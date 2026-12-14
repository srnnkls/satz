//! Running a plan: each rule's queries over the corpus, their rows turned
//! into diagnostics.

use std::collections::{BTreeMap, BTreeSet};
use std::{iter, slice};

use super::compile::Compiled;
use super::load::{Clause, Method};
use super::{
    Corpus, Diagnostic, Example, Expect, Outcome, Plan, RuleId, RuleMeta, RunError, Score,
    Selection,
};
use crate::query::{self, Capture, Environment, Hit, Row, Table, Value};
use crate::similarity::{Shingles, fold};
use crate::template::{Sigil, hit, number, placeholders, render};
use crate::tree::{NodeRef, Origin, Position, Tree};

/// How many shared phrases a finding reports.
const SHARED_PHRASES: usize = 5;

impl Plan {
    /// Runs the selected rules that settings leave enabled over `corpus`,
    /// returning their findings ordered by file, line, column, rule and
    /// message, without repeats; a finding keeps the fixes of its repeats.
    ///
    /// A rule's own params and data override the environment's. Rules
    /// comparing texts under a semantic model run only when the settings
    /// enable them, and findings in a file whose frontmatter names the rule
    /// under the disable key are dropped. Within one module, a finding
    /// scored by cosine is dropped where a finding scored by jaccard or
    /// containment points at the same place, so a semantic rule reports
    /// only what the lexical ones miss.
    ///
    /// # Errors
    /// Returns [`RunError::Query`] naming the rule whose query failed.
    pub fn run(&self, corpus: &Corpus, rules: &Selection) -> Result<Vec<Diagnostic>, RunError> {
        let prose_base = without_units(&corpus.environment);
        let mut plain = corpus.environment.clone();
        let mut prose = prose_base.clone();
        let mut found = Vec::new();
        let mut lexical = BTreeSet::new();
        for (meta, compiled) in self.rules.iter().zip(&self.compiled) {
            if self.disabled.contains(&meta.id) || !rules.includes(meta.id.as_str()) {
                continue;
            }
            let (tree, base) = tree_for(meta, corpus, &prose_base)?;
            let environment = if meta.prose { &mut prose } else { &mut plain };
            scope(environment, base, &compiled.params, &compiled.data);
            let diagnostics = self
                .evaluate(compiled, tree, environment)
                .map_err(|source| RunError::Query {
                    rule: meta.id.clone(),
                    source,
                })?;
            for diagnostic in diagnostics {
                if matches!(
                    diagnostic.score(),
                    Some(Score::Jaccard { .. } | Score::Containment { .. })
                ) {
                    lexical.insert((meta.module.as_str(), place(&diagnostic)));
                }
                found.push((meta.module.as_str(), diagnostic));
            }
        }
        let mut found: Vec<Diagnostic> = found
            .into_iter()
            .filter(|(module, diagnostic)| {
                !matches!(diagnostic.score(), Some(Score::Cosine { .. }))
                    || !lexical.contains(&(*module, place(diagnostic)))
            })
            .map(|(_, diagnostic)| diagnostic)
            .collect();
        found.sort_by(|a, b| order(a).cmp(&order(b)));
        found.dedup_by(|a, b| {
            let same = order(a) == order(b);
            if same {
                b.fixes.append(&mut a.fixes);
            }
            same
        });
        Ok(found)
    }

    /// Runs one example against a corpus the caller built from its text,
    /// with the example's params and data over the rule's.
    ///
    /// # Errors
    /// Returns [`RunError::UnknownRule`] when the plan lacks the example's
    /// rule, and [`RunError::Query`] when the rule's query fails.
    pub fn run_example(&self, example: &Example, corpus: &Corpus) -> Result<Outcome, RunError> {
        let (meta, compiled) = self
            .rules
            .iter()
            .zip(&self.compiled)
            .find(|(rule, _)| rule.id == example.rule)
            .ok_or_else(|| RunError::UnknownRule(example.rule.clone()))?;
        let prose_base = without_units(&corpus.environment);
        let (tree, base) = tree_for(meta, corpus, &prose_base)?;
        let mut params = compiled.params.clone();
        params.extend(example.params.clone());
        let mut data = compiled.data.clone();
        data.extend(example.data.clone());
        let mut environment = base.clone();
        scope(&mut environment, base, &params, &data);
        let found = self
            .evaluate(compiled, tree, &environment)
            .map_err(|source| RunError::Query {
                rule: example.rule.clone(),
                source,
            })?;
        Ok(if found.is_empty() == (example.expect == Expect::Passes) {
            Outcome::Pass
        } else {
            Outcome::Fail { found: found.len() }
        })
    }

    fn evaluate(
        &self,
        compiled: &Compiled,
        tree: &Tree,
        environment: &Environment,
    ) -> Result<Vec<Diagnostic>, query::RunError> {
        let mut found = Vec::new();
        for clause in &compiled.clauses {
            let query = &clause.rule.query;
            if query.is_semantic() && !self.semantic || query.impossible(environment) {
                continue;
            }
            if let Some(name) = clause
                .rule
                .params()
                .into_keys()
                .find(|name| !environment.params.contains_key(name))
            {
                return Err(query::RunError::MissingParam(name));
            }
            let rows = if query.file_local() {
                let mut rows = Vec::new();
                for file in tree.root().children() {
                    rows.extend(query.run_in_file(tree, environment, file.id())?);
                }
                rows
            } else {
                query.run(tree, environment)?
            };
            for row in rows {
                found.extend(self.diagnostic(clause, &row, tree, environment)?);
            }
        }
        Ok(found)
    }

    fn diagnostic(
        &self,
        clause: &Clause,
        row: &Row,
        tree: &Tree,
        environment: &Environment,
    ) -> Result<Option<Diagnostic>, query::RunError> {
        let rule = &clause.rule;
        let Some((at, located)) = rule
            .at
            .iter()
            .chain(rule.query.captures())
            .find_map(|name| locate(row, tree, name))
        else {
            return Ok(None);
        };
        if self.disabled_in_file(at, &rule.id) {
            return Ok(None);
        }
        let origin = match (
            located,
            rule.focus.as_ref().and_then(|var| row.vars.get(var)),
        ) {
            (Some(origin), _) => origin,
            (None, Some(value)) => focus(&at.node().origin, &at.node().text, value),
            (None, None) => at.node().origin.clone(),
        };
        let related = rule
            .related
            .iter()
            .map(|name| places(row, tree, name))
            .find(|places| !places.is_empty())
            .unwrap_or_default();
        let shared = rule
            .shared
            .as_ref()
            .and_then(|(a, b)| Some(shared_phrases(node(row, tree, a)?, node(row, tree, b)?)))
            .unwrap_or_default();
        let message = render(&rule.message, row, tree, &environment.params)?
            .replace("{shared}", &shared.join("; "));
        let fixes = rule
            .query
            .changes(slice::from_ref(row), tree, &environment.params)?;
        let shown = placeholders(&rule.message);
        let prints = |sigil: Sigil, name: &str| {
            shown
                .iter()
                .any(|placeholder| placeholder.sigil == sigil && placeholder.name == name)
        };
        let captured = row
            .captures
            .iter()
            .filter(|(name, _)| prints(Sigil::Capture, name))
            .filter_map(|(name, capture)| match capture {
                Capture::Value(value) => Some((format!("@{name}"), value.clone())),
                _ => None,
            });
        let bound = row
            .vars
            .iter()
            .filter(|(name, _)| prints(Sigil::Var, name))
            .map(|(name, value)| (format!("?{name}"), Value::Text(value.clone())));
        let diagnostic = Diagnostic::new(rule.id.clone(), origin, rule.severity, message)
            .with_related(related)
            .with_fixes(fixes)
            .with_values(captured.chain(bound).collect());
        Ok(Some(match score(clause, row, shared, environment) {
            Some(score) => diagnostic.with_score(score),
            None => diagnostic,
        }))
    }

    /// Whether the file holding `at` names `rule` under the disable key of
    /// its frontmatter.
    fn disabled_in_file(&self, at: NodeRef<'_>, rule: &RuleId) -> bool {
        let Some(file) = iter::once(at)
            .chain(at.ancestors())
            .find(|node| node.node().kind == "file")
        else {
            return false;
        };
        file.child(0)
            .filter(|head| head.node().kind == "frontmatter")
            .is_some_and(|head| {
                head.children().any(|entry| {
                    let attrs = &entry.node().attrs;
                    attrs.get("key") == Some(&self.disable_key)
                        && attrs.get("value").is_some_and(|value| {
                            value.split(',').any(|id| id.trim() == rule.as_str())
                        })
                })
            })
    }
}

/// The corpus environment without the targets and typed values that index
/// the tree without prose.
fn without_units(environment: &Environment) -> Environment {
    let mut prose = environment.clone();
    prose.targets.clear();
    prose.typed.clear();
    prose
}

/// The tree a rule runs over, and the environment it starts from.
fn tree_for<'c>(
    meta: &RuleMeta,
    corpus: &'c Corpus,
    prose_base: &'c Environment,
) -> Result<(&'c Tree, &'c Environment), RunError> {
    if !meta.prose {
        return Ok((&corpus.tree, &corpus.environment));
    }
    let tree = corpus
        .prose
        .as_ref()
        .ok_or_else(|| RunError::MissingProse {
            rule: meta.id.clone(),
        })?;
    Ok((tree, prose_base))
}

/// Sets the environment's params and data to the corpus's with a rule's
/// over them.
fn scope(
    environment: &mut Environment,
    corpus: &Environment,
    params: &BTreeMap<String, Value>,
    data: &BTreeMap<String, Table>,
) {
    environment.params.clone_from(&corpus.params);
    environment
        .params
        .extend(params.iter().map(|(k, v)| (k.clone(), v.clone())));
    environment.data.clone_from(&corpus.data);
    environment
        .data
        .extend(data.iter().map(|(k, v)| (k.clone(), v.clone())));
}

/// Where a finding points: its file, line and column.
fn place(diagnostic: &Diagnostic) -> (String, Option<(u32, u32)>) {
    let origin = diagnostic.origin();
    (
        origin.file().to_owned(),
        origin.position().map(|p| (p.line(), p.column())),
    )
}

fn order(diagnostic: &Diagnostic) -> (&str, Option<(u32, u32)>, &str, &str) {
    let origin = diagnostic.origin();
    (
        origin.file(),
        origin.position().map(|p| (p.line(), p.column())),
        diagnostic.rule().as_str(),
        diagnostic.message(),
    )
}

/// The first node `name` captured in `row`.
/// Where capture `name` locates a finding: the node, and the origin of its
/// first match range when the capture records one.
fn locate<'t>(row: &Row, tree: &'t Tree, name: &str) -> Option<(NodeRef<'t>, Option<Origin>)> {
    if let Some((id, range)) = row.spans(name).first() {
        let node = tree.get(*id)?;
        return Some((node, Some(at_range(&node.node().origin, range))));
    }
    node(row, tree, name).map(|node| (node, None))
}

/// The related locations capture `name` gives: each match range it records,
/// each node a group collected, or else its first node.
fn places(row: &Row, tree: &Tree, name: &str) -> Vec<Origin> {
    let spans = row.spans(name);
    if !spans.is_empty() {
        return spans
            .iter()
            .filter_map(|(id, range)| Some(at_range(&tree.get(*id)?.node().origin, range)))
            .collect();
    }
    match row.captures.get(name) {
        Some(Capture::Collected(hits)) => hits
            .iter()
            .filter_map(|hit| match hit {
                Hit::Node(id) => tree.get(*id).map(|node| node.node().origin.clone()),
                Hit::Row(_) => None,
            })
            .collect(),
        _ => node(row, tree, name).map_or_else(Vec::new, |node| vec![node.node().origin.clone()]),
    }
}

/// `origin` moved to the source bytes `range` of its file.
fn at_range(origin: &Origin, range: &std::ops::Range<usize>) -> Origin {
    let text = origin.source().text();
    let Some(before) = text.get(..range.start) else {
        return origin.clone();
    };
    let line = count(before.matches('\n').count() + 1);
    let last = text
        .get(..range.end.max(range.start + 1).min(text.len()))
        .map_or(line, |upto| {
            count(upto.trim_end_matches('\n').matches('\n').count() + 1)
        });
    let column = count(range.start - before.rfind('\n').map_or(0, |at| at + 1) + 1);
    Position::new(range.clone(), line..=last.max(line), column)
        .ok()
        .and_then(|position| origin.with_position(Some(position)).ok())
        .unwrap_or_else(|| origin.clone())
}

fn node<'t>(row: &Row, tree: &'t Tree, name: &str) -> Option<NodeRef<'t>> {
    match hit(row, name)? {
        Hit::Node(id) => tree.get(*id),
        Hit::Row(_) => None,
    }
}

fn shared_phrases(a: NodeRef<'_>, b: NodeRef<'_>) -> Vec<String> {
    let a = Shingles::of(&a.node().text, Shingles::DEFAULT_SIZE);
    let b = Shingles::of(&b.node().text, Shingles::DEFAULT_SIZE);
    a.shared(&b, SHARED_PHRASES)
        .into_iter()
        .map(str::to_owned)
        .collect()
}

fn score(
    clause: &Clause,
    row: &Row,
    shared: Vec<String>,
    environment: &Environment,
) -> Option<Score> {
    let value = number(row.value(clause.rule.score.as_deref()?)?)?;
    Some(match clause.method? {
        Method::Jaccard => Score::Jaccard { value, shared },
        Method::Containment => Score::Containment { value, shared },
        Method::Cosine => Score::Cosine {
            value,
            model: environment
                .embed
                .as_ref()
                .map_or_default(|model| model.model().to_owned()),
        },
    })
}

/// `origin` moved to where `value` first appears in the node's `text`,
/// matched case-insensitively as `contains` matches.
fn focus(origin: &Origin, text: &str, value: &str) -> Origin {
    let (Some(position), Some(index)) = (origin.position(), find_folded(text, value)) else {
        return origin.clone();
    };
    let before = &text[..index];
    let (line, column) = match before.rfind('\n') {
        Some(newline) => (
            position
                .line()
                .saturating_add(count(before.matches('\n').count())),
            count(index - newline),
        ),
        None => (
            position.line(),
            position.column().saturating_add(count(index)),
        ),
    };
    Position::new(
        position.span(),
        line..=position.end_line().max(line),
        column,
    )
    .ok()
    .and_then(|at| origin.with_position(Some(at)).ok())
    .unwrap_or_else(|| origin.clone())
}

/// The byte offset of the first place in `text` that matches `value` char by
/// lower-cased char; none for an empty `value`.
fn find_folded(text: &str, value: &str) -> Option<usize> {
    let needle: Vec<char> = value.chars().map(fold).collect();
    if needle.is_empty() {
        return None;
    }
    let haystack: Vec<(usize, char)> = text.char_indices().map(|(i, c)| (i, fold(c))).collect();
    haystack
        .windows(needle.len())
        .find(|window| window.iter().map(|&(_, c)| c).eq(needle.iter().copied()))
        .map(|window| window[0].0)
}

fn count(n: usize) -> u32 {
    u32::try_from(n).unwrap_or(u32::MAX)
}
