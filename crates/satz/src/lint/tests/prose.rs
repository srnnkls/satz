//! Rules over prose trees.

use std::sync::Arc;
use std::time::UNIX_EPOCH;

use crate::frontend::Frontend;
use crate::lint::*;
use crate::markdown::Markdown;
use crate::query::{Attribute, Environment, Schema, SchemaSpec, TypeSpec, Unit};
use crate::tree::{Origin, Source, Tree};

fn id(id: &str) -> RuleId {
    RuleId::new(id).unwrap()
}

fn inline(rule: &str, query: &str, message: &str) -> InlineRule {
    InlineRule::new(id(rule), query, message)
}

fn plan(rules: Vec<InlineRule>) -> Result<Plan, CompileError> {
    let settings = Settings {
        rules,
        ..Settings::default()
    };
    Plan::compile(&Config::new(vec![], Spec::default(), settings).unwrap())
}

fn trees(markdown: &Markdown, text: &str) -> Tree {
    let mut tree = markdown.parse(&Arc::new(Source::new("a.md", text)));
    let root = tree.root().id();
    let file = tree.node_mut(root).unwrap();
    file.attrs.insert("path".to_owned(), "a.md".to_owned());
    tree
}

fn corpus(text: &str, prose: bool) -> Corpus {
    let corpus = Corpus::new(
        [trees(&Markdown::new(), text)],
        Environment::new(UNIX_EPOCH),
    )
    .unwrap();
    if prose {
        corpus
            .with_prose([trees(&Markdown::new().with_prose(), text)])
            .unwrap()
    } else {
        corpus
    }
}

fn listed(diagnostics: &[Diagnostic]) -> Vec<String> {
    diagnostics
        .iter()
        .map(|d| format!("{} {}: {}", d.rule(), d.origin(), d.message()))
        .collect()
}

const TEXT: &str = "See [the guide](g.md). This matters.\n";

#[test]
fn rules_reading_prose_run_over_the_prose_tree() {
    let plan = plan(vec![
        inline("flag", "(sentence :prose /^This matters/) @s", "flagged"),
        inline("linked", "(paragraph > (link)) @p", "linked"),
    ])
    .unwrap();
    assert!(plan.reads_prose(&Selection::All));
    assert!(!plan.reads_prose(&Selection::Only([id("linked")].into())));
    let found = plan.run(&corpus(TEXT, true), &Selection::All).unwrap();
    assert_eq!(
        listed(&found),
        ["linked a.md:1:1: linked", "flag a.md:1:24: flagged"]
    );
}

#[test]
fn structural_rules_read_the_same_with_and_without_prose() {
    let plan = plan(vec![inline("linked", "(paragraph > (link)) @p", "linked")]).unwrap();
    let without = plan.run(&corpus(TEXT, false), &Selection::All).unwrap();
    let with = plan.run(&corpus(TEXT, true), &Selection::All).unwrap();
    assert_eq!(listed(&without), listed(&with));
}

#[test]
fn a_corpus_without_prose_trees_fails_a_prose_rule() {
    let plan = plan(vec![inline("flag", "(sentence) @s", "flagged")]).unwrap();
    let error = plan.run(&corpus(TEXT, false), &Selection::All).unwrap_err();
    assert!(matches!(error, RunError::MissingProse { rule } if rule == id("flag")));
}

#[test]
fn prose_rules_read_no_typed_values() {
    let unknown = plan(vec![inline("typed", "(paragraph :size ?s) @p", "typed")]);
    assert!(unknown.is_err(), "size is no paragraph key");
    let words = plan(vec![inline(
        "words",
        "(paragraph :prosewords (> 1)) @p",
        "words",
    )])
    .unwrap();
    let mut corpus = corpus(TEXT, true);
    let paragraph = corpus
        .tree
        .root()
        .descendants()
        .find(|node| node.node().kind == "paragraph")
        .unwrap()
        .id();
    corpus.environment.typed.insert(
        paragraph,
        [("prosewords".to_owned(), Attribute::Amount(0.0))].into(),
    );
    let found = words.run(&corpus, &Selection::All).unwrap();
    assert_eq!(listed(&found), ["words a.md:1:1: words"]);
}

#[test]
fn prose_rules_follow_no_relations() {
    let schema = Schema::new(SchemaSpec {
        types: vec![TypeSpec::new("skill", ["name"])],
        unit: Some(Unit::new("skill", "name")),
        ..SchemaSpec::default()
    })
    .unwrap();
    let spec = Spec {
        schema,
        ..Spec::default()
    };
    let settings = Settings {
        rules: vec![inline(
            "related",
            "(skill (sentence) (reaches (skill))) @s",
            "related",
        )],
        ..Settings::default()
    };
    let error = Plan::compile(&Config::new(vec![], spec, settings).unwrap()).unwrap_err();
    assert!(
        matches!(&error, CompileError::ProseRelation { rule } if *rule == id("related")),
        "{error}"
    );
}

fn located(rule: InlineRule, text: &str) -> Vec<String> {
    let plan = plan(vec![rule]).unwrap();
    let found = plan.run(&corpus(text, true), &Selection::All).unwrap();
    listed(&found)
}

fn at(mut rule: InlineRule, capture: &str) -> InlineRule {
    rule.at = Some(capture.to_owned());
    rule
}

const PATTERN_ONE: &str = r"(paragraph :prose /(?i)\b(?<neg>\w+n['’]t|not\s+(?:just|only|merely|because))\s+[^.;:?!…]{1,100}?[.;:?!…]\s*(?:it|they|you)(?:['’](?:s|re|m))?\s+(?-i:(?<next>[a-z]{2,}(?:[a-km-z][a-z]|l[a-xz])))\b/ @m) (not (row :table stops :value ?next))";

fn pattern_one() -> InlineRule {
    let mut rule = at(inline("antithesis", PATTERN_ONE, "{?neg}"), "@m");
    rule.data
        .insert("stops".to_owned(), Table::List(vec!["still".to_owned()]));
    rule
}

#[test]
fn every_match_binds_and_locates_at_its_own_range() {
    assert_eq!(
        located(
            pattern_one(),
            "It isn't hard. You still need practice. It doesn't matter. You decide now.\n"
        ),
        ["antithesis a.md:1:44: doesn't"]
    );
    assert_eq!(
        located(
            pattern_one(),
            "This isn't about speed. It's about trust. This isn't about speed. It's about trust.\n"
        ),
        ["antithesis a.md:1:6: isn't", "antithesis a.md:1:48: isn't"]
    );
}

#[test]
fn a_capture_range_skips_what_prose_leaves_out() {
    let rule = at(
        inline("salience", "(paragraph :prose /This matters/ @m)", "flag"),
        "@m",
    );
    assert_eq!(
        located(rule, "Ünïcode \"This matters\" first. This matters.\n"),
        ["salience a.md:1:33: flag"]
    );
    let rule = at(
        inline(
            "opener",
            r"(paragraph (sentence :prose /^(?<w>\w+)/) . (sentence :prose /^(?<w>\w+)/ @m))",
            "{?w}",
        ),
        "@m",
    );
    assert_eq!(
        located(rule, "Then it ran. Then it stopped.\n"),
        ["opener a.md:1:14: Then"]
    );
}

#[test]
fn zero_width_matches_locate_and_empty_prose_does_not() {
    let rule = || at(inline("start", "(paragraph :prose /^/ @m)", "start"), "@m");
    assert_eq!(located(rule(), "  Text here.\n"), ["start a.md:1:3: start"]);
    assert_eq!(located(rule(), "`code`\n"), Vec::<String>::new());
}

#[test]
fn a_grouped_capture_relates_every_hit() {
    let mut rule = at(
        inline(
            "rather",
            "(file (sentence :prose /rather than/) @s) @f (group @f (rate @s @f @r (> 0)))",
            "rate {@r}",
        ),
        "@f",
    );
    rule.related = Some("@s".to_owned());
    let plan = plan(vec![rule]).unwrap();
    let text = "Tea rather than coffee.\n\nNo.\n\nWalk rather than run.\n";
    let found = plan.run(&corpus(text, true), &Selection::All).unwrap();
    assert_eq!(found.len(), 1);
    let lines: Vec<u32> = found[0].related().iter().filter_map(Origin::line).collect();
    assert_eq!(lines, [1, 5]);
}

#[test]
fn focus_moves_only_a_node_location() {
    let text = r#"
## moved

Located at a node, moved by focus.

```sq
(rule moved :message "{?p}" :focus ?p
  (sentence :prose ?p :prose /matters/) @s)
```

## kept

Located at a capture range, which focus leaves.

```sq
(rule kept :message "{?p}" :focus ?p :at @m
  (sentence :prose ?p :prose /matters/ @m) @s)
```
"#;
    let layer = Layer::from_files(
        None,
        vec![ModuleFile {
            path: "focus.md".to_owned(),
            text: text.to_owned(),
        }],
    )
    .unwrap();
    let plan =
        Plan::compile(&Config::new(vec![layer], Spec::default(), Settings::default()).unwrap())
            .unwrap();
    let found = plan
        .run(&corpus("Remote access matters.\n", true), &Selection::All)
        .unwrap();
    assert_eq!(
        listed(&found),
        [
            "moved a.md:1:1: Remote access matters.",
            "kept a.md:1:15: Remote access matters."
        ]
    );
}
