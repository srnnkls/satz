//! The plain-text frontend: paragraphs separated by blank lines.

use std::ops::Range;
use std::sync::Arc;

use crate::frontend::Frontend;
use crate::prose::{quoted, sentences, trimmed, word_count};
use crate::tree::{Node, NodeId, Origin, Position, Prose, ProseBuilder, Source, Tree};

/// Reads any text as paragraphs, each a run of non-blank lines. It claims no
/// extension; a registry names it as the fallback for files no other
/// frontend claims.
#[derive(Debug, Clone, Copy, Default)]
pub struct Plain {
    prose: bool,
}

impl Plain {
    /// The frontend reading plain trees.
    #[must_use]
    pub fn new() -> Self {
        Self::default()
    }

    /// The frontend reading prose trees: every paragraph holds its
    /// sentences, and paragraphs and sentences carry `:prose` and
    /// `:prosewords`, which the file sums.
    #[cfg(feature = "prose")]
    #[must_use]
    pub fn with_prose(mut self) -> Self {
        self.prose = true;
        self
    }
}

impl Frontend for Plain {
    fn name(&self) -> &'static str {
        "plain"
    }

    fn extensions(&self) -> &[&str] {
        &[]
    }

    fn parse(&self, source: &Arc<Source>) -> Tree {
        let text = source.text();
        let mut root = Node::new("file", Origin::within(source, None));
        text.clone_into(&mut root.body);
        let mut tree = Tree::new(root);
        let root = tree.root().id();
        let mut words = 0;
        for span in Paragraphs::new(text) {
            let position = position(text, span);
            let mut node = Node::new("paragraph", Origin::within(source, position.clone()));
            text[position.as_ref().map_or(0..0, Position::span)]
                .trim_end_matches('\n')
                .clone_into(&mut node.text);
            let start = position.as_ref().map_or(0, |p| p.span().start);
            let content = start..start + node.text.len();
            node.position = position;
            let read = self.prose.then(|| read(text, content));
            if let Some((prose, _)) = &read {
                words += set_prose(&mut node, prose.clone());
            }
            let Ok(id) = tree.append(root, node) else {
                break;
            };
            if let Some((prose, ranges)) = read
                && !append_sentences(&mut tree, id, source, &prose, &ranges)
            {
                break;
            }
        }
        if self.prose
            && let Some(file) = tree.node_mut(root)
        {
            file.attrs
                .insert("prosewords".to_owned(), words.to_string());
        }
        tree
    }
}

/// The paragraph spans of a text: from a paragraph's first byte to the start
/// of the blank line after it, or to the end of the text.
struct Paragraphs<'a> {
    text: &'a str,
    offset: usize,
}

impl<'a> Paragraphs<'a> {
    fn new(text: &'a str) -> Self {
        Self { text, offset: 0 }
    }
}

impl Iterator for Paragraphs<'_> {
    type Item = Range<usize>;

    fn next(&mut self) -> Option<Self::Item> {
        let mut start = None;
        while self.offset <= self.text.len() {
            let offset = self.offset;
            let end = self.text[offset..]
                .find('\n')
                .map_or(self.text.len(), |n| offset + n);
            self.offset = end + 1;
            let blank = self.text[offset..end].trim().is_empty();
            match start {
                None if !blank => start = Some(offset),
                Some(start) if blank => return Some(start..offset),
                _ => {}
            }
        }
        start.map(|start| start..self.text.len())
    }
}

/// The prose of the paragraph at `span` of `text`, its quoted spans removed
/// sentence by sentence, and its sentence ranges.
fn read(text: &str, span: Range<usize>) -> (Prose, Vec<Range<usize>>) {
    let paragraph = &text[span.clone()];
    let ranges: Vec<Range<usize>> = sentences(paragraph)
        .into_iter()
        .filter_map(|range| trimmed(paragraph, range))
        .map(|range| span.start + range.start..span.start + range.end)
        .collect();
    let mut builder = ProseBuilder::default();
    builder.exact(paragraph, span.start);
    let read = builder.finish();
    let mut cuts: Vec<Range<usize>> = ranges
        .iter()
        .filter_map(|range| read.span_of(range))
        .flat_map(|range| quoted(read.text(), range))
        .collect();
    cuts.sort_by_key(|cut| cut.start);
    (read.without(&cuts), ranges)
}

/// Gives `node` its prose and `:prosewords`, and returns the word count.
fn set_prose(node: &mut Node, prose: Prose) -> usize {
    let words = word_count(prose.text());
    node.attrs
        .insert("prosewords".to_owned(), words.to_string());
    node.prose = Some(prose);
    words
}

/// Appends a sentence node per range under `paragraph`; `false` when the
/// tree is full.
fn append_sentences(
    tree: &mut Tree,
    paragraph: NodeId,
    source: &Arc<Source>,
    prose: &Prose,
    ranges: &[Range<usize>],
) -> bool {
    for (index, range) in ranges.iter().enumerate() {
        let position = position(source.text(), range.clone());
        let mut node = Node::new("sentence", Origin::within(source, position.clone()));
        source.text()[range.clone()].clone_into(&mut node.text);
        node.attrs.insert("index".to_owned(), index.to_string());
        node.position = position;
        set_prose(&mut node, prose.restrict(range));
        if tree.append(paragraph, node).is_err() {
            return false;
        }
    }
    true
}

fn position(text: &str, span: Range<usize>) -> Option<Position> {
    let lines = |at: usize| u32::try_from(text[..at].matches('\n').count() + 1).unwrap_or(u32::MAX);
    let line_start = text[..span.start].rfind('\n').map_or(0, |n| n + 1);
    let column = u32::try_from(span.start - line_start + 1).unwrap_or(u32::MAX);
    let last = text[..span.end]
        .char_indices()
        .next_back()
        .map_or(span.start, |(at, _)| at);
    let lines = lines(span.start)..=lines(span.start.max(last));
    Position::new(span, lines, column).ok()
}

#[cfg(test)]
mod tests {
    use std::path::Path;

    use super::*;
    use crate::frontend::Frontends;
    use crate::markdown::Markdown;

    fn paragraphs(text: &str) -> Vec<String> {
        Plain::new()
            .parse(&Arc::new(Source::new("notes.txt", text)))
            .root()
            .children()
            .map(|p| {
                let node = p.node();
                let at = node.origin.position().unwrap();
                format!("{:?} L{}-{}", node.text, at.line(), at.end_line())
            })
            .collect()
    }

    #[test]
    fn blank_lines_separate_paragraphs() {
        assert_eq!(
            paragraphs("a\nb\n\n\nc\n"),
            [r#""a\nb" L1-2"#, r#""c" L5-5"#]
        );
    }

    #[test]
    fn markup_is_plain_text() {
        assert_eq!(
            paragraphs("# no heading\n  \n[no](link)"),
            [r##""# no heading" L1-1"##, r#""[no](link)" L3-3"#]
        );
        assert_eq!(paragraphs(""), Vec::<String>::new());
        assert_eq!(paragraphs("\n \n"), Vec::<String>::new());
    }

    #[cfg(feature = "prose")]
    #[test]
    fn prose_paragraphs_hold_their_sentences() {
        let text = "Say \"stop\" now. It works.\n\nOne more.\n";
        let tree = Plain::new()
            .with_prose()
            .parse(&Arc::new(Source::new("notes.txt", text)));
        let paragraph = tree.root().child(0).unwrap();
        let prose = paragraph.node().prose.as_ref().unwrap();
        assert_eq!(prose.text(), "Say now. It works.");
        let sentences: Vec<&str> = paragraph
            .children()
            .map(|s| s.node().text.as_str())
            .collect();
        assert_eq!(sentences, ["Say \"stop\" now.", "It works."]);
        let at = prose.text().find("It").unwrap();
        assert_eq!(prose.source(at..at + 2), Some(16..18));
        assert_eq!(tree.root().node().attrs["prosewords"], "6");
    }

    #[cfg(feature = "prose")]
    #[test]
    fn sentences_may_end_in_a_multibyte_character() {
        let text = "He said ‘go’. She left ’n’ came back’\n";
        let tree = Plain::new()
            .with_prose()
            .parse(&Arc::new(Source::new("notes.txt", text)));
        let sentences: Vec<&str> = tree
            .root()
            .child(0)
            .unwrap()
            .children()
            .map(|s| s.node().text.as_str())
            .collect();
        assert_eq!(sentences, ["He said ‘go’.", "She left ’n’ came back’"]);
    }

    #[test]
    fn the_file_holds_the_whole_text_as_its_body() {
        let tree = Plain::new().parse(&Arc::new(Source::new("notes.txt", "a\n\nb\n")));
        let file = tree.root().node();
        assert_eq!(file.body, "a\n\nb\n");
        assert_eq!(file.text, "");
    }

    #[test]
    fn plain_is_the_fallback_beside_markdown() {
        let frontends = Frontends::new(
            vec![Arc::new(Markdown::new()), Arc::new(Plain::new())],
            Some("plain"),
        )
        .unwrap();
        let name = |path: &str| frontends.for_named(Path::new(path)).map(Frontend::name);
        assert_eq!(name("docs/a.md"), Some("markdown"));
        assert_eq!(name("notes.txt"), Some("plain"));
        assert_eq!(
            frontends
                .by_path(Path::new("notes.txt"))
                .map(Frontend::name),
            None
        );
    }
}
