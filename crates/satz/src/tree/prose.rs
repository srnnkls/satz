//! A node's prose: the text a reader reads, mapped back to its source.

use std::ops::Range;

/// The text a reader reads in a node, with the source range every part of it
/// came from: markup dropped, entities and escapes decoded, code spans and
/// quoted spans removed.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Prose {
    text: String,
    segments: Vec<Segment>,
}

/// A run of prose text and the source range it came from.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct Segment {
    /// Where the run starts in the prose text; it ends where the next run
    /// starts.
    at: usize,
    /// The source range the run came from.
    start: usize,
    end: usize,
    /// Whether the run is its source's bytes, one for one; otherwise every
    /// part of it maps to the whole source range.
    exact: bool,
}

impl Prose {
    /// The prose text.
    #[must_use]
    pub fn text(&self) -> &str {
        &self.text
    }

    /// The source range the prose bytes `range` came from: from where its
    /// first byte starts to where its last byte ends. An empty range maps to
    /// the source offset where it lies. `None` when the range is out of
    /// bounds or off a character boundary, or the prose is empty.
    #[must_use]
    pub fn source(&self, range: Range<usize>) -> Option<Range<usize>> {
        let fits = range.start <= range.end
            && self.text.is_char_boundary(range.start)
            && self.text.is_char_boundary(range.end);
        if !fits || self.segments.is_empty() {
            return None;
        }
        let start = if range.start == self.text.len() {
            self.segments.last().map_or(0, |segment| segment.end)
        } else {
            let (segment, _) = self.segment(range.start);
            if segment.exact {
                segment.start + (range.start - segment.at)
            } else {
                segment.start
            }
        };
        if range.is_empty() {
            return Some(start..start);
        }
        let (segment, _) = self.segment(range.end - 1);
        let end = if segment.exact {
            segment.start + (range.end - segment.at)
        } else {
            segment.end
        };
        Some(start..end.max(start))
    }

    /// The segment holding prose byte `at`, and where it ends.
    fn segment(&self, at: usize) -> (&Segment, usize) {
        let index = self
            .segments
            .partition_point(|segment| segment.at <= at)
            .saturating_sub(1);
        (&self.segments[index], self.segment_end(index))
    }

    fn segment_end(&self, index: usize) -> usize {
        self.segments
            .get(index + 1)
            .map_or(self.text.len(), |next| next.at)
    }

    /// The prose bytes whose source lies in `source`, trimmed of whitespace;
    /// a segment that maps to a whole range counts only when that range lies
    /// in `source`.
    pub(crate) fn restrict(&self, source: &Range<usize>) -> Self {
        self.span_of(source)
            .map_or_else(Self::default, |range| self.slice(range))
    }

    /// The range of prose bytes whose source lies in `source`, as
    /// [`Prose::restrict`] selects them, untrimmed.
    pub(crate) fn span_of(&self, source: &Range<usize>) -> Option<Range<usize>> {
        let mut found: Option<Range<usize>> = None;
        for (index, segment) in self.segments.iter().enumerate() {
            let end = self.segment_end(index);
            let piece = if segment.exact {
                let lo = segment.start.max(source.start);
                let hi = segment.end.min(source.end);
                (lo < hi)
                    .then(|| segment.at + (lo - segment.start)..segment.at + (hi - segment.start))
            } else {
                (source.start <= segment.start && segment.end <= source.end && segment.at < end)
                    .then_some(segment.at..end)
            };
            if let Some(piece) = piece {
                found = Some(found.map_or(piece.clone(), |found| found.start..piece.end));
            }
        }
        found
    }

    /// The prose bytes `range`, trimmed of whitespace, with their segments.
    fn slice(&self, range: Range<usize>) -> Self {
        let text = &self.text[range.clone()];
        let start = range.start + (text.len() - text.trim_start().len());
        let end = range.start + text.trim_end().len();
        if start >= end {
            return Self::default();
        }
        let mut segments = Vec::new();
        for (index, segment) in self.segments.iter().enumerate() {
            let segment_end = self.segment_end(index);
            if segment_end <= start || segment.at >= end {
                continue;
            }
            let lo = segment.at.max(start);
            let hi = segment_end.min(end);
            let (source_start, source_end) = if segment.exact {
                (
                    segment.start + (lo - segment.at),
                    segment.start + (hi - segment.at),
                )
            } else {
                (segment.start, segment.end)
            };
            segments.push(Segment {
                at: lo - start,
                start: source_start,
                end: source_end,
                exact: segment.exact,
            });
        }
        Self {
            text: self.text[start..end].to_owned(),
            segments,
        }
    }

    /// The prose without the bytes of `removed`, whitespace around each
    /// removal collapsed.
    pub(crate) fn without(&self, removed: &[Range<usize>]) -> Self {
        if removed.is_empty() {
            return self.clone();
        }
        let mut builder = ProseBuilder::default();
        let mut cuts = removed.iter().peekable();
        for (index, segment) in self.segments.iter().enumerate() {
            let mut at = segment.at;
            let end = self.segment_end(index);
            while at < end {
                while cuts.peek().is_some_and(|cut| cut.end <= at) {
                    cuts.next();
                }
                let (keep_end, skip_to) = match cuts.peek() {
                    Some(cut) if cut.start <= at => (at, cut.end.min(end)),
                    Some(cut) if cut.start < end => (cut.start, cut.end.min(end)),
                    _ => (end, end),
                };
                if keep_end > at {
                    let text = &self.text[at..keep_end];
                    if segment.exact {
                        builder.exact(text, segment.start + (at - segment.at));
                    } else {
                        builder.atomic(text, segment.start..segment.end);
                    }
                }
                if skip_to > keep_end {
                    builder.gap();
                }
                at = skip_to.max(keep_end);
            }
        }
        builder.finish()
    }

    /// The prose with every source offset passed through `map`; a run whose
    /// mapped range no longer has its length maps as a whole.
    pub(crate) fn map_source(&self, map: impl Fn(usize) -> usize) -> Self {
        let segments = self
            .segments
            .iter()
            .enumerate()
            .map(|(index, segment)| {
                let (start, end) = (map(segment.start), map(segment.end));
                let length = self.segment_end(index) - segment.at;
                Segment {
                    start,
                    end,
                    exact: segment.exact && end - start == length,
                    ..*segment
                }
            })
            .collect();
        Self {
            text: self.text.clone(),
            segments,
        }
    }
}

/// Builds a prose text run by run, collapsing whitespace where a span was
/// removed.
#[derive(Debug, Default)]
pub(crate) struct ProseBuilder {
    text: String,
    segments: Vec<Segment>,
    gap: bool,
}

/// The straight form of a curly quote or apostrophe.
fn straight(c: char) -> Option<&'static str> {
    match c {
        '\u{2018}' | '\u{2019}' => Some("'"),
        '\u{201c}' | '\u{201d}' => Some("\""),
        _ => None,
    }
}

impl ProseBuilder {
    /// Appends `text`, which is the source's bytes from `start` on, with
    /// curly quotes and apostrophes made straight.
    pub(crate) fn exact(&mut self, text: &str, start: usize) {
        let mut from = 0;
        for (at, c) in text.char_indices() {
            let Some(plain) = straight(c) else {
                continue;
            };
            let end = at + c.len_utf8();
            self.push(&text[from..at], start + from..start + at, true);
            self.push(plain, start + at..start + end, false);
            from = end;
        }
        self.push(&text[from..], start + from..start + text.len(), true);
    }

    /// Appends `text`, which came from the whole source range `source`, with
    /// curly quotes and apostrophes made straight.
    pub(crate) fn atomic(&mut self, text: &str, source: Range<usize>) {
        if text.chars().any(|c| straight(c).is_some()) {
            let text: String = text
                .chars()
                .map(|c| straight(c).map_or_else(|| c.to_string(), str::to_owned))
                .collect();
            self.push(&text, source, false);
        } else {
            self.push(text, source, false);
        }
    }

    /// Marks a removed span: whitespace on both sides of it collapses.
    pub(crate) fn gap(&mut self) {
        self.gap = true;
    }

    fn push(&mut self, text: &str, mut source: Range<usize>, exact: bool) {
        let mut text = text;
        let leading =
            self.text.is_empty() || (self.gap && self.text.ends_with(char::is_whitespace));
        if leading {
            let trimmed = text.trim_start();
            if exact {
                source.start += text.len() - trimmed.len();
            }
            text = trimmed;
        }
        if text.is_empty() {
            return;
        }
        self.gap = false;
        if exact
            && let Some(last) = self.segments.last_mut()
            && last.exact
            && last.end == source.start
        {
            last.end = source.end;
        } else {
            self.segments.push(Segment {
                at: self.text.len(),
                start: source.start,
                end: source.end,
                exact,
            });
        }
        self.text.push_str(text);
    }

    /// The prose, trimmed of trailing whitespace.
    pub(crate) fn finish(self) -> Prose {
        let prose = Prose {
            text: self.text,
            segments: self.segments,
        };
        let length = prose.text.len();
        prose.slice(0..length)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn built(parts: &[(&str, Option<usize>, Range<usize>)]) -> Prose {
        let mut builder = ProseBuilder::default();
        for (text, exact, source) in parts {
            match exact {
                Some(start) => builder.exact(text, *start),
                None if text.is_empty() => builder.gap(),
                None => builder.atomic(text, source.clone()),
            }
        }
        builder.finish()
    }

    #[test]
    fn exact_runs_map_byte_for_byte() {
        let prose = built(&[("Wait ", Some(10), 0..0), ("now", Some(15), 0..0)]);
        assert_eq!(prose.text(), "Wait now");
        assert_eq!(prose.source(0..4), Some(10..14));
        assert_eq!(prose.source(5..8), Some(15..18));
        assert_eq!(prose.source(2..2), Some(12..12));
    }

    #[test]
    fn decoded_runs_map_to_their_whole_source() {
        let prose = built(&[
            ("Wait ", Some(0), 0..0),
            ("\u{2014}", None, 5..12),
            (" continue.", Some(12), 0..0),
        ]);
        assert_eq!(prose.text(), "Wait \u{2014} continue.");
        assert_eq!(prose.source(5..8), Some(5..12));
        assert_eq!(prose.source(4..9), Some(4..13));
    }

    #[test]
    fn removed_spans_collapse_their_whitespace() {
        let prose = built(&[
            ("Run ", Some(0), 0..0),
            ("", None, 0..0),
            (" first.", Some(14), 0..0),
        ]);
        assert_eq!(prose.text(), "Run first.");
        assert_eq!(prose.source(4..9), Some(15..20));
    }

    #[test]
    fn quoted_spans_are_cut_and_the_rest_maps_back() {
        let prose = built(&[("Say \"stop\" now.", Some(100), 0..0)]);
        let quote = 4..10;
        let cut = prose.without(std::slice::from_ref(&quote));
        assert_eq!(cut.text(), "Say now.");
        assert_eq!(cut.source(4..7), Some(111..114));
    }

    #[test]
    fn restriction_keeps_what_lies_in_the_range() {
        let prose = built(&[
            ("This matters. ", Some(2), 0..0),
            ("This matters.", Some(16), 0..0),
        ]);
        let second = prose.restrict(&(16..31));
        assert_eq!(second.text(), "This matters.");
        assert_eq!(second.source(0..4), Some(16..20));
        let decoded = built(&[("a ", Some(0), 0..0), ("\u{2014}", None, 2..9)]);
        assert_eq!(decoded.restrict(&(0..5)).text(), "a");
    }

    #[test]
    fn curly_quotes_read_straight_and_map_to_their_source() {
        let prose = built(&[("Don\u{2019}t \u{201c}go\u{201d}", Some(10), 0..0)]);
        assert_eq!(prose.text(), "Don't \"go\"");
        assert_eq!(prose.source(3..4), Some(13..16));
        assert_eq!(prose.source(0..5), Some(10..17));
        assert_eq!(built(&[("\u{2019}", None, 4..11)]).text(), "'");
    }

    #[test]
    fn mapped_runs_that_change_length_map_as_a_whole() {
        let prose = built(&[("a\u{fffd}b", Some(0), 0..0)]);
        let mapped = prose.map_source(|at| if at >= 4 { at - 2 } else { at });
        assert_eq!(mapped.source(0..1), Some(0..3));
        assert!(Prose::default().source(0..0).is_none());
    }
}
