//! The rules of `std/prose`, `std/prose-semantic`, `std/typeset`,
//! `std/clarity` and `std/ai-text`.

use std::collections::{BTreeMap, BTreeSet};
use std::sync::Arc;
use std::time::UNIX_EPOCH;

use crate::frontend::Frontend;
use crate::lint::*;
use crate::markdown::Markdown;
use crate::query::{Environment, Table, Value};
use crate::similarity::{Embed, EmbedError};
use crate::tree::{Source, Tree};

fn id(id: &str) -> RuleId {
    RuleId::new(id).unwrap()
}

fn tree(markdown: &Markdown, text: &str) -> Tree {
    let mut tree = markdown.parse(&Arc::new(Source::new("a.md", text)));
    let root = tree.root().id();
    let file = tree.node_mut(root).unwrap();
    file.attrs.insert("path".to_owned(), "a.md".to_owned());
    tree
}

fn corpus(text: &str) -> Corpus {
    Corpus::new([tree(&Markdown::new(), text)], Environment::new(UNIX_EPOCH))
        .unwrap()
        .with_prose([tree(&Markdown::new().with_prose(), text)])
        .unwrap()
}

/// `std/prose` with `rule` alone enabled and `params` over its own.
fn only(rule: &str, params: &[(&str, f64)], data: &[(&str, Table)]) -> Plan {
    let config = RuleConfig {
        params: params
            .iter()
            .map(|(k, v)| ((*k).to_owned(), Value::Number(*v)))
            .collect(),
        data: data
            .iter()
            .map(|(k, v)| ((*k).to_owned(), v.clone()))
            .collect(),
        ..RuleConfig::default()
    };
    let settings = Settings {
        enable: [rule.to_owned()].into(),
        config: BTreeMap::from([(id(rule), config)]),
        ..Settings::default()
    };
    Plan::compile(&Config::new(vec![], Spec::default(), settings).unwrap()).unwrap()
}

fn findings(plan: &Plan, text: &str) -> Vec<Diagnostic> {
    plan.run(&corpus(text), &Selection::All)
        .unwrap()
        .into_iter()
        .filter(|d| d.rule().as_str() != "duplicate-content")
        .collect()
}

fn columns(plan: &Plan, text: &str) -> Vec<(u32, u32)> {
    findings(plan, text)
        .iter()
        .filter_map(|d| d.origin().position().map(|p| (p.line(), p.column())))
        .collect()
}

#[test]
fn quoted_patterns_are_no_instances() {
    let text = "Patterns such as \"not X, but Y\" are common.\n";
    for rule in ["corrective-antithesis", "additive-antithesis"] {
        let plan = only(rule, &[("min-words", 0.0), ("max", 0.0)], &[]);
        assert_eq!(columns(&plan, text), [], "{rule}");
    }
}

#[test]
fn corrective_antithesis_counts_paragraphs_and_honours_its_exclusions() {
    let plan = only(
        "corrective-antithesis",
        &[("min-words", 0.0), ("max", 0.0)],
        &[],
    );
    let related = |text: &str| -> Vec<Vec<u32>> {
        findings(&plan, text)
            .iter()
            .map(|d| d.related().iter().filter_map(Origin::line).collect())
            .collect()
    };
    assert_eq!(related("It wasn't the rain. It was the silence.\n"), [[1]]);
    for text in [
        "It wasn't even close. It was over.\n",
        "It was not even. It was odd.\n",
        "This isn't done. They aren't coming.\n",
        "I cannot wait. It was lovely.\n",
        "It isn't hard. You still need practice.\n",
    ] {
        assert_eq!(related(text), Vec::<Vec<u32>>::new(), "{text}");
    }
    assert_eq!(
        related("It isn't hard. You still need practice. It doesn't matter. You decide now.\n"),
        [[1]]
    );
    let twice = "This isn't about speed. It's about trust. This isn't about speed. It's about trust.\n\nFine.\n\nIt wasn't the rain. It was the silence.\n";
    assert_eq!(related(twice), [[1, 5]]);
}

#[test]
fn salience_flags_survive_bold_and_links() {
    let plan = only("salience-flag", &[], &[]);
    assert_eq!(columns(&plan, "**This matters. This matters.**\n").len(), 2);
    assert_eq!(
        columns(&plan, "Say less... [This matters](note.md).\n"),
        [(1, 13)]
    );
}

#[test]
fn a_density_finding_names_its_rate_and_relates_every_hit() {
    let mut text = String::new();
    for _ in 0..5 {
        text.push_str("We chose this rather than that.\n\n");
    }
    for _ in 0..37 {
        text.push_str("One two three four five six seven eight nine ten.\n\n");
    }
    let pinned = [("min-words", 300.0), ("max", 0.268)];
    let found = findings(&only("rather-than", &pinned, &[]), &text);
    assert_eq!(found.len(), 1);
    assert_eq!(
        found[0].message(),
        "a.md says \"rather than\" or \"instead of\" 12.50 times per 1,000 words; at most 0.268"
    );
    let lines: Vec<u32> = found[0].related().iter().filter_map(Origin::line).collect();
    assert_eq!(lines, [1, 3, 5, 7, 9]);
    assert_eq!(
        findings(&only("rather-than", &[("max", 100.0)], &[]), &text).len(),
        0
    );
}

#[test]
fn overrep_compares_sentence_rates_with_the_baseline() {
    let baseline = Table::Map(vec![("meticulous".to_owned(), "0.01".to_owned())]);
    let text = |hits: usize| {
        let mut text = String::new();
        for _ in 0..hits {
            text.push_str("A meticulous plan.\n\n");
        }
        for _ in 0..(400 - 3 * hits) / 10 {
            text.push_str("One two three four five six seven eight nine ten.\n\n");
        }
        for _ in 0..(400 - 3 * hits) % 10 {
            text.push_str("Word.\n\n");
        }
        text
    };
    let pinned = [("min-words", 300.0), ("ratio", 10.0), ("min-count", 3.0)];
    let plan = only("overrep", &pinned, &[("baseline", baseline)]);
    let found = findings(&plan, &text(3));
    assert_eq!(found.len(), 1);
    assert_eq!(
        found[0].message(),
        "\"meticulous\" appears in 7.50 sentences per 1,000 words, over 10x its baseline of 0.01"
    );
    assert_eq!(findings(&plan, &text(2)).len(), 0);
    assert_eq!(
        findings(
            &only("overrep", &pinned, &[("baseline", Table::Map(Vec::new()))]),
            &text(3)
        )
        .len(),
        0
    );
}

#[test]
fn wording_adds_the_weight_of_each_word_a_file_holds_once() {
    let weights = |rows: &[(&str, &str)]| {
        Table::Map(
            rows.iter()
                .map(|(k, v)| ((*k).to_owned(), (*v).to_owned()))
                .collect(),
        )
    };
    let table = weights(&[
        ("sits", "6"),
        ("the whole", "4"),
        ("anyone", "2.5"),
        ("so", "5"),
        ("perhaps", "-4"),
    ]);
    let scores = |max: f64, text: &str| -> Vec<String> {
        let pinned = [("min-words", 10.0), ("max", max)];
        let plan = only("ai-wording", &pinned, &[("weights", table.clone())]);
        findings(&plan, text)
            .iter()
            .map(|d| d.message().to_owned())
            .collect()
    };
    let message = |score: &str, max: &str, words: &str| {
        vec![format!(
            "the wording scores {score}, above {max}, and reads like AI text: {words}"
        )]
    };

    let ten = "It sits and sits. Anyone sees the\nwhole. Perhaps so.\n";
    assert_eq!(scores(0.0, ten), message("13.5", "0", "sits, the whole"));
    assert_eq!(scores(13.5, ten), Vec::<String>::new());

    let repeated = "It sits here.\n\nIt sits here.\n\nOne two three four.\n";
    assert_eq!(scores(0.0, repeated), message("6.0", "0", "sits"));

    let quoted = "He wrote \"it sits\" and `sits` in one two three four five six.\n";
    assert_eq!(scores(-1.0, quoted), Vec::<String>::new());
    assert_eq!(scores(0.0, "It sits there.\n"), Vec::<String>::new());
}

#[test]
fn slop_needs_the_wording_and_the_marks() {
    let table = Table::Map(vec![("gizmo".to_owned(), "45".to_owned())]);
    let pinned = [("min-words", 0.0), ("max", 40.0), ("marks", 50.0)];
    let plan = only("slop", &pinned, &[("weights", table)]);
    let found = findings(
        &plan,
        "Our gizmo spins on its axis: the wheel hums and then it stops.\n",
    );
    let messages: Vec<&str> = found.iter().map(Diagnostic::message).collect();
    assert_eq!(
        messages,
        [
            "reads like AI text (wording 45.0, above 40) and has 76.9 marked passages per 1,000 words, above 50 (colons 76.9, dashes 0.0, negations 0.0, denials 0.0, announcements 0.0, insertions 0.0, long sentences 0.0, long paragraphs 0.0, acting things 0.0, consequences 0.0, absent subjects 0.0, images 0.0); std/clarity and std/grammar name the places"
        ]
    );
    let habits = "The gizmo refuses it. Nothing stops the wheel, so the shed is loud.\n";
    let found = findings(&plan, habits);
    assert!(
        found[0].message().contains("has 230.8 marked passages")
            && found[0]
                .message()
                .contains("acting things 76.9, consequences 76.9, absent subjects 76.9"),
        "{}",
        found[0].message()
    );
    for passes in [
        "Our gizmo spins, hums and stops.\n",
        "Our wheel spins on its axis: the wheel hums and then it stops.\n",
        "Our gizmo spins on its axis: the wheel hums and then it stops. The rest of the old shed is quiet.\n",
    ] {
        assert!(findings(&plan, passes).is_empty(), "{passes}");
    }
}

#[test]
fn a_dictionary_entry_reaches_every_rule_that_reads_the_table() {
    let text = "Our gizmo turns. The sobering answer is that it stops.\n";
    let gizmo = Table::Map(vec![("gizmo".to_owned(), "45".to_owned())]);
    let run = |data: BTreeMap<String, Table>| {
        let config = RuleConfig {
            params: [("min-words", 0.0), ("max", 40.0), ("marks", 50.0)]
                .map(|(name, value)| (name.to_owned(), Value::Number(value)))
                .into(),
            data: BTreeMap::from([("weights".to_owned(), gizmo.clone())]),
            ..RuleConfig::default()
        };
        let settings = Settings {
            enable: ["slop".to_owned(), "announced-claim".to_owned()].into(),
            config: BTreeMap::from([(id("slop"), config)]),
            data,
            ..Settings::default()
        };
        let plan = Plan::compile(&Config::new(vec![], Spec::default(), settings).unwrap()).unwrap();
        findings(&plan, text)
            .iter()
            .map(|found| found.rule().to_string())
            .collect::<Vec<_>>()
    };
    assert_eq!(run(BTreeMap::new()), [""; 0]);
    let grade = Table::List(vec!["sobering".to_owned()]);
    assert_eq!(
        run(BTreeMap::from([("grade".to_owned(), grade)])),
        ["slop", "announced-claim"]
    );
}

#[test]
fn habits_are_reported_at_every_place_above_the_limit() {
    let text = "The worker retries every job: the queue keeps it until it ends. It is calm.\n\n\
                The cache holds one entry: the writer drops the oldest one first.\n";
    let place = |max| {
        let plan = only("joined-colon", &[("min-words", 0.0), ("max", max)], &[]);
        findings(&plan, text)
            .iter()
            .filter_map(|found| found.origin().line())
            .collect::<Vec<_>>()
    };
    assert_eq!(place(10.0), [1, 3]);
    assert_eq!(place(100.0), [0; 0]);
}

#[test]
fn habits_are_reported_in_files_with_hundreds_of_them() {
    let limits = [("min-words", 0.0), ("max", 1.0)];
    let text = "The cache does not hold a key that nobody asked for (it has no room left): \
        the writer drops every old entry when it fills up; the reader waits.\n\n"
        .repeat(400);
    for rule in [
        "joined-semicolon",
        "bracketed-remark",
        "absolute-word",
        "stacked-negation",
    ] {
        assert_eq!(
            findings(&only(rule, &limits, &[]), &text).len(),
            400,
            "{rule}"
        );
    }
}

#[test]
fn a_bare_section_opens_on_a_list_without_a_sentence() {
    let limits = [("min-words", 0.0), ("max", 20.0)];
    let plan = only("bare-section", &limits, &[]);
    let text = "# Cache\n\n## Keys\n\n- one\n\n## See also\n\n- two\n\n## Steps\n\n1. Run it.\n2. Stop it.\n";
    let found = findings(&plan, text);
    let messages: Vec<&str> = found.iter().map(Diagnostic::message).collect();
    assert_eq!(
        messages,
        [
            "1 of 4 sections in this file open on a list, a table or code; write a sentence before it that says what it holds"
        ]
    );
    assert_eq!(columns(&plan, text), [(3, 4)]);
    let few = "# Cache\n\n## Keys\n\n- one\n\n## Limits\n\nTen.\n";
    assert_eq!(columns(&plan, few), Vec::<(u32, u32)>::new());
}

#[test]
fn labels_and_lists_are_no_joined_statements() {
    let limits = [("min-words", 0.0), ("max", 0.0)];
    for (rule, text) in [
        (
            "joined-colon",
            "- **Caller timeout** (5 s): each call ends after this long.\n",
        ),
        (
            "joined-colon",
            "The command takes the following values: on, off or auto when unset.\n",
        ),
        (
            "joined-colon",
            "It reads four kinds of file: notes, plans, drafts and reports of the week.\n",
        ),
        (
            "joined-dash",
            "- **Caller timeout** (5 s) — each call ends after this long.\n",
        ),
        ("joined-dash", "Install — the short way.\n"),
        (
            "denied-alternative",
            "It is a default, not only for files.\n",
        ),
    ] {
        assert!(
            findings(&only(rule, &limits, &[]), text).is_empty(),
            "{text}"
        );
    }
}

#[test]
fn packed_sentences_count_what_joins_clauses() {
    let plan = only("packed-sentence", &[], &[]);
    for (text, count) in [
        (
            "It reads (one row at a time): it checks — then skips; it logs.\n",
            1,
        ),
        ("It reads; it checks; it logs.\n", 1),
        ("It reads; it checks: it logs.\n", 0),
        (
            "The API (HTTP) reads (JSON): it checks — it logs (UTC).\n",
            0,
        ),
        (
            "**Status:** done (on main)\n**Rows:** two; three\n**Size:** 5 — small\n",
            0,
        ),
        ("It runs `a; b; c; d` and stops.\n", 0),
    ] {
        assert_eq!(findings(&plan, text).len(), count, "{text}");
    }
}

#[test]
fn appendix_originals_report_and_their_revisions_pass() {
    let rows: [(&str, &str, &str); 14] = [
        (
            "rather-than",
            "LLM speech tics are measurable, mostly created by post-training on human preferences, and increasingly studied as linguistic phenomena rather than detection features.",
            "LLM speech tics are measurable, and most trace back to post-training on human preferences. Linguists now study them as language change in their own right.",
        ),
        (
            "rather-than",
            "Explicit rather than implied. Model antitheses spell out the negation with not/isn't instead of letting the reader infer the contrast (Dead Language Society, an essay rather than a study)",
            "The negation is spelled out. Model antitheses state it with not or isn't, where human writers often leave the contrast for the reader to infer (Dead Language Society, an essay without measurements)",
        ),
        (
            "rather-than",
            "...so the leak moved into the trace rather than disappearing.",
            "...so the leak moved into the trace.",
        ),
        (
            "rather-than",
            "they wrote away from the secret instead of toward it",
            "they steered their stories away from the secret",
        ),
        (
            "rather-than",
            "...where stance follows the user's view instead of the evidence.",
            "...where stance follows the user's view.",
        ),
        (
            "postposed-negation",
            "The Boggia result matters: overuse is genre-dependent. ... so the tic is a register mismatch, not just a frequency problem.",
            "Boggia found that overuse depends on genre. ... which makes the tic partly a register mismatch.",
        ),
        (
            "postposed-negation",
            "...place it in commercial preference data and objectives, not in post-training as such.",
            "...locate it in the preference data and objectives of commercial models.",
        ),
        (
            "postposed-negation",
            "This is leakage across training contexts, not within a prompt: ...",
            "This is leakage across training contexts: ...",
        ),
        (
            "postposed-negation",
            "Post-training can cause it, not just amplify it.",
            "Post-training can also cause it.",
        ),
        (
            "postposed-negation",
            "...are a model-made idiom, not a borrowed one.",
            "...are an idiom the model invented.",
        ),
        (
            "postposed-negation",
            "The aim is to calibrate rates to the human baseline for the genre, not to ban the forms.",
            "Mitigation aims to bring rates down to the human baseline for the genre.",
        ),
        (
            "postposed-negation",
            "Human Mandarin antitheses were 63.6% substantive, not 100%",
            "Even human Mandarin antitheses were only 63.6% substantive",
        ),
        (
            "tricolon",
            "(dense, polite, expository)",
            "(dense and expository)",
        ),
        (
            "tricolon",
            "Lists of exactly three (adjectives, benefits, takeaways) ... Wikipedia's guide notes",
            "Tricolons, lists of exactly three items ... Editors of Wikipedia's guide note",
        ),
    ];
    for (rule, original, revised) in rows {
        let plan = only(rule, &[("min-words", 0.0), ("max", 0.0)], &[]);
        assert_eq!(
            findings(&plan, &format!("{original}\n")).len(),
            1,
            "{rule}: {original}"
        );
        assert_eq!(
            findings(&plan, &format!("{revised}\n")).len(),
            0,
            "{rule}: {revised}"
        );
    }
}

#[test]
fn tricolons_count_lists_of_exactly_three() {
    let plan = only("tricolon", &[("min-words", 0.0), ("max", 0.0)], &[]);
    assert_eq!(
        findings(&plan, "We tested red, green, and blue.\n").len(),
        1
    );
    assert_eq!(
        findings(&plan, "We tested red, green, blue, and gold.\n").len(),
        0
    );
}

#[derive(Debug)]
struct Repair;

impl Embed for Repair {
    fn model(&self) -> &'static str {
        "repair"
    }

    fn embed(&self, text: &str) -> Result<Vec<f32>, EmbedError> {
        let lower = text.to_lowercase();
        Ok(if lower.contains("repair") || lower.contains("fix") {
            vec![1.0, 0.0]
        } else {
            vec![0.0, 1.0]
        })
    }
}

#[test]
fn exemplar_echo_finds_sentences_close_to_an_exemplar() {
    let exemplars = Table::List(vec!["repair broken program".to_owned()]);
    let config = RuleConfig {
        data: BTreeMap::from([("exemplars".to_owned(), exemplars)]),
        ..RuleConfig::default()
    };
    let settings = Settings {
        enable: ["exemplar-echo".to_owned()].into(),
        config: BTreeMap::from([(id("exemplar-echo"), config)]),
        semantic: true,
        ..Settings::default()
    };
    let plan = Plan::compile(&Config::new(vec![], Spec::default(), settings).unwrap()).unwrap();
    let mut corpus = corpus("Fix faulty code. Simmer vegetable soup.\n");
    corpus.environment.embed = Some(Arc::new(Repair));
    let found: Vec<(String, u32)> = plan
        .run(&corpus, &Selection::All)
        .unwrap()
        .iter()
        .filter(|d| d.rule().as_str() == "exemplar-echo")
        .filter_map(|d| Some((d.message().to_owned(), d.origin().position()?.column())))
        .collect();
    assert_eq!(
        found,
        [(
            "sentence is 100.0% similar to the exemplar \"repair broken program\"".to_owned(),
            1
        )]
    );
}

#[test]
fn density_rules_hold_their_budget_per_file() {
    let file: String = "Short one. Another here.\n\n".repeat(250);
    let markdown = (Markdown::new(), Markdown::new().with_prose());
    let named = |markdown: &Markdown, i: usize| {
        let path = format!("f{i}.md");
        let mut tree = markdown.parse(&Arc::new(Source::new(path.as_str(), file.as_str())));
        let root = tree.root().id();
        tree.node_mut(root)
            .unwrap()
            .attrs
            .insert("path".to_owned(), path);
        tree
    };
    let corpus = Corpus::new(
        (0..210).map(|i| named(&markdown.0, i)),
        Environment::new(UNIX_EPOCH),
    )
    .unwrap()
    .with_prose((0..210).map(|i| named(&markdown.1, i)))
    .unwrap();
    let plan = only(
        "sentence-rhythm",
        &[("min-words", 0.0), ("min", 0.5), ("min-sentences", 3.0)],
        &[],
    );
    let found: Vec<Diagnostic> = plan
        .run(&corpus, &Selection::All)
        .unwrap()
        .into_iter()
        .filter(|d| d.rule().as_str() == "sentence-rhythm")
        .collect();
    assert_eq!(found.len(), 210);
}

/// `std/typeset` with `rule` alone enabled.
fn typeset(rule: &str) -> Plan {
    let settings = Settings {
        enable: [rule.to_owned()].into(),
        ..Settings::default()
    };
    Plan::compile(&Config::new(vec![], Spec::default(), settings).unwrap()).unwrap()
}

#[test]
fn range_hyphens_spare_dates_versions_and_names() {
    let plan = typeset("range-hyphen");
    assert_eq!(
        findings(&plan, "Rates rose 2-9x, 68-77% and 2025-26.\n").len(),
        1
    );
    for text in [
        "On 2021-12-31 in version 1-2-3 for x86-64.\n",
        "Rates rose 2–9x.\n",
        "Run `seq 1-5` here.\n",
    ] {
        assert_eq!(findings(&plan, text).len(), 0, "{text}");
    }
}

#[test]
fn bold_is_flagged_in_running_text_only() {
    let plan = typeset("bold-emphasis");
    let text =
        "# A **bold** heading\n\n| **Head** |\n| --- |\n| **cell** |\n\nSome **bold** text.\n";
    let lines: Vec<u32> = findings(&plan, text)
        .iter()
        .filter_map(|d| d.origin().line())
        .collect();
    assert_eq!(lines, [5, 7]);
}

#[test]
fn caps_for_emphasis_spare_rfc_keywords_and_acronyms() {
    let plan = typeset("caps-emphasis");
    assert_eq!(columns(&plan, "You NEVER retry.\n"), [(1, 5)]);
    assert_eq!(
        columns(&plan, "Clients MUST NOT retry an HTTP request.\n"),
        []
    );
}

/// The std rules with the profile `name` applied.
fn profile(name: &str) -> Plan {
    let settings = Settings {
        enable: [name.to_owned()].into(),
        ..Settings::default()
    };
    let config = Config::new(Vec::new(), Spec::default(), settings).unwrap();
    Plan::compile(&config).unwrap()
}

#[test]
fn std_profiles_apply_the_habits_of_their_models() {
    let text = "This document outlines a premium cache. It holds keys \u{2014} the store holds values \u{2014} and the loader reads both.\n";
    let dashes = format!("{text}\n").repeat(40);
    let reported = |name: &str| -> BTreeSet<String> {
        findings(&profile(name), &dashes)
            .iter()
            .map(|finding| finding.rule().as_str().to_owned())
            .collect()
    };
    let gemini = reported("std/profile/gemini");
    assert!(gemini.contains("outlined-document"), "{gemini:?}");
    assert!(gemini.contains("praise-word"), "{gemini:?}");
    let five = reported("std/profile/claude-5");
    assert!(!five.contains("outlined-document"), "{five:?}");
    assert!(!five.contains("praise-word"), "{five:?}");
    let next = reported("std/profile/claude-5.5");
    assert!(!next.contains("joined-dash"), "{next:?}");
}
