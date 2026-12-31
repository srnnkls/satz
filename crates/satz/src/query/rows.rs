//! Rows from bindings: one per distinct match, or one per group, then
//! sorted and published.

use std::borrow::Cow;
use std::cmp::Ordering;
use std::collections::{BTreeMap, HashMap, HashSet};
use std::fmt::Write as _;
use std::ops::Range;

use super::group::{Aggregate, Group, Input, Op};
use super::matcher::{Binding, Matcher};
use super::pattern::Pattern;
use super::sort::SortBy;
use super::{Capture, Row, RunError, Value};
use crate::tree::Tree;

/// What a row holds for one capture before it is published.
pub(super) enum Cell {
    /// Nodes, by view position; `collected` when a group gathered them.
    Nodes { nodes: Vec<usize>, collected: bool },
    /// Values; `number` when they print as numbers.
    Values {
        values: Vec<String>,
        number: bool,
        collected: bool,
    },
}

pub(super) struct Out {
    cells: Vec<(String, Cell)>,
    vars: BTreeMap<String, String>,
    /// Value captures' match ranges, by view position.
    spans: BTreeMap<String, Vec<(usize, Range<usize>)>>,
}

impl Out {
    fn value(&self, name: &str) -> Option<&str> {
        self.cells.iter().find_map(|(cell, content)| match content {
            Cell::Values { values, .. } if cell == name => values.first().map(String::as_str),
            _ => None,
        })
    }
}

impl<'q> Matcher<'q, '_> {
    /// One row per distinct capture, sort and message value.
    pub(super) fn rows(&self, bindings: Vec<Binding<'_>>) -> Vec<Out> {
        let query = self.query;
        let mut seen = HashSet::new();
        let mut rows = Vec::new();
        for binding in bindings {
            let mut key = String::new();
            let mut cells = Vec::with_capacity(query.captures.len());
            for name in &query.captures {
                if query.values.contains(name) {
                    let value = binding.vars.get(&format!("@{name}"));
                    if let Some(value) = value {
                        let _ = write!(key, "{value:?}");
                    }
                    key.push(';');
                    cells.push((
                        name.clone(),
                        Cell::Values {
                            values: value.cloned().into_iter().collect(),
                            number: query.numbers.contains(name),
                            collected: false,
                        },
                    ));
                    continue;
                }
                let nodes = binding
                    .captures
                    .get(name.as_str())
                    .cloned()
                    .unwrap_or_default();
                for node in &nodes {
                    let _ = write!(key, "{node},");
                }
                key.push(';');
                cells.push((
                    name.clone(),
                    Cell::Nodes {
                        nodes,
                        collected: false,
                    },
                ));
            }
            for var in query.sorts.iter().filter_map(|s| s.var()) {
                match binding.vars.get(var) {
                    Some(value) => {
                        let _ = write!(key, "{value:?}");
                    }
                    None => key.push('-'),
                }
            }
            for name in &query.printed {
                let value = binding.vars.get(name).map_or("", String::as_str);
                let _ = write!(key, "{value:?};");
            }
            for (name, ranges) in &binding.spans {
                let _ = write!(key, "{name}{ranges:?};");
            }
            if seen.insert(key) {
                rows.push(Out {
                    cells,
                    vars: binding.vars,
                    spans: binding
                        .spans
                        .into_iter()
                        .map(|(name, ranges)| (name.to_owned(), ranges))
                        .collect(),
                });
            }
        }
        rows
    }

    /// One row per group of bindings with equal keys; a group without keys
    /// is one row even over no bindings.
    pub(super) fn group_rows(
        &mut self,
        group: &'q Group,
        bindings: &[Binding<'_>],
        tree: &Tree,
    ) -> Result<Vec<Out>, RunError> {
        let mut slots: HashMap<String, usize> = HashMap::new();
        let mut groups: Vec<Vec<&Binding<'_>>> = Vec::new();
        if group.keys.is_empty() {
            slots.insert(String::new(), 0);
            groups.push(Vec::new());
        }
        for binding in bindings {
            let key = group_key(group, binding);
            let next = groups.len();
            let slot = *slots.entry(key).or_insert(next);
            if slot == next {
                groups.push(Vec::new());
            }
            groups[slot].push(binding);
        }
        groups
            .iter()
            .filter_map(|members| self.group_row(group, members, tree).transpose())
            .collect()
    }

    fn group_row(
        &mut self,
        group: &'q Group,
        members: &[&Binding<'_>],
        tree: &Tree,
    ) -> Result<Option<Out>, RunError> {
        let query = self.query;
        let nodes = |name: &str| {
            let mut all: Vec<usize> = members
                .iter()
                .flat_map(|b| b.captures.get(name).into_iter().flatten().copied())
                .collect();
            all.sort_unstable();
            all.dedup();
            all
        };
        let values = |name: &str| {
            let mut all: Vec<String> = Vec::new();
            for value in members
                .iter()
                .filter_map(|b| b.vars.get(&format!("@{name}")))
            {
                if !all.contains(value) {
                    all.push(value.clone());
                }
            }
            all
        };
        let mut vars = BTreeMap::new();
        for var in group.keys.iter().filter_map(|k| k.input.var()) {
            if let Some(value) = members.first().and_then(|b| b.vars.get(var)) {
                vars.insert(var.to_owned(), value.clone());
            }
        }
        let Some(results) = self.aggregates(group, members, tree, &nodes, &vars)? else {
            return Ok(None);
        };
        let cells = query
            .captures
            .iter()
            .map(|name| {
                let keyed = group
                    .keys
                    .iter()
                    .any(|k| k.input.capture() == Some(name.as_str()));
                let cell = if group.is_output(name) {
                    Cell::Values {
                        values: results.get(name.as_str()).cloned().into_iter().collect(),
                        number: query.numbers.contains(name),
                        collected: false,
                    }
                } else if query.values.contains(name) {
                    Cell::Values {
                        values: values(name),
                        number: query.numbers.contains(name),
                        collected: !keyed,
                    }
                } else {
                    Cell::Nodes {
                        nodes: nodes(name),
                        collected: !keyed,
                    }
                };
                (name.clone(), cell)
            })
            .collect();
        let mut spans: BTreeMap<String, Vec<(usize, Range<usize>)>> = BTreeMap::new();
        for binding in members {
            for (name, ranges) in &binding.spans {
                spans
                    .entry((*name).to_owned())
                    .or_default()
                    .extend(ranges.iter().cloned());
            }
        }
        for ranges in spans.values_mut() {
            ranges.sort_by_key(|(at, range)| (range.start, range.end, *at));
            ranges.dedup();
        }
        Ok(Some(Out { cells, vars, spans }))
    }

    /// The outputs of the group's aggregates over `members`, in order;
    /// `None` when a filter drops the group.
    fn aggregates(
        &mut self,
        group: &'q Group,
        members: &[&Binding<'_>],
        tree: &Tree,
        nodes: &impl Fn(&str) -> Vec<usize>,
        vars: &BTreeMap<String, String>,
    ) -> Result<Option<BTreeMap<&'q str, String>>, RunError> {
        let mut results: BTreeMap<&str, String> = BTreeMap::new();
        let roots = group.root().map_or_else(Vec::new, nodes);
        for aggregate in &group.aggregates {
            let read = |results: &BTreeMap<&str, String>, name: &str| match name.strip_prefix('@') {
                Some(output) => results.get(output).and_then(|v| finite(v)),
                None => vars.get(name).and_then(|v: &String| finite(v)),
            };
            let value = if let Op::Join {
                template,
                separator,
                ..
            } = &aggregate.op
            {
                let items = self.items(&aggregate.input, template.as_deref(), members, tree)?;
                Some(items.join(separator.as_deref().unwrap_or("\n")))
            } else {
                let value = match &aggregate.input {
                    Input::Expr(expr) => expr
                        .eval(&|name| read(&results, name), &|operand| {
                            self.env.number(operand)
                        })
                        .filter(|v| v.is_finite()),
                    Input::Pattern(pattern) => {
                        let per = aggregate
                            .per
                            .as_ref()
                            .map(|(per, _)| self.words(&nodes(per)));
                        self.over(aggregate, pattern, &roots, per)?
                    }
                    _ => self.evaluate(aggregate, members, nodes),
                };
                if let Some((comparison, limit)) = &aggregate.filter {
                    let var = |name: &str| read(&results, name);
                    let limit = limit.eval(&var, &|operand| self.env.number(operand));
                    let holds = value
                        .zip(limit)
                        .is_some_and(|(v, limit)| comparison.holds(v, limit));
                    if !holds {
                        return Ok(None);
                    }
                }
                value.map(|v| v.to_string())
            };
            if let (Some(out), Some(value)) = (&aggregate.out, value) {
                results.insert(out.as_str(), value);
            }
        }
        Ok(Some(results))
    }

    /// The distinct items of `input`, nodes in document order or values in
    /// first-seen order, each through `template`; a node defaults to its
    /// source and a value to itself.
    fn items(
        &self,
        input: &Input,
        template: Option<&str>,
        members: &[&Binding<'_>],
        tree: &Tree,
    ) -> Result<Vec<String>, RunError> {
        let mut items = Vec::new();
        let render = |template: &str, row: &Row| {
            crate::template::render(template, row, tree, &self.env.params)
        };
        match input {
            Input::Capture(name, false) => {
                let mut nodes = BTreeMap::new();
                for binding in members {
                    for &node in binding.captures.get(name.as_str()).into_iter().flatten() {
                        nodes.entry(node).or_insert(*binding);
                    }
                }
                let source = format!("{{@{name}.source}}");
                for (node, binding) in nodes {
                    let mut row = self.item_row(binding);
                    row.captures
                        .insert(name.clone(), Capture::Nodes(vec![self.view.hit(node)]));
                    items.push(render(template.unwrap_or(&source), &row)?);
                }
            }
            input => {
                let Some(var) = input.bound() else {
                    return Ok(items);
                };
                let mut seen = HashSet::new();
                for binding in members {
                    let Some(value) = binding.vars.get(&var) else {
                        continue;
                    };
                    if !seen.insert(value) {
                        continue;
                    }
                    items.push(match template {
                        Some(template) => render(template, &self.item_row(binding))?,
                        None => value.clone(),
                    });
                }
            }
        }
        Ok(items)
    }

    /// A row of `binding`'s captures and variables, as a join template reads
    /// it.
    fn item_row(&self, binding: &Binding<'_>) -> Row {
        let mut captures: BTreeMap<String, Capture> = binding
            .captures
            .iter()
            .map(|(&name, nodes)| {
                let hits = nodes.iter().map(|&n| self.view.hit(n)).collect();
                (name.to_owned(), Capture::Nodes(hits))
            })
            .collect();
        for (name, value) in &binding.vars {
            if let Some(name) = name.strip_prefix('@') {
                captures.insert(name.to_owned(), Capture::Value(Value::Text(value.clone())));
            }
        }
        Row {
            captures,
            vars: binding.vars.clone(),
            spans: BTreeMap::new(),
        }
    }

    /// The prose words of `nodes`.
    fn words(&self, nodes: &[usize]) -> f64 {
        nodes
            .iter()
            .filter_map(|&e| self.value(e, "prosewords"))
            .filter_map(|v| finite(&v))
            .sum()
    }

    /// The aggregate over `pattern`'s matches below `roots`: a count or rate
    /// counts every binding, the others read the key of every matched node.
    fn over(
        &mut self,
        aggregate: &Aggregate,
        pattern: &'q Pattern,
        roots: &[usize],
        per: Option<f64>,
    ) -> Result<Option<f64>, RunError> {
        let (mut bindings, mut hit) = (0, Vec::new());
        for &root in roots {
            for at in self.below(pattern, root) {
                let found = self.at(pattern, at)?.len();
                if found > 0 {
                    bindings += found;
                    hit.push(at);
                }
            }
        }
        hit.sort_unstable();
        hit.dedup();
        Ok(match (&aggregate.op, per) {
            (Op::Count, _) => Some(count(bindings)),
            (Op::Rate, Some(words)) => (words > 0.0).then(|| count(bindings) * 1000.0 / words),
            _ => {
                let key = aggregate.key.as_deref().unwrap_or_default();
                let operands: Vec<f64> = hit
                    .iter()
                    .filter_map(|&at| self.value(at, key))
                    .filter_map(|v| finite(&v))
                    .collect();
                reduce(&aggregate.op, &operands)
            }
        })
    }

    fn evaluate(
        &self,
        aggregate: &Aggregate,
        members: &[&Binding<'_>],
        nodes: &impl Fn(&str) -> Vec<usize>,
    ) -> Option<f64> {
        let mut operands = Vec::new();
        match &aggregate.input {
            Input::Capture(name, false) => {
                let elements = nodes(name);
                if aggregate.op == Op::Count {
                    return Some(count(elements.len()));
                }
                if let Some((per, _)) = &aggregate.per {
                    let words = self.words(&nodes(per));
                    return (words > 0.0).then(|| count(elements.len()) * 1000.0 / words);
                }
                let key = aggregate.key.as_deref().unwrap_or_default();
                operands.extend(
                    elements
                        .iter()
                        .filter_map(|&e| self.value(e, key))
                        .filter_map(|v| finite(&v)),
                );
            }
            input => {
                let name = input.bound()?;
                let mut seen = Vec::new();
                for value in members.iter().filter_map(|b| b.vars.get(&name)) {
                    if matches!(aggregate.op, Op::Sum | Op::Cv | Op::Median) {
                        operands.extend(finite(value));
                    } else if !seen.contains(&value) {
                        seen.push(value);
                        operands.extend(finite(value));
                    }
                }
                if aggregate.op == Op::Count {
                    return Some(count(seen.len()));
                }
            }
        }
        reduce(&aggregate.op, &operands)
    }

    /// Orders rows stably by the query's sort keys; rows lacking a key's
    /// value follow those that have it, and a key compares as numbers when
    /// every present value parses as one.
    pub(super) fn sort(&self, rows: Vec<Out>) -> Vec<Out> {
        let sorts = &self.query.sorts;
        if sorts.is_empty() {
            return rows;
        }
        let keyed: Vec<Vec<Option<String>>> = rows
            .iter()
            .map(|row| sorts.iter().map(|s| self.sort_value(&s.by, row)).collect())
            .collect();
        let numeric: Vec<bool> = (0..sorts.len())
            .map(|k| {
                keyed
                    .iter()
                    .filter_map(|values| values[k].as_deref())
                    .all(|v| v.parse::<f64>().is_ok())
            })
            .collect();
        let mut order: Vec<usize> = (0..rows.len()).collect();
        order.sort_by(|&a, &b| {
            for (k, sort) in sorts.iter().enumerate() {
                let ordering = match (&keyed[a][k], &keyed[b][k]) {
                    (Some(_), None) => return Ordering::Less,
                    (None, Some(_)) => return Ordering::Greater,
                    (None, None) => continue,
                    (Some(x), Some(y)) if numeric[k] => {
                        compare_floats(x.parse().unwrap_or(0.0), y.parse().unwrap_or(0.0))
                    }
                    (Some(x), Some(y)) => x.cmp(y),
                };
                let ordering = if sort.descending {
                    ordering.reverse()
                } else {
                    ordering
                };
                if ordering != Ordering::Equal {
                    return ordering;
                }
            }
            Ordering::Equal
        });
        let mut rows: Vec<Option<Out>> = rows.into_iter().map(Some).collect();
        order.into_iter().filter_map(|i| rows[i].take()).collect()
    }

    fn sort_value(&self, by: &SortBy, row: &Out) -> Option<String> {
        match by {
            SortBy::Var(var) => row.vars.get(var).cloned(),
            SortBy::Capture(capture) => row.value(capture).map(str::to_owned),
            SortBy::Key(capture, key) => row.cells.iter().find_map(|(name, cell)| match cell {
                Cell::Nodes { nodes, .. } if name == capture => {
                    let &first = nodes.iter().min()?;
                    self.value(first, key).map(Cow::into_owned)
                }
                _ => None,
            }),
        }
    }

    /// The row as callers see it: unbound captures left out, nodes as hits.
    pub(super) fn publish(&self, row: Out) -> Row {
        let captures = row
            .cells
            .into_iter()
            .filter_map(|(name, cell)| {
                let capture = match cell {
                    Cell::Nodes { nodes, .. } if nodes.is_empty() => return None,
                    Cell::Values { values, .. } if values.is_empty() => return None,
                    Cell::Nodes { nodes, collected } => {
                        let hits = nodes.into_iter().map(|n| self.view.hit(n)).collect();
                        if collected {
                            Capture::Collected(hits)
                        } else {
                            Capture::Nodes(hits)
                        }
                    }
                    Cell::Values {
                        values,
                        number,
                        collected,
                    } => {
                        let mut values: Vec<Value> = values
                            .into_iter()
                            .map(|v| publish_value(v, number))
                            .collect();
                        if !collected && values.len() == 1 {
                            Capture::Value(values.swap_remove(0))
                        } else {
                            Capture::Values(values)
                        }
                    }
                };
                Some((name, capture))
            })
            .collect();
        let vars = row
            .vars
            .into_iter()
            .filter(|(name, _)| !name.starts_with('@'))
            .collect();
        let spans = row
            .spans
            .into_iter()
            .map(|(name, ranges)| {
                let ranges = ranges
                    .into_iter()
                    .filter_map(|(at, range)| Some((self.view.entries[at].id?, range)))
                    .collect();
                (name, ranges)
            })
            .collect();
        Row {
            captures,
            vars,
            spans,
        }
    }
}

/// `op` over `operands`; `None` without operands.
fn reduce(op: &Op, operands: &[f64]) -> Option<f64> {
    let first = *operands.first()?;
    Some(match op {
        Op::Min => operands.iter().copied().fold(first, f64::min),
        Op::Max => operands.iter().copied().fold(first, f64::max),
        Op::Sum | Op::Count => operands.iter().sum(),
        Op::Cv => return variation(operands),
        Op::Median => median(operands),
        Op::Rate | Op::Let | Op::Join { .. } => return None,
    })
}

/// The middle of `values`, or the mean of the middle two.
fn median(values: &[f64]) -> f64 {
    let mut sorted = values.to_vec();
    sorted.sort_by(f64::total_cmp);
    let middle = sorted.len() / 2;
    if sorted.len() % 2 == 1 {
        sorted[middle]
    } else {
        f64::midpoint(sorted[middle - 1], sorted[middle])
    }
}

/// The population standard deviation of `values` over their mean; `None`
/// for fewer than two values or a mean of 0.
fn variation(values: &[f64]) -> Option<f64> {
    if values.len() < 2 {
        return None;
    }
    let n = count(values.len());
    let mean = values.iter().sum::<f64>() / n;
    if mean == 0.0 {
        return None;
    }
    let variance = values.iter().map(|v| (v - mean).powi(2)).sum::<f64>() / n;
    Some(variance.sqrt() / mean)
}

fn group_key(group: &Group, binding: &Binding<'_>) -> String {
    let mut key = String::new();
    for k in &group.keys {
        let var = match &k.input {
            Input::Var(var) => Some(var.clone()),
            Input::Capture(name, true) => Some(format!("@{name}")),
            Input::Capture(_, false) | Input::Pattern(_) | Input::Expr(_) => None,
        };
        match (var, &k.input) {
            (Some(var), _) => match binding.vars.get(&var) {
                Some(value) => {
                    let _ = write!(key, "{value:?}");
                }
                None => key.push('-'),
            },
            (None, input) => {
                let mut nodes = input
                    .capture()
                    .and_then(|name| binding.captures.get(name))
                    .cloned()
                    .unwrap_or_default();
                nodes.sort_unstable();
                nodes.dedup();
                for node in nodes {
                    let _ = write!(key, "{node},");
                }
            }
        }
        key.push(';');
    }
    key
}

fn publish_value(value: String, number: bool) -> Value {
    match value.parse::<f64>() {
        Ok(n) if number && n.is_finite() => Value::Number(n),
        _ => Value::Text(value),
    }
}

fn finite(value: &str) -> Option<f64> {
    value.parse::<f64>().ok().filter(|n| n.is_finite())
}

fn count(n: usize) -> f64 {
    f64::from(u32::try_from(n).unwrap_or(u32::MAX))
}

/// Go's `cmp.Compare` for floats: NaN sorts first and equals NaN.
fn compare_floats(x: f64, y: f64) -> Ordering {
    match (x.is_nan(), y.is_nan()) {
        (true, true) => Ordering::Equal,
        (true, false) => Ordering::Less,
        (false, true) => Ordering::Greater,
        (false, false) => x.partial_cmp(&y).unwrap_or(Ordering::Equal),
    }
}
