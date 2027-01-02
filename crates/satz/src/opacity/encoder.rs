//! A transformer encoder that gives every token of a text a score, run from
//! an ONNX file.

use std::error::Error;
use std::fmt;
use std::ops::Range;
use std::path::{Path, PathBuf};

use rten::{Model, NodeId};
use rten_tensor::NdTensor;
use rten_tensor::prelude::*;
use tokenizers::Tokenizer;

use super::{Confidence, Mark, Opacity, OpacityError};

/// The tokens of a window, those that open and close it included.
const WINDOW: usize = 512;

/// The tokens that open and close a window.
const MARGINS: [&str; 2] = ["[CLS]", "[SEP]"];

/// A model read from a local directory: `model.onnx`, which turns
/// `input_ids` and `attention_mask` into `scores`, and its
/// `tokenizer.json`.
///
/// A score above 0 marks a token, and the logistic function turns it into a
/// [`Confidence`].
pub struct Encoder {
    name: String,
    model: Model,
    ports: Ports,
    tokenizer: Tokenizer,
    margins: [i32; 2],
}

/// The model's inputs and its output.
struct Ports {
    ids: NodeId,
    mask: NodeId,
    scores: NodeId,
}

/// A model directory that failed to load.
#[derive(Debug, thiserror::Error)]
#[error("opacity model {} failed to load", model.display())]
pub struct LoadError {
    model: PathBuf,
    #[source]
    source: Box<dyn Error + Send + Sync>,
}

impl LoadError {
    /// The model directory.
    #[must_use]
    pub fn model(&self) -> &Path {
        &self.model
    }
}

/// A model whose output does not fit its input.
#[derive(Debug, thiserror::Error)]
enum ShapeError {
    #[error("the tokenizer has no token {0}")]
    NoToken(&'static str),
    #[error("token {0} is out of the model's range")]
    TokenRange(u32),
    #[error("the model returned {got} scores for {want} tokens")]
    Scores { got: usize, want: usize },
}

type Cause = Box<dyn Error + Send + Sync>;

impl Encoder {
    /// Loads the model in `dir`, named by the directory in errors.
    ///
    /// # Errors
    /// Returns [`LoadError`] when the directory holds no readable model.
    pub fn load(dir: impl AsRef<Path>) -> Result<Self, LoadError> {
        let dir = dir.as_ref();
        Self::read(dir).map_err(|source| LoadError {
            model: dir.to_owned(),
            source,
        })
    }

    fn read(dir: &Path) -> Result<Self, Cause> {
        let model = Model::load_file(dir.join("model.onnx"))?;
        let tokenizer = Tokenizer::from_file(dir.join("tokenizer.json"))?;
        let ports = Ports {
            ids: model.node_id("input_ids")?,
            mask: model.node_id("attention_mask")?,
            scores: model.node_id("scores")?,
        };
        let margin = |token: &'static str| -> Result<i32, Cause> {
            let id = tokenizer
                .token_to_id(token)
                .ok_or(ShapeError::NoToken(token))?;
            Ok(signed(id)?)
        };
        let margins = [margin(MARGINS[0])?, margin(MARGINS[1])?];
        Ok(Self {
            name: dir.display().to_string(),
            model,
            ports,
            tokenizer,
            margins,
        })
    }

    /// The score of every token of `text` and the bytes it covers.
    fn tokens(&self, text: &str) -> Result<Vec<Scored>, Cause> {
        let encoding = self.tokenizer.encode(text, false)?;
        let ids = encoding
            .get_ids()
            .iter()
            .map(|&id| signed(id))
            .collect::<Result<Vec<i32>, _>>()?;
        let mut scores = Vec::with_capacity(ids.len());
        for window in ids.chunks(WINDOW - MARGINS.len()) {
            scores.extend(self.window(window)?);
        }
        Ok(encoding
            .get_offsets()
            .iter()
            .zip(scores)
            .map(|(&(start, end), score)| Scored {
                at: start..end,
                score,
            })
            .collect())
    }

    /// The scores of one window's tokens.
    fn window(&self, ids: &[i32]) -> Result<Vec<f32>, Cause> {
        let [open, close] = self.margins;
        let padded: Vec<i32> = [&[open], ids, &[close]].concat();
        let shape = [1, padded.len()];
        let mask = NdTensor::full(shape, 1_i32);
        let ids = NdTensor::from_data(shape, padded);
        let [scores] = self.model.run_n(
            vec![
                (self.ports.ids, ids.view().into()),
                (self.ports.mask, mask.view().into()),
            ],
            [self.ports.scores],
            None,
        )?;
        let scores: NdTensor<f32, 2> = scores.try_into()?;
        let want = shape[1];
        if scores.len() != want {
            let got = scores.len();
            return Err(ShapeError::Scores { got, want }.into());
        }
        Ok(scores.iter().skip(1).take(want - 2).copied().collect())
    }
}

/// A token of a text and its score.
struct Scored {
    at: Range<usize>,
    score: f32,
}

fn signed(id: u32) -> Result<i32, ShapeError> {
    i32::try_from(id).map_err(|_| ShapeError::TokenRange(id))
}

impl Opacity for Encoder {
    fn model(&self) -> &str {
        &self.name
    }

    fn marks(&self, text: &str) -> Result<Vec<Mark>, OpacityError> {
        let tokens = self
            .tokens(text)
            .map_err(|source| OpacityError::new(&self.name, source))?;
        Ok(phrases(text, &tokens))
    }
}

impl fmt::Debug for Encoder {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("Encoder")
            .field("name", &self.name)
            .finish_non_exhaustive()
    }
}

/// A word of a text with the mean score of its tokens.
struct Word {
    at: Range<usize>,
    score: f32,
}

impl Word {
    fn marked(&self, text: &str) -> bool {
        self.score > 0.0 && !is_function_word(&text[self.at.clone()])
    }
}

/// The marked phrases of `text`: runs of marked words on one line, with at
/// most one other word between two of them.
fn phrases(text: &str, tokens: &[Scored]) -> Vec<Mark> {
    let words = words(text, tokens);
    let mut found: Vec<(Range<usize>, usize, f32)> = Vec::new();
    for (index, word) in words.iter().enumerate() {
        if !word.marked(text) {
            continue;
        }
        match found.last_mut() {
            Some((at, last, score))
                if index - *last <= 2 && joins(&text[at.end..word.at.start]) =>
            {
                at.end = word.at.end;
                *last = index;
                *score = score.max(word.score);
            }
            _ => found.push((word.at.clone(), index, word.score)),
        }
    }
    found
        .into_iter()
        .filter_map(|(span, _, score)| {
            let phrase = text[span.clone()].trim_end_matches(|c: char| !c.is_alphanumeric());
            Some(Mark {
                span: span.start..span.start + phrase.len(),
                confidence: Confidence::new(logistic(score))?,
            })
        })
        .collect()
}

fn logistic(score: f32) -> f64 {
    1.0 / (1.0 + (-f64::from(score)).exp())
}

/// Whether the text between two marked words leaves them one phrase.
fn joins(between: &str) -> bool {
    between
        .chars()
        .all(|c| c.is_alphanumeric() || matches!(c, ' ' | '_' | '`' | '*' | '\'' | '-'))
}

fn words(text: &str, tokens: &[Scored]) -> Vec<Word> {
    let mut tokens = tokens.iter().peekable();
    let mut words = Vec::new();
    for at in word_spans(text) {
        while tokens.next_if(|token| token.at.end <= at.start).is_some() {}
        let (mut sum, mut count) = (0.0, 0.0);
        let mut ahead = tokens.clone();
        while let Some(token) = ahead.next_if(|token| token.at.start < at.end) {
            sum += token.score;
            count += 1.0;
        }
        if count > 0.0 {
            words.push(Word {
                at,
                score: sum / count,
            });
        }
    }
    words
}

/// The words of `text`, each from a letter or digit up to where neither
/// these nor the signs inside names and paths go on.
fn word_spans(text: &str) -> Vec<Range<usize>> {
    let mut spans: Vec<Range<usize>> = Vec::new();
    for (start, c) in text.char_indices() {
        let end = start + c.len_utf8();
        match spans.last_mut() {
            Some(last)
                if last.end == start
                    && (c.is_alphanumeric()
                        || matches!(c, '_' | '\'' | '\u{2019}' | '.' | '/' | '+' | '-')) =>
            {
                last.end = end;
            }
            _ if c.is_ascii_alphanumeric() => spans.push(start..end),
            _ => {}
        }
    }
    spans
}

/// Whether `word` only ties others together, so that no reader asks what it
/// means.
fn is_function_word(word: &str) -> bool {
    FUNCTION_WORDS
        .binary_search(&word.to_ascii_lowercase().as_str())
        .is_ok()
}

/// English function words, sorted.
const FUNCTION_WORDS: [&str; 76] = [
    "a", "am", "an", "and", "are", "as", "at", "be", "been", "being", "but", "by", "can", "could",
    "did", "do", "does", "done", "for", "from", "had", "has", "have", "he", "her", "here", "his",
    "how", "i", "if", "in", "is", "it", "it's", "its", "may", "me", "might", "must", "my", "no",
    "not", "of", "on", "or", "our", "she", "should", "so", "than", "that", "the", "their", "them",
    "then", "there", "these", "they", "this", "those", "to", "us", "was", "we", "were", "what",
    "when", "where", "which", "who", "why", "will", "with", "would", "you", "your",
];

#[cfg(test)]
mod tests {
    use super::*;

    /// A token per word of `text`, scored by `score`.
    fn scored(text: &str, score: impl Fn(&str) -> f32) -> Vec<Scored> {
        word_spans(text)
            .into_iter()
            .map(|at| Scored {
                score: score(&text[at.clone()]),
                at,
            })
            .collect()
    }

    fn marked(text: &str, words: &[&str]) -> Vec<String> {
        let tokens = scored(text, |word| if words.contains(&word) { 2.0 } else { -2.0 });
        phrases(text, &tokens)
            .into_iter()
            .map(|mark| text[mark.span].to_owned())
            .collect()
    }

    #[test]
    fn function_words_are_sorted() {
        assert!(FUNCTION_WORDS.is_sorted());
    }

    #[test]
    fn words_keep_hyphens_and_paths_together() {
        let text = "Run `a/b.md` in day-2 mode, café";
        let words: Vec<&str> = word_spans(text).into_iter().map(|at| &text[at]).collect();
        assert_eq!(words, ["Run", "a/b.md", "in", "day-2", "mode", "café"]);
    }

    #[test]
    fn neighbouring_marked_words_are_one_phrase() {
        assert_eq!(
            marked(
                "A calm reading surface for all",
                &["calm", "reading", "surface"]
            ),
            ["calm reading surface"]
        );
    }

    #[test]
    fn one_word_between_two_marked_ones_joins_the_phrase() {
        let text = "The shape of the seam binds, and the gate holds";
        assert_eq!(marked(text, &["shape", "seam"]), ["shape", "seam"]);
        assert_eq!(
            marked(text, &["seam", "binds", "gate"]),
            ["seam binds", "gate"]
        );
    }

    #[test]
    fn a_phrase_ends_at_a_comma_and_at_a_line_break() {
        assert_eq!(
            marked("seam, scan\nrail", &["seam", "scan", "rail"]),
            ["seam", "scan", "rail"]
        );
    }

    #[test]
    fn a_phrase_leaves_out_the_full_stop_after_it() {
        assert_eq!(marked("It is the seam.", &["seam."]), ["seam"]);
    }

    #[test]
    fn function_words_are_never_marked() {
        assert_eq!(marked("The seam", &["The", "seam"]), ["seam"]);
    }

    #[test]
    fn a_word_takes_the_mean_of_its_tokens() {
        let tokens = [
            Scored {
                at: 0..2,
                score: 3.0,
            },
            Scored {
                at: 2..4,
                score: -1.0,
            },
        ];
        let words = words("seam", &tokens);
        assert_eq!(words.len(), 1);
        assert!((words[0].score - 1.0).abs() < f32::EPSILON);
    }
}
