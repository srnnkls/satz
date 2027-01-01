//! Profiles: modules whose `lint` key holds settings for rules of any
//! module, applied below the user's own once `enable` names them.

use std::collections::{BTreeMap, BTreeSet};

use super::{CompileError, RuleConfig, RuleId, Severity};
use crate::query::{Table, Value};

/// What a module's `lint` key holds, each key as in satz's `[lint]` table.
#[derive(Debug, Clone, Default, PartialEq)]
pub(super) struct Profile {
    /// Modules, folders, rules and other profiles to enable.
    pub(super) enable: Vec<String>,
    /// Per-rule overrides.
    pub(super) config: BTreeMap<RuleId, RuleConfig>,
    /// Entries for data tables, by table.
    pub(super) data: BTreeMap<String, Table>,
}

/// Every profile by module name.
pub(super) type Profiles = BTreeMap<String, Profile>;

/// The settings of the profiles a set of names enables.
#[derive(Debug, Default)]
pub(super) struct Joined<'a> {
    /// The names given and those their profiles enable.
    pub(super) enable: BTreeSet<&'a str>,
    /// Entries for data tables, each with the profile adding them, a profile
    /// after those it enables.
    pub(super) data: Vec<(&'a str, &'a BTreeMap<String, Table>)>,
    overrides: BTreeMap<(&'a RuleId, &'a str), Choice<'a>>,
}

/// One key of a rule's config.
#[derive(Debug, Clone, Copy, PartialEq)]
enum Setting<'a> {
    Severity(Severity),
    Param(&'a Value),
    Table(&'a Table),
}

/// What profiles set a key to.
#[derive(Debug, Clone, Copy)]
enum Choice<'a> {
    /// A value and the profile setting it.
    Set(&'a str, Setting<'a>),
    /// Two profiles setting different values.
    Clash(&'a str, &'a str),
}

impl<'a> Joined<'a> {
    /// The settings of `names` and of every profile they reach.
    ///
    /// A profile's own settings replace those of the profiles it enables.
    pub(super) fn of(
        profiles: &'a Profiles,
        names: impl IntoIterator<Item = &'a String>,
    ) -> Result<Self, CompileError> {
        Self::reach(profiles, names, &mut Vec::new())
    }

    fn reach(
        profiles: &'a Profiles,
        names: impl IntoIterator<Item = &'a String>,
        open: &mut Vec<&'a str>,
    ) -> Result<Self, CompileError> {
        let mut joined = Self::default();
        for name in names {
            joined.enable.insert(name);
            let Some(profile) = profiles.get(name) else {
                continue;
            };
            if open.contains(&name.as_str()) {
                return Err(CompileError::ProfileCycle(name.clone()));
            }
            open.push(name);
            let mut inner = Self::reach(profiles, &profile.enable, open)?;
            open.pop();
            inner.replace(name, profile);
            joined.merge(inner);
        }
        Ok(joined)
    }

    fn replace(&mut self, name: &'a str, profile: &'a Profile) {
        if !profile.data.is_empty() {
            self.data.push((name, &profile.data));
        }
        for (rule, config) in &profile.config {
            for (key, setting) in settings(config) {
                self.overrides
                    .insert((rule, key), Choice::Set(name, setting));
            }
        }
    }

    fn merge(&mut self, other: Self) {
        self.enable.extend(other.enable);
        for (name, data) in other.data {
            if self.data.iter().all(|(known, _)| *known != name) {
                self.data.push((name, data));
            }
        }
        for (key, choice) in other.overrides {
            self.overrides
                .entry(key)
                .and_modify(|held| {
                    if let (Choice::Set(first, a), Choice::Set(second, b)) = (*held, choice)
                        && a != b
                    {
                        *held = Choice::Clash(first, second);
                    }
                })
                .or_insert(choice);
        }
    }

    /// The per-rule overrides, leaving out every key `config` sets itself,
    /// each with the profile it comes from.
    pub(super) fn config(
        &self,
        config: &BTreeMap<RuleId, RuleConfig>,
    ) -> Result<Vec<(&'a str, &'a RuleId, RuleConfig)>, CompileError> {
        let mut overrides = Vec::new();
        for (&(rule, key), &choice) in &self.overrides {
            let own = config.get(rule);
            if own.is_some_and(|own| settings(own).any(|(set, _)| set == key)) {
                continue;
            }
            let (name, setting) = match choice {
                Choice::Set(name, setting) => (name, setting),
                Choice::Clash(first, second) => {
                    return Err(CompileError::ProfileClash {
                        rule: rule.clone(),
                        key: key.to_owned(),
                        first: first.to_owned(),
                        second: second.to_owned(),
                    });
                }
            };
            let mut one = RuleConfig::default();
            match setting {
                Setting::Severity(severity) => one.severity = Some(severity),
                Setting::Param(value) => {
                    one.params.insert(key.to_owned(), value.clone());
                }
                Setting::Table(table) => {
                    one.data.insert(key.to_owned(), table.clone());
                }
            }
            overrides.push((name, rule, one));
        }
        Ok(overrides)
    }
}

/// The keys `config` sets.
fn settings(config: &RuleConfig) -> impl Iterator<Item = (&str, Setting<'_>)> {
    let severity = config
        .severity
        .map(|severity| ("severity", Setting::Severity(severity)));
    let params = config
        .params
        .iter()
        .map(|(key, value)| (key.as_str(), Setting::Param(value)));
    let data = config
        .data
        .iter()
        .map(|(key, table)| (key.as_str(), Setting::Table(table)));
    severity.into_iter().chain(params).chain(data)
}
