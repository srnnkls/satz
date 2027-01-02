//! `satz lint`: satz's std rules, the lint modules of the user's and the
//! project's layers and `satz.toml`'s inline rules over files, and
//! `satz lint test`, which runs every rule's examples.
//!
//! The user's layer is `$XDG_CONFIG_HOME/satz/lint`, or `~/.config/satz/lint`;
//! the project's is `.satz/lint` in the nearest directory holding `.git`, or
//! else in the current directory.

#![expect(
    clippy::disallowed_methods,
    clippy::print_stderr,
    reason = "adapter: runs the lint command"
)]

use std::collections::{BTreeMap, BTreeSet};
use std::env;
use std::fmt;
use std::io::{self, Read, Write};
use std::path::{Path, PathBuf};
use std::sync::Arc;
use std::time::SystemTime;

use satz::lint::{
    CompileError, Config, Corpus, Diagnostic, Expect, Layer, Outcome, Plan, RuleId, Score,
    Selection, Settings, Severity, Spec,
};
use satz::markdown::Markdown;
use satz::query::{Environment, Value};
use satz::{Frontend, Frontends, Origin, Tree};
use serde::{Serialize, Serializer};

use crate::config::{self, Source};
use crate::failure::Failure;
use crate::{Status, edits, input, json};

#[derive(Debug, clap::Args)]
#[command(args_conflicts_with_subcommands = true)]
pub(crate) struct Args {
    #[command(subcommand)]
    command: Option<Command>,
    /// Files and directories to lint, `-` for stdin [default: the current
    /// directory]
    paths: Vec<PathBuf>,
    /// The path stdin is shown as, which also picks its frontend.
    #[arg(long, value_name = "PATH")]
    stdin_path: Option<PathBuf>,
    /// Diagnostic output.
    #[arg(long, value_enum, default_value_t = Format::Text)]
    format: Format,
    /// Exit unsuccessfully on warnings as well as errors.
    #[arg(long)]
    strict: bool,
    /// Rules to disable (comma-separated, repeatable).
    #[arg(long, value_name = "RULE", value_delimiter = ',')]
    disable: Vec<String>,
    /// Default-off rules, modules or folders of modules to run, and profiles
    /// to apply (comma-separated, repeatable).
    #[arg(long, value_name = "NAME", value_delimiter = ',')]
    enable: Vec<String>,
    /// Apply the edits of the rules that found something.
    #[arg(long)]
    fix: bool,
    /// Add to each JSON finding the values its message prints.
    #[arg(long)]
    values: bool,
}

#[derive(Debug, clap::Subcommand)]
enum Command {
    /// Run every rule's Matches and Passes examples.
    Test,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, clap::ValueEnum)]
enum Format {
    Text,
    Json,
}

pub(crate) fn run(args: &Args, source: &Source, out: &mut impl Write) -> Result<Status, Failure> {
    let config::Config {
        mut settings,
        model,
        opacity,
    } = source.load()?;
    for id in &args.disable {
        let id = RuleId::new(id.as_str()).map_err(|error| Failure::chain(&error))?;
        settings.disable.insert(id);
    }
    settings.enable.extend(args.enable.iter().cloned());
    let environment = environment(settings.semantic, model.as_deref())?;
    let frontends = input::frontends(false)?;
    let mut spec = Spec::default();
    config::DEFAULT.clone_into(&mut spec.labels.inline);
    spec.schema = frontends.schema().map_err(|error| Failure::chain(&error))?;
    let config = Config::new(layers()?, spec, settings).map_err(|error| Failure::chain(&error))?;
    let plan = Plan::compile(&config).map_err(|error| compiled(&error, config.settings()))?;
    if let Some(Command::Test) = &args.command {
        return test(&plan, &environment, out);
    }
    if args.values && args.format != Format::Json {
        return Err(Failure::new(
            "--values adds to JSON findings; pass --format json",
        ));
    }
    let sources = sources(args, &frontends)?;
    let mut corpus = Corpus::new(input::parse(&sources, &frontends), environment)
        .map_err(|error| Failure::chain(&error))?;
    if plan.reads_prose(&Selection::All) {
        let mut trees = input::parse(&sources, &input::frontends(true)?);
        if plan.reads_opacity(&Selection::All) {
            annotate(&mut trees, opacity.as_deref())?;
        }
        corpus = corpus
            .with_prose(trees)
            .map_err(|error| Failure::chain(&error))?;
    }
    let diagnostics = plan
        .run(&corpus, &Selection::All)
        .map_err(|error| Failure::chain(&error))?;
    match args.format {
        Format::Json => json::write(
            out,
            &diagnostics
                .iter()
                .map(|diagnostic| Record::new(diagnostic, args.values))
                .collect::<Vec<_>>(),
        )?,
        Format::Text => {
            for diagnostic in &diagnostics {
                let (line, column) = location(diagnostic.origin());
                writeln!(
                    out,
                    "{}:{line}:{column}: {} [{}] {}",
                    diagnostic.origin().file(),
                    diagnostic.severity(),
                    diagnostic.rule(),
                    diagnostic.message()
                )?;
            }
        }
    }
    if args.fix {
        let fixes = diagnostics.iter().flat_map(Diagnostic::fixes).cloned();
        edits::emit(&fixes.collect::<Vec<_>>(), true, &mut io::stderr())?;
    }
    let failing = diagnostics
        .iter()
        .any(|d| args.strict || d.severity() == Severity::Error);
    Ok(if failing {
        Status::Findings
    } else {
        Status::Clean
    })
}

/// The files `args` name: stdin for `-`, read once and shown as
/// `--stdin-path`, beside the files of the other paths.
fn sources(args: &Args, frontends: &Frontends) -> Result<Vec<input::File>, Failure> {
    let stdin = args
        .paths
        .iter()
        .filter(|path| path.as_os_str() == "-")
        .count();
    if stdin > 1 {
        return Err(Failure::new("- reads stdin, which can be named once"));
    }
    if stdin == 1 && args.fix {
        return Err(Failure::new("--fix writes files, and stdin is no file"));
    }
    if stdin == 0 && args.stdin_path.is_some() {
        return Err(Failure::new("--stdin-path names stdin, which only - reads"));
    }
    let roots: Vec<PathBuf> = args
        .paths
        .iter()
        .filter(|path| path.as_os_str() != "-")
        .cloned()
        .collect();
    let mut files = if roots.is_empty() && stdin == 1 {
        Vec::new()
    } else {
        input::files(&roots, frontends)?
    };
    if stdin == 1 {
        let shown = args
            .stdin_path
            .clone()
            .unwrap_or_else(|| PathBuf::from("stdin.md"));
        let mut text = String::new();
        io::stdin().read_to_string(&mut text)?;
        let file = input::File::named(&shown, text, frontends)
            .ok_or_else(|| Failure::new("no frontend reads stdin"))?;
        if files.iter().any(|other| other.name() == file.name()) {
            return Err(Failure::new(format!(
                "--stdin-path {} names a file that is linted too",
                file.name()
            )));
        }
        files.push(file);
    }
    Ok(files)
}

/// The environment rules run in, with the semantic model `dir` holds when
/// semantic rules are enabled.
fn environment(semantic: bool, dir: Option<&Path>) -> Result<Environment, Failure> {
    let mut environment = Environment::new(SystemTime::now());
    if semantic {
        let dir =
            dir.ok_or_else(|| Failure::new("semantic rules are enabled but no model_path is set"))?;
        environment.embed = Some(Arc::new(config::model(dir)?));
    }
    Ok(environment)
}

/// Adds the phrases to `trees` that the model in `dir` marks as opaque.
pub(crate) fn annotate(trees: &mut [Tree], dir: Option<&Path>) -> Result<(), Failure> {
    let dir = dir.ok_or_else(|| {
        Failure::new("opaque phrases need a model that marks them; set [lint.opacity] model_path")
    })?;
    let model = config::opacity(dir)?;
    for tree in trees {
        satz::opacity::annotate(tree, &model).map_err(|error| Failure::chain(&error))?;
    }
    Ok(())
}

/// The module layers that exist: the user's, then the project's.
pub(crate) fn layers() -> Result<Vec<Layer>, Failure> {
    let user = env::var_os("XDG_CONFIG_HOME")
        .filter(|dir| !dir.is_empty())
        .map(PathBuf::from)
        .or_else(|| env::home_dir().map(|home| home.join(".config")))
        .map(|dir| dir.join("satz/lint"));
    let cwd = env::current_dir()?;
    let project = cwd
        .ancestors()
        .find(|dir| dir.join(".git").exists())
        .unwrap_or(&cwd)
        .join(".satz/lint");
    user.into_iter()
        .chain([project])
        .filter(|dir| dir.is_dir())
        .map(|dir| Layer::read_dir(None, dir).map_err(|error| Failure::chain(&error)))
        .collect()
}

/// A compile error; an inline rule's query error points into its query.
fn compiled(error: &CompileError, settings: &Settings) -> Failure {
    if let CompileError::Query {
        module,
        rule,
        source,
    } = error
        && let Some(inline) = settings.rules.iter().find(|inline| &inline.id == rule)
    {
        return Failure::explain(&inline.query, source)
            .context(format!("module {module:?}, rule {rule}"));
    }
    Failure::chain(error)
}

/// Runs each example over a corpus of its Markdown, printing the failures.
fn test(plan: &Plan, environment: &Environment, out: &mut impl Write) -> Result<Status, Failure> {
    let (markdown, prose) = (Markdown::new(), Markdown::new().with_prose());
    let reads_prose: BTreeSet<&RuleId> = plan
        .rules()
        .iter()
        .filter(|rule| rule.prose)
        .map(|rule| &rule.id)
        .collect();
    let examples = plan.examples();
    let mut failed = 0;
    for example in examples {
        let source = Arc::new(satz::tree::Source::new("example.md", example.text.as_str()));
        let tree = |markdown: &Markdown| {
            let mut tree = markdown.parse(&source);
            let root = tree.root().id();
            if let Some(file) = tree.node_mut(root) {
                file.attrs
                    .insert("path".to_owned(), "example.md".to_owned());
            }
            tree
        };
        let mut corpus = Corpus::new([tree(&markdown)], environment.clone())
            .map_err(|error| Failure::chain(&error))?;
        if reads_prose.contains(&example.rule) {
            corpus = corpus
                .with_prose([tree(&prose)])
                .map_err(|error| Failure::chain(&error))?;
        }
        let at = format!("{}:{}", example.module, example.line);
        let found = match plan.run_example(example, &corpus) {
            Ok(Outcome::Pass) => continue,
            Ok(Outcome::Fail { found }) => found,
            Ok(_) => 0,
            Err(error) => {
                failed += 1;
                writeln!(out, "{at}: {}", Failure::chain(&error))?;
                continue;
            }
        };
        failed += 1;
        match example.expect {
            Expect::Matches => writeln!(
                out,
                "{at}: {} should report this example, but did not",
                example.rule
            )?,
            Expect::Passes => writeln!(
                out,
                "{at}: {} should pass this example, but reported {found} diagnostics",
                example.rule
            )?,
        }
    }
    if failed > 0 {
        eprintln!("satz: {failed} of {} lint examples failed", examples.len());
        return Ok(Status::Findings);
    }
    writeln!(out, "{} lint examples passed", examples.len())?;
    Ok(Status::Clean)
}

/// The line and column of `origin`; a whole-file origin points at 1:1.
fn location(origin: &Origin) -> (u32, u32) {
    origin
        .position()
        .map_or((1, 1), |at| (at.line(), at.column()))
}

/// A diagnostic as `--format json` writes it.
#[derive(Serialize)]
struct Record<'a> {
    path: &'a str,
    line: u32,
    column: u32,
    #[serde(serialize_with = "display")]
    severity: Severity,
    rule: &'a str,
    message: &'a str,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    related: Vec<Location<'a>>,
    #[serde(skip_serializing_if = "Option::is_none")]
    similarity: Option<f64>,
    #[serde(skip_serializing_if = "Option::is_none")]
    method: Option<&'static str>,
    #[serde(skip_serializing_if = "<[String]>::is_empty")]
    shared_phrases: &'a [String],
    #[serde(skip_serializing_if = "Option::is_none")]
    model: Option<&'a str>,
    #[serde(skip_serializing_if = "BTreeMap::is_empty")]
    values: BTreeMap<&'a str, serde_json::Value>,
}

fn display<S: Serializer>(value: &impl fmt::Display, serializer: S) -> Result<S::Ok, S::Error> {
    serializer.collect_str(value)
}

#[derive(Serialize)]
struct Location<'a> {
    path: &'a str,
    line: u32,
    column: u32,
}

impl<'a> Location<'a> {
    fn new(origin: &'a Origin) -> Self {
        let (line, column) = location(origin);
        Self {
            path: origin.file(),
            line,
            column,
        }
    }
}

impl<'a> Record<'a> {
    fn new(diagnostic: &'a Diagnostic, values: bool) -> Self {
        let origin = Location::new(diagnostic.origin());
        let (method, shared_phrases, model): (_, &[String], _) = match diagnostic.score() {
            Some(Score::Jaccard { shared, .. }) => (Some("jaccard"), shared, None),
            Some(Score::Containment { shared, .. }) => (Some("containment"), shared, None),
            Some(Score::Cosine { model, .. }) => (Some("cosine"), &[], Some(model.as_str())),
            _ => (None, &[], None),
        };
        Self {
            path: origin.path,
            line: origin.line,
            column: origin.column,
            severity: diagnostic.severity(),
            rule: diagnostic.rule().as_str(),
            message: diagnostic.message(),
            related: diagnostic.related().iter().map(Location::new).collect(),
            similarity: diagnostic.score().map(Score::value),
            method,
            shared_phrases,
            model,
            values: diagnostic
                .values()
                .iter()
                .filter(|_| values)
                .map(|(name, value)| {
                    let value = match value {
                        Value::Number(n) => serde_json::Number::from_f64(*n)
                            .map_or(serde_json::Value::Null, serde_json::Value::Number),
                        Value::Text(text) => serde_json::Value::String(text.clone()),
                    };
                    (name.as_str(), value)
                })
                .collect(),
        }
    }
}
