//! `(group …)`: keys and aggregates over a query's matches.

use std::collections::{BTreeMap, BTreeSet};

use super::check::Mention;
use super::lex::{Kind, Place, Token};
use super::pattern::{Check, Comparison, Expr, Negation, Pattern};
use super::read::{Reader, suggest, unexpected};
use super::{Query, ReadError, ReadErrorKind};
use crate::template::{Sigil, placeholders};

#[derive(Debug, Clone)]
pub(super) struct Group {
    pub(super) keys: Vec<GroupKey>,
    pub(super) aggregates: Vec<Aggregate>,
}

#[derive(Debug, Clone)]
pub(super) struct GroupKey {
    pub(super) input: Input,
    pub(super) pos: usize,
}

/// What a group key or an aggregate reads.
#[derive(Debug, Clone)]
pub(super) enum Input {
    Var(String),
    /// A capture, and whether it captures a value rather than nodes.
    Capture(String, bool),
    /// A pattern matched below the node of the group's key capture.
    Pattern(Box<Pattern>),
    /// An expression over the group's keys and earlier outputs, as `let`
    /// reads it.
    Expr(Expr),
}

impl Input {
    pub(super) fn var(&self) -> Option<&str> {
        match self {
            Self::Var(var) => Some(var),
            _ => None,
        }
    }

    pub(super) fn capture(&self) -> Option<&str> {
        match self {
            Self::Capture(name, _) => Some(name),
            _ => None,
        }
    }

    /// The name a binding holds the input's values under: `?var` as
    /// `var`, a value capture `@c` as `@c`.
    pub(super) fn bound(&self) -> Option<String> {
        match self {
            Self::Var(var) => Some(var.clone()),
            Self::Capture(name, _) => Some(format!("@{name}")),
            Self::Pattern(_) | Self::Expr(_) => None,
        }
    }

    fn label(&self) -> String {
        match self {
            Self::Var(var) => format!("?{var}"),
            Self::Capture(name, _) => format!("@{name}"),
            Self::Pattern(_) => "a pattern".to_owned(),
            Self::Expr(_) => "an expression".to_owned(),
        }
    }
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub(super) enum Op {
    Count,
    Sum,
    Min,
    Max,
    /// Distinct nodes per 1,000 prose words of the group's nodes.
    Rate,
    /// Population standard deviation over mean of a key.
    Cv,
    /// The middle value, or the mean of the middle two, of a key or of every
    /// match's value.
    Median,
    /// An expression's value.
    Let,
    /// The input's items, each through `template`, between `separator`s;
    /// `place` is where the template's text sits in the source.
    Join {
        template: Option<String>,
        separator: Option<String>,
        place: Place,
    },
}

impl Op {
    const NAMES: [&str; 9] = [
        "count", "sum", "min", "max", "rate", "cv", "median", "let", "join",
    ];

    fn from_name(name: &str) -> Option<Self> {
        match name {
            "count" => Some(Self::Count),
            "sum" => Some(Self::Sum),
            "min" => Some(Self::Min),
            "max" => Some(Self::Max),
            "rate" => Some(Self::Rate),
            "cv" => Some(Self::Cv),
            "median" => Some(Self::Median),
            "let" => Some(Self::Let),
            "join" => Some(Self::Join {
                template: None,
                separator: None,
                place: Place::default(),
            }),
            _ => None,
        }
    }

    pub(super) fn name(&self) -> &'static str {
        match self {
            Self::Count => "count",
            Self::Sum => "sum",
            Self::Min => "min",
            Self::Max => "max",
            Self::Rate => "rate",
            Self::Cv => "cv",
            Self::Median => "median",
            Self::Let => "let",
            Self::Join { .. } => "join",
        }
    }

    /// The node keys the aggregate reads from a capture, beside defined
    /// keys.
    fn keys(&self) -> &'static [&'static str] {
        match self {
            Self::Count | Self::Rate | Self::Let | Self::Join { .. } => &[],
            Self::Sum | Self::Cv | Self::Median => {
                &["words", "lines", "chars", "prosewords", "carry", "value"]
            }
            Self::Min | Self::Max => &[
                "words",
                "lines",
                "chars",
                "prosewords",
                "carry",
                "value",
                "level",
            ],
        }
    }
}

#[derive(Debug, Clone)]
pub(super) struct Aggregate {
    pub(super) op: Op,
    pub(super) key: Option<String>,
    pub(super) input: Input,
    /// The group key capture whose prose words a rate divides by, and its
    /// offset.
    pub(super) per: Option<(String, usize)>,
    pub(super) out: Option<String>,
    pub(super) filter: Option<(Comparison, Expr)>,
    pub(super) pos: usize,
}

impl Reader<'_> {
    pub(super) fn group(&mut self, open: &Token) -> Result<Group, ReadError> {
        let mut group = Group {
            keys: Vec::new(),
            aggregates: Vec::new(),
        };
        loop {
            let token = self.next();
            match token.kind {
                Kind::Close => return Ok(group),
                Kind::Eof => {
                    return Err(ReadError::syntax(open.pos, "unclosed (group")
                        .with_hint("add the matching )"));
                }
                Kind::Var | Kind::Capture => {
                    if !group.aggregates.is_empty() {
                        return Err(ReadError::syntax(
                            token.pos,
                            "group keys precede the aggregates",
                        )
                        .with_hint("e.g. (group ?l (count @c @n))"));
                    }
                    let input = if token.kind == Kind::Var {
                        Input::Var(token.text)
                    } else {
                        Input::Capture(token.text, false)
                    };
                    group.keys.push(GroupKey {
                        input,
                        pos: token.pos,
                    });
                }
                Kind::Open => group.aggregates.push(self.aggregate()?),
                _ => {
                    return Err(unexpected(
                        &token,
                        "a ?variable, a @capture, an aggregate such as (count @c @n) or )",
                    ));
                }
            }
        }
    }

    fn aggregate(&mut self) -> Result<Aggregate, ReadError> {
        let op_token = self.next();
        let mut op = Op::from_name(&op_token.text)
            .filter(|_| op_token.kind == Kind::Symbol)
            .ok_or_else(|| {
                ReadError::syntax(
                    op_token.pos,
                    format!("unknown aggregate {:?}", op_token.text),
                )
                .with_hint(suggest(&op_token.text, &Op::NAMES))
            })?;
        if op == Op::Let {
            return self.binding(op_token.pos);
        }
        let key = self.aggregate_key(&op)?;
        let input = self.aggregate_input(&op, key.as_deref())?;
        let per = if op == Op::Rate {
            let per = self.next();
            if per.kind != Kind::Capture {
                return Err(unexpected(
                    &per,
                    "the @capture of the group key whose prose words the rate divides by, as in (rate @s @f @r)",
                ));
            }
            Some((per.text, per.pos))
        } else {
            None
        };
        if let Op::Join {
            template,
            separator,
            place,
        } = &mut op
            && self.peek().kind == Kind::String
        {
            let text = self.next();
            *place = text.place();
            self.text_params(&text.text);
            self.template(&text.text, place)?;
            *template = Some(text.text);
            if self.peek().kind == Kind::String {
                *separator = Some(self.next().text);
            }
        }
        let out = self.aggregate_out(&op)?;
        let filter = self.aggregate_filter(&op)?;
        let close = self.next();
        if close.kind != Kind::Close {
            return Err(unexpected(&close, &format!(") closing ({}", op.name())));
        }
        Ok(Aggregate {
            op,
            key,
            input,
            per,
            out,
            filter,
            pos: op_token.pos,
        })
    }

    fn aggregate_key(&mut self, op: &Op) -> Result<Option<String>, ReadError> {
        if self.peek().kind != Kind::Key {
            return Ok(None);
        }
        let token = self.next();
        let (name, keys) = (op.name(), op.keys());
        let defined = self.keys.contains_key(&token.text) && keys.contains(&"prosewords");
        if defined {
            self.read_key(&token.text);
        }
        if defined || keys.contains(&token.text.as_str()) {
            return Ok(Some(token.text));
        }
        let hint = if keys.is_empty() {
            format!("{name} takes no key; it reads nodes or values")
        } else {
            format!("({name} ...) takes :{}", keys.join(" :"))
        };
        Err(ReadError::syntax(
            token.pos,
            format!("({name} ...) has no key :{}", token.text),
        )
        .with_hint(hint))
    }

    /// Reads `@z expr filter?)` of `(let …)`.
    fn binding(&mut self, pos: usize) -> Result<Aggregate, ReadError> {
        let out = self.next();
        if out.kind != Kind::Capture {
            return Err(unexpected(
                &out,
                "the @capture the value goes to, as in (let @r (/ @n @w))",
            ));
        }
        self.value(&out)?;
        self.numbers.insert(out.text.clone());
        self.outputs = true;
        let expr = self.expr("let");
        self.outputs = false;
        let expr = expr?;
        let filter = self.aggregate_filter(&Op::Let)?;
        let close = self.next();
        if close.kind != Kind::Close {
            return Err(unexpected(&close, ") closing (let"));
        }
        Ok(Aggregate {
            op: Op::Let,
            key: None,
            input: Input::Expr(expr),
            per: None,
            out: Some(out.text),
            filter,
            pos,
        })
    }

    /// Reads a pattern an aggregate matches below the group's node; it
    /// captures nothing.
    fn aggregate_pattern(&mut self, op: &Op, key: Option<&str>) -> Result<Input, ReadError> {
        let name = op.name();
        let pos = self.peek().pos;
        if matches!(op, Op::Join { .. } | Op::Let) {
            return Err(
                ReadError::syntax(pos, format!("({name} ...) reads no pattern"))
                    .with_hint(format!("e.g. ({name} @c @n)")),
            );
        }
        if let Some(example) = op.keys().first().filter(|_| key.is_none()) {
            return Err(
                ReadError::syntax(pos, format!("({name} (pattern) ...) needs a :key"))
                    .with_hint(format!("e.g. ({name} :{example} (sentence) @n)")),
            );
        }
        let captures = self.captures.len();
        let pattern = self.uncaptured("")?;
        if let Some(capture) = self.captures.get(captures..).and_then(<[String]>::first) {
            return Err(ReadError::syntax(
                pattern.pos,
                format!(
                    "a pattern ({name} ...) reads captures nothing, yet it captures @{capture}"
                ),
            )
            .with_hint(
                "drop the capture; the aggregate counts or measures the pattern's matches",
            ));
        }
        Ok(Input::Pattern(Box::new(pattern)))
    }

    fn aggregate_input(&mut self, op: &Op, key: Option<&str>) -> Result<Input, ReadError> {
        if matches!(self.peek().kind, Kind::Open | Kind::OpenAlt) {
            return self.aggregate_pattern(op, key);
        }
        let operand = self.next();
        let name = op.name();
        match operand.kind {
            Kind::Capture => {
                let c = &operand.text;
                match op.keys().first() {
                    Some(example) if key.is_none() && !self.values.contains(c) => Err(
                        ReadError::syntax(operand.pos, format!("({name} @{c}) needs a :key"))
                            .with_hint(format!("e.g. ({name} :{example} @{c} @n)")),
                    ),
                    _ => Ok(Input::Capture(operand.text, false)),
                }
            }
            Kind::Var => {
                let v = &operand.text;
                if *op == Op::Sum {
                    return Err(ReadError::syntax(
                        operand.pos,
                        format!("(sum ...) takes a @capture, not ?{v}"),
                    )
                    .with_hint("equal values of distinct nodes would collapse; sum a key over a capture, as in (sum :words @p @n)"));
                }
                if matches!(op, Op::Rate | Op::Cv) {
                    return Err(ReadError::syntax(
                        operand.pos,
                        format!("({name} ...) reads nodes of a @capture, not ?{v}"),
                    )
                    .with_hint(match op {
                        Op::Rate => "e.g. (rate @s @f @r)",
                        _ => "e.g. (cv :prosewords @s @v)",
                    }));
                }
                if let Some(key) = key {
                    return Err(ReadError::syntax(
                        operand.pos,
                        format!("({name} :{key} ...) reads the key from a @capture, not ?{v}"),
                    )
                    .with_hint(format!("drop :{key} to compare the values of ?{v}")));
                }
                Ok(Input::Var(operand.text))
            }
            _ => Err(unexpected(
                &operand,
                &format!("a @capture or ?variable, as in ({name} @c @n)"),
            )),
        }
    }

    fn aggregate_out(&mut self, op: &Op) -> Result<Option<String>, ReadError> {
        let next = self.peek().clone();
        match next.kind {
            Kind::Capture => {
                self.next();
                self.value(&next)?;
                if !matches!(op, Op::Join { .. }) {
                    self.numbers.insert(next.text.clone());
                }
                Ok(Some(next.text))
            }
            Kind::Var => {
                let (name, t) = (op.name(), &next.text);
                Err(ReadError::syntax(
                    next.pos,
                    format!(
                        "the result of ({name} ...) is output, so it is a capture: @{t}, not ?{t}"
                    ),
                )
                .with_hint(format!("e.g. ({name} @c @{t})")))
            }
            _ => Ok(None),
        }
    }

    fn aggregate_filter(&mut self, op: &Op) -> Result<Option<(Comparison, Expr)>, ReadError> {
        if self.peek().kind != Kind::Open {
            return Ok(None);
        }
        let open = self.next();
        if matches!(op, Op::Join { .. }) {
            return Err(ReadError::syntax(open.pos, "(join ...) takes no filter")
                .with_hint("filter the group with another aggregate, as in (count @c @n (>= 1))"));
        }
        let form = self.next();
        let symbol = if form.kind == Kind::Direct {
            ">"
        } else {
            form.text.as_str()
        };
        let comparison = Comparison::from_symbol(symbol).ok_or_else(|| {
            ReadError::syntax(
                form.pos,
                format!(
                    "an aggregate filters with >, >=, < or <=, not {:?}",
                    form.text
                ),
            )
            .with_hint(format!("e.g. ({} @c @n (>= 3))", op.name()))
        })?;
        let symbol = symbol.to_owned();
        self.outputs = true;
        let limit = self.expr(&symbol);
        self.outputs = false;
        let limit = limit?;
        let close = self.next();
        if close.kind != Kind::Close {
            return Err(unexpected(&close, &format!(") closing ({symbol}")));
        }
        Ok(Some((comparison, limit)))
    }
}

impl Group {
    /// Whether an aggregate reads what only prose trees hold.
    pub(super) fn reads_prose(&self, prose_key: impl Fn(&str) -> bool) -> bool {
        self.aggregates
            .iter()
            .any(|a| a.op == Op::Rate || a.key.as_deref().is_some_and(&prose_key))
    }

    /// The patterns aggregates match below the group's node.
    pub(super) fn patterns(&self) -> impl Iterator<Item = &Pattern> {
        self.aggregates.iter().filter_map(|a| match &a.input {
            Input::Pattern(pattern) => Some(pattern.as_ref()),
            _ => None,
        })
    }

    /// Whether an aggregate adds up a value once per binding, so that equal
    /// bindings change its result.
    pub(super) fn counts_repeats(&self) -> bool {
        self.aggregates.iter().any(|a| {
            matches!(a.op, Op::Sum | Op::Cv | Op::Median)
                && matches!(a.input, Input::Var(_) | Input::Capture(_, true))
        })
    }

    /// The node capture `aggregate`'s pattern matches below: the one a rate
    /// divides by, else the group's one node key.
    pub(super) fn root<'a>(&'a self, aggregate: &'a Aggregate) -> Option<&'a str> {
        let per = aggregate.per.as_ref().map(|(per, _)| per.as_str());
        per.or_else(|| {
            self.keys.iter().find_map(|k| match &k.input {
                Input::Capture(name, false) => Some(name.as_str()),
                _ => None,
            })
        })
    }

    /// How often each variable is used by keys and aggregates.
    pub(super) fn uses(&self) -> BTreeMap<String, usize> {
        let mut uses = BTreeMap::new();
        let inputs = self
            .keys
            .iter()
            .map(|k| &k.input)
            .chain(self.aggregates.iter().map(|a| &a.input));
        for var in inputs.filter_map(Input::var) {
            *uses.entry(var.to_owned()).or_default() += 1;
        }
        let filtered = self
            .aggregates
            .iter()
            .filter_map(|a| a.filter.as_ref())
            .flat_map(|(_, limit)| limit.vars())
            .chain(self.aggregates.iter().flat_map(|a| match &a.input {
                Input::Expr(expr) => expr.vars(),
                _ => Vec::new(),
            }));
        for var in filtered {
            *uses.entry(var.to_owned()).or_default() += 1;
        }
        uses
    }

    /// Fails unless aggregate `i` reads a pattern below the group's one node
    /// key or the key a rate names, earlier outputs, and group key variables.
    fn check_reads(
        &self,
        i: usize,
        key_vars: &BTreeSet<&str>,
        node_keys: usize,
    ) -> Result<(), ReadError> {
        let aggregate = &self.aggregates[i];
        let op = aggregate.op.name();
        if let Input::Pattern(pattern) = &aggregate.input {
            if aggregate.per.is_none() && node_keys != 1 {
                return Err(ReadError::syntax(
                    aggregate.pos,
                    format!("({op} (pattern) ...) matches below the node of the group's key, and the group has {node_keys} node keys"),
                )
                .with_hint(format!("key the group on one node capture, as in (group @f ({op} (sentence) @n))")));
            }
            local(pattern)?;
        }
        let reads = aggregate
            .filter
            .iter()
            .flat_map(|(_, limit)| limit.outputs())
            .chain(match &aggregate.input {
                Input::Expr(expr) => expr.outputs(),
                _ => Vec::new(),
            });
        for output in reads {
            let earlier = self.aggregates[..i]
                .iter()
                .any(|a| a.out.as_deref() == Some(output));
            if !earlier {
                return Err(ReadError::new(
                    ReadErrorKind::Unbound,
                    aggregate.pos,
                    format!("({op} ...) reads @{output}, which no earlier aggregate outputs"),
                )
                .with_hint("read the output of an aggregate or let that comes before it"));
            }
        }
        if let Input::Expr(expr) = &aggregate.input
            && let Some(var) = expr.vars().into_iter().find(|v| !key_vars.contains(v))
        {
            return Err(ReadError::new(
                ReadErrorKind::Unbound,
                aggregate.pos,
                format!("(let ...) reads ?{var}, which is no group key"),
            )
            .with_hint(format!("key the group on ?{var}")));
        }
        Ok(())
    }

    pub(super) fn is_output(&self, name: &str) -> bool {
        self.aggregates
            .iter()
            .any(|a| a.out.as_deref() == Some(name))
    }

    /// Checks that keys and aggregates read what the patterns bind and
    /// capture, and marks the captures that hold values.
    pub(super) fn check(&mut self, query: &Query, mentions: &[Mention]) -> Result<(), ReadError> {
        let context = Context {
            query,
            mentions,
            outputs: self
                .aggregates
                .iter()
                .filter_map(|a| a.out.clone())
                .collect(),
        };
        let repeated = repeated_captures(&query.members);
        for key in &mut self.keys {
            match &mut key.input {
                Input::Pattern(_) | Input::Expr(_) => {}
                Input::Var(var) => context.bound(var, key.pos, "is a group key")?,
                Input::Capture(name, value) => {
                    *value = context.captured(name, key.pos, "so it cannot key it")?;
                    if repeated.contains(name.as_str()) {
                        return Err(ReadError::syntax(
                            key.pos,
                            format!("@{name} is captured under * or +, so it cannot key a group"),
                        )
                        .with_hint(format!("key the group on a capture that holds one node per match, or aggregate @{name}")));
                    }
                }
            }
        }
        let key_vars: BTreeSet<&str> = self.keys.iter().filter_map(|k| k.input.var()).collect();
        let key_captures: BTreeSet<&str> =
            self.keys.iter().filter_map(|k| k.input.capture()).collect();
        let node_keys = self
            .keys
            .iter()
            .filter(|k| matches!(k.input, Input::Capture(_, false)))
            .count();
        for (i, aggregate) in self.aggregates.iter().enumerate() {
            let op = aggregate.op.name();
            self.check_reads(i, &key_vars, node_keys)?;
            if let Some((per, pos)) = &aggregate.per
                && !key_captures.contains(per.as_str())
            {
                return Err(ReadError::syntax(
                    *pos,
                    format!(
                        "(rate ...) divides by the prose words of @{per}, which is no group key"
                    ),
                )
                .with_hint(format!(
                    "key the group on @{per}, as in (group @{per} (rate @s @{per} @r))"
                )));
            }
            if let Some((_, limit)) = &aggregate.filter
                && let Some(var) = limit.vars().into_iter().find(|v| !key_vars.contains(v))
            {
                return Err(ReadError::new(
                    ReadErrorKind::Unbound,
                    aggregate.pos,
                    format!("the filter of ({op} ...) reads ?{var}, which is no group key"),
                )
                .with_hint(format!(
                    "key the group on ?{var}, or filter with a number or $param"
                )));
            }
        }
        for aggregate in &mut self.aggregates {
            let op = aggregate.op.name();
            let keyed = aggregate.op == Op::Rate || aggregate.key.is_some();
            match &mut aggregate.input {
                Input::Pattern(_) | Input::Expr(_) => {}
                Input::Var(var) => context.bound(var, aggregate.pos, "is aggregated")?,
                Input::Capture(name, value) => {
                    let reads = format!("so ({op} ...) cannot read it");
                    *value = context.captured(name, aggregate.pos, &reads)?;
                    if *value && keyed {
                        return Err(ReadError::syntax(
                            aggregate.pos,
                            format!(
                                "@{name} captures a value, so ({op} ...) cannot read a key from it"
                            ),
                        )
                        .with_hint(format!(
                            "count it or take its min or max, as in (max @{name} @m)"
                        )));
                    }
                }
            }
            if let Op::Join {
                template: Some(template),
                place,
                ..
            } = &aggregate.op
            {
                context.item(&self.keys, &aggregate.input, template, place)?;
            }
        }
        Ok(())
    }
}

/// What a group's keys and aggregates are checked against.
struct Context<'a> {
    query: &'a Query,
    mentions: &'a [Mention],
    outputs: BTreeSet<String>,
}

impl Context<'_> {
    /// Fails unless a pattern binds `var`, which `role` reads.
    fn bound(&self, var: &str, pos: usize, role: &str) -> Result<(), ReadError> {
        let binds = self
            .mentions
            .iter()
            .any(|m| m.name == var && m.binds() && !m.negated);
        if binds {
            return Ok(());
        }
        Err(ReadError::new(
            ReadErrorKind::Unbound,
            pos,
            format!("?{var} {role} but no pattern binds it"),
        )
        .with_hint(format!(
            "bind it with :key ?{var} in a pattern of the query"
        )))
    }

    /// Whether the pattern capture `name` holds values; fails when no pattern
    /// captures it or an aggregate outputs it, which `reads` explains.
    fn captured(&self, name: &str, pos: usize, reads: &str) -> Result<bool, ReadError> {
        let captures = &self.query.captures;
        if !captures.iter().any(|c| c == name) {
            let candidates: Vec<&str> = captures.iter().map(String::as_str).collect();
            return Err(ReadError::new(
                ReadErrorKind::Unbound,
                pos,
                format!("@{name} is not captured by a pattern of the query"),
            )
            .with_hint(suggest(name, &candidates)));
        }
        if self.outputs.contains(name) {
            return Err(ReadError::syntax(
                pos,
                format!("@{name} is an aggregate of the group, {reads}"),
            )
            .with_hint("key the group on a ?variable, or aggregate a capture of the patterns"));
        }
        Ok(self.query.values.contains(name))
    }

    /// Fails unless the join `template` over `input`, whose text sits at
    /// `place`, reads only what each item determines, group keys and params.
    fn item(
        &self,
        keys: &[GroupKey],
        input: &Input,
        template: &str,
        place: &Place,
    ) -> Result<(), ReadError> {
        let determined = match input {
            Input::Capture(name, false) => determined(&self.query.members, name),
            _ => BTreeSet::new(),
        };
        let reads_var = |var: &str| {
            input.var() == Some(var)
                || determined.contains(var)
                || keys.iter().any(|k| k.input.var() == Some(var))
        };
        let reads_capture = |name: &str| {
            input.capture() == Some(name) || keys.iter().any(|k| k.input.capture() == Some(name))
        };
        let placeholders = placeholders(template);
        let vars = placeholders
            .iter()
            .filter(|p| p.sigil == Sigil::Var)
            .map(|p| (p.name, place.offset(p.span.start)))
            .chain(
                self.query
                    .computed
                    .iter()
                    .filter(|(_, pos)| place.contains(template, *pos))
                    .map(|(var, pos)| (var.as_str(), *pos)),
            );
        let read = |name: String, pos: usize| {
            let item = input.label();
            ReadError::new(
                ReadErrorKind::Unbound,
                pos,
                format!("the join template reads {name}, which its item {item} does not determine"),
            )
            .with_hint(
                "read the item, a variable its pattern binds by a key, a group key or a $param",
            )
        };
        for (var, pos) in vars {
            if !reads_var(var) {
                return Err(read(format!("?{var}"), pos));
            }
        }
        for p in &placeholders {
            if p.sigil == Sigil::Capture && !reads_capture(p.name) {
                return Err(read(format!("@{}", p.name), place.offset(p.span.start)));
            }
        }
        Ok(())
    }
}

/// Fails unless the pattern an aggregate reads binds every variable it
/// compares, since nothing outside it binds them. An alternative compares
/// what it binds itself or what the pattern around the alternatives binds.
fn local(pattern: &Pattern) -> Result<(), ReadError> {
    fn walk<'p>(
        pattern: &'p Pattern,
        around: &BTreeSet<&'p str>,
    ) -> Result<BTreeSet<&'p str>, (&'p str, usize)> {
        let (mut bound, mut compared, mut alts) = (around.clone(), Vec::new(), Vec::new());
        let mut open = vec![pattern];
        while let Some(pattern) = open.pop() {
            for attr in &pattern.attrs {
                bound.extend(attr.bindings());
                if !matches!(attr.check, Check::Bind(_)) {
                    compared.extend(attr.vars().into_iter().map(|v| (v, attr.pos)));
                }
            }
            alts.extend(&pattern.alts);
            open.extend(children(pattern).skip(pattern.alts.len()));
            open.extend(pattern.nots.iter().map(Negation::target));
        }
        let mut all = bound.clone();
        for alt in alts {
            all.extend(walk(alt, &bound)?);
        }
        match compared.into_iter().find(|(var, _)| !all.contains(var)) {
            Some(unbound) => Err(unbound),
            None => Ok(all),
        }
    }
    match walk(pattern, &BTreeSet::new()).err() {
        Some((var, pos)) => Err(ReadError::new(
            ReadErrorKind::Unbound,
            pos,
            format!("?{var} is compared in an aggregate's pattern, which does not bind it"),
        )
        .with_hint("an aggregate's pattern binds its own variables; bind it in the pattern")),
        None => Ok(()),
    }
}

/// The variables every pattern capturing `name` binds by the same key, in
/// every alternative.
fn determined(members: &[Pattern], name: &str) -> BTreeSet<String> {
    fn find<'p>(pattern: &'p Pattern, name: &str, found: &mut Vec<&'p Pattern>) {
        if pattern.capture.as_deref() == Some(name) {
            found.push(pattern);
        }
        for child in children(pattern) {
            find(child, name, found);
        }
    }
    fn binds(pattern: &Pattern) -> BTreeSet<(&str, &str)> {
        let mut pairs: BTreeSet<(&str, &str)> = pattern
            .attrs
            .iter()
            .filter_map(|a| match &a.check {
                Check::Bind(var) => Some((a.key.as_str(), var.as_str())),
                _ => None,
            })
            .collect();
        pairs.extend(shared(pattern.alts.iter().map(binds)));
        pairs
    }
    fn shared<'p>(
        mut sets: impl Iterator<Item = BTreeSet<(&'p str, &'p str)>>,
    ) -> BTreeSet<(&'p str, &'p str)> {
        let first = sets.next().unwrap_or_default();
        sets.fold(first, |all, set| all.intersection(&set).copied().collect())
    }
    let mut found = Vec::new();
    for pattern in members {
        find(pattern, name, &mut found);
    }
    shared(found.into_iter().map(binds))
        .into_iter()
        .map(|(_, var)| var.to_owned())
        .collect()
}

/// The captures under `*` or `+`, which hold several nodes per match.
pub(super) fn repeated_captures(members: &[Pattern]) -> BTreeSet<String> {
    fn walk(pattern: &Pattern, under: bool, repeated: &mut BTreeSet<String>) {
        let under = under || pattern.repeats();
        if under {
            repeated.extend(pattern.capture.iter().cloned());
            for attr in &pattern.attrs {
                repeated.extend(attr.capture.iter().map(|(name, _)| name.clone()));
                repeated.extend(attr.score().map(str::to_owned));
            }
        }
        for child in children(pattern) {
            walk(child, under, repeated);
        }
    }
    let mut repeated = BTreeSet::new();
    for pattern in members {
        walk(pattern, false, &mut repeated);
    }
    repeated
}

/// The alternatives, chain links and relation targets of `pattern`.
fn children(pattern: &Pattern) -> impl Iterator<Item = &Pattern> {
    pattern
        .alts
        .iter()
        .chain(
            pattern
                .chains
                .iter()
                .flat_map(|chain| chain.links.iter().map(|link| &link.pattern)),
        )
        .chain(pattern.relations.iter().map(|r| r.target.as_ref()))
}
