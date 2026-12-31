//! Sentence boundaries, quoted spans, words and word measures of prose
//! text.

use std::borrow::Cow;
use std::collections::{BTreeSet, HashMap};
use std::ops::Range;

use crate::similarity::runs;

/// The sentences of `text` as sentencex's English rules split it, each
/// range running to where the next starts; without the `prose` feature the
/// whole text is one sentence.
pub(crate) fn sentences(text: &str) -> Vec<Range<usize>> {
    #[cfg(feature = "prose")]
    let ranges = sentencex::get_sentence_boundaries("en", text)
        .iter()
        .map(|boundary| boundary.start_byte..boundary.end_byte)
        .collect();
    #[cfg(not(feature = "prose"))]
    let ranges = std::iter::once(0..text.len()).collect();
    ranges
}

/// `range` of `text` without its leading and trailing whitespace, or `None`
/// when only whitespace is left.
pub(crate) fn trimmed(text: &str, range: Range<usize>) -> Option<Range<usize>> {
    let slice = text.get(range.clone())?;
    let start = range.start + (slice.len() - slice.trim_start().len());
    let end = range.start + slice.trim_end().len();
    (start < end).then_some(start..end)
}

/// The double-quoted spans of `text` within `within`, quotes included:
/// straight quotes pair in order, `“` pairs with the next `”`, and an
/// unmatched quote stays.
pub(crate) fn quoted(text: &str, within: Range<usize>) -> Vec<Range<usize>> {
    let Some(slice) = text.get(within.clone()) else {
        return Vec::new();
    };
    let mut found: Vec<Range<usize>> = Vec::new();
    let (mut straight, mut curly) = (None, None);
    for (offset, c) in slice.char_indices() {
        let at = within.start + offset;
        match c {
            '"' => match straight.take() {
                Some(open) => found.push(open..at + 1),
                None => straight = Some(at),
            },
            '\u{201c}' => {
                curly.get_or_insert(at);
            }
            '\u{201d}' => {
                if let Some(open) = curly.take() {
                    found.push(open..at + c.len_utf8());
                }
            }
            _ => {}
        }
    }
    found.sort_by_key(|span| span.start);
    let mut merged: Vec<Range<usize>> = Vec::with_capacity(found.len());
    for span in found {
        match merged.last_mut() {
            Some(last) if span.start < last.end => last.end = last.end.max(span.end),
            _ => merged.push(span),
        }
    }
    merged
}

/// The first place `word` stands in `text` as a whole word, compared
/// case-insensitively; the words of a phrase may be apart by any
/// whitespace.
pub(crate) fn find_word(text: &str, word: &str) -> Option<Range<usize>> {
    let parts: Vec<&str> = word.split_whitespace().collect();
    let first = parts.first()?.chars().next()?;
    let mut inside = false;
    text.char_indices()
        .filter(|&(_, c)| !std::mem::replace(&mut inside, is_word(c)) && same_letter(c, first))
        .find_map(|(start, _)| {
            let mut at = start;
            for (index, part) in parts.iter().enumerate() {
                if index > 0 {
                    let gap = text[at..].len() - text[at..].trim_start().len();
                    if gap == 0 {
                        return None;
                    }
                    at += gap;
                }
                at += folded_prefix(&text[at..], part)?;
            }
            (!text[at..].chars().next().is_some_and(is_word)).then_some(start..at)
        })
}

/// The runs of letters in `text` and where each starts, a new one at a
/// capital after a small letter, as in `openFile`.
pub(crate) fn letter_runs(text: &str) -> impl Iterator<Item = (usize, &str)> {
    let mut rest = text.char_indices().peekable();
    std::iter::from_fn(move || {
        let (start, first) = rest.find(|(_, c)| c.is_alphabetic())?;
        let mut last = first;
        let mut end = start + first.len_utf8();
        while let Some(&(at, c)) = rest.peek() {
            if !c.is_alphabetic() || (last.is_lowercase() && c.is_uppercase()) {
                break;
            }
            last = c;
            end = at + c.len_utf8();
            rest.next();
        }
        Some((start, &text[start..end]))
    })
}

/// A key that an English noun's singular and plural share: `word` in lower
/// case without a plural ending or a final `e`, as `cas` for `case` and
/// `cases`.
pub(crate) fn number_blind(word: &str) -> String {
    let mut word = word.to_lowercase();
    if word.len() > 4 && word.ends_with("ies") {
        word.truncate(word.len() - 3);
        word.push('y');
        return word;
    }
    if word.len() > 3 && word.ends_with('s') && !word.ends_with("ss") {
        word.pop();
    }
    if word.len() > 3 && word.ends_with('e') {
        word.pop();
    }
    word
}

/// Whether `c` is a letter, digit or `_`, as in a whole word.
fn is_word(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

fn same_letter(a: char, b: char) -> bool {
    if a.is_ascii() && b.is_ascii() {
        return a.eq_ignore_ascii_case(&b);
    }
    a.to_lowercase().eq(b.to_lowercase())
}

/// The byte length of the prefix of `text` that equals `part` compared
/// case-insensitively.
fn folded_prefix(text: &str, part: &str) -> Option<usize> {
    let mut chars = text.char_indices();
    for want in part.chars() {
        let (_, have) = chars.next()?;
        if !same_letter(have, want) {
            return None;
        }
    }
    Some(chars.next().map_or(text.len(), |(at, _)| at))
}

/// The runs of letters, digits and `_` in `text`, lowercased. A text in which
/// [`find_word`] finds a word holds every run of that word.
pub(crate) fn word_runs(text: &str) -> impl Iterator<Item = Cow<'_, str>> {
    text.split(|c| !is_word(c))
        .filter(|run| !run.is_empty())
        .map(|run| {
            if run.bytes().all(|b| b.is_ascii() && !b.is_ascii_uppercase()) {
                Cow::Borrowed(run)
            } else {
                Cow::Owned(run.chars().flat_map(char::to_lowercase).collect())
            }
        })
}

/// The number of words in `text`, as `:words` counts them.
pub(crate) fn word_count(text: &str) -> usize {
    runs(text).count()
}

/// English function words, which `:carry` leaves out unless a `stopwords`
/// table replaces them.
pub(crate) const STOPWORDS: &[&str] = &[
    "a", "about", "above", "after", "again", "against", "all", "also", "am", "an", "and", "any",
    "are", "as", "at", "be", "because", "been", "before", "being", "below", "between", "both",
    "but", "by", "can", "could", "did", "do", "does", "doing", "down", "during", "each", "even",
    "few", "for", "from", "further", "had", "has", "have", "having", "he", "her", "here", "hers",
    "him", "his", "how", "i", "if", "in", "into", "is", "it", "its", "just", "may", "me", "might",
    "more", "most", "must", "my", "no", "nor", "not", "now", "of", "off", "on", "once", "one",
    "only", "or", "other", "our", "out", "over", "own", "same", "she", "should", "so", "some",
    "such", "than", "that", "the", "their", "them", "then", "there", "these", "they", "this",
    "those", "through", "to", "too", "under", "until", "up", "us", "very", "was", "we", "were",
    "what", "when", "where", "which", "while", "who", "whom", "why", "will", "with", "would",
    "yet", "you", "your", "it's", "don't", "can't", "won't", "isn't", "doesn't",
];

/// The words of `text`, lowercased: runs of letters, digits and `_`, with
/// apostrophes inside a word kept.
pub(crate) fn tokens(text: &str) -> Vec<String> {
    let is_word = |c: char| c.is_alphanumeric() || c == '_';
    let mut found = Vec::new();
    let mut word = String::new();
    let mut chars = text.chars().peekable();
    while let Some(c) = chars.next() {
        let inner = c == '\'' && !word.is_empty() && chars.peek().is_some_and(|&n| is_word(n));
        if is_word(c) || inner {
            word.extend(c.to_lowercase());
        } else if !word.is_empty() {
            found.push(std::mem::take(&mut word));
        }
    }
    if !word.is_empty() {
        found.push(word);
    }
    found
}

/// The distinct content words of `text`: its words outside `stopwords`
/// that hold a letter, a trailing `'s` dropped.
pub(crate) fn content_words(text: &str, stopwords: &BTreeSet<String>) -> BTreeSet<String> {
    tokens(text)
        .into_iter()
        .filter(|word| !stopwords.contains(word) && word.chars().any(char::is_alphabetic))
        .map(|word| match word.strip_suffix("'s") {
            Some(stem) => stem.to_owned(),
            None => word,
        })
        .collect()
}

/// The moving-average type-token ratio of `words` over windows of `window`
/// words; `None` when there are fewer words than the window.
pub(crate) fn mattr(words: &[String], window: usize) -> Option<f64> {
    if window == 0 || words.len() < window {
        return None;
    }
    let mut counts: HashMap<&str, usize> = HashMap::new();
    for word in &words[..window] {
        *counts.entry(word).or_default() += 1;
    }
    let mut types = counts.len();
    let mut total = types;
    for (gone, new) in words.iter().zip(&words[window..]) {
        if let Some(count) = counts.get_mut(gone.as_str()) {
            *count -= 1;
            if *count == 0 {
                types -= 1;
            }
        }
        let count = counts.entry(new).or_default();
        if *count == 0 {
            types += 1;
        }
        *count += 1;
        total += types;
    }
    let windows = words.len() - window + 1;
    Some(as_float(total) / as_float(windows * window))
}

fn as_float(n: usize) -> f64 {
    f64::from(u32::try_from(n).unwrap_or(u32::MAX))
}

#[cfg(test)]
mod tests {
    use proptest::prelude::*;

    use super::*;

    #[test]
    fn quotes_pair_and_unmatched_ones_stay() {
        let text = "Say \"stop\" and “go” or \"wait";
        let spans: Vec<&str> = quoted(text, 0..text.len())
            .into_iter()
            .map(|span| &text[span])
            .collect();
        assert_eq!(spans, ["\"stop\"", "“go”"]);
    }

    #[test]
    fn words_match_whole_and_ignore_case() {
        let text = "Delve, delving and \"delve\". Rather   than not.";
        assert_eq!(find_word(text, "delve"), Some(0..5));
        assert_eq!(find_word("delving delve", "delve"), Some(8..13));
        assert_eq!(find_word(text, "rather than"), Some(28..41));
        assert_eq!(find_word("undelve", "delve"), None);
        assert_eq!(find_word("Ünïcode ÜNÏCODE", "ünïcode"), Some(0..9));
    }

    proptest! {
        #[test]
        fn a_text_holds_every_run_of_a_word_found_in_it(
            before in "[aAbB1_' .-]{0,6}",
            word in "[aAbB1_' .\\-İıßΣσςKké]{0,8}",
            after in "[aAbB1_' .-]{0,6}",
            upper in any::<bool>(),
        ) {
            let same = |c: char| {
                let mut upper = c.to_uppercase();
                upper.next().filter(|u| upper.len() == 0 && u.to_lowercase().eq(c.to_lowercase()))
            };
            let written: String = word
                .chars()
                .map(|c| same(c).filter(|_| upper).unwrap_or(c))
                .collect();
            let text = format!("{before}{written}{after}");
            if find_word(&text, &word).is_some() {
                let runs: Vec<_> = word_runs(&text).collect();
                for run in word_runs(&word) {
                    prop_assert!(runs.contains(&run), "{text:?} lacks {run:?} of {word:?}");
                }
            }
        }
    }

    #[test]
    fn tokens_keep_inner_apostrophes() {
        assert_eq!(
            tokens("Don't stop the users' cache_key, 'Kube'."),
            ["don't", "stop", "the", "users", "cache_key", "kube"]
        );
    }

    #[test]
    fn content_words_drop_stopwords_and_possessives() {
        let stopwords = STOPWORDS.iter().map(|&w| w.to_owned()).collect();
        let found = content_words("The cache's keys expire in 2 hours.", &stopwords);
        let found: Vec<&str> = found.iter().map(String::as_str).collect();
        assert_eq!(found, ["cache", "expire", "hours", "keys"]);
    }

    #[test]
    fn mattr_averages_the_type_token_ratio_of_every_window() {
        let words: Vec<String> = "a b a c".split(' ').map(str::to_owned).collect();
        assert_eq!(mattr(&words, 2), Some(1.0));
        let three = mattr(&words, 3).unwrap_or_default();
        assert!((three - 5.0 / 6.0).abs() < 1e-12, "{three}");
        assert_eq!(mattr(&words, 4), Some(0.75));
        assert_eq!(mattr(&words, 5), None);
    }

    #[test]
    fn nested_quotes_merge() {
        let text = "“a \"b\" c” d";
        let merged = quoted(text, 0..text.len());
        assert_eq!(merged.len(), 1);
        assert_eq!(merged[0], 0..13);
    }

    #[cfg(feature = "prose")]
    #[test]
    fn sentences_split_after_abbreviations_only_where_a_sentence_ends() {
        let text = "Dr. Smith measured 0.134 vs. 0.993 in 2026. That is 7x.";
        let found: Vec<&str> = sentences(text)
            .into_iter()
            .filter_map(|range| trimmed(text, range))
            .map(|range| &text[range])
            .collect();
        assert_eq!(
            found,
            ["Dr. Smith measured 0.134 vs. 0.993 in 2026.", "That is 7x."]
        );
    }
}
