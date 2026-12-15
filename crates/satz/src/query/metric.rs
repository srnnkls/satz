//! Defined keys: a name bound to a measure and its arguments,
//! `(define :variety (mattr :prose 50))`, read like any key.

use super::lex::Kind;
use super::pattern::Operand;
use super::read::{Reader, suggest, unexpected};
use super::{ParamKind, ReadError, TEXT_KEYS};

/// A measure with its arguments, which a defined key reads.
#[derive(Debug, Clone, PartialEq)]
pub(crate) enum Metric {
    /// The moving-average type-token ratio of the prose words over windows
    /// of the operand's words.
    Mattr(Operand),
    /// The share of a sentence's content words that the sentence before it
    /// holds, outside the stopwords of the named table.
    Carry(String),
}

impl Metric {
    const NAMES: [&str; 2] = ["mattr", "carry"];

    /// The key a node type takes for the measure to apply to it.
    pub(super) fn base(&self) -> &'static str {
        match self {
            Self::Mattr(_) => "prosewords",
            Self::Carry(_) => "carry",
        }
    }

    /// The `$param` the measure reads, if any.
    pub(super) fn param(&self) -> Option<&str> {
        match self {
            Self::Mattr(Operand::Param(name)) => Some(name),
            _ => None,
        }
    }

    /// The data table the measure reads, if any.
    pub(super) fn table(&self) -> Option<&str> {
        match self {
            Self::Carry(table) => Some(table),
            Self::Mattr(_) => None,
        }
    }
}

impl Reader<'_> {
    /// Notes that the query reads the defined key `name`, and the `$param`
    /// its measure reads.
    pub(super) fn read_key(&mut self, name: &str) {
        let Some(measure) = self.keys.get(name).cloned() else {
            return;
        };
        if let Some(param) = measure.param() {
            self.params.insert(param.to_owned(), ParamKind::Number);
        }
        self.read_keys.insert(name.to_owned(), measure);
    }

    /// Reads `:name (measure …))` of a key define, after `(define`, and
    /// makes the key readable by what follows.
    pub(super) fn define_key(&mut self) -> Result<(String, Metric), ReadError> {
        let name = self.next();
        let taken = TEXT_KEYS.contains(&name.text.as_str())
            || self
                .schema
                .types
                .values()
                .any(|keys| keys.contains(&name.text));
        if taken {
            return Err(ReadError::syntax(
                name.pos,
                format!(
                    ":{} is a key of the schema, so a define cannot name it",
                    name.text
                ),
            )
            .with_hint("pick a key name no node type takes"));
        }
        if self.keys.contains_key(&name.text) {
            return Err(
                ReadError::syntax(name.pos, format!(":{} is defined already", name.text))
                    .with_hint("define each key once"),
            );
        }
        let form = self.next();
        if form.kind != Kind::Open {
            return Err(unexpected(
                &form,
                "a measure, as in (define :variety (mattr :prose 50))",
            ));
        }
        let function = self.next();
        let measure = match function.text.as_str() {
            "mattr" if function.kind == Kind::Symbol => self.mattr()?,
            "carry" if function.kind == Kind::Symbol => self.carry()?,
            _ => {
                return Err(ReadError::syntax(
                    function.pos,
                    format!("unknown measure {:?}", function.text),
                )
                .with_hint(suggest(&function.text, &Metric::NAMES)));
            }
        };
        for closing in [function.text.as_str(), "define"] {
            let close = self.next();
            if close.kind != Kind::Close {
                return Err(unexpected(&close, &format!(") closing ({closing}")));
            }
        }
        self.keys.insert(name.text.clone(), measure.clone());
        Ok((name.text, measure))
    }

    /// Reads `:prose window` of `(mattr …`.
    fn mattr(&mut self) -> Result<Metric, ReadError> {
        let source = self.next();
        if source.kind != Kind::Key || source.text != "prose" {
            return Err(unexpected(&source, ":prose, as in (mattr :prose 50)"));
        }
        let window = self.next();
        let operand = match window.kind {
            Kind::Param => Operand::Param(window.text),
            Kind::Int => match window.text.parse::<u32>() {
                Ok(n) if n > 0 => Operand::Number(f64::from(n)),
                _ => {
                    return Err(unexpected(
                        &window,
                        "a window of words, a positive whole number or $param, as in (mattr :prose 50)",
                    ));
                }
            },
            _ => {
                return Err(unexpected(
                    &window,
                    "a window of words, a positive whole number or $param, as in (mattr :prose 50)",
                ));
            }
        };
        Ok(Metric::Mattr(operand))
    }

    /// Reads `"table"` of `(carry …`.
    fn carry(&mut self) -> Result<Metric, ReadError> {
        let table = self.next();
        if !matches!(table.kind, Kind::String | Kind::Symbol) {
            return Err(unexpected(
                &table,
                "the data table of stopwords, as in (carry \"stopwords\")",
            ));
        }
        Ok(Metric::Carry(table.text))
    }
}
