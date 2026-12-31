//! Phrases of data tables: `(phrase "table")` holds any entry of a table as
//! whole words. In an entry, `{slot}` holds any entry of the table `slot`,
//! `...` up to three words, `*` the rest of a word, as in `*s`, and a leading
//! `^` ties it to the text's start.

use std::collections::{BTreeMap, BTreeSet};

use regex::Regex;

use super::{RunError, Table};

/// The expression of each phrase table a query reads.
pub(super) type Phrases = BTreeMap<String, Regex>;

/// Compiles the tables `names`, which `lookup` finds, into one expression
/// each.
pub(super) fn compile<'a>(
    names: &BTreeSet<String>,
    lookup: &impl Fn(&str) -> Option<&'a Table>,
) -> Result<Phrases, RunError> {
    names
        .iter()
        .map(|name| {
            let any = alternatives(name, lookup, &mut Vec::new(), WHOLE)?;
            let regex = Regex::new(&format!("(?i){any}")).map_err(|_| RunError::PhraseTable {
                table: name.clone(),
                problem: "holds more phrases than one expression takes".to_owned(),
            })?;
            Ok((name.clone(), regex))
        })
        .collect()
}

/// Whether an entry has to start and to end on a whole word.
type Ends = (bool, bool);

const WHOLE: Ends = (true, true);

/// An expression for any entry of `table`, the longest first. `open` holds
/// the tables whose slots led here.
fn alternatives<'a>(
    table: &str,
    lookup: &impl Fn(&str) -> Option<&'a Table>,
    open: &mut Vec<String>,
    ends: Ends,
) -> Result<String, RunError> {
    let failed = |problem: String| RunError::PhraseTable {
        table: table.to_owned(),
        problem,
    };
    let mut entries: Vec<&str> = match lookup(table) {
        None => return Err(RunError::MissingTable(table.to_owned())),
        Some(Table::List(entries)) => entries.iter().map(String::as_str).collect(),
        Some(Table::Map(rows)) => rows.iter().map(|(key, _)| key.as_str()).collect(),
    };
    if open.iter().any(|name| name == table) {
        return Err(failed("fills a slot of its own".to_owned()));
    }
    entries.retain(|entry| !entry.trim().is_empty());
    if entries.is_empty() {
        return Ok("[^\\s\\S]".to_owned());
    }
    entries.sort_by_key(|entry| std::cmp::Reverse(entry.len()));
    open.push(table.to_owned());
    let entries = entries
        .into_iter()
        .map(|entry| self::entry(entry, lookup, open, ends, &failed))
        .collect::<Result<Vec<_>, _>>()?;
    open.pop();
    Ok(format!("(?:{})", entries.join("|")))
}

/// Up to three words that end on no punctuation, each with the whitespace
/// after it, for `...`.
const GAP: &str = r"(?:\S*\w\s+){0,3}?";

/// An expression for one entry: its words with any whitespace between them
/// and, where `ends` asks for one, a boundary at an end that is a letter, digit
/// or `_`. A slot joined to letters, as in `{person}s`, has none there.
fn entry<'a>(
    entry: &str,
    lookup: &impl Fn(&str) -> Option<&'a Table>,
    open: &mut Vec<String>,
    ends: Ends,
    failed: &impl Fn(String) -> RunError,
) -> Result<String, RunError> {
    let trimmed = entry.trim();
    let (start, phrase) = match trimmed.strip_prefix('^') {
        Some(phrase) => ("^", phrase),
        None => ("", trimmed),
    };
    let mut pattern = String::new();
    let mut words = phrase.split_whitespace().peekable();
    while let Some(word) = words.next() {
        if word == "..." {
            pattern.push_str(GAP);
            continue;
        }
        let first = pattern.is_empty();
        let last = words.peek().is_none();
        let mut rest = word;
        while let Some((text, after)) = rest.split_once('{') {
            let (slot, after) = after
                .split_once('}')
                .ok_or_else(|| failed(format!("has an unclosed {{ in {entry:?}")))?;
            let starts = text.is_empty() && rest.len() == word.len();
            let ends = (
                starts && (!first || ends.0),
                after.is_empty() && (!last || ends.1),
            );
            pattern.push_str(&literal(text));
            pattern.push_str(&alternatives(slot, lookup, open, ends)?);
            rest = after;
        }
        pattern.push_str(&literal(rest));
        if !last {
            pattern.push_str(r"\s+");
        }
    }
    let whole = |asked: bool, c: Option<char>| match c {
        Some(c) if asked && (c.is_alphanumeric() || matches!(c, '_' | '*')) => r"\b",
        _ => "",
    };
    Ok(format!(
        "{start}{}{pattern}{}",
        whole(ends.0, phrase.chars().next()),
        whole(ends.1, phrase.chars().next_back()),
    ))
}

/// `text` matched as written, with either form of an apostrophe and any
/// letters, at least one, for a `*`.
fn literal(text: &str) -> String {
    regex::escape(&text.replace('’', "'"))
        .replace('\'', "['’]")
        .replace(r"\*", r"\w+")
}
