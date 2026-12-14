//! Prose trees of the Markdown frontend.

use std::sync::Arc;

use super::Markdown;
use crate::frontend::Frontend;
use crate::tree::{NodeRef, Position, Source, Tree};

fn prose_tree(text: &str) -> Tree {
    Markdown::new()
        .with_prose()
        .parse(&Arc::new(Source::new("a.md", text)))
}

fn plain_tree(text: &str) -> Tree {
    Markdown::new().parse(&Arc::new(Source::new("a.md", text)))
}

fn first<'t>(tree: &'t Tree, kind: &str) -> NodeRef<'t> {
    tree.root()
        .descendants()
        .find(|node| node.node().kind == kind)
        .unwrap_or_else(|| panic!("no {kind}"))
}

fn kinds(node: NodeRef<'_>) -> Vec<&str> {
    node.children()
        .map(|child| child.node().kind.as_str())
        .collect()
}

fn sentence_texts(text: &str) -> Vec<String> {
    let tree = prose_tree(text);
    tree.root()
        .descendants()
        .filter(|node| node.node().kind == "sentence")
        .map(|node| node.node().text.clone())
        .collect()
}

fn column(node: NodeRef<'_>) -> u32 {
    node.node().origin.position().map_or(0, Position::column)
}

fn prose(node: NodeRef<'_>) -> &str {
    node.node().prose.as_ref().map_or("", |prose| prose.text())
}

#[test]
fn paragraphs_hold_their_sentences_and_sentences_their_inline_nodes() {
    let tree = prose_tree("Run `go test ./...` first. Then e.g. check [v1.2](x.md) notes.\n");
    let paragraph = first(&tree, "paragraph");
    assert_eq!(kinds(paragraph), ["sentence", "sentence"]);
    let second = paragraph.child(1).unwrap();
    assert_eq!(column(second), 28);
    assert_eq!(second.node().attrs["index"], "1");
    assert_eq!(first(&tree, "link").parent(), Some(second));
    assert_eq!(prose(paragraph), "Run first. Then e.g. check v1.2 notes.");
}

#[test]
fn sentences_split_where_a_reader_sees_a_sentence_end() {
    let cases: [(&str, &[&str]); 11] = [
        (
            "Dr. Smith measured 0.134 vs. 0.993 in 2026. That is 7x.",
            &["Dr. Smith measured 0.134 vs. 0.993 in 2026.", "That is 7x."],
        ),
        (
            "Wait... what? Yes! See Fig. 3 and Paech et al. for details.",
            &[
                "Wait... what?",
                "Yes!",
                "See Fig. 3 and Paech et al. for details.",
            ],
        ),
        (
            "He said \"Stop. Now.\" and left. She stayed.",
            &["He said \"Stop. Now.\" and left.", "She stayed."],
        ),
        (
            "First line\nsecond line of the same sentence. Next one\nwraps too.",
            &[
                "First line\nsecond line of the same sentence.",
                "Next one\nwraps too.",
            ],
        ),
        (
            "Use `make test`. It runs. See [the guide](g.md). Done.",
            &[
                "Use `make test`.",
                "It runs.",
                "See [the guide](g.md).",
                "Done.",
            ],
        ),
        (
            "Call :abbr[NASA]{title=x} now. Then stop.",
            &["Call :abbr[NASA]{title=x} now.", "Then stop."],
        ),
        (
            "Wait &mdash; continue. Then stop.",
            &["Wait &mdash; continue.", "Then stop."],
        ),
        (
            "Ünïcode \"This matters\" first. This matters.",
            &["Ünïcode \"This matters\" first.", "This matters."],
        ),
        ("**Note.** This matters.", &["**Note.**", "This matters."]),
        ("Foo. **Bar.** Baz.", &["Foo.", "**Bar.**", "Baz."]),
        (
            "Say less... [This matters](note.md).",
            &["Say less...", "[This matters](note.md)."],
        ),
    ];
    for (text, expected) in cases {
        assert_eq!(sentence_texts(text), expected, "{text}");
    }
}

#[test]
fn a_leading_strong_span_is_a_lead() {
    let tree = prose_tree("- **Recaps.** A closing summary repeats it.\n");
    let strong = first(&tree, "strong");
    assert_eq!(strong.node().attrs["lead"], "true");
    assert_eq!(column(strong), 3);
    assert_eq!(prose(strong), "Recaps.");
    let paragraph = first(&tree, "paragraph");
    let second = paragraph.child(1).unwrap();
    assert_eq!(second.node().text, "A closing summary repeats it.");
    let inline = prose_tree("Some **bold** text.\n");
    assert_eq!(first(&inline, "strong").node().attrs["lead"], "false");
}

#[test]
fn a_span_across_sentences_follows_them_with_its_descendants() {
    let tree = prose_tree("**This matters. This matters.**\n");
    let paragraph = first(&tree, "paragraph");
    assert_eq!(kinds(paragraph), ["sentence", "sentence", "strong"]);
    let sentences: Vec<&str> = paragraph.children().take(2).map(prose).collect();
    assert_eq!(sentences, ["This matters.", "This matters."]);
    let note = prose_tree("**Note.** This matters.\n");
    assert_eq!(
        first(&note, "strong").parent().unwrap().node().kind,
        "sentence"
    );
    let atlas = prose_tree("**See [Atlas](atlas.md). Continue now.**\n");
    assert_eq!(
        first(&atlas, "link").parent().unwrap().node().kind,
        "strong"
    );
}

#[test]
fn prose_drops_markup_code_and_quotes_and_decodes_entities() {
    let tree = prose_tree("Wait &mdash; continue.\n");
    let paragraph = first(&tree, "paragraph");
    let read = paragraph.node().prose.as_ref().unwrap();
    assert_eq!(read.text(), "Wait \u{2014} continue.");
    assert_eq!(read.source(5..8), Some(5..12));
    let quoted = prose_tree("Patterns such as \"not X, but Y\" are common.\n");
    assert_eq!(
        prose(first(&quoted, "paragraph")),
        "Patterns such as are common."
    );
    let marked = prose_tree("A *b* and **c**, [d](e) `f` ![g](h) \\*.\n");
    assert_eq!(prose(first(&marked, "paragraph")), "A b and c, d *.");
}

#[test]
fn prose_offsets_index_the_file_past_frontmatter() {
    let text = "---\ntitle: x\n---\n\nÜnïcode \"This matters\" first. This matters.\n";
    let tree = prose_tree(text);
    let paragraph = first(&tree, "paragraph");
    let read = paragraph.node().prose.as_ref().unwrap();
    let at = read.text().find("This").unwrap();
    let source = read.source(at..at + 4).unwrap();
    assert_eq!(&text[source], "This");
}

#[test]
fn prose_words_sum_over_paragraphs_headings_and_cells() {
    let text = "# Title words\n\nOne two three four five six seven eight nine ten.\n\n:::note\nEleven twelve thirteen fourteen fifteen.\n:::\n\n```\ncode code code\n```\n\n| A b |\n| --- |\n| c d |\n";
    let tree = prose_tree(text);
    assert_eq!(tree.root().node().attrs["prosewords"], "21");
    assert_eq!(first(&tree, "paragraph").node().attrs["prosewords"], "10");
    assert!(!first(&tree, "code").node().attrs.contains_key("prosewords"));
}

#[test]
fn prose_nodes_leave_every_other_node_as_it_was() {
    let corpus = [
        include_str!("../../../../docs/query.md"),
        include_str!("../../../../docs/lint.md"),
        include_str!("../../../../docs/rules.md"),
        "[*em*](v) and *[x](y) z* with `c` and **a\nb** _c_.\n\n> **Quoted.** Then more.\n> Still quoted.\n\n- *one.* two\n- **three**\n\n| **h** | *i* |\n| --- | --- |\n| a. b | c |\n",
    ];
    for text in corpus {
        let plain = plain_tree(text);
        let prose = prose_tree(text);
        let view = |tree: &Tree| -> Vec<(String, String, Option<std::ops::Range<usize>>)> {
            tree.root()
                .descendants()
                .filter(|node| {
                    !matches!(
                        node.node().kind.as_str(),
                        "sentence" | "emphasis" | "strong"
                    )
                })
                .map(|node| {
                    let data = node.node();
                    (
                        data.kind.clone(),
                        data.text.clone(),
                        data.origin.position().map(Position::span),
                    )
                })
                .collect()
        };
        assert_eq!(view(&plain), view(&prose));
    }
    let tree = prose_tree("[*em*](v)\n");
    assert_eq!(first(&tree, "link").node().text, "em");
}
