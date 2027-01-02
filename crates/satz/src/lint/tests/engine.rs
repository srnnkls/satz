use std::collections::{BTreeMap, BTreeSet};
use std::sync::Arc;
use std::time::UNIX_EPOCH;

use crate::frontend::Frontend;
use crate::lint::*;
use crate::markdown::Markdown;
use crate::query::{self, CORPUS, Environment, ReadErrorKind, Table, Value};
use crate::similarity::{Embed, EmbedError};
use crate::tree::Source;

fn id(id: &str) -> RuleId {
    RuleId::new(id).unwrap()
}

fn compile(layers: Vec<Layer>, settings: Settings) -> Result<Plan, CompileError> {
    Plan::compile(&Config::new(layers, Spec::default(), settings).unwrap())
}

fn plan(settings: Settings) -> Plan {
    compile(vec![], settings).unwrap()
}

fn module(path: &str, text: &str) -> Layer {
    Layer::from_files(
        None,
        vec![ModuleFile {
            path: path.to_owned(),
            text: text.to_owned(),
        }],
    )
    .unwrap()
}

/// Markdown files with their `path`, as the CLI's walker reads them.
fn corpus(files: &[(&str, &str)]) -> Corpus {
    let markdown = Markdown::new();
    let trees = files.iter().map(|&(path, text)| {
        let mut tree = markdown.parse(&Arc::new(Source::new(path, text)));
        let root = tree.root().id();
        let file = tree.node_mut(root).unwrap();
        file.attrs.insert("path".to_owned(), path.to_owned());
        tree
    });
    Corpus::new(trees, Environment::new(UNIX_EPOCH)).unwrap()
}

fn example_corpus(text: &str) -> Corpus {
    let plain = corpus(&[("example.md", text)]);
    #[cfg(feature = "prose")]
    {
        let mut tree = Markdown::new()
            .with_prose()
            .parse(&Arc::new(Source::new("example.md", text)));
        let root = tree.root().id();
        let file = tree.node_mut(root).unwrap();
        file.attrs
            .insert("path".to_owned(), "example.md".to_owned());
        plain.with_prose([tree]).unwrap()
    }
    #[cfg(not(feature = "prose"))]
    plain
}

fn run(plan: &Plan, files: &[(&str, &str)]) -> Vec<Diagnostic> {
    plan.run(&corpus(files), &Selection::All).unwrap()
}

fn listed(diagnostics: &[Diagnostic]) -> Vec<String> {
    diagnostics
        .iter()
        .map(|d| format!("{} {}: {}", d.rule(), d.origin(), d.message()))
        .collect()
}

fn configured(rule: &str, params: &[(&str, Value)], data: &[(&str, Table)]) -> Settings {
    let config = RuleConfig {
        params: params
            .iter()
            .map(|(k, v)| ((*k).to_owned(), v.clone()))
            .collect(),
        data: data
            .iter()
            .map(|(k, v)| ((*k).to_owned(), v.clone()))
            .collect(),
        ..RuleConfig::default()
    };
    Settings {
        config: BTreeMap::from([(id(rule), config)]),
        ..Settings::default()
    }
}

fn outdated() -> Table {
    Table::Map(vec![(
        "legacy-model".to_owned(),
        "current-model".to_owned(),
    )])
}

#[test]
fn std_examples_pass() {
    let plan = plan(Settings::default());
    assert!(!plan.examples().is_empty(), "{:?}", plan.examples());
    for example in plan.examples() {
        let outcome = plan
            .run_example(example, &example_corpus(&example.text))
            .unwrap();
        assert_eq!(
            outcome,
            Outcome::Pass,
            "{} line {}",
            example.module,
            example.line
        );
    }
}

#[test]
fn std_rules_come_from_their_modules() {
    let plan = plan(Settings::default());
    let rules: Vec<(&str, &str)> = plan
        .rules()
        .iter()
        .filter(|r| !r.default_off)
        .map(|r| (r.id.as_str(), r.module.as_str()))
        .collect();
    assert_eq!(
        rules,
        [
            ("duplicate-content", "std/duplicates"),
            ("outdated-reference", "std/links"),
            ("similar-content", "std/similarity"),
            ("semantic-content", "std/similarity"),
            ("duplicate-heading", "std/structure"),
        ]
    );
}

#[test]
fn examples_type_their_settings_as_the_rule_declares() {
    let plan = plan(Settings::default());
    let example = |rule: &str| {
        plan.examples()
            .iter()
            .find(|e| e.rule.as_str() == rule)
            .unwrap()
    };
    let duplicates = example("duplicate-content");
    assert_eq!((duplicates.line, duplicates.expect), (27, Expect::Matches));
    assert_eq!(duplicates.params["min-words"], Value::Number(3.0));
    assert_eq!(example("outdated-reference").data["outdated"], outdated());
}

const ALPHA: &str = "---
name: alpha
description: Fixture skill on which every satz rule fires.
---

# Alpha

## Usage

The gate runs every formatter, linter and test before a commit lands on the main branch.

The gate runs every formatter, linter and test before a commit lands on the main branch.

The gate runs every formatter, linter and the tests before any commit lands on the main branch today.

Use legacy-model here.

## Usage

Before a change lands on main, the gate executes all formatters, linters and tests first.
";

const BETA: &str = "---
name: beta
description: Repeats a heading but disables duplicate-heading for itself.
henia.lint.disable: duplicate-heading
---

# Beta

## Notes

Short.

## Notes

Shorter.
";

#[test]
fn parity_fixture_findings_match_henia() {
    let mut settings = configured(
        "similar-content",
        &[
            ("similarity", Value::Number(0.3)),
            ("containment", Value::Number(0.8)),
        ],
        &[],
    );
    settings.config.insert(
        id("outdated-reference"),
        RuleConfig {
            data: BTreeMap::from([("outdated".to_owned(), outdated())]),
            ..RuleConfig::default()
        },
    );
    "henia.lint.disable".clone_into(&mut settings.disable_key);
    let found = run(
        &plan(settings),
        &[
            ("skills/alpha/SKILL.md", ALPHA),
            ("skills/beta/SKILL.md", BETA),
        ],
    );
    assert_eq!(
        listed(&found),
        [
            "duplicate-content skills/alpha/SKILL.md:12:1: paragraph duplicates skills/alpha/SKILL.md:10",
            "similar-content skills/alpha/SKILL.md:14:1: paragraph has 42.9% word-shingle jaccard with skills/alpha/SKILL.md:10; shared phrases: commit lands on; every formatter linter; formatter linter and; gate runs every; lands on the",
            "outdated-reference skills/alpha/SKILL.md:16:5: \"legacy-model\" is marked outdated; use \"current-model\"",
            "duplicate-heading skills/alpha/SKILL.md:18:4: heading repeated; first occurrence on line 8",
        ]
    );
    let related: Vec<String> = found
        .iter()
        .map(|d| d.related().iter().map(ToString::to_string).collect())
        .collect();
    assert_eq!(
        related,
        [
            "skills/alpha/SKILL.md:10:1",
            "skills/alpha/SKILL.md:10:1",
            "",
            "skills/alpha/SKILL.md:8:4",
        ]
    );
    let shared = [
        "commit lands on",
        "every formatter linter",
        "formatter linter and",
        "gate runs every",
        "lands on the",
    ];
    assert_eq!(
        found[1].score(),
        Some(&Score::Jaccard {
            value: 0.428_571_428_571_428_55,
            shared: shared.map(str::to_owned).to_vec(),
        })
    );
    assert_eq!(found[0].score(), None);
}

#[derive(Debug)]
struct Soup;

impl Embed for Soup {
    fn model(&self) -> &'static str {
        "soup"
    }

    fn embed(&self, text: &str) -> Result<Vec<f32>, EmbedError> {
        Ok(if text.contains("soup") {
            vec![0.0, 1.0]
        } else {
            vec![1.0, 0.0]
        })
    }
}

fn semantic(enabled: bool) -> Settings {
    let mut settings = configured(
        "semantic-content",
        &[
            ("min-words", Value::Number(1.0)),
            ("threshold", Value::Number(0.85)),
        ],
        &[],
    );
    settings.config.insert(
        id("duplicate-content"),
        RuleConfig {
            params: BTreeMap::from([("min-words".to_owned(), Value::Number(1.0))]),
            ..RuleConfig::default()
        },
    );
    settings.semantic = enabled;
    settings
}

#[test]
fn semantic_rules_run_with_a_model_once_enabled() {
    let mut corpus = corpus(&[
        ("a.md", "Repair broken program.\n"),
        ("b.md", "Fix faulty code.\n"),
        ("c.md", "Simmer vegetable soup.\n"),
        ("d.md", "Repair broken program.\n"),
    ]);
    corpus.environment.embed = Some(Arc::new(Soup));
    let found = plan(semantic(true)).run(&corpus, &Selection::All).unwrap();
    assert_eq!(
        listed(&found),
        [
            "semantic-content b.md:1:1: paragraph may express similar instructions to a.md:1 (cosine 1.000); review meaning and constraints",
            "duplicate-content d.md:1:1: paragraph duplicates a.md:1",
        ]
    );
    assert_eq!(
        found[0].score(),
        Some(&Score::Cosine {
            value: 1.0,
            model: "soup".to_owned()
        })
    );
    let lexical = plan(semantic(false)).run(&corpus, &Selection::All).unwrap();
    assert_eq!(listed(&lexical), listed(&found[1..]));
}

#[test]
fn semantic_findings_defer_to_lexical_ones() {
    let mut settings = semantic(true);
    settings.config.insert(
        id("similar-content"),
        configured(
            "similar-content",
            &[
                ("min-words", Value::Number(4.0)),
                ("similarity", Value::Number(0.3)),
            ],
            &[],
        )
        .config
        .remove(&id("similar-content"))
        .unwrap(),
    );
    let mut corpus = corpus(&[(
        "a.md",
        "Repair the broken program and review the changes.\n\nRepair the broken program and review the fixes.\n",
    )]);
    corpus.environment.embed = Some(Arc::new(Soup));
    let found = plan(settings.clone())
        .run(&corpus, &Selection::All)
        .unwrap();
    assert_eq!(
        found.iter().map(|d| d.rule().as_str()).collect::<Vec<_>>(),
        ["similar-content"]
    );
    let only = Selection::Only(BTreeSet::from([id("semantic-content")]));
    let found = plan(settings).run(&corpus, &only).unwrap();
    assert_eq!(
        found.iter().map(|d| d.rule().as_str()).collect::<Vec<_>>(),
        ["semantic-content"]
    );
}

#[test]
fn outdated_references_point_at_the_match_in_any_case() {
    let settings = configured("outdated-reference", &[], &[("outdated", outdated())]);
    let found = run(
        &plan(settings),
        &[("a.md", "Prefer\nthe Legacy-Model now.\n")],
    );
    assert_eq!(
        listed(&found),
        ["outdated-reference a.md:2:5: \"legacy-model\" is marked outdated; use \"current-model\""]
    );
}

#[test]
fn duplicate_directive_content_reports_the_original() {
    let paragraph = "Inspect every changed function and report concrete failures with enough context to reproduce the problem.";
    let first = format!(":::instruction\n{paragraph}\n:::\n");
    let second = format!(
        ":::outer\n:::instruction\n{}\n:::\n:::\n",
        paragraph.to_uppercase()
    );
    let found = run(
        &plan(Settings::default()),
        &[("a.md", &first), ("b.md", &second)],
    );
    assert_eq!(
        listed(&found),
        ["duplicate-content b.md:3:1: paragraph duplicates a.md:2"]
    );
    assert_eq!(found[0].related()[0].to_string(), "a.md:2:1");
}

#[test]
fn duplicate_content_keeps_link_destinations_apart() {
    let text = "Read this detailed guide before proceeding with any changes to the project configuration or dependencies.";
    let a = format!("[{text}](https://example.test/first)\n");
    let b = format!("[{text}](https://example.test/second)\n");
    assert_eq!(
        run(&plan(Settings::default()), &[("a.md", &a), ("b.md", &b)]),
        []
    );
}

#[test]
fn duplicate_content_threshold_and_literal_contexts() {
    let text = "Run the checks first.\n\nRun  the checks\nfirst.\n\n```md\nRun the checks first.\n```\n\nRun {{.checks}} first.\n\nRun {{.checks}} first.\n";
    let files = [("a.md", text)];
    assert_eq!(run(&plan(Settings::default()), &files), []);
    let mut settings = configured(
        "duplicate-content",
        &[("min-words", Value::Number(4.0))],
        &[],
    );
    assert_eq!(
        listed(&run(&plan(settings.clone()), &files)),
        ["duplicate-content a.md:3:1: paragraph duplicates a.md:1"]
    );
    settings.disable.insert(id("duplicate-content"));
    assert_eq!(run(&plan(settings), &files), []);
}

struct Similar<'a> {
    name: &'a str,
    a: &'a str,
    b: &'a str,
    method: Option<&'a str>,
    similarity: f64,
    containment: f64,
    want: f64,
}

#[test]
fn lexical_similarity_scores_edits_and_containment() {
    let base = "Inspect every changed function and report concrete failures with enough context to reproduce the problem.";
    let edited = base.replacen("every", "each", 1);
    let contained = format!(
        "Before opening a pull request, follow these steps. {base} Afterwards, summarize your findings clearly for the reviewer."
    );
    let preceded = format!("Additional setup instructions precede the main task. {base}");
    let cases = [
        Similar {
            name: "edited",
            a: base,
            b: &edited,
            method: Some("jaccard"),
            similarity: 0.7,
            containment: 0.0,
            want: 11.0 / 15.0,
        },
        Similar {
            name: "reordered",
            a: "Inspect every changed function and report concrete failures. Include enough context to reproduce the problem.",
            b: "Include enough context to reproduce the problem. Inspect every changed function and report concrete failures.",
            method: Some("jaccard"),
            similarity: 0.7,
            containment: 0.0,
            want: 11.0 / 15.0,
        },
        Similar {
            name: "contained",
            a: base,
            b: &contained,
            method: Some("containment"),
            similarity: 0.9,
            containment: 1.0,
            want: 1.0,
        },
        Similar {
            name: "contained-reverse",
            a: &preceded,
            b: base,
            method: Some("containment"),
            similarity: 0.0,
            containment: 1.0,
            want: 1.0,
        },
        Similar {
            name: "different",
            a: base,
            b: "Prepare the vegetable broth by simmering chopped carrots and onions together in a large covered pot.",
            method: None,
            similarity: 0.7,
            containment: 0.9,
            want: 0.0,
        },
        Similar {
            name: "paraphrase",
            a: base,
            b: "Examine modified routines, identify reproducible defects, and explain each issue clearly so another developer can investigate it.",
            method: None,
            similarity: 0.7,
            containment: 0.9,
            want: 0.0,
        },
    ];
    for case in cases {
        let name = case.name;
        let settings = configured(
            "similar-content",
            &[
                ("similarity", Value::Number(case.similarity)),
                ("containment", Value::Number(case.containment)),
            ],
            &[],
        );
        let a = format!(":::instruction\n{}\n:::\n", case.a);
        let b = format!(":::instruction\n{}\n:::\n", case.b);
        let found = run(&plan(settings), &[("a.md", &a), ("b.md", &b)]);
        let Some(method) = case.method else {
            assert_eq!(found, [], "{name}");
            continue;
        };
        assert_eq!(found.len(), 1, "{name}: {:?}", listed(&found));
        let d = &found[0];
        let (value, shared) = match (d.score(), method) {
            (Some(Score::Jaccard { value, shared }), "jaccard")
            | (Some(Score::Containment { value, shared }), "containment") => (value, shared),
            other => panic!("{name}: {other:?}"),
        };
        assert!((value - case.want).abs() < 1e-10, "{name}: {value}");
        assert_eq!(d.rule().as_str(), "similar-content");
        assert_eq!(d.origin().to_string(), "b.md:2:1", "{name}");
        assert_eq!(d.related()[0].file(), "a.md");
        assert!(
            d.message()
                .contains(&format!("shared phrases: {}", shared[0])),
            "{name}"
        );
    }
}

#[test]
fn lexical_thresholds_and_disabling() {
    let one = "Inspect every changed function and report concrete failures with enough context to reproduce the problem.";
    let a = format!(":::instruction\n{one}\n:::\n");
    let b = format!(
        ":::instruction\n{}\n:::\n",
        one.replacen("every", "each", 1)
    );
    let files = [("a.md", a.as_str()), ("b.md", b.as_str())];
    for params in [
        vec![],
        vec![("similarity", Value::Number(1.0))],
        vec![
            ("similarity", Value::Number(0.7)),
            ("min-words", Value::Number(100.0)),
        ],
    ] {
        let settings = configured("similar-content", &params, &[]);
        assert_eq!(run(&plan(settings), &files), [], "{params:?}");
    }
    let mut settings = configured(
        "similar-content",
        &[("similarity", Value::Number(0.7))],
        &[],
    );
    assert_eq!(run(&plan(settings.clone()), &files).len(), 1);
    settings.disable.insert(id("similar-content"));
    assert_eq!(run(&plan(settings), &files), []);
}

fn inline(rule: &str, query: &str, message: &str) -> InlineRule {
    InlineRule {
        id: id(rule),
        query: query.to_owned(),
        message: message.to_owned(),
        severity: None,
        at: None,
        related: None,
        params: BTreeMap::new(),
        data: BTreeMap::new(),
    }
}

#[test]
fn inline_rules_report_disable_and_take_severity() {
    let file = "---\nname: example\ndescription: Example\n---\n\n:::instruction{priority=low}\nText.\n:::\n\n:::instruction\nmissing\n:::\n\n```md\n:::instruction\n:::\n```\n\n:::instruction{priority=critical}\nTyped.\n:::\n";
    let rule = inline(
        "instruction-priority",
        r#"(directive :name "instruction" :priority (not /^(normal|high|critical)$/)) @d"#,
        "Invalid priority {@d.priority}",
    );
    let mut settings = Settings {
        rules: vec![rule],
        ..Settings::default()
    };
    let files = [("SKILL.md", file)];
    let found = run(&plan(settings.clone()), &files);
    assert_eq!(
        listed(&found),
        [
            "instruction-priority SKILL.md:6:1: Invalid priority low",
            "instruction-priority SKILL.md:10:1: Invalid priority ",
        ]
    );
    assert_eq!(found[0].severity(), Severity::Warning);
    settings.config.insert(
        id("instruction-priority"),
        RuleConfig {
            severity: Some(Severity::Error),
            ..RuleConfig::default()
        },
    );
    assert_eq!(
        run(&plan(settings.clone()), &files)[0].severity(),
        Severity::Error
    );
    settings.disable.insert(id("instruction-priority"));
    assert_eq!(run(&plan(settings), &files), []);
}

const HEADINGS: &str = "---\ndata:\n  banned: [usage]\n---\n\n## repeated-usage\n\n```hq\n(import std/structure)\n(rule repeated-usage\n  :message \"{@h.text} repeats; first on line {@first.line}\"\n  :at @h\n  (repeated-heading @first @h ?text)\n  (row :table banned :value ?text))\n```\n";

#[test]
fn modules_import_std_defines_and_read_their_data() {
    let settings = Settings {
        disable: BTreeSet::from([id("duplicate-heading")]),
        ..Settings::default()
    };
    let plan = compile(vec![module("team/headings.md", HEADINGS)], settings).unwrap();
    let skill = "---\nname: guide\ndescription: A guide skill for tests.\n---\n\n# Guide\n\n## Usage\n\nText.\n\n## Usage\n\nMore.\n";
    assert_eq!(
        listed(&run(&plan, &[("SKILL.md", skill)])),
        ["repeated-usage SKILL.md:12:4: Usage repeats; first on line 8"]
    );
}

/// A module whose define reads the table `banned`, and one that imports it
/// with `head` as its frontmatter.
fn importing(head: &str) -> Vec<Layer> {
    let rule = |id: &str, define: &str| {
        format!(
            "## {id}\n\n```sq\n{define}\n(rule {id} :message \"{{@b.text}}\" (banned @b))\n```\n"
        )
    };
    let base = "---\ndata:\n  banned: [usage]\n---\n\n".to_owned()
        + &rule(
            "one",
            "(define (banned @b) (row :table banned :value ?t) (heading :text ?t) @b)",
        );
    let files = [
        ("base.md", base),
        ("more.md", head.to_owned() + &rule("two", "(import base)")),
    ]
    .map(|(path, text)| ModuleFile {
        path: path.to_owned(),
        text,
    });
    vec![Layer::from_files(None, files.into()).unwrap()]
}

#[test]
fn an_import_brings_the_tables_its_defines_read() {
    let files = [("a.md", "# usage\n\n## setup\n\n## notes\n")];
    let found = |head: &str, settings: Settings| {
        listed(&run(&compile(importing(head), settings).unwrap(), &files))
    };
    assert_eq!(
        found("", Settings::default()),
        ["one a.md:1:3: usage", "two a.md:1:3: usage"]
    );
    let own = "---\ndata:\n  banned: [setup]\n---\n\n";
    assert_eq!(
        found(own, Settings::default()),
        ["one a.md:1:3: usage", "two a.md:3:4: setup"]
    );
    let notes = Table::List(vec!["notes".to_owned()]);
    let mut settings = configured("one", &[], &[("banned", notes.clone())]);
    settings.data.insert("banned".to_owned(), notes);
    assert_eq!(
        found("", settings),
        [
            "two a.md:1:3: usage",
            "one a.md:5:4: notes",
            "two a.md:5:4: notes"
        ]
    );
}

#[test]
fn shared_data_extends_tables_and_names_known_ones() {
    let shared = |name: &str, table| Settings {
        data: BTreeMap::from([(name.to_owned(), table)]),
        ..Settings::default()
    };
    let rows = |rows: &[(&str, &str)]| {
        Table::Map(
            rows.iter()
                .map(|(k, v)| ((*k).to_owned(), (*v).to_owned()))
                .collect(),
        )
    };
    let mut table = rows(&[("a", "1"), ("b", "2")]);
    assert!(table.extend(&rows(&[("a", "3"), ("c", "4")])));
    assert_eq!(table, rows(&[("b", "2"), ("a", "3"), ("c", "4")]));
    let plan = plan(shared("outdated", outdated()));
    assert_eq!(
        listed(&run(&plan, &[("a.md", "Use legacy-model here.\n")])),
        ["outdated-reference a.md:1:5: \"legacy-model\" is marked outdated; use \"current-model\""]
    );
    assert_eq!(
        compile_error(shared("outdate", outdated())).to_string(),
        "no rule has a data table \"outdate\"; did you mean outdated?"
    );
    assert_eq!(
        compile_error(shared("outdated", Table::List(vec![]))).to_string(),
        "rule outdated-reference: data outdated must be a table"
    );
}

#[test]
fn modules_cannot_shadow_a_std_rule() {
    let clash = "## duplicate-heading\n\n```hq\n(rule duplicate-heading :message \"m\" (heading) @h)\n```\n";
    assert_eq!(
        compile(vec![module("team/clash.md", clash)], Settings::default()).unwrap_err(),
        CompileError::DuplicateRule {
            rule: id("duplicate-heading"),
            first: "std/structure".to_owned(),
            second: "team/clash".to_owned(),
        }
    );
}

fn compile_error(settings: Settings) -> CompileError {
    compile(vec![], settings).unwrap_err()
}

fn inline_error(rule: InlineRule) -> CompileError {
    compile_error(Settings {
        rules: vec![rule],
        ..Settings::default()
    })
}

#[test]
fn invalid_inline_rules_fail_to_compile() {
    let CompileError::Query {
        module,
        rule,
        source,
    } = inline_error(inline("bad", "(headng) @h", "m"))
    else {
        panic!("not a query error");
    };
    assert_eq!(
        (
            module.as_str(),
            rule.as_str(),
            source.kind(),
            source.offset()
        ),
        ("inline", "bad", ReadErrorKind::UnknownType, 1)
    );
    for (rule, message) in [
        (inline("Bad", "(heading) @h", "m"), "lowercase letters"),
        (inline("x", "(heading) @h", "{@y}"), "uses @y"),
    ] {
        let CompileError::Query { source, .. } = inline_error(rule) else {
            panic!("not a query error");
        };
        assert!(source.message().contains(message), "{source}");
    }
    assert_eq!(
        inline_error(inline("duplicate-heading", "(heading) @h", "m")),
        CompileError::DuplicateRule {
            rule: id("duplicate-heading"),
            first: "std/structure".to_owned(),
            second: "inline".to_owned(),
        }
    );
    let mut limit = inline("limit", "(file :lines (> $limit)) @f", "m");
    limit
        .params
        .insert("limit".to_owned(), Value::Text("many".to_owned()));
    assert_eq!(
        inline_error(limit).to_string(),
        "rule limit: param limit must be a number"
    );
}

#[test]
fn invalid_settings_fail_to_compile() {
    let disabled = Settings {
        disable: BTreeSet::from([id("no-such-rule")]),
        ..Settings::default()
    };
    let unknown = compile_error(disabled).to_string();
    assert!(
        unknown.starts_with("no rule no-such-rule; valid: ")
            && unknown.contains("duplicate-content acting-thing")
            && unknown.contains("verdict-opener missing-that outdated-reference")
            && unknown.contains("similar-content semantic-content duplicate-heading"),
        "{unknown}"
    );
    let mut typo = Settings::default();
    typo.config
        .insert(id("duplicate-conten"), RuleConfig::default());
    assert_eq!(
        compile_error(typo).to_string(),
        "no rule duplicate-conten; did you mean duplicate-content?"
    );
    let text = |text: &str| Value::Text(text.to_owned());
    let cases = [
        (
            configured(
                "duplicate-content",
                &[("min-word", Value::Number(2.0))],
                &[],
            ),
            "rule duplicate-content has no param or data \"min-word\"; did you mean min-words?",
        ),
        (
            configured("similar-content", &[("similarity", text("high"))], &[]),
            "rule similar-content: param similarity must be a number",
        ),
        (
            configured("outdated-reference", &[("outdated", text("x"))], &[]),
            "rule outdated-reference: data outdated must be a table",
        ),
        (
            configured(
                "outdated-reference",
                &[],
                &[("outdated", Table::List(vec!["a".to_owned()]))],
            ),
            "rule outdated-reference: data outdated must be a table",
        ),
        (
            configured(
                "duplicate-content",
                &[],
                &[("min-words", Table::List(vec![]))],
            ),
            "rule duplicate-content: param min-words must be a number",
        ),
        (
            configured("duplicate-heading", &[("max", Value::Number(3.0))], &[]),
            "rule duplicate-heading has no param or data \"max\"; it takes none",
        ),
    ];
    for (settings, message) in cases {
        assert_eq!(compile_error(settings).to_string(), message);
    }
}

#[test]
fn params_no_module_sets_come_from_the_environment() {
    let settings = Settings {
        rules: vec![inline(
            "limit",
            "(file :lines (> $limit)) @f",
            "over {$limit}",
        )],
        ..Settings::default()
    };
    let plan = plan(settings);
    let only = Selection::Only(BTreeSet::from([id("limit")]));
    let mut corpus = corpus(&[("a.md", "Text.\n")]);
    let error = plan.run(&corpus, &only).unwrap_err();
    assert!(matches!(
        error,
        RunError::Query { ref rule, source: query::RunError::MissingParam(ref p) }
            if rule.as_str() == "limit" && p == "limit"
    ));
    corpus
        .environment
        .params
        .insert("limit".to_owned(), Value::Number(-1.0));
    assert_eq!(
        listed(&plan.run(&corpus, &only).unwrap()),
        ["limit a.md: over -1"]
    );
}

#[test]
fn files_disable_rules_through_the_disable_key() {
    let nested = "---\nname: guide\ndescription: A guide skill for tests.\nhenia:\n  lint:\n    disable: [duplicate-heading]\n---\n\n# Guide\n\n## Usage\n\n## Usage\n";
    let flat = "---\nsatz.lint.disable: duplicate-heading\n---\n\n## Usage\n\n## Usage\n";
    let listed =
        "---\nsatz.lint.disable: empty-section, duplicate-heading\n---\n\n## Usage\n\n## Usage\n";
    let other = "---\nname: other\ndescription: Another skill for tests.\n---\n\n# Other\n\n## Usage\n\n## Usage\n";
    let files = [
        ("guide.md", nested),
        ("flat.md", flat),
        ("listed.md", listed),
        ("other.md", other),
    ];
    let reported = |settings: Settings| -> Vec<String> {
        run(&plan(settings), &files)
            .iter()
            .map(|d| d.origin().file().to_string())
            .collect()
    };
    assert_eq!(reported(Settings::default()), ["guide.md", "other.md"]);
    let mut henia = Settings::default();
    "henia.lint.disable".clone_into(&mut henia.disable_key);
    assert_eq!(reported(henia), ["flat.md", "listed.md", "other.md"]);
}

const CONVENTIONS: &str = "---
data:
  axes: [Errors, Effects]
---

## missing-axis

A scope lists every axis in its Conventions table.

~~~hq
(rule missing-axis :message \"Conventions has no {?axis} row\" :at @s
  (row :table axes :value ?axis)
  (file :path ?p (frontmatter :issue_type /^(Initiative|Feature|Task)$/) (section :title \"Conventions\") @s)
  (not (file :path ?p (section :title \"Conventions\" (table (row (cell :column \"Axis\" :text ?axis)))))))
~~~

### Matches

~~~md
---
issue_type: Task
---

## Conventions

| Axis | Rule |
| --- | --- |
| Errors | Wrap them. |
~~~

### Passes

~~~md
---
issue_type: Task
---

## Conventions

| Axis | Rule |
| --- | --- |
| Errors | Wrap them. |
| Effects | Name them. |
~~~

## unchecked-invariant

Every invariant names its check.

~~~hq
(rule unchecked-invariant :message \"invariant has no check\" :at @r
  (section :title \"Invariants\" (table (row (cell :column \"Check\" :text \"\")) @r)))
~~~

### Matches

~~~md
## Invariants

| Invariant | Check |
| --- | --- |
| Lines exact |  |
~~~

### Passes

~~~md
## Invariants

| Invariant | Check |
| --- | --- |
| Lines exact | go test |
~~~
";

#[test]
fn table_rules_hold_through_negation() {
    let plan = compile(
        vec![module("team/conventions.md", CONVENTIONS)],
        Settings::default(),
    )
    .unwrap();
    let examples: Vec<&Example> = plan
        .examples()
        .iter()
        .filter(|e| e.module == "team/conventions")
        .collect();
    assert_eq!(examples.len(), 4);
    for example in examples {
        assert_eq!(
            plan.run_example(example, &corpus(&[("scope.md", &example.text)]))
                .unwrap(),
            Outcome::Pass,
            "{} line {}",
            example.rule,
            example.line
        );
    }
    let partial = "---\nissue_type: Task\n---\n\n# X\n\n## Conventions\n\n| Axis | Rule |\n| --- | --- |\n| Errors | Wrap them. |\n\n## Invariants\n\n| Invariant | Check |\n| --- | --- |\n| Rows bound | go test |\n| Lines exact |  |\n";
    let complete = "---\nissue_type: Feature\n---\n\n# Y\n\n## Conventions\n\n| Axis | Rule |\n| --- | --- |\n| Errors | Wrap them. |\n| Effects | Name them. |\n";
    let only = Selection::Only(BTreeSet::from([
        id("missing-axis"),
        id("unchecked-invariant"),
    ]));
    let files = corpus(&[("x/scope.md", partial), ("y/scope.md", complete)]);
    assert_eq!(
        listed(&plan.run(&files, &only).unwrap()),
        [
            "missing-axis x/scope.md:7:1: Conventions has no Effects row",
            "unchecked-invariant x/scope.md:18:1: invariant has no check",
        ]
    );
}

#[test]
fn failing_examples_report_their_count() {
    let plan = plan(Settings::default());
    let example = plan
        .examples()
        .iter()
        .find(|e| e.rule.as_str() == "duplicate-heading" && e.expect == Expect::Passes)
        .unwrap();
    let repeated = corpus(&[("example.md", "# A\n\n# A\n")]);
    assert_eq!(
        plan.run_example(example, &repeated).unwrap(),
        Outcome::Fail { found: 1 }
    );
}

#[test]
fn declared_meta_keys_reach_their_rules() {
    let text = "---\nstage:\n  shouting: rendered\n---\n\n## shouting\n\n```hq\n(rule shouting :message \"m\" (heading) @h)\n(rule quiet :message \"m\" (paragraph) @p)\n```\n";
    let spec = Spec {
        meta_keys: BTreeSet::from(["stage".to_owned()]),
        ..Spec::default()
    };
    let config = Config::new(
        vec![module("team/headings.md", text)],
        spec,
        Settings::default(),
    );
    let plan = Plan::compile(&config.unwrap()).unwrap();
    let meta = |rule: &str| {
        plan.rules()
            .iter()
            .find(|r| r.id.as_str() == rule)
            .map(|r| r.meta.clone())
            .unwrap()
    };
    assert_eq!(meta("shouting")["stage"], "rendered");
    assert!(meta("quiet").is_empty(), "{:?}", meta("quiet"));
    assert_eq!(
        compile(vec![module("team/headings.md", text)], Settings::default()).unwrap_err(),
        CompileError::UnknownMetaKey {
            module: "team/headings".to_owned(),
            key: "stage".to_owned()
        }
    );
}

#[test]
fn a_module_defined_by_two_layers_fails_to_compile() {
    let text = "```hq\n(rule shouting :message \"m\" (heading) @h)\n```\n";
    assert_eq!(
        compile(
            vec![module("team/a.md", text), module("team/a.md", text)],
            Settings::default()
        )
        .unwrap_err(),
        CompileError::DuplicateModule("team/a".to_owned())
    );
}

#[test]
fn a_selection_runs_only_its_rules() {
    let packaged = |package: &str, text: &str| {
        Layer::from_files(
            Some(package.to_owned()),
            vec![ModuleFile {
                path: "rules.md".to_owned(),
                text: text.to_owned(),
            }],
        )
        .unwrap()
    };
    let plan = compile(
        vec![
            packaged(
                "one",
                "```hq\n(rule shouting :message \"loud\" (heading) @h)\n```\n",
            ),
            packaged(
                "two",
                "```hq\n(rule talking :message \"talk\" (paragraph) @p)\n```\n",
            ),
        ],
        Settings::default(),
    )
    .unwrap();
    let files = corpus(&[("a.md", "# Title\n\nText.\n")]);
    let only = |rule: &str| {
        let selection = Selection::Only(BTreeSet::from([id(rule)]));
        listed(&plan.run(&files, &selection).unwrap())
    };
    assert_eq!(only("shouting"), ["shouting a.md:1:3: loud"]);
    assert_eq!(only("talking"), ["talking a.md:3:1: talk"]);
    let modules: Vec<&str> = plan
        .rules()
        .iter()
        .map(|r| r.module.as_str())
        .filter(|m| !m.starts_with("std/"))
        .collect();
    assert_eq!(modules, ["one/rules", "two/rules"]);
}

#[test]
fn read_errors_point_into_their_module() {
    let text = "---\ndescription: Broken.\n---\n\n# Broken\n\n```hq\n(rule loud :message \"m\"\n  (headng) @h)\n```\n";
    let CompileError::Read {
        module,
        line,
        source,
    } = compile(vec![module("team/broken.md", text)], Settings::default()).unwrap_err()
    else {
        panic!("not a read error");
    };
    assert_eq!(
        (module.as_str(), line, source.kind(), source.offset()),
        ("team/broken", 9, ReadErrorKind::UnknownType, 27)
    );
}

#[test]
fn imports_name_existing_modules_without_cycles() {
    let missing = "```hq\n(import team/none)\n```\n";
    let CompileError::Read { source, .. } =
        compile(vec![module("team/a.md", missing)], Settings::default()).unwrap_err()
    else {
        panic!("not a read error");
    };
    assert_eq!(source.message(), "no module \"team/none\"");
    let file = |path: &str, import: &str| ModuleFile {
        path: path.to_owned(),
        text: format!("```hq\n(import {import})\n```\n"),
    };
    let cycle = Layer::from_files(None, vec![file("a.md", "b"), file("b.md", "a")]).unwrap();
    let CompileError::Read { source, .. } = compile(vec![cycle], Settings::default()).unwrap_err()
    else {
        panic!("not a read error");
    };
    assert!(
        source.message().contains("module \"a\" imports itself"),
        "{source}"
    );
}

#[test]
fn malformed_modules_fail_to_compile() {
    for text in ["---\nparams: [1]\n---\n", "---\nname: [broken\n---\n"] {
        assert!(matches!(
            compile(vec![module("team/m.md", text)], Settings::default()),
            Err(CompileError::Malformed { .. })
        ));
    }
}

#[test]
fn a_corpus_holds_its_files_under_one_root() {
    let corpus = corpus(&[("a.md", "A.\n"), ("b.md", "B.\n")]);
    let root = corpus.tree.root();
    assert_eq!(root.node().kind, CORPUS);
    let files: Vec<&str> = root
        .children()
        .map(|file| file.node().attrs["path"].as_str())
        .collect();
    assert_eq!(files, ["a.md", "b.md"]);
}

fn fixed(text: &str, rule: InlineRule) -> (usize, String) {
    let id = rule.id.clone();
    let found = run(
        &plan(Settings {
            rules: vec![rule],
            ..Settings::default()
        }),
        &[("a.md", text)],
    );
    let found: Vec<&Diagnostic> = found.iter().filter(|d| *d.rule() == id).collect();
    let fixes: Vec<_> = found.iter().flat_map(|d| d.fixes()).cloned().collect();
    (found.len(), crate::edit::apply(text, &fixes).unwrap())
}

#[test]
fn rule_messages_take_expression_placeholders() {
    let rule = inline(
        "next-level",
        "(heading :level ?l) @h",
        "next level {(+ ?l 1)}",
    );
    let found = run(
        &plan(Settings {
            rules: vec![rule],
            ..Settings::default()
        }),
        &[("a.md", "## A\n")],
    );
    let messages: Vec<&str> = found
        .iter()
        .filter(|d| d.rule().as_str() == "next-level")
        .map(Diagnostic::message)
        .collect();
    assert_eq!(messages, ["next level 3"]);

    let CompileError::Query { source, .. } =
        inline_error(inline("unbound", "(heading) @h", "{(+ ?x 1)}"))
    else {
        panic!("not a query error");
    };
    assert!(
        source.message().contains("?x") && source.hint().is_some_and(|h| !h.is_empty()),
        "{source:?}"
    );

    let block = "(rule odd-level :message \"level {(% ?l 2)}\"\n  (heading :level ?l) @h)";
    let text = format!("## odd-level\n\n```hq\n{block}\n```\n");
    let CompileError::Read { source, .. } =
        compile(vec![module("team/odd.md", &text)], Settings::default()).unwrap_err()
    else {
        panic!("not a read error");
    };
    let start = block.find("\"level").unwrap();
    let end = block.find("\"\n").unwrap() + 1;
    assert!(
        format!("{} {}", source.message(), source.hint().unwrap_or_default()).contains('%')
            && (start..end).contains(&source.offset())
            && source.hint().is_some_and(|h| !h.is_empty()),
        "{source:?}, want an offset in {start}..{end}"
    );
}

#[test]
fn grouped_edits_in_rule_fixes_apply_every_merged_row() {
    let mut marked = inline(
        "marked",
        r#"(file (heading) @h) @f (group @h) (insert-after @h "!")"#,
        "headings",
    );
    marked.at = Some("f".to_owned());
    assert_eq!(
        fixed("# A\n\n# B\n", marked),
        (1, "# A!\n\n# B!\n".to_owned()),
        "one diagnostic for the file, both insertions"
    );

    let toc = inline(
        "stale-toc",
        r#"(file (directive :name "toc") @m (section :level 2 :title ?t :id ?id) @s) (group @m (join @s "- [{?t}](#{?id})" @toc)) (replace @m ":::toc\n{@toc}\n:::")"#,
        "the table of contents is stale",
    );
    assert_eq!(
        fixed("# Doc\n\n:::toc\n:::\n\n## One\n\n## Two\n", toc).1,
        "# Doc\n\n:::toc\n- [One](#one)\n- [Two](#two)\n:::\n\n## One\n\n## Two\n"
    );
}

const OPT_IN: &str = "---\ndefault: off\nparams:\n  level: 1\n  loud: {level: 2}\n---\n\n## loud\n\n```sq\n(rule loud :message \"loud {$level}\" (heading :level $level) @h)\n```\n\n## quiet\n\n```sq\n(rule quiet :message \"quiet {$level}\" (heading :level $level) @h)\n```\n";

const LEVELS: &[(&str, &str)] = &[("a.md", "# One\n\n## Two\n")];

fn opt_in(enable: &[&str], disable: &[&str]) -> Result<Plan, CompileError> {
    compile(
        vec![module("opt.md", OPT_IN)],
        Settings {
            enable: enable.iter().map(|name| (*name).to_owned()).collect(),
            disable: disable.iter().map(|name| id(name)).collect(),
            ..Settings::default()
        },
    )
}

#[test]
fn default_off_rules_run_only_when_enabled() {
    let off = opt_in(&[], &[]).unwrap();
    assert!(
        off.rules()
            .iter()
            .any(|rule| rule.id == id("loud") && rule.default_off)
    );
    assert_eq!(listed(&run(&off, LEVELS)), Vec::<String>::new());
    let module = opt_in(&["opt"], &[]).unwrap();
    assert_eq!(
        listed(&run(&module, LEVELS)),
        ["quiet a.md:1:3: quiet 1", "loud a.md:3:4: loud 2"]
    );
    let rule = opt_in(&["loud"], &[]).unwrap();
    assert_eq!(listed(&run(&rule, LEVELS)), ["loud a.md:3:4: loud 2"]);
    let disabled = opt_in(&["opt"], &["loud"]).unwrap();
    assert_eq!(listed(&run(&disabled, LEVELS)), ["quiet a.md:1:3: quiet 1"]);
    assert_eq!(off.examples().len(), module.examples().len());
}

/// `OPT_IN` as `team/opt`, with profiles by name and frontmatter.
fn profiled(profiles: &[(&str, &str)], settings: Settings) -> Result<Plan, CompileError> {
    let mut files = vec![module("team/opt.md", OPT_IN)];
    files.extend(
        profiles
            .iter()
            .map(|(name, lint)| module(&format!("{name}.md"), &format!("---\n{lint}---\n"))),
    );
    compile(files, settings)
}

fn enabling(names: &[&str]) -> Settings {
    Settings {
        enable: names.iter().map(|name| (*name).to_owned()).collect(),
        ..Settings::default()
    }
}

const ONE: &str = "lint:\n  enable: [loud]\n  config:\n    loud: {level: 1, severity: error}\n";

#[test]
fn a_folder_enables_the_modules_below_it() {
    let plan = profiled(&[], enabling(&["team"])).unwrap();
    assert_eq!(listed(&run(&plan, LEVELS)).len(), 2);
    let error = profiled(&[], enabling(&["tea"])).unwrap_err();
    assert!(
        matches!(error, CompileError::UnknownEnable { .. }),
        "{error}"
    );
    let plan = profiled(&[("team/one", ONE)], enabling(&["team"])).unwrap();
    assert!(listed(&run(&plan, LEVELS)).contains(&"loud a.md:3:4: loud 2".to_owned()));
}

#[test]
fn a_profile_enables_and_configures_rules_below_the_settings() {
    let off = profiled(&[("one", ONE)], Settings::default()).unwrap();
    assert_eq!(listed(&run(&off, LEVELS)), Vec::<String>::new());

    let plan = profiled(&[("one", ONE)], enabling(&["one"])).unwrap();
    let found = run(&plan, LEVELS);
    assert_eq!(listed(&found), ["loud a.md:1:3: loud 1"]);
    assert_eq!(found[0].severity(), Severity::Error);

    let mut own = enabling(&["one"]);
    let mut config = RuleConfig::default();
    config.params.insert("level".to_owned(), Value::Number(2.0));
    own.config.insert(id("loud"), config);
    let found = run(&profiled(&[("one", ONE)], own).unwrap(), LEVELS);
    assert_eq!(listed(&found), ["loud a.md:3:4: loud 2"]);
    assert_eq!(found[0].severity(), Severity::Error);

    let mut disabled = enabling(&["one"]);
    disabled.disable.insert(id("loud"));
    let plan = profiled(&[("one", ONE)], disabled).unwrap();
    assert_eq!(listed(&run(&plan, LEVELS)), Vec::<String>::new());
}

#[test]
fn a_profile_overrides_those_it_enables_and_clashes_with_others() {
    let outer = (
        "outer",
        "lint:\n  enable: [one, quiet]\n  config:\n    loud: {level: 2}\n",
    );
    let plan = profiled(&[("one", ONE), outer], enabling(&["outer"])).unwrap();
    assert_eq!(
        listed(&run(&plan, LEVELS)),
        ["quiet a.md:1:3: quiet 1", "loud a.md:3:4: loud 2"]
    );

    let two = ("two", "lint:\n  config:\n    loud: {level: 2}\n");
    let error = profiled(&[("one", ONE), two], enabling(&["one", "two"])).unwrap_err();
    assert_eq!(
        error.to_string(),
        "profiles \"one\" and \"two\" set level of rule loud differently; set it yourself in [lint.config.loud]"
    );
    let same = ("two", "lint:\n  config:\n    loud: {level: 1}\n");
    assert!(profiled(&[("one", ONE), same], enabling(&["one", "two"])).is_ok());
    let mut own = enabling(&["one", "two"]);
    let mut config = RuleConfig::default();
    config.params.insert("level".to_owned(), Value::Number(2.0));
    own.config.insert(id("loud"), config);
    assert!(profiled(&[("one", ONE), two], own).is_ok());

    let ring = [
        ("a", "lint:\n  enable: [b]\n"),
        ("b", "lint:\n  enable: [a]\n"),
    ];
    let error = profiled(&ring, enabling(&["a"])).unwrap_err();
    assert_eq!(error, CompileError::ProfileCycle("a".to_owned()));
}

#[test]
fn a_profile_adds_to_tables_and_settings_add_after_it() {
    let words = "---\ndata:\n  words: {}\n---\n\n## word\n\n```sq\n(rule word :message \"{?to}\" (heading :text ?t) @h (row :table words :key ?t :value ?to))\n```\n";
    let words = words.replace("words: {}", "words: {Zero: nil}");
    let profile = "---\nlint:\n  data:\n    words: {One: first, Two: second}\n---\n";
    let mut settings = enabling(&["more"]);
    settings.data.insert(
        "words".to_owned(),
        Table::Map(vec![("Two".to_owned(), "mine".to_owned())]),
    );
    let files = vec![module("words.md", &words), module("more.md", profile)];
    let plan = compile(files, settings).unwrap();
    assert_eq!(
        listed(&run(&plan, LEVELS)),
        ["word a.md:1:3: first", "word a.md:3:4: mine"]
    );
}

#[test]
fn faults_in_a_profile_name_it() {
    for (lint, message) in [
        ("lint:\n  enable: [lout]\n", "no module or rule lout"),
        ("lint:\n  config:\n    lout: {level: 1}\n", "no rule lout"),
    ] {
        let error = profiled(&[("one", lint)], Settings::default()).unwrap_err();
        let CompileError::Profile { module, source } = &error else {
            panic!("{error}");
        };
        assert_eq!(module, "one");
        assert!(source.to_string().starts_with(message), "{source}");
    }
    let lint = "lint:\n  config:\n    loud: {height: 1}\n";
    let error = profiled(&[("one", lint)], enabling(&["one"])).unwrap_err();
    assert!(
        matches!(&error, CompileError::Profile { source, .. } if matches!(**source, CompileError::UnknownSetting { .. })),
        "{error}"
    );
    for (head, message) in [
        ("default: on\nlint:\n  enable: [loud]\n", "off by default"),
        ("lint:\n  disable: [loud]\n", "not disable"),
        ("lint:\n  enable: loud\n", "must be a list"),
        (
            "lint:\n  config:\n    loud: {severity: bad}\n",
            "warning or error",
        ),
    ] {
        let error = profiled(&[("one", head)], Settings::default()).unwrap_err();
        assert!(
            matches!(&error, CompileError::Malformed { message: m, .. } if m.contains(message)),
            "{error}"
        );
    }
}

#[test]
fn unknown_enable_names_hint_the_nearest() {
    let error = opt_in(&["lout"], &[]).unwrap_err();
    assert!(
        matches!(&error, CompileError::UnknownEnable { name, hint } if name == "lout" && hint.contains("loud")),
        "{error}"
    );
}

#[test]
fn default_off_rule_ids_collide_like_any_other() {
    let settings = Settings {
        rules: vec![InlineRule::new(id("loud"), "(heading) @h", "m")],
        ..Settings::default()
    };
    let error = compile(vec![module("opt.md", OPT_IN)], settings).unwrap_err();
    assert!(
        matches!(error, CompileError::DuplicateRule { .. }),
        "{error}"
    );
}

#[test]
fn rule_params_need_their_rule_and_a_name_of_their_own() {
    let clash = "---\nparams:\n  loud: 1\n---\n\n## loud\n\n```sq\n(rule loud :message \"m\" (heading) @h)\n```\n";
    let error = compile(vec![module("clash.md", clash)], Settings::default()).unwrap_err();
    assert!(matches!(error, CompileError::Malformed { .. }), "{error}");
    let stray = "---\nparams:\n  gone: {level: 1}\n---\n\n## loud\n\n```sq\n(rule loud :message \"m\" (heading) @h)\n```\n";
    let error = compile(vec![module("stray.md", stray)], Settings::default()).unwrap_err();
    assert!(error.to_string().contains("gone"), "{error}");
}

#[test]
fn an_enabled_semantic_rule_needs_semantic_settings() {
    let semantic = "---\ndefault: off\n---\n\n## echo\n\n```sq\n(rule echo :message \"m\" (paragraph :text ?t) (paragraph :text (similar ?t 0.8 @s)) @p)\n```\n";
    let off = compile(vec![module("echo.md", semantic)], Settings::default());
    assert!(off.is_ok());
    let enabled = Settings {
        enable: BTreeSet::from(["echo".to_owned()]),
        ..Settings::default()
    };
    let error = compile(vec![module("echo.md", semantic)], enabled).unwrap_err();
    assert!(
        matches!(error, CompileError::SemanticDisabled { .. }),
        "{error}"
    );
}

#[test]
fn an_enabled_rule_on_opaque_phrases_needs_opacity_settings() {
    let rule = "---\ndefault: off\n---\n\n## vague\n\n```sq\n(rule vague :message \"{?p}\" (opaque :prose ?p :score (> 0.5)) @o)\n```\n";
    let enabled = |opacity| Settings {
        enable: BTreeSet::from(["vague".to_owned()]),
        opacity,
        ..Settings::default()
    };
    let error = compile(vec![module("vague.md", rule)], enabled(false)).unwrap_err();
    assert!(
        matches!(error, CompileError::OpacityDisabled { .. }),
        "{error}"
    );
    let plan = compile(vec![module("vague.md", rule)], enabled(true)).unwrap();
    assert!(plan.reads_opacity(&Selection::All) && plan.reads_prose(&Selection::All));
    let off = compile(vec![module("vague.md", rule)], Settings::default()).unwrap();
    assert!(!off.reads_opacity(&Selection::All));
}
