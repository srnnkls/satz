//! Opaque phrases: places where a reader cannot tell what is meant, as
//! marked by a model that has read the file up to there.
//!
//! A model implements [`Opacity`]. [`annotate`] gives it a file's text
//! without code, tables and markup for links, and adds an `opaque` node to
//! the tree for every phrase it marks, which queries then match like any
//! other node.

use std::error::Error;
use std::fmt;
use std::ops::Range;

use crate::tree::{Node, NodeId, NodeRef, Origin, Position, Prose, ProseBuilder, Tree, TreeError};

#[cfg(feature = "opacity")]
mod encoder;

#[cfg(feature = "opacity")]
pub use encoder::{Encoder, LoadError};

/// The node type of a marked phrase.
pub const OPAQUE: &str = "opaque";

/// What stands in for a code block in the text a model reads.
const CODE: &str = "[code]";

/// A model that marks the phrases of a text a reader would ask about.
pub trait Opacity: Send + Sync + fmt::Debug {
    /// The model's name, reported when it fails.
    fn model(&self) -> &str;

    /// The marked phrases of `text`, in text order and without overlaps.
    ///
    /// # Errors
    /// Returns [`OpacityError`] when the model cannot read the text.
    fn marks(&self, text: &str) -> Result<Vec<Mark>, OpacityError>;
}

/// A model that failed to read a text.
#[derive(Debug, thiserror::Error)]
#[error("model {model:?} failed to read a text")]
pub struct OpacityError {
    model: String,
    #[source]
    source: Box<dyn Error + Send + Sync>,
}

impl OpacityError {
    /// The failure of `model`, caused by the model's own `source` error.
    pub fn new(model: impl Into<String>, source: impl Into<Box<dyn Error + Send + Sync>>) -> Self {
        Self {
            model: model.into(),
            source: source.into(),
        }
    }

    /// The model.
    #[must_use]
    pub fn model(&self) -> &str {
        &self.model
    }
}

/// How sure a model is that a reader would ask about a phrase, from 0 to 1.
#[derive(Debug, Clone, Copy, PartialEq, PartialOrd)]
pub struct Confidence(f64);

impl Confidence {
    /// A confidence of `value`; `None` outside 0 to 1.
    #[must_use]
    pub fn new(value: f64) -> Option<Self> {
        (0.0..=1.0).contains(&value).then_some(Self(value))
    }

    /// The value.
    #[must_use]
    pub fn value(self) -> f64 {
        self.0
    }
}

impl fmt::Display for Confidence {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{:.2}", self.0)
    }
}

/// A phrase a model marked.
#[derive(Debug, Clone, PartialEq)]
pub struct Mark {
    /// The phrase's bytes in the text the model read.
    pub span: Range<usize>,
    /// How sure the model is.
    pub confidence: Confidence,
}

/// Why a tree could not be annotated.
#[derive(Debug, thiserror::Error)]
#[non_exhaustive]
pub enum AnnotateError {
    /// The model failed.
    #[error(transparent)]
    Model(#[from] OpacityError),
    /// The tree takes no more nodes.
    #[error(transparent)]
    Tree(#[from] TreeError),
}

/// Adds an `opaque` node to `tree`, the tree of one file, for every phrase
/// `model` marks in it. Each goes under the innermost node that holds the
/// whole phrase and carries its `:prose` and its `:score`.
///
/// # Errors
/// Returns [`AnnotateError`] when the model fails or the tree is full.
pub fn annotate(tree: &mut Tree, model: &dyn Opacity) -> Result<(), AnnotateError> {
    let reading = reading(tree.root());
    if reading.text().is_empty() {
        return Ok(());
    }
    for mark in model.marks(reading.text())? {
        let Some(span) = reading.source(mark.span) else {
            continue;
        };
        let (parent, node) = opaque(tree.root(), &span, mark.confidence);
        tree.append(parent, node)?;
    }
    Ok(())
}

/// The `opaque` node for the source bytes `span` and the node it goes under.
fn opaque(root: NodeRef<'_>, span: &Range<usize>, confidence: Confidence) -> (NodeId, Node) {
    let mut holder = root;
    while let Some(inner) = holder.children().find(|child| covers(*child, span)) {
        holder = inner;
    }
    let source = root.node().origin.source();
    let origin = Origin::within(source, position(source.text(), span));
    let mut node = Node::new(OPAQUE, origin);
    let phrase = source.text().get(span.clone()).unwrap_or_default();
    let mut prose = ProseBuilder::default();
    prose.exact(phrase, span.start);
    let prose = prose.finish();
    phrase.clone_into(&mut node.text);
    node.attrs
        .insert("score".to_owned(), confidence.to_string());
    node.attrs
        .insert("prose".to_owned(), prose.text().to_owned());
    node.prose = Some(prose);
    (holder.id(), node)
}

fn covers(node: NodeRef<'_>, span: &Range<usize>) -> bool {
    place(node).is_some_and(|at| at.start <= span.start && span.end <= at.end)
}

/// The source bytes of `node`.
fn place(node: NodeRef<'_>) -> Option<Range<usize>> {
    node.node().origin.position().map(Position::span)
}

/// The position of `span` in `text`.
fn position(text: &str, span: &Range<usize>) -> Option<Position> {
    let before = text.get(..span.start)?;
    let phrase = text.get(span.clone())?;
    let line = |text: &str| u32::try_from(text.matches('\n').count()).ok();
    let first = line(before)?.checked_add(1)?;
    let last = first.checked_add(line(phrase)?)?;
    let start = before.rfind('\n').map_or(0, |at| at + 1);
    let column = u32::try_from(span.start - start).ok()?.checked_add(1)?;
    Position::new(span.clone(), first..=last, column).ok()
}

/// A stretch of source the model does not read as written.
struct Cut {
    at: Range<usize>,
    instead: &'static str,
}

/// The text a model reads in the file `root`: its source without
/// frontmatter, tables and images, with [`CODE`] for each code block and
/// only the label of each link.
fn reading(root: NodeRef<'_>) -> Prose {
    let mut cuts = Vec::new();
    collect(root, &mut cuts);
    cuts.sort_by_key(|cut| cut.at.start);
    let text = root.node().origin.source().text();
    let mut prose = ProseBuilder::default();
    let mut from = 0;
    for cut in cuts {
        if cut.at.start < from {
            continue;
        }
        prose.exact(&text[from..cut.at.start], from);
        if cut.instead.is_empty() {
            prose.gap();
        } else {
            prose.atomic(cut.instead, cut.at.clone());
        }
        from = cut.at.end;
    }
    prose.exact(&text[from..], from);
    prose.finish()
}

fn collect(node: NodeRef<'_>, cuts: &mut Vec<Cut>) {
    let drop = |at| Cut { at, instead: "" };
    let at = place(node);
    match node.node().kind.as_str() {
        "code"
            if node
                .node()
                .attrs
                .get("inline")
                .is_some_and(|inline| inline == "false") =>
        {
            cuts.extend(at.map(|at| Cut { at, instead: CODE }));
        }
        "table" | "frontmatter" | "image" => cuts.extend(at.map(drop)),
        "link" => {
            let label = node
                .node()
                .prose
                .as_ref()
                .and_then(|prose| prose.source(0..prose.text().len()));
            if let (Some(at), Some(label)) = (at, label)
                && at.start <= label.start
                && label.end <= at.end
            {
                cuts.push(drop(at.start..label.start));
                cuts.push(drop(label.end..at.end));
            }
        }
        _ => node.children().for_each(|child| collect(child, cuts)),
    }
}

#[cfg(test)]
#[cfg(feature = "prose")]
mod tests {
    use std::sync::Arc;

    use super::*;
    use crate::frontend::Frontend;
    use crate::markdown::Markdown;
    use crate::tree::Source;

    /// Marks every place a phrase stands in a text.
    #[derive(Debug)]
    struct Finds(&'static str);

    impl Opacity for Finds {
        fn model(&self) -> &'static str {
            "finds"
        }

        fn marks(&self, text: &str) -> Result<Vec<Mark>, OpacityError> {
            let confidence = Confidence::new(0.75).ok_or_else(|| {
                OpacityError::new(self.model(), "0.75 is no confidence".to_owned())
            })?;
            Ok(text
                .match_indices(self.0)
                .map(|(start, phrase)| Mark {
                    span: start..start + phrase.len(),
                    confidence,
                })
                .collect())
        }
    }

    fn parse(text: &str) -> Tree {
        let source = Arc::new(Source::new("a.md", text));
        Markdown::new().with_prose().parse(&source)
    }

    fn marked(text: &str, phrase: &'static str) -> Vec<(String, String, u32)> {
        let mut tree = parse(text);
        annotate(&mut tree, &Finds(phrase)).unwrap();
        tree.root()
            .descendants()
            .filter(|node| node.node().kind == OPAQUE)
            .map(|node| {
                let parent = node.parent().map(|parent| parent.node().kind.clone());
                (
                    node.source().to_owned(),
                    parent.unwrap_or_default(),
                    node.node().origin.line().unwrap_or_default(),
                )
            })
            .collect()
    }

    #[test]
    fn a_model_reads_no_code_tables_or_urls() {
        let text = "---\ntitle: x\n---\n\n# The gate\n\nSee [the plan](https://a.example) first.\n\n```sh\nrun\n```\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n- It holds.\n";
        let prose = reading(parse(text).root());
        assert_eq!(
            prose.text(),
            "# The gate\n\nSee the plan first.\n\n[code]\n\n- It holds."
        );
    }

    #[test]
    fn a_marked_phrase_goes_under_its_sentence() {
        let text = "# Notes\n\nIt works. The seam scan binds here.\n";
        assert_eq!(
            marked(text, "seam scan"),
            [("seam scan".to_owned(), "sentence".to_owned(), 3)]
        );
    }

    #[test]
    fn a_marked_phrase_is_found_past_a_link_and_a_code_block() {
        let text =
            "See [the plan](https://a.example).\n\n```sh\nrun\n```\n\n## The seam scan binds\n";
        assert_eq!(
            marked(text, "seam scan"),
            [("seam scan".to_owned(), "heading".to_owned(), 7)]
        );
    }

    #[test]
    fn a_marked_phrase_carries_its_prose_and_score() {
        let mut tree = parse("The seam scan binds here.\n");
        annotate(&mut tree, &Finds("seam scan")).unwrap();
        let attrs = tree
            .root()
            .descendants()
            .find(|node| node.node().kind == OPAQUE)
            .map(|node| node.node().attrs.clone())
            .unwrap();
        assert_eq!(attrs["prose"], "seam scan");
        assert_eq!(attrs["score"], "0.75");
    }

    #[test]
    fn a_confidence_lies_between_0_and_1() {
        assert!(Confidence::new(0.0).is_some() && Confidence::new(1.0).is_some());
        assert!(Confidence::new(-0.1).is_none() && Confidence::new(1.1).is_none());
        assert!(Confidence::new(f64::NAN).is_none());
    }
}
