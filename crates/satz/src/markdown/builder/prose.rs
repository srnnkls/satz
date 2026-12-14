//! Prose mode: what a reader reads in paragraphs, headings and cells, and
//! the sentences of paragraphs.

use markdown_it::document::{NodeId, Text, TextSpecial};
use markdown_it::plugins::cmark::inline::autolink::Autolink;
use markdown_it::plugins::cmark::inline::backticks::CodeInline;
use markdown_it::plugins::cmark::inline::emphasis::{Em, Strong};
use markdown_it::plugins::cmark::inline::image::Image;
use markdown_it::plugins::cmark::inline::link::Link;
use markdown_it::plugins::cmark::inline::newline::{Hardbreak, Softbreak};
use markdown_it::plugins::html::html_inline::HtmlInline;

use super::super::directive::{InlineDirective, Span, source_span};
use super::{Builder, Element, cover};
use crate::prose::{quoted, sentences, trimmed, word_count};
use crate::tree::{Prose, ProseBuilder};

/// Whether `kind` is a type only prose trees hold; such nodes never change
/// another node's extent.
pub(super) fn is_prose_only(kind: &str) -> bool {
    matches!(kind, "sentence" | "emphasis" | "strong")
}

/// Sets `:prosewords` on every node with prose and on the containers that
/// sum their paragraphs, headings and cells; returns what `e` adds to its
/// container's sum.
pub(super) fn count_words(e: &mut Element) -> usize {
    if let Some(prose) = &e.prose {
        let words = word_count(prose.text());
        e.attrs.insert("prosewords".to_owned(), words.to_string());
        for child in &mut e.children {
            count_words(child);
        }
        return if matches!(e.kind, "paragraph" | "heading" | "cell") {
            words
        } else {
            0
        };
    }
    let total: usize = e.children.iter_mut().map(count_words).sum();
    if matches!(
        e.kind,
        "file" | "section" | "list" | "item" | "quote" | "table" | "row"
    ) {
        e.attrs.insert("prosewords".to_owned(), total.to_string());
    }
    total
}

/// One reading of a node's inline content.
struct Reading {
    prose: ProseBuilder,
    /// The content as the sentence splitter sees it, from the window's
    /// start: markup as spaces, a span read as one word as a run of `x`.
    masked: Vec<u8>,
    start: usize,
    /// Opening and closing delimiters of emphasis and strong spans, from
    /// the window's start.
    opens: Vec<Span>,
    closes: Vec<Span>,
    /// The source end of the last run, where text without a source lands.
    last: usize,
}

impl Reading {
    fn new((start, end): Span) -> Self {
        Self {
            prose: ProseBuilder::default(),
            masked: vec![b' '; end - start],
            start,
            opens: Vec::new(),
            closes: Vec::new(),
            last: start,
        }
    }

    fn local(&self, (a, b): Span) -> Option<(usize, usize)> {
        let a = a.checked_sub(self.start)?;
        let b = b.checked_sub(self.start)?;
        (a <= b && b <= self.masked.len()).then_some((a, b))
    }

    fn copy(&mut self, body: &str, span: Span) {
        if let Some((a, b)) = self.local(span) {
            self.masked[a..b].copy_from_slice(&body.as_bytes()[span.0..span.1]);
        }
    }

    fn word(&mut self, span: Span, upper: bool) {
        if let Some((a, b)) = self.local(span) {
            self.masked[a..b].fill(b'x');
            if upper && a < b {
                self.masked[a] = b'X';
            }
        }
    }

    fn text(&mut self, content: &str, span: Option<Span>, body: &str) {
        match span {
            Some((s, t)) if body.get(s..t) == Some(content) => self.prose.exact(content, s),
            Some((s, t)) => self.prose.atomic(content, s..t),
            None => self.prose.atomic(content, self.last..self.last),
        }
        if let Some((_, t)) = span {
            self.last = t;
        }
    }

    fn masked_text(&mut self) -> String {
        let bytes = std::mem::take(&mut self.masked);
        String::from_utf8(bytes).unwrap_or_else(|error| {
            error
                .into_bytes()
                .iter()
                .map(|&b| if b.is_ascii() { char::from(b) } else { 'x' })
                .collect()
        })
    }
}

impl Builder<'_> {
    /// Reads the prose of `e` from its inline nodes `ids`; with `split`,
    /// `e` is a paragraph, whose inline nodes move under its sentences.
    pub(super) fn read_prose(&self, e: &mut Element, ids: &[NodeId], split: bool) {
        if !self.prose {
            return;
        }
        let mut window = None;
        for &id in ids {
            if let Some(span) = source_span(self.doc, id) {
                cover(&mut window, span);
            }
        }
        let Some(window) = window else {
            e.prose = Some(Prose::default());
            return;
        };
        let mut reading = Reading::new(window);
        for &id in ids {
            self.read(&mut reading, id, true);
        }
        let masked = reading.masked_text();
        let units: Vec<std::ops::Range<usize>> = if split {
            sentences(&masked)
                .into_iter()
                .filter_map(|range| trimmed(&masked, range))
                .map(|range| {
                    let (a, b) = extend(&masked, &reading, (range.start, range.end));
                    window.0 + a..window.0 + b
                })
                .collect()
        } else {
            std::iter::once(window.0..window.1).collect()
        };
        let read = std::mem::take(&mut reading.prose).finish();
        let mut cuts: Vec<std::ops::Range<usize>> = units
            .iter()
            .filter_map(|unit| read.span_of(unit))
            .flat_map(|range| quoted(read.text(), range))
            .collect();
        cuts.sort_by_key(|cut| cut.start);
        let prose = read.without(&cuts);
        annotate(&mut e.children, &prose, &masked, window.0);
        e.prose = Some(prose.clone());
        if split {
            e.children = into_sentences(std::mem::take(&mut e.children), &units, &prose);
        }
    }

    /// Reads inline node `id` into `reading`; `masking` is unset inside a
    /// span read as one word.
    fn read(&self, reading: &mut Reading, id: NodeId, masking: bool) {
        let n = self.doc.node(id);
        let span = source_span(self.doc, id);
        if let Some(text) = n.cast::<Text>() {
            reading.text(text.as_str(), span, self.body);
            if masking && let Some(span) = span {
                reading.copy(self.body, span);
            }
            return;
        }
        if let Some(special) = n.cast::<TextSpecial>() {
            let (s, t) = span.unwrap_or((reading.last, reading.last));
            reading.prose.atomic(special.content(), s..t);
            reading.last = t;
            if masking && let Some(span) = span {
                reading.copy(self.body, span);
            }
            return;
        }
        if n.is::<Softbreak>() || n.is::<Hardbreak>() {
            let (s, t) = span.unwrap_or((reading.last, reading.last));
            reading.prose.atomic(" ", s..t);
            return;
        }
        let word = n.is::<Link>()
            || n.is::<Image>()
            || n.is::<Autolink>()
            || n.is::<CodeInline>()
            || n.is::<InlineDirective>();
        if word {
            if masking && let Some(span) = span {
                reading.word(span, self.initial_upper(id, span));
            }
            if n.is::<Link>() {
                for &child in self.doc.children(id) {
                    self.read(reading, child, false);
                }
            } else {
                reading.prose.gap();
            }
            return;
        }
        if n.is::<HtmlInline>() {
            return;
        }
        if masking
            && (n.is::<Em>() || n.is::<Strong>())
            && let Some((s, t)) = span
        {
            let mut inner = None;
            for &child in self.doc.children(id) {
                self.text_extent(child, &mut inner);
            }
            if let Some((a, b)) = inner {
                let open = reading.local((s, a.max(s)));
                let close = reading.local((b.min(t), t));
                reading.opens.extend(open);
                reading.closes.extend(close);
            }
        }
        for &child in self.doc.children(id) {
            self.read(reading, child, masking);
        }
    }

    /// Whether the first letter a reader sees in node `id` is upper case.
    fn initial_upper(&self, id: NodeId, span: Span) -> bool {
        let shown = self.shown_initial(id);
        let first = shown.or_else(|| self.text(span).chars().find(|c| c.is_alphabetic()));
        first.is_some_and(char::is_uppercase)
    }

    fn shown_initial(&self, id: NodeId) -> Option<char> {
        let n = self.doc.node(id);
        let content = n
            .cast::<Text>()
            .map(Text::as_str)
            .or_else(|| n.cast::<TextSpecial>().map(TextSpecial::content));
        if let Some(content) = content {
            return content.chars().find(|c| c.is_alphabetic());
        }
        self.doc
            .children(id)
            .iter()
            .find_map(|&child| self.shown_initial(child))
    }
}

/// Content range `(a, b)` of the masked text grown over the emphasis
/// delimiters that open right before it and close right after it.
fn extend(masked: &str, reading: &Reading, (mut a, mut b): Span) -> Span {
    let blank = |from: usize, to: usize| {
        masked
            .as_bytes()
            .get(from..to)
            .is_some_and(|gap| gap.iter().all(u8::is_ascii_whitespace))
    };
    while let Some(open) = reading
        .opens
        .iter()
        .find(|open| open.0 < a && open.1 <= a && blank(open.1, a))
    {
        a = open.0;
    }
    while let Some(close) = reading
        .closes
        .iter()
        .find(|close| close.1 > b && close.0 >= b && blank(b, close.0))
    {
        b = close.1;
    }
    (a, b)
}

/// The extent an inline element covers in the parsed text.
fn extent(e: &Element) -> Option<Span> {
    e.link.or_else(|| e.start.map(|start| (start, e.end)))
}

/// Gives emphasis, strong and link elements their prose, and emphasis and
/// strong their `:lead`.
fn annotate(children: &mut [Element], prose: &Prose, masked: &str, start: usize) {
    for child in children {
        if let Some((a, b)) = extent(child)
            && matches!(child.kind, "emphasis" | "strong" | "link")
        {
            child.prose = Some(prose.restrict(&(a..b)));
            if child.kind != "link" {
                let before = masked.as_bytes().get(..a.saturating_sub(start));
                let lead = before.is_none_or(|bytes| bytes.iter().all(u8::is_ascii_whitespace));
                child.attrs.insert("lead".to_owned(), lead.to_string());
            }
        }
        annotate(&mut child.children, prose, masked, start);
    }
}

/// The paragraph's children: a sentence per range, holding the inline
/// elements it contains whole, then the elements no sentence contains.
fn into_sentences(
    children: Vec<Element>,
    ranges: &[std::ops::Range<usize>],
    prose: &Prose,
) -> Vec<Element> {
    let mut sentences: Vec<Element> = ranges
        .iter()
        .enumerate()
        .map(|(index, range)| {
            let mut sentence = Element::new("sentence").attr("index", index.to_string());
            sentence.span((range.start, range.end));
            sentence.prose = Some(prose.restrict(range));
            sentence
        })
        .collect();
    let mut lifted = Vec::new();
    for child in children {
        let home = extent(&child).and_then(|(a, b)| {
            ranges
                .iter()
                .position(|range| range.start <= a && b <= range.end)
        });
        match home {
            Some(index) => sentences[index].children.push(child),
            None => lifted.push(child),
        }
    }
    sentences.extend(lifted);
    sentences
}
