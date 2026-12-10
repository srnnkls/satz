use std::fmt;
use std::ops::{Range, RangeInclusive};
use std::sync::Arc;

/// A validated span of text: byte offsets plus 1-based lines and column.
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct Position {
    span: Range<usize>,
    lines: RangeInclusive<u32>,
    column: u32,
}

/// Why a [`Position`] was rejected.
#[derive(Debug, Clone, PartialEq, Eq, thiserror::Error)]
#[non_exhaustive]
pub enum PositionError {
    /// The span ends before it starts.
    #[error("span {start}..{end} ends before it starts")]
    Span {
        /// The start offset.
        start: usize,
        /// The end offset.
        end: usize,
    },
    /// A line or the column is 0, or the last line precedes the first.
    #[error("lines {first}..={last} at column {column} are not 1-based and ordered")]
    Lines {
        /// The first line.
        first: u32,
        /// The last line.
        last: u32,
        /// The column.
        column: u32,
    },
}

impl Position {
    /// A position over the byte `span`, on `lines`, starting at `column`.
    ///
    /// # Errors
    /// Returns [`PositionError::Span`] when the span ends before it starts,
    /// and [`PositionError::Lines`] when a line or the column is 0 or the
    /// last line precedes the first.
    pub fn new(
        span: Range<usize>,
        lines: RangeInclusive<u32>,
        column: u32,
    ) -> Result<Self, PositionError> {
        if span.end < span.start {
            return Err(PositionError::Span {
                start: span.start,
                end: span.end,
            });
        }
        let (first, last) = (*lines.start(), *lines.end());
        if first == 0 || column == 0 || last < first {
            return Err(PositionError::Lines {
                first,
                last,
                column,
            });
        }
        Ok(Self {
            span,
            lines,
            column,
        })
    }

    /// The byte span.
    #[must_use]
    pub fn span(&self) -> Range<usize> {
        self.span.clone()
    }

    /// The first line, 1-based.
    #[must_use]
    pub fn line(&self) -> u32 {
        *self.lines.start()
    }

    /// The last line, 1-based.
    #[must_use]
    pub fn end_line(&self) -> u32 {
        *self.lines.end()
    }

    /// The column of the start, 1-based.
    #[must_use]
    pub fn column(&self) -> u32 {
        self.column
    }

    /// The position moved down by `lines` lines, as when a caller strips
    /// frontmatter of that many lines; span and column stay.
    #[must_use]
    pub fn shifted(&self, lines: u32) -> Self {
        Self {
            span: self.span.clone(),
            lines: self.line().saturating_add(lines)..=self.end_line().saturating_add(lines),
            column: self.column,
        }
    }

    /// The position moved down `lines` lines and on `bytes` bytes, as a
    /// body's position becomes its file's past a header of that size.
    #[must_use]
    pub fn moved(&self, lines: u32, bytes: usize) -> Self {
        let mut moved = self.shifted(lines);
        moved.span = self.span.start + bytes..self.span.end + bytes;
        moved
    }
}

/// A file's or a generated document's text under its name; immutable, and
/// shared by the origins of every node parsed from it.
#[derive(Debug, PartialEq, Eq, Hash)]
pub struct Source {
    name: String,
    text: String,
}

impl Source {
    /// The text `text` named `name`.
    #[must_use]
    pub fn new(name: impl Into<String>, text: impl Into<String>) -> Self {
        Self {
            name: name.into(),
            text: text.into(),
        }
    }

    /// The name, as the caller gave it.
    #[must_use]
    pub fn name(&self) -> &str {
        &self.name
    }

    /// The whole text.
    #[must_use]
    pub fn text(&self) -> &str {
        &self.text
    }
}

/// Why an origin was rejected: its position does not index its source.
#[derive(Debug, Clone, PartialEq, Eq, thiserror::Error)]
#[non_exhaustive]
pub enum OriginError {
    /// The span ends past the source's text.
    #[error("{file}: span {span:?} lies outside the text")]
    OutOfRange {
        /// The source's name.
        file: String,
        /// The span.
        span: Range<usize>,
    },
    /// The span starts or ends inside a character.
    #[error("{file}: span {span:?} splits a character")]
    SplitChar {
        /// The source's name.
        file: String,
        /// The span.
        span: Range<usize>,
    },
}

/// Where a node comes from: the source it was parsed from and its position
/// in that source's text.
///
/// Every position satz reports reads the origin; a node's own
/// [`Node::position`](super::Node::position) stays relative to the parsed text.
#[derive(Debug, Clone, PartialEq, Eq, Hash)]
pub struct Origin {
    source: Arc<Source>,
    position: Option<Position>,
}

impl Origin {
    /// An origin in `source` at `position`, with no position for nodes that
    /// span the whole source.
    ///
    /// # Errors
    /// Returns [`OriginError::OutOfRange`] when the position's span ends past
    /// the text, and [`OriginError::SplitChar`] when it starts or ends inside
    /// a character.
    pub fn new(source: Arc<Source>, position: Option<Position>) -> Result<Self, OriginError> {
        if let Some(at) = &position {
            let span = at.span();
            let text = source.text();
            if span.end > text.len() {
                return Err(OriginError::OutOfRange {
                    file: source.name().to_owned(),
                    span,
                });
            }
            if !text.is_char_boundary(span.start) || !text.is_char_boundary(span.end) {
                return Err(OriginError::SplitChar {
                    file: source.name().to_owned(),
                    span,
                });
            }
        }
        Ok(Self { source, position })
    }

    /// An origin in `source` at `position`, or over the whole source when
    /// `position` does not index it.
    pub(crate) fn within(source: &Arc<Source>, position: Option<Position>) -> Self {
        Self::new(Arc::clone(source), position).unwrap_or_else(|_| Self {
            source: Arc::clone(source),
            position: None,
        })
    }

    /// The file, as its source names it.
    #[must_use]
    pub fn file(&self) -> &str {
        self.source.name()
    }

    /// The source the position indexes, shared with the file's other nodes.
    #[must_use]
    pub fn source(&self) -> &Arc<Source> {
        &self.source
    }

    /// An origin in the same source at `position`; the source is shared,
    /// not copied.
    ///
    /// # Errors
    /// Returns [`OriginError`] as [`Origin::new`] does.
    pub fn with_position(&self, position: Option<Position>) -> Result<Self, OriginError> {
        Self::new(Arc::clone(&self.source), position)
    }

    /// The position in the source, absent for a whole-file node.
    #[must_use]
    pub fn position(&self) -> Option<&Position> {
        self.position.as_ref()
    }

    /// The first source line, absent for a whole-file node.
    #[must_use]
    pub fn line(&self) -> Option<u32> {
        self.position.as_ref().map(Position::line)
    }
}

impl fmt::Display for Origin {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match &self.position {
            Some(at) => write!(f, "{}:{}:{}", self.file(), at.line(), at.column()),
            None => f.write_str(self.file()),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn position_rejects_reversed_spans() {
        assert_eq!(
            Position::new(Range { start: 5, end: 4 }, 1..=1, 1),
            Err(PositionError::Span { start: 5, end: 4 })
        );
    }

    #[test]
    fn position_rejects_zero_and_reversed_lines() {
        assert!(Position::new(0..1, 0..=1, 1).is_err());
        assert!(Position::new(0..1, 1..=1, 0).is_err());
        assert!(Position::new(0..1, RangeInclusive::new(3, 2), 1).is_err());
    }

    #[test]
    fn shifted_moves_lines_only() {
        let at = Position::new(40..52, 10..=11, 4).unwrap().shifted(4);
        assert_eq!(
            (at.span(), at.line(), at.end_line(), at.column()),
            (40..52, 14, 15, 4)
        );
    }

    #[test]
    fn source_origin_rejects_spans_off_its_text() {
        let source = Arc::new(Source::new("a.md", "é"));
        let at = |span: Range<usize>| Some(Position::new(span, 1..=1, 1).unwrap());
        assert_eq!(
            Origin::new(Arc::clone(&source), at(1..2)),
            Err(OriginError::SplitChar {
                file: "a.md".to_owned(),
                span: 1..2,
            })
        );
        assert_eq!(
            Origin::new(Arc::clone(&source), at(0..3)),
            Err(OriginError::OutOfRange {
                file: "a.md".to_owned(),
                span: 0..3,
            })
        );
        let whole = Origin::new(Arc::clone(&source), at(0..2)).unwrap();
        assert_eq!(whole.file(), "a.md");
        assert!(matches!(
            whole.with_position(at(1..2)),
            Err(OriginError::SplitChar { .. })
        ));
    }

    #[test]
    fn origin_prints_its_location() {
        let source = Arc::new(Source::new("docs/a.md", "# A\n"));
        let origin = Origin::new(
            Arc::clone(&source),
            Some(Position::new(0..3, 14..=14, 2).unwrap()),
        )
        .unwrap();
        assert_eq!(origin.line(), Some(14));
        assert_eq!(origin.to_string(), "docs/a.md:14:2");
        assert_eq!(Origin::new(source, None).unwrap().to_string(), "docs/a.md");
    }
}
