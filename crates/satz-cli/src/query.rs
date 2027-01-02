//! `satz query`: rows of a sq pattern over files, as a listing, whole node
//! texts, JSON or a count.

#![expect(
    clippy::disallowed_methods,
    clippy::print_stderr,
    reason = "adapter: runs the query command"
)]

use std::collections::BTreeMap;
use std::io::Write;
use std::iter;
use std::path::PathBuf;
use std::sync::Arc;
use std::time::SystemTime;

use satz::lint::{Config, Corpus, Settings, Spec};
use satz::query::{Capture, Environment, Hit, Query, Row, Value};
use satz::{NodeRef, Tree};
use serde_json::{Map, Number, Value as Json};

use crate::config::{self, Source};
use crate::failure::Failure;
use crate::{Status, edits, input, json, lint};

/// A snippet longer than this many characters is cut.
const SNIPPET: usize = 80;

#[derive(Debug, clap::Args)]
#[command(group = clap::ArgGroup::new("output").args(["json", "text", "count", "raw", "write"]))]
pub(crate) struct Args {
    /// The sq pattern.
    pattern: String,
    /// A file or directory to read instead of the current directory
    /// (repeatable).
    #[arg(long = "path", value_name = "PATH")]
    paths: Vec<PathBuf>,
    #[command(flatten)]
    output: Output,
    /// Order rows by ?var, @value or @capture.key, descending with a leading -.
    #[arg(long, value_name = "KEY", allow_hyphen_values = true)]
    sort: Option<String>,
    /// Print at most N rows.
    #[arg(long, value_name = "N")]
    limit: Option<usize>,
    #[arg(
        long,
        value_name = "DIR",
        help = "The Model2Vec directory for (similar …) [default: [lint.semantic] model_path]"
    )]
    model: Option<PathBuf>,
    /// Apply the query's edits to the files instead of printing their diff.
    #[arg(long)]
    write: bool,
}

#[derive(Debug, clap::Args)]
struct Output {
    /// Print rows as JSON objects keyed by capture.
    #[arg(long)]
    json: bool,
    /// Print whole node texts.
    #[arg(long)]
    text: bool,
    /// Print the number of rows.
    #[arg(long)]
    count: bool,
    /// Print each row's values of @NAME, or each node's source, verbatim.
    #[arg(long, value_name = "@NAME")]
    raw: Option<String>,
}

pub(crate) fn run(args: &Args, config: &Source, out: &mut impl Write) -> Result<Status, Failure> {
    let mut spec = Spec::default();
    config::DEFAULT.clone_into(&mut spec.labels.inline);
    spec.schema = input::frontends(false)?
        .schema()
        .map_err(|error| Failure::chain(&error))?;
    let modules = Config::new(lint::layers()?, spec, Settings::default())
        .map_err(|error| Failure::chain(&error))?;
    let query = modules
        .query(&args.pattern, args.sort.as_deref())
        .map_err(|error| Failure::explain(&args.pattern, &error))?;
    let mut trees = input::read(&args.paths, &input::frontends(query.prose())?)?;
    if query.reads_opacity() {
        lint::annotate(&mut trees, config.load()?.opacity.as_deref())?;
    }
    let mut environment = Environment::new(SystemTime::now());
    if query.is_semantic() {
        let dir = match &args.model {
            Some(dir) => dir.clone(),
            None => config.load()?.model.ok_or_else(|| {
                Failure::new(
                    "(similar …) needs a semantic model; pass --model or set [lint.semantic] model_path",
                )
            })?,
        };
        environment.embed = Some(Arc::new(config::model(&dir)?));
    }
    let corpus = Corpus::new(trees, environment).map_err(|error| Failure::chain(&error))?;
    let mut rows = query
        .run(&corpus.tree, &corpus.environment)
        .map_err(|error| Failure::chain(&error))?;
    if query.has_edits() {
        let Output {
            json,
            text,
            count,
            ref raw,
        } = args.output;
        if json || text || count || raw.is_some() || args.limit.is_some() {
            return Err(Failure::new(
                "a query with edits prints their diff; drop --json, --text, --count, --raw and --limit",
            ));
        }
        let changes = query
            .changes(&rows, &corpus.tree, &corpus.environment.params)
            .map_err(|error| Failure::chain(&error))?;
        if edits::emit(&changes, args.write, out)? == 0 {
            eprintln!("satz: no edits");
        }
        return Ok(Status::Clean);
    }
    if args.write {
        return Err(Failure::new(
            "--write applies edits, and the query makes none",
        ));
    }
    let total = rows.len();
    if args.output.count {
        writeln!(out, "{total}")?;
        return Ok(Status::Clean);
    }
    if let Some(limit) = args.limit {
        rows.truncate(limit);
    }
    if let Some(raw) = &args.output.raw {
        return raw_values(out, &query, &corpus.tree, &rows, raw);
    }
    let printer = Printer {
        query: &query,
        tree: &corpus.tree,
    };
    if args.output.json {
        json::write(out, &printer.json(&rows))?;
    } else if rows.is_empty() {
        eprintln!("satz: no matches");
    } else {
        printer.listing(out, &rows, args.output.text)?;
        if rows.len() < total {
            eprintln!("satz: {} of {total} rows shown", rows.len());
        }
    }
    Ok(Status::Clean)
}

/// Each row's values of the capture `raw` names, or each node's source,
/// verbatim with a line break each.
fn raw_values(
    out: &mut impl Write,
    query: &Query,
    tree: &Tree,
    rows: &[Row],
    raw: &str,
) -> Result<Status, Failure> {
    let Some(name) = raw
        .strip_prefix('@')
        .filter(|name| query.captures().iter().any(|capture| capture == name))
    else {
        return Err(Failure::new(format!(
            "--raw {raw} names no capture of the query"
        )));
    };
    for capture in rows.iter().filter_map(|row| row.captures.get(name)) {
        match capture {
            Capture::Value(value) => writeln!(out, "{value}")?,
            Capture::Values(values) => {
                for value in values {
                    writeln!(out, "{value}")?;
                }
            }
            Capture::Nodes(hits) | Capture::Collected(hits) => {
                for hit in hits {
                    match hit {
                        Hit::Node(id) => {
                            if let Some(node) = tree.get(*id) {
                                writeln!(out, "{}", node.source())?;
                            }
                        }
                        _ => writeln!(out)?,
                    }
                }
            }
            _ => {}
        }
    }
    Ok(Status::Clean)
}

struct Printer<'a> {
    query: &'a Query,
    tree: &'a Tree,
}

impl Printer<'_> {
    /// Rows as JSON: each capture by name, the
    /// unnamed one as `match`, and each variable as `?name`.
    fn json(&self, rows: &[Row]) -> Json {
        let records = rows
            .iter()
            .map(|row| {
                let mut record = Map::new();
                for name in self.query.captures() {
                    let key = if name.is_empty() { "match" } else { name };
                    let value = row
                        .captures
                        .get(name)
                        .map_or(Json::Null, |capture| self.capture_json(capture));
                    record.insert(key.to_owned(), value);
                }
                for (name, value) in &row.vars {
                    record.insert(format!("?{name}"), Json::String(value.clone()));
                }
                Json::Object(record)
            })
            .collect();
        Json::Array(records)
    }

    fn capture_json(&self, capture: &Capture) -> Json {
        match capture {
            Capture::Nodes(hits) | Capture::Collected(hits) => match hits.as_slice() {
                [] => Json::Null,
                [hit] => self.hit_json(hit),
                hits => Json::Array(hits.iter().map(|hit| self.hit_json(hit)).collect()),
            },
            Capture::Value(value) => value_json(value),
            Capture::Values(values) => Json::Array(values.iter().map(value_json).collect()),
            _ => Json::Null,
        }
    }

    fn hit_json(&self, hit: &Hit) -> Json {
        let Some(node) = self.describe(hit) else {
            return Json::Null;
        };
        let mut record = Map::new();
        record.insert("address".to_owned(), Json::String(node.address));
        record.insert("type".to_owned(), Json::String(node.kind.to_owned()));
        record.insert(
            "attrs".to_owned(),
            Json::Object(
                node.attrs
                    .iter()
                    .map(|(k, v)| (k.clone(), Json::String(v.clone())))
                    .collect(),
            ),
        );
        if node.kind != "file" {
            record.insert(
                "lines".to_owned(),
                Json::Array(vec![node.lines.0.into(), node.lines.1.into()]),
            );
            record.insert("text".to_owned(), Json::String(node.text.to_owned()));
        }
        Json::Object(record)
    }

    /// Rows as a listing: the shown variables, then a line
    /// per capture, and a blank line between rows of several lines.
    fn listing(&self, out: &mut impl Write, rows: &[Row], whole: bool) -> std::io::Result<()> {
        let shown = self.query.shown_vars();
        let captures = self.query.captures();
        for (index, row) in rows.iter().enumerate() {
            let vars: Vec<String> = shown
                .iter()
                .filter_map(|name| Some(format!("?{name}={}", row.vars.get(*name)?)))
                .collect();
            if index > 0 && (captures.len() > 1 || !vars.is_empty()) && !whole {
                writeln!(out)?;
            }
            if !vars.is_empty() {
                writeln!(out, "{}", vars.join("  "))?;
            }
            for name in captures {
                let label = if name.is_empty() {
                    String::new()
                } else {
                    format!("@{name}  ")
                };
                match row.captures.get(name) {
                    Some(Capture::Value(value)) => writeln!(out, "{label}{value}")?,
                    Some(Capture::Values(values)) => {
                        let values: Vec<String> = values.iter().map(Value::to_string).collect();
                        writeln!(out, "{label}{}", values.join(", "))?;
                    }
                    Some(Capture::Collected(hits)) if !whole => {
                        let (one, many) = if name.is_empty() {
                            ("match", "matches")
                        } else {
                            ("node", "nodes")
                        };
                        let noun = if hits.len() == 1 { one } else { many };
                        writeln!(out, "{label}{} {noun}", hits.len())?;
                    }
                    Some(Capture::Nodes(hits) | Capture::Collected(hits)) => {
                        for node in hits.iter().filter_map(|hit| self.describe(hit)) {
                            writeln!(out, "{label}{}", node.line())?;
                            if whole && !node.text.is_empty() {
                                writeln!(out, "{}\n", node.text)?;
                            }
                        }
                    }
                    _ => writeln!(out, "{label}-")?,
                }
            }
        }
        Ok(())
    }

    fn describe<'h>(&'h self, hit: &'h Hit) -> Option<Described<'h>> {
        match hit {
            Hit::Node(id) => self.tree.get(*id).map(Described::node),
            Hit::Row(attrs) => Some(Described::row(attrs)),
            _ => None,
        }
    }
}

/// What output shows of a hit.
struct Described<'a> {
    address: String,
    kind: &'a str,
    attrs: &'a BTreeMap<String, String>,
    lines: (u32, u32),
    text: &'a str,
}

impl<'a> Described<'a> {
    fn node(node: NodeRef<'a>) -> Self {
        let data = node.node();
        let lines = data
            .origin
            .position()
            .map_or((0, 0), |at| (at.line(), at.end_line()));
        Self {
            address: address(node),
            kind: &data.kind,
            attrs: &data.attrs,
            lines,
            text: &data.text,
        }
    }

    fn row(attrs: &'a BTreeMap<String, String>) -> Self {
        Self {
            address: String::new(),
            kind: "row",
            attrs,
            lines: (0, 0),
            text: "",
        }
    }

    /// `address  L3-5  type  snippet`.
    fn line(&self) -> String {
        let mut parts = vec![self.address.clone()];
        let (first, last) = self.lines;
        if first > 0 && self.kind != "file" {
            parts.push(if last > first {
                format!("L{first}-{last}")
            } else {
                format!("L{first}")
            });
        }
        parts.push(self.kind.to_owned());
        if let Some(snippet) = self.snippet() {
            parts.push(snippet);
        }
        parts.join("  ")
    }

    /// The first non-blank line of the text, or a section's title.
    fn snippet(&self) -> Option<String> {
        let text = match self.kind {
            "section" => self.attrs.get("title").map_or("", String::as_str),
            _ => self.text,
        };
        let line = text.lines().map(str::trim).find(|line| !line.is_empty())?;
        Some(if line.chars().count() > SNIPPET {
            line.chars()
                .take(SNIPPET - 1)
                .chain(iter::once('…'))
                .collect()
        } else {
            line.to_owned()
        })
    }
}

/// The enclosing file's path, with the enclosing section's id after `#`.
fn address(node: NodeRef<'_>) -> String {
    let enclosing = |kind: &str| {
        iter::once(node)
            .chain(node.ancestors())
            .find(|n| n.node().kind == kind)
    };
    let Some(file) = enclosing("file") else {
        return String::new();
    };
    let mut address = file.node().attrs.get("path").cloned().unwrap_or_default();
    if let Some(id) = enclosing("section")
        .and_then(|section| section.node().attrs.get("id"))
        .filter(|id| !id.is_empty())
    {
        address.push('#');
        address.push_str(id);
    }
    address
}

fn value_json(value: &Value) -> Json {
    match value {
        Value::Number(n) => {
            Number::from_f64(*n).map_or_else(|| Json::String(n.to_string()), Json::Number)
        }
        Value::Text(text) => Json::String(text.clone()),
    }
}

#[cfg(test)]
mod tests {
    use satz::Frontend;
    use satz::markdown::Markdown;
    use satz::query::{Schema, Table};
    use satz::tree::Source;

    use super::*;

    #[test]
    fn raw_prints_an_empty_line_per_data_row() {
        let tree = Markdown::new().parse(&Arc::new(Source::new("a.md", "# A\n")));
        let mut env = Environment::new(SystemTime::UNIX_EPOCH);
        env.data = BTreeMap::from([(
            "t".to_owned(),
            Table::List(vec!["x".to_owned(), "y".to_owned()]),
        )]);
        let query = Query::read(r#"(row :table "t") @r"#, &Schema::core(), None).unwrap();
        let rows = query.run(&tree, &env).unwrap();
        let mut out = Vec::new();
        raw_values(&mut out, &query, &tree, &rows, "@r").unwrap();
        assert_eq!(String::from_utf8(out).unwrap(), "\n\n");
    }
}
