//! henia's pattern tests, ported, with satz's schema, environment and
//! regexp checks.

use std::collections::{BTreeMap, BTreeSet};
use std::sync::Arc;
use std::time::{Duration, SystemTime, UNIX_EPOCH};

use super::*;
use crate::frontend::Frontend;
use crate::lint::module::Module;
use crate::markdown::Markdown;
use crate::similarity::{Embed, EmbedError};
use crate::template::{Sigil, placeholders};
use crate::tree::{Node, NodeRef, Origin};

fn schema() -> Schema {
    let keys = |kind: &str, keys: &[&str]| {
        (
            kind.to_owned(),
            keys.iter().map(|&k| k.to_owned()).collect::<BTreeSet<_>>(),
        )
    };
    Schema::new(SchemaSpec {
        types: vec![TypeSpec {
            name: "skill".to_owned(),
            keys: vec!["id".to_owned(), "name".to_owned(), "package".to_owned()],
        }],
        keys: BTreeMap::from([
            keys("file", &["main", "kind", "file"]),
            keys("link", &["target", "path", "anchor"]),
        ]),
        unit: Some(Unit {
            kind: "skill".to_owned(),
            id_key: "id".to_owned(),
            qualifier_key: Some("package".to_owned()),
        }),
        ..SchemaSpec::default()
    })
    .unwrap()
}

/// A corpus of skills with files and links, as henia's pattern tests build
/// one: link targets resolve through the environment.
struct Corpus {
    tree: Tree,
    env: Environment,
    schema: Schema,
}

impl Corpus {
    fn new(skills: &[(&str, &[(&str, &str)])], links: &[(&str, &[&str])]) -> Self {
        let corpus = Arc::new(crate::tree::Source::new("corpus", ""));
        let origin = || Origin::new(Arc::clone(&corpus), None).unwrap();
        let mut tree = Tree::new(Node::new(CORPUS, origin()));
        let root = tree.root().id();
        let mut env = Environment::new(UNIX_EPOCH);
        for &(id, files) in skills {
            let mut skill = Node::new("skill", origin());
            skill.attrs.insert("id".to_owned(), id.to_owned());
            let skill = tree.append(root, skill).unwrap();
            env.targets.insert(id.to_owned(), skill);
            let mut main = None;
            for path in ["SKILL.md", "refs/more.md"] {
                let Some(&(_, text)) = files.iter().find(|(p, _)| *p == path) else {
                    continue;
                };
                let file = tree
                    .graft(
                        skill,
                        Markdown::new().parse(&Arc::new(crate::tree::Source::new(path, text))),
                    )
                    .unwrap();
                let node = tree.node_mut(file).unwrap();
                node.attrs.insert("path".to_owned(), path.to_owned());
                node.attrs
                    .insert("main".to_owned(), (path == "SKILL.md").to_string());
                main.get_or_insert(file);
            }
            let specs = links
                .iter()
                .find(|(s, _)| *s == id)
                .map_or(&[][..], |l| l.1);
            for spec in specs {
                let mut link = Node::new("link", origin());
                let (target, anchor) = spec.split_once('#').unwrap_or((spec, ""));
                link.attrs.insert("target".to_owned(), target.to_owned());
                if !anchor.is_empty() {
                    link.attrs.insert("path".to_owned(), "SKILL.md".to_owned());
                    link.attrs.insert("anchor".to_owned(), anchor.to_owned());
                }
                (*spec).clone_into(&mut link.text);
                tree.append(main.unwrap(), link).unwrap();
            }
        }
        Self {
            tree,
            env,
            schema: schema(),
        }
    }

    fn read(&self, query: &str) -> Query {
        Query::read(query, &self.schema, None)
            .unwrap_or_else(|e| panic!("read {query:?}: {e} ({:?})", e.hint()))
    }

    fn run(&self, query: &str) -> Vec<Row> {
        self.run_with(query, &self.env)
    }

    fn run_with(&self, query: &str, env: &Environment) -> Vec<Row> {
        self.read(query).run(&self.tree, env).unwrap()
    }

    fn node(&self, hit: &Hit) -> Option<NodeRef<'_>> {
        match hit {
            Hit::Node(id) => self.tree.get(*id),
            Hit::Row(_) => None,
        }
    }

    /// Each row as `capture=text+text`, captures in query order.
    fn texts(&self, query: &str, rows: &[Row]) -> Vec<String> {
        let query = self.read(query);
        rows.iter()
            .map(|row| {
                query
                    .captures()
                    .iter()
                    .map(|name| {
                        let texts: Vec<&str> = hits(row, name)
                            .iter()
                            .map(|hit| self.node(hit).map_or("", |n| n.node().text.as_str()))
                            .collect();
                        format!("{name}={}", texts.join("+"))
                    })
                    .collect::<Vec<_>>()
                    .join(" ")
            })
            .collect()
    }

    fn texts_of(&self, query: &str) -> Vec<String> {
        self.texts(query, &self.run(query))
    }

    /// Each row as `capture=ids` in query order, a link by its text, rows
    /// sorted.
    fn idents(&self, query: &str) -> Vec<String> {
        self.identify(query, false)
    }

    /// As [`Self::idents`], with each row's cells sorted too.
    fn sorted_cells(&self, query: &str) -> Vec<String> {
        self.identify(query, true)
    }

    fn identify(&self, query: &str, sort_cells: bool) -> Vec<String> {
        let rows = self.run(query);
        let query = self.read(query);
        let mut out: Vec<String> = rows
            .iter()
            .map(|row| {
                let mut cells: Vec<String> = query
                    .captures()
                    .iter()
                    .map(|name| {
                        let ids: Vec<&str> = hits(row, name)
                            .iter()
                            .filter_map(|hit| self.node(hit))
                            .map(|n| {
                                let node = n.node();
                                if node.kind == "link" {
                                    node.text.as_str()
                                } else {
                                    node.attrs.get("id").map_or("", String::as_str)
                                }
                            })
                            .collect();
                        format!("{name}={}", ids.join("+"))
                    })
                    .collect();
                if sort_cells {
                    cells.sort();
                }
                cells.join(" ")
            })
            .collect();
        out.sort();
        out
    }

    /// Each row as sorted parts: node captures by skill id or trimmed text,
    /// bound value captures as `@name=v+v`, variables as `?name=v`.
    fn groups(&self, query: &Query, rows: &[Row]) -> Vec<String> {
        let mut out: Vec<String> = rows
            .iter()
            .map(|row| {
                let mut parts = Vec::new();
                for name in query.captures() {
                    if query.values.contains(name) {
                        let values: Vec<String> = match row.captures.get(name) {
                            Some(Capture::Value(v)) => vec![v.to_string()],
                            Some(Capture::Values(vs)) => vs.iter().map(Value::to_string).collect(),
                            _ => continue,
                        };
                        parts.push(format!("@{name}={}", values.join("+")));
                        continue;
                    }
                    let nodes: Vec<String> = hits(row, name)
                        .iter()
                        .filter_map(|hit| self.node(hit))
                        .map(|n| {
                            let node = n.node();
                            if node.kind == "skill" {
                                node.attrs["id"].clone()
                            } else {
                                node.text.trim().to_owned()
                            }
                        })
                        .collect();
                    parts.push(format!("{name}={}", nodes.join("+")));
                }
                parts.extend(row.vars.iter().map(|(k, v)| format!("?{k}={v}")));
                parts.sort();
                parts.join(" ")
            })
            .collect();
        out.sort();
        out
    }

    fn grouped(&self, query: &str, env: &Environment) -> Vec<String> {
        let q = self.read(query);
        let rows = q.run(&self.tree, env).unwrap();
        self.groups(&q, &rows)
    }
}

/// The nodes a capture holds in a row.
fn hits<'a>(row: &'a Row, name: &str) -> &'a [Hit] {
    match row.captures.get(name) {
        Some(Capture::Nodes(hits) | Capture::Collected(hits)) => hits,
        _ => &[],
    }
}

fn fixture() -> Corpus {
    Corpus::new(
        &[
            (
                "a",
                &[
                    (
                        "SKILL.md",
                        "# A\n\nIntro.\n\n## Usage\n\nFirst para.\n\nSecond has Term here.\n\nThird para.\n\n```bash\necho top\n```\n\n### Deeper\n\n```bash\necho deep\n```\n\n```go\nfunc x() {}\n```\n\n## Other\n\nTerm leads this section.\n\n- item one\n- item two\n",
                    ),
                    ("refs/more.md", "# More\n\nResource para with term.\n"),
                ],
            ),
            (
                "b",
                &[("SKILL.md", "# B\n\nPlain.\n\nSecond has Term here too.\n")],
            ),
            (
                "c",
                &[("SKILL.md", "# C\n\nNo links.\n\n## Usage\n\nC usage.\n")],
            ),
        ],
        &[("a", &["b", "c#usage", "c#nope"]), ("b", &["a", "c"])],
    )
}

fn self_linked() -> Corpus {
    Corpus::new(
        &[
            ("a", &[("SKILL.md", "# A\n\nIntro.\n")]),
            ("b", &[("SKILL.md", "# B\n\nIntro.\n")]),
            (
                "c",
                &[("SKILL.md", "# C\n\nIntro.\n\n## Usage\n\nC usage.\n")],
            ),
        ],
        &[("a", &["a"]), ("b", &["a", "c#usage"])],
    )
}

fn chained() -> Corpus {
    Corpus::new(
        &[
            ("a", &[("SKILL.md", "# A\n\nIntro.\n")]),
            ("b", &[("SKILL.md", "# B\n\nIntro.\n")]),
            (
                "c",
                &[("SKILL.md", "# C\n\nIntro.\n\n## Usage\n\nC usage.\n")],
            ),
        ],
        &[("a", &["b"]), ("b", &["c#usage"])],
    )
}

fn grouped() -> Corpus {
    Corpus::new(
        &[
            (
                "a",
                &[(
                    "SKILL.md",
                    "# A\n\nOne two three.\n\nSeven eight.\n\n```go\nx\n```\n\n```bash\ny\n```\n\n```bash\nz\n```\n",
                )],
            ),
            ("b", &[("SKILL.md", "# B\n\nFour five.\n\n```go\nw\n```\n")]),
            ("c", &[("SKILL.md", "# C\n\nSix.\n")]),
        ],
        &[],
    )
}

fn tabled() -> Corpus {
    Corpus::new(
        &[(
            "a",
            &[(
                "SKILL.md",
                "# A\n\n## Conventions\n\n| Axis | Rule |\n| --- | --- |\n| Errors | Wrap them. |\n\n## Invariants\n\n| Invariant | Check |\n| --- | --- |\n| Rows bound | `go test` |\n| Lines exact |  |\n",
            )],
        )],
        &[],
    )
}

fn axes() -> BTreeMap<String, Table> {
    BTreeMap::from([(
        "axes".to_owned(),
        Table::List(vec!["Errors".to_owned(), "Effects".to_owned()]),
    )])
}

fn read_error(query: &str) -> ReadError {
    match Query::read(query, &schema(), None) {
        Ok(_) => panic!("{query}: read, want an error"),
        Err(e) => e,
    }
}

fn module_error(source: &str) -> ReadError {
    match Module::read(source, &schema(), |name: &str| {
        Err(format!("no module {name}"))
    }) {
        Ok(_) => panic!("{source}: read, want an error"),
        Err(e) => e,
    }
}

fn mentions(error: &ReadError) -> String {
    format!("{} {}", error.message(), error.hint().unwrap_or_default())
}

#[test]
fn run_joins_negations_and_relations() {
    let c = fixture();
    let cases: &[(&str, &[&str])] = &[
        (
            r#"(skill :id "a" (heading) @h)"#,
            &["h=A", "h=Usage", "h=Deeper", "h=Other", "h=More"],
        ),
        (
            r#"(skill :id "a" (paragraph)? @prev . (paragraph :contains "term") @hit . (paragraph)? @next)"#,
            &[
                "prev=First para. hit=Second has Term here. next=Third para.",
                "prev= hit=Term leads this section. next=",
                "prev= hit=Resource para with term. next=",
            ],
        ),
        (
            r#"(section :id "usage" (code :lang "bash") @c)"#,
            &["c=echo top\n", "c=echo deep\n"],
        ),
        (
            r#"(section :id "usage" > (code :lang "bash") @c)"#,
            &["c=echo top\n"],
        ),
        (r#"(skill (link :target "a")) @s"#, &["s="]),
        (
            r#"(skill :id "c" (inbound (skill) @from))"#,
            &["from=", "from="],
        ),
        (
            "(skill :id ?x (heading :text ?t) @h1) (skill :id (not ?x) (heading :text ?t) @h2)",
            &["h1=Usage h2=Usage", "h1=Usage h2=Usage"],
        ),
        (
            "(skill (link :target ?s :path ?p :anchor ?a) @l) (not (skill :id ?s (file :path ?p (section :id ?a))))",
            &["l=c#nope"],
        ),
        (
            r#"(skill :id "a" (code :lang ?l) @c (not (section :id "usage" > (code :lang ?l))))"#,
            &["c=func x() {}\n"],
        ),
        (
            "(paragraph :words 4..)",
            &[
                "=Second has Term here.",
                "=Term leads this section.",
                "=Resource para with term.",
                "=Second has Term here too.",
            ],
        ),
        (
            "(skill :id ?x (paragraph :text ?t) @a) (skill :id (after ?x) (paragraph :text (near ?t 0.6)) @b)",
            &["a=Second has Term here. b=Second has Term here too."],
        ),
        (
            "(link (to (section) @s)) @l",
            &["s=## Usage\n\nC usage. l=c#usage"],
        ),
        (r#"(link :target "c" (to (skill) @s)) @l"#, &["s= l=c"]),
        ("(link :anchor /./ (not (to (section)))) @l", &["l=c#nope"]),
        (
            r#"(section :id "usage" (from (link) @l)) @s"#,
            &["l=c#usage s=## Usage\n\nC usage."],
        ),
        (
            r#"(section :level 2 :title (not "Usage") > (heading) @h)"#,
            &["h=Other"],
        ),
        ("(skill (not (inbound (skill)))) @s", &[]),
        ("(skill (not (reaches (skill)))) @s", &["s="]),
        (
            r#"(skill :id "a" (reaches (skill) @t))"#,
            &["t=", "t=", "t="],
        ),
        (
            "(section :level 2 (not (code)) (heading) @h)",
            &["h=Other", "h=Usage"],
        ),
        (
            "(section :level 3 (heading) @title (code) @c)",
            &["title=Deeper c=echo deep\n", "title=Deeper c=func x() {}\n"],
        ),
    ];
    for (query, want) in cases {
        assert_eq!(c.texts_of(query), *want, "{query}");
    }
}

#[test]
fn run_shapes_and_values() {
    let c = fixture();
    let cases: &[(&str, &[&str])] = &[
        (r#"(heading :level 1..1 :matches "^[BC]$")"#, &["=B", "=C"]),
        (
            r#"(section :id "deeper" [(code :lang "go") (code :lang "rust")] @c)"#,
            &["c=func x() {}\n"],
        ),
        ("(item . (paragraph) @p)", &["p=item one", "p=item two"]),
        (r#"(file :main "false" (heading) @h)"#, &["h=More"]),
        ("(section :title /^D/ > (heading) @h)", &["h=Deeper"]),
        (
            r#"(skill :id "a" (section :id "usage" > (heading) @h))"#,
            &["h=Usage"],
        ),
    ];
    for (query, want) in cases {
        assert_eq!(c.texts_of(query), *want, "{query}");
    }
}

#[test]
fn reach_follows_targets() {
    let c = fixture();
    let rows = c.run(r#"(skill :id "a" (reaches (skill) @t))"#);
    let ids: Vec<&str> = rows
        .iter()
        .map(|row| c.node(&hits(row, "t")[0]).unwrap().node().attrs["id"].as_str())
        .collect();
    assert_eq!(ids, ["a", "b", "c"]);
}

/// Queries the reader rejects, with the message, hint and offset of the
/// error.
const READ_ERRORS: &[(&str, &str, &str, usize)] = &[
    (
        "(skill (headng) @h)",
        r#"unknown type "headng""#,
        "did you mean heading?",
        8,
    ),
    (
        r#"(skill :id "x" (heading)"#,
        "unclosed (",
        "add the matching )",
        0,
    ),
    (
        r#"(code :language "go")"#,
        "code has no key :language",
        "did you mean lang?",
        6,
    ),
    (
        "(skill :id 'x')",
        r"unexpected '\''",
        "quote strings with \"",
        11,
    ),
    (
        "(heading :level two)",
        ":level takes a number or a range",
        ":level 2",
        16,
    ),
    (
        r#"(paragraph :matches "(")"#,
        "invalid regular expression",
        "",
        20,
    ),
    (
        "(not (code))",
        "a query needs a pattern outside (not ...)",
        "",
        0,
    ),
    (
        "(heading)?",
        "a query needs a pattern that is not optional",
        "",
        0,
    ),
    ("(section . )", "anchor . needs a pattern after it", "", 11),
    ("(link :url /^https)", "unterminated /regexp/", "", 11),
    (
        "(heading :text ``a`)",
        "unterminated string",
        "close the string with ``",
        15,
    ),
    (
        "(heading :text ``)",
        "unterminated string",
        "write an empty string as \"\"",
        15,
    ),
    (
        "(heading :text ?t) (skill)",
        "a query of several patterns prints its captures",
        "",
        0,
    ),
    (
        "(paragraph :text (near ?t 2))",
        "(near ?x T) takes a threshold above 0 and at most 1",
        "e.g. (near ?t 0.7)",
        26,
    ),
    (
        r#"(paragraph :text (near "x" 0.5))"#,
        "expected a ?variable",
        "",
        23,
    ),
    (
        "(paragraph :text (twin ?t))",
        "expected not, after, before, contains",
        "",
        18,
    ),
    ("(skill :id ?x)", "?x appears only once", "use ?x again", 11),
    (
        r#"(skill :id "a" (heading :text (not ?t)) @h) (skill :id "b" (heading :text (not ?t)))"#,
        "?t is only compared, never bound",
        "bind it with :key ?t",
        35,
    ),
    (
        "(skill (paragraph :text ?t)? @p (heading :text ?t)) @s",
        "?t is bound in an optional pattern",
        "",
        24,
    ),
    (
        "(skill :id ?s (not (section :id ?a @x)) (link :anchor ?a :target ?s)) @k",
        "@x is inside (not ...), so it never prints",
        "capture a value outside the negation",
        35,
    ),
    (
        "(skill (heading :text ?t)) @a (skill (heading :text ?t)) @b (code) @c",
        "shares no variable with the first",
        "share a ?variable",
        60,
    ),
    (
        "(skill :id ?s (link :target ?s) @l) (not (section :id ?a (heading :text ?a)))",
        "(not ...) shares no variable",
        "",
        41,
    ),
    (
        "(skill [(heading :text ?t) (code :lang ?l)] (paragraph :text ?t)) @s",
        "alternatives bind different variables: ?t and ?l",
        "",
        27,
    ),
    (
        "(heading :contains ?t)",
        ":contains takes a string, not a variable",
        "bind the text with :text ?x",
        19,
    ),
];

#[test]
fn read_errors() {
    for &(query, message, hint, offset) in READ_ERRORS {
        let e = read_error(query);
        assert!(
            e.message().contains(message)
                && e.hint().unwrap_or_default().contains(hint)
                && e.offset() == offset,
            "{query}: got {:?} / {:?} at {}, want {message:?} / {hint:?} at {offset}",
            e.message(),
            e.hint(),
            e.offset(),
        );
    }
}

#[test]
fn read_errors_carry_their_kind() {
    assert_eq!(
        read_error("(skill (headng) @h)").kind(),
        ReadErrorKind::UnknownType
    );
    assert_eq!(
        read_error(r#"(code :language "go")"#).kind(),
        ReadErrorKind::UnknownKey
    );
    assert_eq!(read_error("(skill :id ?x)").kind(), ReadErrorKind::Unbound);
    assert_eq!(read_error("(skill :id 'x')").kind(), ReadErrorKind::Syntax);
}

#[derive(Debug)]
struct TermModel;

impl Embed for TermModel {
    fn model(&self) -> &'static str {
        "term"
    }

    fn embed(&self, text: &str) -> Result<Vec<f32>, EmbedError> {
        Ok(if text.to_lowercase().contains("term") {
            vec![1.0, 0.0]
        } else {
            vec![0.0, 0.0]
        })
    }
}

#[test]
fn similar_needs_a_model_and_skips_zero_vectors() {
    let c = fixture();
    let source = r#"(skill :id "a" (paragraph :text ?t) @a) (skill :id "b" (paragraph :text (similar ?t 0.9)) @b)"#;
    let query = c.read(source);
    assert!(matches!(query.run(&c.tree, &c.env), Err(RunError::NoModel)));
    let mut env = c.env.clone();
    env.embed = Some(Arc::new(TermModel));
    let rows = query.run(&c.tree, &env).unwrap();
    assert_eq!(
        c.texts(source, &rows),
        [
            "a=Second has Term here. b=Second has Term here too.",
            "a=Term leads this section. b=Second has Term here too.",
            "a=Resource para with term. b=Second has Term here too.",
        ]
    );
}

fn october_fifth() -> SystemTime {
    UNIX_EPOCH + Duration::from_hours(497_544)
}

#[test]
fn environment_params_data_and_clock() {
    let c = fixture();
    let mut env = c.env.clone();
    env.params = BTreeMap::from([
        ("max".to_owned(), Value::Number(10.0)),
        ("days".to_owned(), Value::Number(30.0)),
    ]);
    env.data = BTreeMap::from([
        (
            "outdated".to_owned(),
            Table::Map(vec![("Term".to_owned(), "Concept".to_owned())]),
        ),
        (
            "dates".to_owned(),
            Table::List(vec!["2020-01-01".to_owned(), "2026-09-30".to_owned()]),
        ),
    ]);
    env.now = october_fifth();
    let cases = [
        ("(file :lines (> $max)) @f", "f="),
        (
            "(heading :norm ?t :node ?n) @dup (heading :norm ?t :node (before ?n)) @first",
            "dup=Usage first=Usage",
        ),
        (
            r#"(row :table "outdated" :key ?old) @r (paragraph :text (contains ?old)) @p"#,
            "r= p=Second has Term here.|r= p=Term leads this section.|r= p=Resource para with term.|r= p=Second has Term here too.",
        ),
        (r#"(row :table "dates" :value (older $days)) @r"#, "r="),
    ];
    for (query, want) in cases {
        let rows = c.run_with(query, &env);
        assert_eq!(c.texts(query, &rows).join("|"), want, "{query}");
    }
    let query = c.read("(file :lines (> $missing)) @f");
    let missing = query.run(&c.tree, &c.env).unwrap_err();
    assert!(missing.to_string().contains("$missing has no value"));
    let query = c.read("(file :lines (> $max)) @f");
    let mut text = c.env.clone();
    text.params = BTreeMap::from([("max".to_owned(), Value::Text("many".to_owned()))]);
    let error = query.run(&c.tree, &text).unwrap_err();
    assert!(error.to_string().contains("compares it as a number"));
}

#[test]
fn aggregates_read_the_values_of_data_rows_once() {
    let c = fixture();
    let mut env = c.env.clone();
    let entry = |k: &str, v: &str| (k.to_owned(), v.to_owned());
    env.data = BTreeMap::from([(
        "weights".to_owned(),
        Table::Map(vec![
            entry("Term", "2.5"),
            entry("Usage", "-1"),
            entry("para", "2.5"),
            entry("Second", "n/a"),
        ]),
    )]);
    let query = r#"(row :table "weights" :key ?w) @r (paragraph :text (contains ?w)) @p
        (group (count @p @n) (sum :value @r @s) (min :value @r @a) (max :value @r @b))"#;
    let rows = c.run_with(query, &env);
    let number = |name: &str| rows[0].value(name).cloned();
    assert_eq!(rows.len(), 1);
    assert_eq!(number("s"), Some(Value::Number(4.0)));
    assert_eq!(number("a"), Some(Value::Number(-1.0)));
    assert_eq!(number("b"), Some(Value::Number(2.5)));
}

#[test]
fn data_rows_are_hits_with_their_attributes() {
    let c = fixture();
    let mut env = c.env.clone();
    env.data = BTreeMap::from([(
        "outdated".to_owned(),
        Table::Map(vec![("Term".to_owned(), "Concept".to_owned())]),
    )]);
    let rows = c.run_with(r#"(row :table "outdated") @r"#, &env);
    let row = BTreeMap::from([
        ("table".to_owned(), "outdated".to_owned()),
        ("key".to_owned(), "Term".to_owned()),
        ("value".to_owned(), "Concept".to_owned()),
    ]);
    assert_eq!(rows.len(), 1);
    assert_eq!(rows[0].captures["r"], Capture::Nodes(vec![Hit::Row(row)]));
    let anywhere = c.run_with("(file (row) @r) @f", &env);
    assert!(anywhere.is_empty(), "data rows sit outside every file");
}

#[test]
fn capture_rows() {
    let c = grouped();
    let cases: &[(&str, &[&str])] = &[
        (r#"(code :lang "go") @c"#, &["c=w", "c=x"]),
        (
            "(code :lang ?l @lang) @c",
            &[
                "?l=bash @lang=bash c=y",
                "?l=bash @lang=bash c=z",
                "?l=go @lang=go c=w",
                "?l=go @lang=go c=x",
            ],
        ),
        (
            "(skill :id ?s @s (code) @c) (group ?s (count @c @n))",
            &["?s=a @n=3 @s=a c=x+y+z", "?s=b @n=1 @s=b c=w"],
        ),
        (
            r#"(code :lang "bash" @l) @c"#,
            &["@l=bash c=y", "@l=bash c=z"],
        ),
        (r#"(skill :id "b" @s)"#, &["@s=b"]),
        (
            "(code :lang ?l @l) @c (group @l (count @c @n))",
            &["@l=bash @n=2 c=y+z", "@l=go @n=2 c=x+w"],
        ),
        (
            "(code :lang ?l @l) @c (group (count @l @k))",
            &["@k=2 @l=go+bash c=x+y+z+w"],
        ),
    ];
    for (query, want) in cases {
        assert_eq!(c.grouped(query, &c.env), *want, "{query}");
    }
}

#[test]
fn score_capture() {
    let c = Corpus::new(
        &[
            (
                "a",
                &[(
                    "SKILL.md",
                    "# A\n\nKeep the branch short and rebase it often.\n",
                )],
            ),
            (
                "b",
                &[(
                    "SKILL.md",
                    "# B\n\nKeep the branch short and rebase it daily.\n",
                )],
            ),
        ],
        &[],
    );
    let rows = c.run(
        "(skill :id ?x (paragraph :text ?t) @a) (skill :id (after ?x) (paragraph :text (near ?t 0.3 @score)) @b)",
    );
    assert_eq!(rows.len(), 1);
    assert!(
        matches!(rows[0].value("score"), Some(Value::Number(n)) if *n > 0.0),
        "@score = {:?}",
        rows[0].value("score")
    );
    assert!(!rows[0].vars.contains_key("score"));
}

#[test]
fn capture_rejected() {
    let cases = [
        ("(skill @s (code))", "captures what precedes it"),
        ("(skill (code) @c @d)", "captures what precedes it"),
        ("(code :lang ?l @c) @c", "already names a value"),
        ("(code :lang ?l @l :text ?t @l) @c", "already captured"),
        ("(skill (code :lang ?l @l)+ @c) @s", "under * or +"),
        (
            "(skill :id ?s (not (code :lang ?l @l)) (link :target ?s)) @k",
            "inside (not ...)",
        ),
        (
            "(paragraph :text ?t) @a (paragraph :text (near ?t 0.6 ?score)) @b",
            "@score, not ?score",
        ),
        ("(code :lang ?l) @c (group ?l (count @c ?n))", "@n, not ?n"),
        (
            "(code :lang ?l) @c (group ?l (count @c @c))",
            "already captured",
        ),
        (
            "(code :lang ?l) @c (group @n (count @c @n))",
            "cannot key it",
        ),
        (
            "(code :lang ?l @l) @c (group (sum :words @l @w))",
            "captures a value",
        ),
    ];
    for (query, want) in cases {
        let e = read_error(query);
        assert!(mentions(&e).contains(want), "{query}: {e:?}, want {want:?}");
    }
}

#[test]
fn sort_by_value_capture() {
    let cases = [
        ("(code :lang ?l) @c (group ?l (count @c @n))", "-@n", ""),
        ("(code :lang ?l @l) @c", "@l", ""),
        ("(code :lang ?l) @c", "@c", "captures nodes"),
        (
            "(code :lang ?l) @c (group ?l (count @c @n))",
            "@n.words",
            "captures a value",
        ),
        (
            "(code :lang ?l) @c (group ?l (count @c @n))",
            "-?n",
            "aggregates are captures",
        ),
    ];
    for (query, sort, want) in cases {
        match Query::read(query, &schema(), Some(sort)) {
            Ok(_) => assert!(
                want.is_empty(),
                "{query} --sort {sort}: read, want {want:?}"
            ),
            Err(e) => assert!(
                !want.is_empty() && mentions(&e).contains(want),
                "{query} --sort {sort}: {e:?}, want {want:?}"
            ),
        }
    }
}

#[test]
fn sort_orders_rows() {
    let c = grouped();
    let query = Query::read(
        "(code :lang ?l) @c (group ?l (count @c @n))",
        &c.schema,
        Some("-@n"),
    )
    .unwrap();
    let rows = query.run(&c.tree, &c.env).unwrap();
    let langs: Vec<&str> = rows.iter().map(|r| r.vars["l"].as_str()).collect();
    assert_eq!(langs, ["go", "bash"]);
    let query = Query::read("(paragraph) @p", &c.schema, Some("-@p.words")).unwrap();
    let rows = query.run(&c.tree, &c.env).unwrap();
    let first = c.node(&hits(&rows[0], "p")[0]).unwrap();
    assert_eq!(first.node().text, "One two three.");
}

#[test]
fn optional_binding_joins_required_binder() {
    assert_eq!(
        self_linked().sorted_cells("(skill :id ?s (link :target ?s)? @l) @t"),
        ["l= t=b", "l= t=c", "l=a t=a"]
    );
}

#[test]
fn optional_binding_without_required_binder_fails() {
    for query in [
        "(skill (code :lang ?l)? @c (paragraph :text ?l)? @p) @s",
        "(skill (link :target ?s)? @l (not (link :anchor ?s))) @t",
        "(skill :id ?s (file (link :target ?s)? @l)) @t",
        "(skill (link :target ?s)? @l (inbound (skill :id ?s) @f)) @t",
        "(skill (link :target ?s)? @l) @t (skill :id ?s) @u",
    ] {
        let e = read_error(query);
        assert!(
            e.message().contains("is bound in an optional pattern"),
            "{query}: {e:?}"
        );
    }
}

#[test]
fn optional_binding_after_required_sibling_parses() {
    Query::read(
        "(skill (link :target ?s) @m (link :target ?s)? @l) @t",
        &schema(),
        None,
    )
    .unwrap();
}

const MISSING_AXIS: &str = r#"(row :table "axes" :value ?axis)
  (file :path ?p (section :title "Conventions") @s)
  (not (file :path ?p (section :title "Conventions" (table (row (cell :column "Axis" :text ?axis))))))"#;

#[test]
fn negation_connects_patterns() {
    let c = Corpus::new(
        &[
            (
                "a",
                &[(
                    "refs/more.md",
                    "# More\n\n## Conventions\n\n| Axis | Rule |\n| --- | --- |\n| Errors | Wrap them. |\n",
                )],
            ),
            (
                "b",
                &[(
                    "SKILL.md",
                    "# B\n\n## Conventions\n\n| Axis | Rule |\n| --- | --- |\n| Errors | Wrap them. |\n| Effects | Name them. |\n",
                )],
            ),
        ],
        &[],
    );
    let mut env = c.env.clone();
    env.data = axes();
    let rows = c.run_with(MISSING_AXIS, &env);
    let got: Vec<String> = rows
        .iter()
        .map(|row| {
            let section = c.node(&hits(row, "s")[0]).unwrap().node();
            let line = section.position.as_ref().unwrap().line();
            format!("{} {} L{line}", row.vars["p"], row.vars["axis"])
        })
        .collect();
    assert_eq!(got, ["refs/more.md Effects L3"]);
}

#[test]
fn negation_joins_both_members() {
    let c = fixture();
    let mut got: Vec<String> = c
        .run("(skill :id ?a) @x (skill :id ?b) @y (not (skill :id ?a (link :target ?b)))")
        .iter()
        .map(|row| format!("{}>{}", row.vars["a"], row.vars["b"]))
        .collect();
    got.sort();
    assert_eq!(got, ["a>a", "b>b", "c>a", "c>b", "c>c"]);
}

#[test]
fn negation_that_connects_nothing_fails() {
    for (query, offset) in [
        ("(skill :id ?a) @x (code) @c (not (skill :id ?a))", 18),
        (
            "(skill :id ?a) @x (code :lang ?l) @c (not (skill :id ?a (not (code :lang ?l))))",
            18,
        ),
        (
            "(skill :id ?a) @x (code :lang ?l) @c (paragraph) @p (not (skill :id ?a (code :lang ?l)))",
            37,
        ),
    ] {
        let e = read_error(query);
        assert!(
            e.message().contains("shares no variable with the first") && e.offset() == offset,
            "{query}: {e:?}, want offset {offset}"
        );
    }
}

/// Lines of the directives a query captures, with `level` typed as a number
/// on directives named in `declared`.
fn directive_lines(text: &str, declared: &[&str], query: &str) -> Vec<u32> {
    let mut c = Corpus::new(&[("a", &[("SKILL.md", text)])], &[]);
    let directives: Vec<(NodeId, f64)> = c
        .tree
        .root()
        .descendants()
        .filter(|n| {
            let node = n.node();
            node.kind == "directive"
                && node
                    .attrs
                    .get("name")
                    .is_some_and(|name| declared.contains(&name.as_str()))
        })
        .filter_map(|n| Some((n.id(), n.node().attrs.get("level")?.parse().ok()?)))
        .collect();
    for (id, level) in directives {
        c.env.typed.insert(
            id,
            BTreeMap::from([("level".to_owned(), Attribute::Amount(level))]),
        );
    }
    c.run(query)
        .iter()
        .flat_map(|row| hits(row, "d").to_vec())
        .map(|hit| {
            c.node(&hit)
                .unwrap()
                .node()
                .position
                .as_ref()
                .unwrap()
                .line()
        })
        .collect()
}

#[test]
fn declared_number_level_compares_by_value() {
    let text = ":::routes{level=3.0}\none\n:::\n\n:::routes{level=3}\ntwo\n:::\n\n:::routes{level=2.5}\nthree\n:::\n\n:::other{level=3.0}\nfour\n:::\n";
    let text = format!("# A\n\n{text}");
    for (query, want) in [
        ("(directive :level 3) @d", vec![3, 7]),
        ("(directive :level 3.0) @d", vec![3, 7]),
        ("(directive :level 2.5) @d", vec![11]),
        ("(directive :level 2..3) @d", vec![3, 7, 11]),
        ("(directive :level 3..) @d", vec![3, 7]),
        ("(directive :level (>= 3)) @d", vec![3, 7, 15]),
    ] {
        assert_eq!(directive_lines(&text, &["routes"], query), want, "{query}");
    }
}

#[test]
fn undeclared_level_keeps_string_semantics() {
    let text = "# A\n\n:::other{level=3.0}\none\n:::\n\n:::other{level=3}\ntwo\n:::\n";
    assert_eq!(directive_lines(text, &[], "(directive :level 3) @d"), [7]);
    assert_eq!(directive_lines(text, &[], "(directive :level 3.0) @d"), [7]);
}

#[test]
fn heading_level_accepts_integral_decimal() {
    let c = Corpus::new(&[("a", &[("SKILL.md", "# A\n\n## B\n")])], &[]);
    assert_eq!(c.texts_of("(heading :level 2.0) @h"), ["h=B"]);
}

#[test]
fn typed_flags_and_members_compare_by_type() {
    let mut c = Corpus::new(&[("a", &[("SKILL.md", "# A\n")])], &[]);
    let skill = c.env.targets["a"];
    c.tree.node_mut(skill).unwrap().attrs.extend([
        ("name".to_owned(), "yes".to_owned()),
        ("package".to_owned(), "x y".to_owned()),
    ]);
    c.env.typed.insert(
        skill,
        BTreeMap::from([
            ("name".to_owned(), Attribute::Flag(true)),
            (
                "package".to_owned(),
                Attribute::Members(vec!["x".to_owned(), "y".to_owned()]),
            ),
        ]),
    );
    assert_eq!(c.run(r#"(skill :name "T") @s"#).len(), 1);
    assert_eq!(c.run(r#"(skill :package "y") @s"#).len(), 1);
    assert_eq!(c.run("(skill :package /^y$/) @s").len(), 1);
    assert!(
        c.run(r#"(skill :package "x y") @s"#).is_empty(),
        "{:?}",
        c.run(r#"(skill :package "x y") @s"#)
    );
}

#[test]
fn qualified_unit_ids_match() {
    let mut c = Corpus::new(&[("a", &[("SKILL.md", "# A\n")])], &[]);
    let skill = c.env.targets["a"];
    c.tree
        .node_mut(skill)
        .unwrap()
        .attrs
        .insert("package".to_owned(), "pkg".to_owned());
    assert_eq!(c.run(r#"(skill :id "pkg:a") @s"#).len(), 1);
    assert_eq!(c.run(r#"(skill :id "a") @s"#).len(), 1);
    assert!(
        c.run(r#"(skill :id "other:a") @s"#).is_empty(),
        "{:?}",
        c.run(r#"(skill :id "other:a") @s"#)
    );
}

#[test]
fn files_and_units_measure_their_bodies() {
    let c = Corpus::new(
        &[(
            "a",
            &[
                (
                    "SKILL.md",
                    "---\nname: a\n---\n\n# A\n\nHello wörld, two\nlines.\n",
                ),
                ("refs/more.md", "More words here.\n"),
            ],
        )],
        &[],
    );
    let sizes = |query: &str| -> Vec<String> {
        c.run(query)
            .iter()
            .map(|row| {
                ["l", "w", "c"]
                    .map(|name| row.value(name).unwrap().to_string())
                    .join(" ")
            })
            .collect()
    };
    let measures = "(sum :lines @n @l) (sum :words @n @w) (sum :chars @n @c)";
    assert_eq!(
        sizes(&format!("(file) @n (group @n {measures})")),
        ["4 5 29", "1 3 17"]
    );
    assert_eq!(
        sizes(&format!("(skill) @n (group @n {measures})")),
        ["5 8 46"]
    );
    assert!(
        c.run(r#"(file :contains "hello") @f"#).is_empty(),
        "{:?}",
        c.run(r#"(file :contains "hello") @f"#)
    );
    assert!(
        c.run("(file :matches /Hello/) @f").is_empty(),
        "{:?}",
        c.run("(file :matches /Hello/) @f")
    );
}

#[test]
fn group_reader() {
    for query in [
        "(code :lang ?l) @c (group ?l)",
        "(code :lang ?l) @c (group ?l (count @c @n))",
        "(skill (code) @c) @s (group @s (count @c (< $max)))",
        "(code :lang ?l) @c (group (count @c @n (>= 3)) (count ?l @k))",
        "(skill (paragraph) @p) @s (group @s (sum :words @p @w) (min :lines @p @m) (max :level @p @x))",
    ] {
        Query::read(query, &schema(), None).unwrap_or_else(|e| panic!("{query}: {e}"));
    }
    for (query, want) in [
        ("(code :lang ?l) @c (group ?n (count @c @n))", "?n"),
        (
            "(code :lang ?l) @c (group ?l (count @c @n) (count ?l @n))",
            "@n",
        ),
        ("(code :lang ?l :text ?n) @c (group ?l (count @c @n))", "?n"),
        ("(code :lang ?l) @c (group (sum ?l @n))", "sum"),
        (
            "(skill (paragraph) @p) @s (group @s (sum :bogus @p @n))",
            "bogus",
        ),
        (
            "(skill (paragraph) @p) @s (group @s (sum :level @p @n))",
            "level",
        ),
        (
            "(skill (paragraph) @p) @s (group @s (count @p @n (older 30)))",
            "older",
        ),
        ("(skill (paragraph)* @p) @s (group @p (count @s @n))", "@p"),
    ] {
        let e = read_error(query);
        assert!(mentions(&e).contains(want), "{query}: {e:?}, want {want:?}");
    }
}

#[test]
fn group_evaluation() {
    let c = grouped();
    let mut env = c.env.clone();
    env.params = BTreeMap::from([("max".to_owned(), Value::Number(2.0))]);
    let cases: &[(&str, &[&str])] = &[
        (
            "(code :lang ?l) @c (group ?l)",
            &["?l=bash c=y+z", "?l=go c=x+w"],
        ),
        (
            "(code :lang ?l) (group ?l)",
            &["=x+w ?l=go", "=y+z ?l=bash"],
        ),
        (
            "(code :lang ?l) (group ?l (count ?l @n))",
            &["?l=bash @n=1", "?l=go @n=1"],
        ),
        (
            "(code :lang ?l) @c (group (count @c @n) (count ?l @k))",
            &["@k=2 @n=4 c=x+y+z+w"],
        ),
        (
            "(skill (code :lang ?l)) @s (group ?l (count @s @n))",
            &["?l=bash @n=1 s=a", "?l=go @n=2 s=a+b"],
        ),
        (
            r#"(code :lang "rust") @c (group (count @c @n) (sum :words @c @w))"#,
            &["@n=0 c="],
        ),
        (
            r#"(code :lang ?l :text "nothing") @c (group ?l (count @c @n))"#,
            &[],
        ),
        (
            r#"(skill (code :lang "bash")? @c) @s (group @s (count @c @n))"#,
            &["@n=0 c= s=b", "@n=0 c= s=c", "@n=2 c=y+z s=a"],
        ),
        (
            "(skill (paragraph :words 3..)? @p) @s (group @p (count @s @n))",
            &["@n=1 p=One two three. s=a", "@n=2 p= s=b+c"],
        ),
        (
            "(skill (paragraph) @p) @s (group @s (sum :words @p @w) (min :words @p @m) (max :words @p @x))",
            &[
                "@m=1 @w=1 @x=1 p=Six. s=c",
                "@m=2 @w=2 @x=2 p=Four five. s=b",
                "@m=2 @w=5 @x=3 p=One two three.+Seven eight. s=a",
            ],
        ),
        (
            "(skill (paragraph :words 3..)? @p) @s (group @s (sum :words @p @w))",
            &["@w=3 p=One two three. s=a", "p= s=b", "p= s=c"],
        ),
        ("(code :lang ?l) @c (group (min ?l @n))", &["c=x+y+z+w"]),
        (
            "(skill (code) @c) @s (group @s (count @c @n (>= 2)))",
            &["@n=3 c=x+y+z s=a"],
        ),
        (
            "(skill (code) @c) @s (group @s (count @c (< $max)))",
            &["c=w s=b"],
        ),
        (
            "(skill (paragraph :words 3..)? @p) @s (group @s (sum :words @p @w (>= 0)))",
            &["@w=3 p=One two three. s=a"],
        ),
    ];
    for (query, want) in cases {
        assert_eq!(c.grouped(query, &env), *want, "{query}");
    }
}

#[test]
fn group_skips_non_finite_operands() {
    let c = Corpus::new(&[("a", &[("SKILL.md", "# A\n\n```NaN\nq\n```\n")])], &[]);
    assert_eq!(
        c.grouped("(code :lang ?l) @c (group (min ?l @n))", &c.env),
        ["c=q"]
    );
}

#[test]
fn group_captures_publish_collected() {
    let c = grouped();
    let query = c.read("(code :lang ?l @l) @c (group ?l (count @c @n))");
    let rows = query.run(&c.tree, &c.env).unwrap();
    let go = rows.iter().find(|r| r.vars["l"] == "go").unwrap();
    assert!(matches!(&go.captures["c"], Capture::Collected(hits) if hits.len() == 2));
    assert_eq!(go.captures["n"], Capture::Value(Value::Number(2.0)));
    assert_eq!(
        go.captures["l"],
        Capture::Values(vec![Value::Text("go".to_owned())])
    );
    assert_eq!(query.shown_vars(), ["l"]);
}

#[test]
fn top_level_optional_left_joins() {
    let query = "(skill :id ?s) @t (skill :id (not ?s) (link :target ?s) @l)?";
    let cases: [(Corpus, &str, &[&str]); 5] = [
        (chained(), query, &["l= t=a", "l=b t=b", "l=c#usage t=c"]),
        (
            fixture(),
            query,
            &[
                "l=a t=a",
                "l=b t=b",
                "l=c t=c",
                "l=c#nope t=c",
                "l=c#usage t=c",
            ],
        ),
        (
            self_linked(),
            query,
            &["l= t=b", "l=a t=a", "l=c#usage t=c"],
        ),
        (
            chained(),
            "(skill :id (not ?s) (link :target ?s) @l)? (skill :id ?s) @t",
            &["l= t=a", "l=b t=b", "l=c#usage t=c"],
        ),
        (
            chained(),
            r#"(skill :id ?s) @t (skill :id (not ?s) (link :target ?s) @l)? (not (skill :id ?s (section :id "usage")))"#,
            &["l= t=a", "l=b t=b"],
        ),
    ];
    for (c, query, want) in cases {
        assert_eq!(c.sorted_cells(query), want, "{query}");
    }
}

#[test]
fn top_level_optional_reader_rules() {
    for (query, want) in [
        (
            "(skill :id ?s) @t (skill :id (not ?s) (link :target ?s) @l)*",
            "quantifiers apply to patterns nested",
        ),
        (
            "(skill :id ?s) @t (skill :id (not ?s) (link :target ?s) @l)+",
            "quantifiers apply to patterns nested",
        ),
        (
            "(skill :id ?t) @a (skill :id ?t (link :target ?s) @l)? (skill :id ?s)? @b",
            "is bound in an optional pattern",
        ),
        (
            "(skill :id ?s) @u (skill (link :target ?s)? @l) @t",
            "is bound in an optional pattern",
        ),
        (
            "(skill :id ?s (link :target ?s) @l) (skill (heading) @h)?",
            "shares no variable with the first",
        ),
    ] {
        let e = read_error(query);
        assert!(e.message().contains(want), "{query}: {e:?}, want {want:?}");
    }
    for query in [
        "(skill)? @s",
        "(skill :id ?t) @a (skill :id ?s (link :target ?t) @l)? (not (skill :id ?s (heading)))",
    ] {
        let e = read_error(query);
        assert!(!e.message().contains("quantifiers apply"), "{query}: {e:?}");
    }
    for query in [
        "(skill :id ?s) @t (skill :id (not ?s) (link :target ?s) @l)?",
        r#"(skill :id ?t) @a (skill (link :target ?t) @l)? (not (skill :id ?t (heading :text "X")))"#,
    ] {
        Query::read(query, &schema(), None).unwrap_or_else(|e| panic!("{query}: {e}"));
    }
}

#[test]
fn top_level_optional_bounded_by_max_bindings() {
    let text = format!("# A\n{}", "\npara.\n".repeat(400));
    let c = Corpus::new(&[("a", &[("SKILL.md", text.as_str())])], &[]);
    let query = c.read("(skill :id ?s (paragraph) @p) (skill :id ?s (paragraph) @q)?");
    assert!(matches!(query.run(&c.tree, &c.env), Err(RunError::TooMany)));
}

#[test]
fn impossible_ignores_optional_members() {
    let mut env = Environment::new(UNIX_EPOCH);
    env.params = BTreeMap::from([("th".to_owned(), Value::Number(0.0))]);
    for (query, want) in [
        (
            "(skill :id ?s (paragraph :text ?t) @a) (skill :id ?s (paragraph :text (near ?t $th)) @b)?",
            false,
        ),
        (
            "(skill :id ?s (paragraph :text ?t) @a) (skill :id ?s (paragraph :text (near ?t $th)) @b)",
            true,
        ),
    ] {
        let query = Query::read(query, &schema(), None).unwrap();
        assert_eq!(query.impossible(&env), want, "{}", query.source());
    }
}

#[test]
fn score_is_not_a_variable() {
    let e = read_error(
        "(paragraph :text ?t) @a (paragraph :text (near ?t 0.6 @score)) @b (paragraph :text ?score)? @c",
    );
    assert!(e.message().contains("?score appears only once"), "{e:?}");
}

#[test]
fn modules_export_defined_keys() {
    let shared = "(define :variety (mattr :prose $window))";
    let source = r#"
(import std)
(rule varied :message "{@v}" (file :variety (> 0.5) @v) @f)"#;
    let import = |_: &str| {
        Module::read(shared, &schema(), |_: &str| Err("no imports"))
            .map(|m| m.defines)
            .map_err(|e| e.to_string())
    };
    let module = Module::read(source, &schema(), import).unwrap();
    let query = &module.rules[0].query;
    assert!(query.prose());
    assert_eq!(
        module.rules[0].params(),
        BTreeMap::from([("window".to_owned(), ParamKind::Number)])
    );
    let twice = "(define :variety (mattr :prose 5)) (import std)";
    let error = Module::read(twice, &schema(), import).unwrap_err();
    assert!(error.message().contains(":variety"), "{}", error.message());
}

#[test]
fn read_module() {
    let shared = "(define (titled ?t) (section > (heading :text ?t)))";
    let source = r#"
(import std)
(define (usage-code ?lang) (section :id "usage" (code :lang ?lang)))
(rule bash-usage
  :severity error
  :message "{@c} is {?l}; use {$want}"
  (skill :id "a" (usage-code ?l) (code :lang ?l :text /top/) @c))
(rule usage :message "{@s}" (titled "Usage") @s)"#;
    let import = |name: &str| {
        if name != "std" {
            return Err(format!("no module {name}"));
        }
        Module::read(shared, &schema(), |_: &str| Err("no imports"))
            .map(|m| m.defines)
            .map_err(|e| e.to_string())
    };
    let module = Module::read(source, &schema(), import).unwrap();
    assert_eq!(module.rules.len(), 2);
    assert_eq!(module.imports, ["std"]);
    let rule = &module.rules[0];
    assert_eq!(rule.id.as_str(), "bash-usage");
    assert_eq!(rule.severity, crate::lint::Severity::Error);
    assert_eq!(
        rule.params(),
        BTreeMap::from([("want".to_owned(), ParamKind::Text)])
    );
    let c = fixture();
    let mut env = c.env.clone();
    env.params = BTreeMap::from([("want".to_owned(), Value::Text("go".to_owned()))]);
    let rows = rule.query.run(&c.tree, &env).unwrap();
    assert_eq!(rows.len(), 1);
    let code = c.node(&hits(&rows[0], "c")[0]).unwrap();
    assert_eq!(code.node().text, "echo top\n");
    assert_eq!(module.rules[1].query.run(&c.tree, &c.env).unwrap().len(), 2);
}

#[test]
fn read_module_errors() {
    for (source, want) in [
        (r#"(rule Bad :message "m" (heading))"#, "lowercase letters"),
        ("(rule r (heading))", "needs a :message"),
        (r#"(rule r :message "{@x}" (heading) @h)"#, "uses @x"),
        (
            r#"(rule r :message "m" :at @x (heading) @h)"#,
            "points at @x",
        ),
        (
            r#"(define (loop ?a) (loop ?a)) (rule r :message "m" (loop "x") @h)"#,
            "is a recursive define of values, so it takes no quantifier or capture",
        ),
        (
            r#"(define (one ?a) (heading :text ?a)) (rule r :message "m" (one) @h)"#,
            "takes 1 arguments, got 0",
        ),
        ("(define (heading) (code)) ", "cannot name a pattern"),
        ("(define (paragraph) (code)) ", "cannot name a pattern"),
        ("(query (heading))", "unknown module form"),
        ("(import other)", "no module other"),
    ] {
        let e = module_error(source);
        assert!(
            e.to_string().contains(want),
            "{source}: {e:?}, want {want:?}"
        );
    }
}

#[test]
fn rule_rows_differ_by_printed_variables() {
    let source =
        format!(r#"(rule missing-axis :message "no {{?axis}} row" :at @s {MISSING_AXIS})"#);
    let module = Module::read(&source, &schema(), |_: &str| Err("no imports")).unwrap();
    let c = Corpus::new(
        &[(
            "a",
            &[(
                "SKILL.md",
                "# A\n\n## Conventions\n\n| Axis | Rule |\n| --- | --- |\n| Naming | Say it. |\n",
            )],
        )],
        &[],
    );
    let mut env = c.env.clone();
    env.data = axes();
    let rows = module.rules[0].query.run(&c.tree, &env).unwrap();
    let mut axes: Vec<&str> = rows.iter().map(|r| r.vars["axis"].as_str()).collect();
    axes.sort_unstable();
    assert_eq!(axes, ["Effects", "Errors"]);
}

#[test]
fn optional_relation_target_falls_back_per_row() {
    let c = chained();
    let cases: &[(&str, &[&str])] = &[
        (
            "(skill (inbound (skill)? @from)) @s",
            &["from= s=a", "from=a s=b", "from=a s=c", "from=b s=c"],
        ),
        (
            "(skill (from (link)? @l)) @s",
            &["l= s=a", "l= s=c", "l=b s=b"],
        ),
        (
            "(skill (reaches (skill)? @t)) @s",
            &["t= s=c", "t=b s=a", "t=c s=a", "t=c s=b"],
        ),
        (
            "(link (to (section)? @t)) @l",
            &["t= l=b", "t=usage l=c#usage"],
        ),
        (
            "(skill (from (link)* @l)) @s",
            &["l= s=a", "l= s=c", "l=b s=b"],
        ),
    ];
    for (query, want) in cases {
        assert_eq!(c.idents(query), *want, "{query}");
    }
}

#[test]
fn optional_sibling_falls_back_per_row() {
    assert_eq!(
        self_linked().idents("(skill :id ?x (link :target (not ?x))? @l) @s"),
        ["l= s=a", "l= s=c", "l=a s=b", "l=c#usage s=b"]
    );
}

#[test]
fn top_level_repeat_hint() {
    for query in ["(code)+ @c", "(code)* @c"] {
        assert!(
            read_error(query).hint().is_some_and(|h| !h.is_empty()),
            "{query}"
        );
    }
}

#[test]
fn submatches_bind_variables() {
    let tree = Markdown::new().parse(&Arc::new(crate::tree::Source::new(
        "a.md",
        "Use `$review`, `@scout`, `plain` and `$git`.\n",
    )));
    let source = r#"
(define (sigiled @r ?sigil ?name) (code :ticks 1 :matches /^(?<sigil>[$@])(?<name>[a-z]+)$/) @r)
(rule all :message "{?s}{?n}" (sigiled @r ?s ?n))
(rule skills :message "{?n}" (sigiled @r "$" ?n))
(rule pair :message "{?n}" (code :matches /^\$(?<n>[a-z]+)$/) @a (paragraph :text (contains ?n)) @p)"#;
    let module = Module::read(source, &schema(), |_: &str| Err("no imports")).unwrap();
    let env = Environment::new(UNIX_EPOCH);
    let want = ["$review @scout $git", "review git", "review git"];
    for (rule, want) in module.rules.iter().zip(want) {
        let rows = rule.query.run(&tree, &env).unwrap();
        let got: Vec<String> = rows
            .iter()
            .map(|row| {
                let var = |name: &str| row.vars.get(name).cloned().unwrap_or_default();
                format!("{}{}", var("s"), var("n"))
            })
            .collect();
        assert_eq!(got.join(" "), want, "rule {}", rule.id);
    }
}

#[test]
fn submatch_errors() {
    for (source, want) in [
        (
            r#"(rule r :message "m" (code :matches /(?<x>a)/) @c)"#,
            "?x appears only once",
        ),
        (
            r#"(rule r :message "m" (code :text (not /(?<x>a)/) :lang ?x) @c)"#,
            "cannot bind ?x",
        ),
        (
            r#"(define (d @c ?x) (code :matches /(?<x>a)/) @c) (rule r :message "m" (d @c (heading)))"#,
            "takes a ?variable or a value",
        ),
    ] {
        let e = module_error(source);
        assert!(
            e.to_string().contains(want),
            "{source}: {e:?}, want {want:?}"
        );
    }
}

#[test]
fn table_rows_and_cells() {
    let c = tabled();
    for (query, want) in [
        (
            "(table (row :header true) @r)",
            "r=| Axis | Rule |\nr=| Invariant | Check |",
        ),
        (
            r#"(section :title "Invariants" (table (row (cell :column "Check" :text "")) @r))"#,
            "r=| Lines exact |  |",
        ),
        (
            "(row :index 1 (cell :index 0) @c)",
            "c=Errors\nc=Rows bound",
        ),
        (
            r#"(row :header false (cell :column "Axis") @c)"#,
            "c=Errors",
        ),
        (
            r#"(cell :column "Check" (code :inline true) @k)"#,
            "k=go test",
        ),
        (r#"(row :contains "wrap") @r"#, "r=| Errors | Wrap them. |"),
        (
            "(table :matches /Rows bound/) @t",
            "t=| Invariant | Check |\n| --- | --- |\n| Rows bound | `go test` |\n| Lines exact |  |",
        ),
    ] {
        assert_eq!(c.texts_of(query).join("\n"), want, "{query}");
    }
}

#[test]
fn table_cell_lines() {
    let c = tabled();
    let rows = c.run(r#"(row (cell :column "Check" :text "") @c) @r"#);
    assert_eq!(rows.len(), 1);
    let at = |name: &str| {
        let node = c.node(&hits(&rows[0], name)[0]).unwrap().node();
        let position = node.position.as_ref().unwrap();
        (position.line(), position.column())
    };
    assert_eq!((at("r"), at("c")), ((14, 1), (14, 18)));
}

#[test]
fn data_rows_and_table_rows_stay_apart() {
    let c = tabled();
    let mut env = c.env.clone();
    env.data = axes();
    for (query, want) in [
        (
            r#"(row :table "axes" :value ?v) @d (cell :text ?v) @c"#,
            "d= c=Errors",
        ),
        (
            "(row :header false) @r",
            "r=| Errors | Wrap them. |\nr=| Rows bound | `go test` |\nr=| Lines exact |  |",
        ),
    ] {
        let rows = c.run_with(query, &env);
        assert_eq!(c.texts(query, &rows).join("\n"), want, "{query}");
    }
}

#[test]
fn table_keys() {
    for (query, message, hint) in [
        (
            r#"(cell :colum "Axis")"#,
            "cell has no key :colum",
            "did you mean column?",
        ),
        (
            "(row :headr true)",
            "row has no key :headr",
            "did you mean header?",
        ),
    ] {
        let e = read_error(query);
        assert!(
            e.message().contains(message) && e.hint().unwrap_or_default().contains(hint),
            "{query}: {e:?}"
        );
    }
}

#[test]
fn core_schema_rejects_the_unit_a_caller_registers() {
    let e = Query::read("(skill :id ?s) @k", &Schema::core(), None).unwrap_err();
    assert_eq!(e.kind(), ReadErrorKind::UnknownType);
    let c = chained();
    let rows = c.run(r#"(skill :id "a" (reaches (skill :id ?s @s) @k))"#);
    let reached: Vec<&str> = rows.iter().map(|r| r.vars["s"].as_str()).collect();
    assert_eq!(reached, ["b", "c"]);
}

#[test]
fn a_caller_file_key_stays_an_attribute() {
    let mut tree = Markdown::new().parse(&Arc::new(crate::tree::Source::new("docs/a.md", "# A\n")));
    let root = tree.root().id();
    tree.node_mut(root)
        .unwrap()
        .attrs
        .insert("file".to_owned(), "physical/a.md".to_owned());
    let query = Query::read(
        r#"(file :file "physical/a.md" :position ?p @p) @f"#,
        &schema(),
        None,
    )
    .unwrap();
    let rows = query.run(&tree, &Environment::new(UNIX_EPOCH)).unwrap();
    assert_eq!(rows[0].captures["f"], Capture::Nodes(vec![Hit::Node(root)]));
    assert_eq!(
        rows[0].value("p"),
        Some(&Value::Text("docs/a.md\u{0}000000000".to_owned()))
    );
    let position = Query::read("(heading :position ?p @p) @h", &schema(), None).unwrap();
    let rows = position.run(&tree, &Environment::new(UNIX_EPOCH)).unwrap();
    assert_eq!(
        rows[0].value("p"),
        Some(&Value::Text("docs/a.md\u{0}000000000".to_owned()))
    );
}

#[test]
fn positions_and_lines_read_origins() {
    let text = "---\ntitle: Parity guide\ntags: [query, tree]\nversion: 3\n---\n\n# Guide\n\nIntro.\n\n## Install\n\nA second install section with a longer paragraph that spans\ntwo source lines.\n";
    let tree = Markdown::new().parse(&Arc::new(crate::tree::Source::new("docs/guide.md", text)));
    let query = Query::read(
        "(section :position ?p @pos :lines ?l @lines) @s",
        &schema(),
        Some("-@pos"),
    )
    .unwrap();
    let rows = query.run(&tree, &Environment::new(UNIX_EPOCH)).unwrap();
    let got: Vec<(String, String)> = rows
        .iter()
        .map(|r| (r.vars["p"].clone(), r.vars["l"].clone()))
        .collect();
    assert_eq!(
        got,
        [
            ("docs/guide.md\u{0}000000017".to_owned(), "4".to_owned()),
            ("docs/guide.md\u{0}000000000".to_owned(), "8".to_owned()),
        ]
    );
}

#[test]
#[expect(clippy::disallowed_methods, reason = "runs a query on two threads")]
fn runs_share_one_tree_across_threads() {
    let c = fixture();
    let query =
        c.read("(skill :id ?x (heading :text ?t) @h1) (skill :id (not ?x) (heading :text ?t) @h2)");
    let before = c.tree.clone();
    let rows = std::thread::scope(|scope| {
        let runs: Vec<_> = (0..2)
            .map(|_| scope.spawn(|| query.run(&c.tree, &c.env).unwrap()))
            .collect();
        runs.into_iter()
            .map(|run| run.join().unwrap())
            .collect::<Vec<_>>()
    });
    assert_eq!(rows[0], rows[1]);
    assert_eq!(rows[0].len(), 2);
    assert_eq!(c.tree, before);
}

#[test]
fn regexps_follow_the_regex_crate() {
    let tree = Markdown::new().parse(&Arc::new(crate::tree::Source::new(
        "a.md",
        "Digits ٣ here.\n\nWord café.\n\nPlain x.\n",
    )));
    let env = Environment::new(UNIX_EPOCH);
    let count = |query: &str| {
        Query::read(query, &Schema::core(), None)
            .unwrap_or_else(|e| panic!("{query}: {e}"))
            .run(&tree, &env)
            .unwrap()
            .len()
    };
    assert_eq!(count(r"(paragraph :matches /\d/)"), 1);
    assert_eq!(count(r"(paragraph :matches /(?-u:\d)/)"), 0);
    assert_eq!(count(r"(paragraph :matches /caf\w\b/)"), 1);
    assert_eq!(count(r"(paragraph :matches /[a-z&&[^aeiou]]\./)"), 1);
    assert_eq!(count(r"(paragraph :matches /\<Plain\>/)"), 1);
    for unsupported in [
        r"(paragraph :matches /\Qa.b\E/)",
        r"(paragraph :matches /\C/)",
    ] {
        let e = Query::read(unsupported, &Schema::core(), None).unwrap_err();
        assert!(
            e.message().starts_with("invalid regular expression"),
            "{unsupported}"
        );
    }
}

#[test]
fn placeholders_name_sigils_and_keys() {
    let found = placeholders("{@swap.key} is {?old}, not {$x}; {@a.b.c} {bad} {@}");
    let got: Vec<(Sigil, &str, Option<&str>)> =
        found.iter().map(|p| (p.sigil, p.name, p.key)).collect();
    assert_eq!(
        got,
        [
            (Sigil::Capture, "swap", Some("key")),
            (Sigil::Var, "old", None),
            (Sigil::Param, "x", None),
            (Sigil::Capture, "a", Some("b.c")),
        ]
    );
    assert_eq!(found[0].span, 0..11);
}

fn skill_spec() -> SchemaSpec {
    SchemaSpec {
        types: vec![TypeSpec {
            name: "skill".to_owned(),
            keys: vec!["id".to_owned(), "package".to_owned()],
        }],
        keys: BTreeMap::from([("file".to_owned(), BTreeSet::from(["file".to_owned()]))]),
        unit: Some(Unit {
            kind: "skill".to_owned(),
            id_key: "id".to_owned(),
            qualifier_key: Some("package".to_owned()),
        }),
        ..SchemaSpec::default()
    }
}

#[test]
fn relations_need_a_unit() {
    for query in [
        "(link (to (section) @t)) @l",
        "(file (reaches (file)) @f)",
        "(file (not (inbound (file)))) @f",
    ] {
        let Err(e) = Query::read(query, &Schema::core(), None) else {
            panic!("{query}: read, want an error");
        };
        assert_eq!(e.kind(), ReadErrorKind::NoUnit, "{query}");
        assert!(e.message().contains("the schema has none"), "{e}");
    }
}

#[test]
fn core_schema_knows_no_unit_and_no_skill() {
    let core = Schema::core();
    assert!(core.unit().is_none());
    assert!(!core.has_type("skill"));
    assert!(core.has_key("heading", "level"));
    assert!(core.has_key("paragraph", "dynamic"));
    assert!(!core.has_key("link", "exists"));
    assert!(core.has_key("directive", "anything"));
}

#[test]
fn a_caller_registers_the_unit_and_its_keys() {
    let schema = Schema::new(skill_spec()).unwrap();
    assert!(schema.has_key("skill", "package"));
    assert!(schema.has_key("file", "file"));
    assert_eq!(schema.unit().map(|u| u.kind.as_str()), Some("skill"));
}

#[test]
fn registering_a_core_type_again_fails() {
    let spec = SchemaSpec {
        types: vec![TypeSpec {
            name: "heading".to_owned(),
            keys: vec![],
        }],
        ..SchemaSpec::default()
    };
    assert_eq!(
        Schema::new(spec),
        Err(SchemaError::DuplicateType("heading".to_owned()))
    );
}

#[test]
fn keys_and_unit_must_name_known_types() {
    let mut spec = skill_spec();
    spec.types.clear();
    spec.keys.clear();
    assert_eq!(
        Schema::new(spec),
        Err(SchemaError::UnknownType("skill".to_owned()))
    );
}

#[test]
fn values_print_like_henia() {
    assert_eq!(Value::Number(3.0).to_string(), "3");
    assert_eq!(Value::Number(0.25).to_string(), "0.25");
    assert_eq!(Value::Text("x".to_owned()).to_string(), "x");
}

fn files(docs: &[(&str, &str)]) -> Tree {
    let trees = docs.iter().map(|(file, text)| {
        let mut tree = Markdown::new().parse(&Arc::new(crate::tree::Source::new(*file, *text)));
        let root = tree.root().id();
        if let Some(node) = tree.node_mut(root) {
            node.attrs.insert("path".to_owned(), (*file).to_owned());
        }
        tree
    });
    crate::lint::Corpus::new(trees, Environment::new(UNIX_EPOCH))
        .unwrap()
        .tree
}

fn texts(rows: &[Row], tree: &Tree, capture: &str) -> Vec<String> {
    rows.iter()
        .filter_map(|row| match row.captures.get(capture) {
            Some(Capture::Nodes(hits)) => match hits.first() {
                Some(Hit::Node(id)) => tree.get(*id).map(|n| n.node().text.clone()),
                _ => None,
            },
            _ => None,
        })
        .collect()
}

#[test]
fn comparisons_take_arithmetic_over_variables() {
    let tree = files(&[(
        "a.md",
        "# A\n\n## B\n\n#### Skipped\n\n### C\n\n##### Deep\n",
    )]);
    let query = Query::read(
        "(section :level ?a > (section :level (> (+ ?a 1))) @s)",
        &Schema::core(),
        None,
    )
    .unwrap();
    let rows = query.run(&tree, &Environment::new(UNIX_EPOCH)).unwrap();
    let titles: Vec<String> = texts(&rows, &tree, "s")
        .iter()
        .map(|text| text.lines().next().unwrap_or_default().to_owned())
        .collect();
    assert_eq!(titles.len(), 2, "{titles:?}");
    for (source, message) in [
        ("(heading :level (> (+ 1 2))) @h", "a constant"),
        ("(heading :level (* ?a)) @h", "at least 2 arguments"),
    ] {
        let error = Query::read(source, &Schema::core(), None).unwrap_err();
        assert!(error.message().contains(message), "{source}: {error:?}");
    }
}

#[test]
fn recursive_defines_derive_facts_to_a_fixpoint() {
    let tree = files(&[
        ("a.md", "# A\n\n[b](b.md)\n"),
        ("b.md", "# B\n\n[c](c.md)\n"),
        ("c.md", "# C\n\nEnd.\n"),
    ]);
    let defines = "(define (reach ?a ?b) (file :path ?a (link :url ?b))) \
                   (define (reach ?a ?b) (file :path ?a (link :url ?m)) (reach ?m ?b))";
    let read = |query: &str| Query::read(&format!("{defines} {query}"), &Schema::core(), None);
    let query = read(r#"(file :path ?p) @f (reach ?p "c.md")"#).unwrap();
    let rows = query.run(&tree, &Environment::new(UNIX_EPOCH)).unwrap();
    let reached: Vec<&str> = rows.iter().map(|row| row.vars["p"].as_str()).collect();
    assert_eq!(reached, ["a.md", "b.md"]);
    for (source, message) in [
        ("(section (reach ?a ?b)) @s", "called at the top level"),
        (
            "(file :path ?a) @f (reach ?a ?b) @r",
            "takes no quantifier or capture",
        ),
    ] {
        let error = read(source).unwrap_err();
        assert!(error.message().contains(message), "{source}: {error:?}");
    }
    let negated = "(define (odd ?a) (file :path ?a) (not (odd ?a))) (file :path ?p) @f (odd ?p)";
    let error = Query::read(negated, &Schema::core(), None).unwrap_err();
    assert!(error.message().contains("still growing"), "{error:?}");
}

#[test]
fn edits_change_the_file_text_past_the_frontmatter() {
    let text = "---\ntitle: T\n---\n\n# Guide\n\n## SETUP\n\nRun it.\n";
    let tree = files(&[("a.md", text)]);
    let query = Query::read(
        r#"(heading :level ?l :text ?t) @h (replace @h "{?l|times:#} {?t|capitalize}")"#,
        &Schema::core(),
        None,
    )
    .unwrap();
    let env = Environment::new(UNIX_EPOCH);
    let rows = query.run(&tree, &env).unwrap();
    let changes = query.changes(&rows, &tree, &env.params).unwrap();
    let edited = crate::edit::apply(text, &changes).unwrap();
    assert_eq!(
        edited,
        "---\ntitle: T\n---\n\n# Guide\n\n## Setup\n\nRun it.\n"
    );
    let error = Query::read(r#"(heading) @h (replace @x "y")"#, &Schema::core(), None).unwrap_err();
    assert!(error.message().contains("captures no node"), "{error:?}");
}

#[test]
fn division_follows_an_open_paren_and_hash_quotes_hold_slashes() {
    let tree = files(&[(
        "a.md",
        "# A\n\n[x](https://example.com/a) and [y](docs/b.md)\n\n## B\n\n#### D\n",
    )]);
    let env = Environment::new(UNIX_EPOCH);
    let count = |source: &str| {
        let query = Query::read(source, &Schema::core(), None).unwrap();
        query.run(&tree, &env).unwrap().len()
    };
    assert_eq!(
        count("(heading :level ?a) @h (heading :level (/ ?a 2)) @half"),
        2
    );
    assert_eq!(
        count("(heading :level ?a) @h (heading :level (> (/ ?a 0))) @g"),
        0
    );
    assert_eq!(count(r#"(link :url #"^https://example\.com/") @l"#), 1);
    assert_eq!(count(r#"(link :url #"^docs/") @l"#), 1);
    assert_eq!(count(r"(link :url /^https:\/\//) @l"), 1);
    let error = Query::read(r#"(link :url #"^docs/) @l"#, &Schema::core(), None).unwrap_err();
    assert!(error.message().contains("unterminated"), "{error:?}");
}

#[test]
fn backtick_strings_hold_their_text_as_written() {
    for (string, text) in [
        (r#"`"a" or "b"`"#, r#""a" or "b""#),
        (r"`a\n\`", r"a\n\"),
        ("`a``b`", "a``b"),
        ("``a`b``", "a`b"),
        ("`` `a` ``", "`a`"),
        ("`  a  `", " a "),
        ("` a`", " a"),
        ("`  `", "  "),
        ("`ä\n b`", "ä\n b"),
    ] {
        assert_eq!(
            edited("# A\n", &format!("(heading) @h (replace @h {string})")),
            format!("{text}\n"),
            "{string}"
        );
    }
    assert_eq!(
        edited("# A\n", r#"(heading :text ?t) @h (replace @h `"{?t}"`)"#),
        "\"A\"\n"
    );
}

fn edited(text: &str, source: &str) -> String {
    let tree = files(&[("a.md", text)]);
    let query = Query::read(source, &Schema::core(), None).unwrap();
    let env = Environment::new(UNIX_EPOCH);
    let rows = query.run(&tree, &env).unwrap();
    let changes = query.changes(&rows, &tree, &env.params).unwrap();
    crate::edit::apply(text, &changes).unwrap()
}

#[test]
fn edits_on_items_and_quotes_include_their_markers() {
    let list = "- one\n- two\n";
    assert_eq!(
        edited(list, r#"(item :text "one") @i (insert-before @i "* ")"#),
        "* - one\n- two\n"
    );
    assert_eq!(
        edited(list, r#"(item :text "one") @i (delete @i)"#),
        "- two\n"
    );
    assert_eq!(
        edited("1. one\n2. two\n", r#"(item :text "one") @i (delete @i)"#),
        "2. two\n"
    );
    assert_eq!(
        edited("Intro.\n\n> Quoted.\n\nAfter.\n", "(quote) @q (delete @q)"),
        "Intro.\n\nAfter.\n"
    );
}

#[test]
fn edits_on_lists_include_their_first_marker() {
    let list = "- one\n- two\n";
    assert_eq!(
        edited(
            "Intro.\n\n- one\n- two\n\nAfter.\n",
            "(list) @l (delete @l)"
        ),
        "Intro.\n\nAfter.\n"
    );
    assert_eq!(edited(list, r#"(list) @l (replace @l "- new")"#), "- new\n");
    assert_eq!(
        edited(list, r#"(list) @l (insert-before @l "X")"#),
        "X- one\n- two\n"
    );
    assert_eq!(
        edited("1. one\n2. two\n", r#"(list) @l (replace @l "1. new")"#),
        "1. new\n"
    );
    assert_eq!(
        edited("> - one\n> - two\n", r#"(list) @l (replace @l "- new")"#),
        "> - new\n"
    );
    assert_eq!(
        edited("> - one\n> - two\n", r#"(list) @l (insert-before @l "X")"#),
        "> X- one\n> - two\n"
    );
}

#[test]
fn edits_on_headings_include_their_marker() {
    assert_eq!(
        edited("Intro.\n\n# Title\n\nBody.\n", "(heading) @h (delete @h)"),
        "Intro.\n\nBody.\n"
    );
    assert_eq!(
        edited(
            "# Title\n\nBody.\n",
            r###"(heading) @h (replace @h "## New")"###
        ),
        "## New\n\nBody.\n"
    );
    assert_eq!(
        edited(
            "# Title\n\nBody.\n",
            r#"(heading) @h (insert-before @h "X")"#
        ),
        "X# Title\n\nBody.\n"
    );
    assert_eq!(
        edited("- # G\n", r##"(heading) @h (replace @h "# X")"##),
        "- # X\n"
    );
    assert_eq!(
        edited("- # G\n", r#"(heading) @h (insert-before @h "X")"#),
        "- X# G\n"
    );
    assert_eq!(
        edited("> # H\n", r##"(heading) @h (replace @h "# X")"##),
        "> # X\n"
    );
    assert_eq!(
        edited("> # H\n", r#"(heading) @h (insert-before @h "X")"#),
        "> X# H\n"
    );
    assert_eq!(
        edited("> Title\n> =====\n", r##"(heading) @h (replace @h "# T")"##),
        "> # T\n"
    );
}

#[test]
fn edits_on_setext_headings_include_their_underline() {
    assert_eq!(
        edited(
            "Title\n=====\n\nBody.\n",
            r##"(heading) @h (replace @h "# Title")"##
        ),
        "# Title\n\nBody.\n"
    );
    assert_eq!(
        edited("Intro.\n\nSub\n---\n\nBody.\n", "(heading) @h (delete @h)"),
        "Intro.\n\nBody.\n"
    );
}

#[test]
fn arithmetic_compares_equal_as_numbers() {
    let tree = files(&[(
        "a.md",
        "---\none: \"1\"\none-again: \"1.0\"\nnan: \"NaN\"\nnan-again: \"NaN\"\nzero: \"0\"\nminus-zero: \"-0\"\n---\n\n# A\n",
    )]);
    let env = Environment::new(UNIX_EPOCH);
    let equal = |a: &str, b: &str| {
        let source =
            format!(r#"(entry :key "{a}" :value ?x) @a (entry :key "{b}" :value (+ ?x 0)) @b"#);
        let query = Query::read(&source, &Schema::core(), None).unwrap();
        !query.run(&tree, &env).unwrap().is_empty()
    };
    assert!(equal("one", "one-again"));
    assert!(!equal("nan", "nan-again"), "NaN equals nothing");
    assert!(equal("zero", "minus-zero"), "-0 equals 0");
}

#[test]
fn edit_templates_name_only_known_variables_and_params() {
    let tree = files(&[("a.md", "# Guide\n")]);
    let env = Environment::new(UNIX_EPOCH);
    let read = |source: &str| Query::read(source, &Schema::core(), None);
    assert!(read(r#"(heading :level ?l) @h (replace @h "{?l|times:#} X")"#).is_ok());
    let error = read(r#"(heading :level ?l) @h (replace @h "{?l|times:#} {?tilte}")"#).unwrap_err();
    assert!(error.message().contains("tilte"), "{error:?}");
    let param = read(r#"(heading :level ?l) @h (replace @h "{?l|times:#} {$tilte}")"#);
    assert!(
        param.is_err() || param.unwrap().run(&tree, &env).is_err(),
        "an unset $tilte must not blank the heading"
    );
}

#[test]
fn source_placeholder_renders_node_bytes() {
    let text = "---\ntitle: T\n---\n\n# Doc\n\n## Target\n\nStays.\n\n## Move\n\n- Moved *item*.\n";
    assert_eq!(
        edited(
            text,
            r#"(file (heading :text "Target") @t (section :title "Move") @s) (delete @s) (insert-after @t "\n\n{@s.source}")"#
        ),
        "---\ntitle: T\n---\n\n# Doc\n\n## Target\n\n## Move\n\n- Moved *item*.\n\nStays.\n"
    );

    let file = "---\ntitle: T\n---\n\n# A\n";
    let tree = files(&[("a.md", file)]);
    let mut env = Environment::new(UNIX_EPOCH);
    env.data = BTreeMap::from([("paths".to_owned(), Table::List(vec!["a.md".to_owned()]))]);
    let query = Query::read(
        r#"(file :path ?p (heading) @h) @f (row :table "paths" :value ?p) @r (insert-after @h "[{@f.source}|{@r.source}]")"#,
        &Schema::core(),
        None,
    )
    .unwrap();
    let rows = query.run(&tree, &env).unwrap();
    let changes = query.changes(&rows, &tree, &env.params).unwrap();
    assert_eq!(
        crate::edit::apply(file, &changes).unwrap(),
        "---\ntitle: T\n---\n\n# A[---\ntitle: T\n---\n\n# A\n|]\n",
        "a file renders its whole text, a data row nothing"
    );
}

#[test]
fn source_is_shared_by_every_node_of_a_file() {
    let text =
        "---\ntitle: Parity guide\ntags: [query, tree]\nversion: 3\n---\n\n# Guide\n\nIntro.\n";
    let source = Arc::new(crate::tree::Source::new("docs/guide.md", text));
    let tree = Markdown::new().parse(&source);
    let root = tree.root();
    for node in std::iter::once(root).chain(root.descendants()) {
        let origin = &node.node().origin;
        let held: &crate::tree::Source = origin.source();
        assert!(
            std::ptr::eq(held, Arc::as_ptr(&source)),
            "{} holds a copy of the file's source",
            node.node().kind
        );
        assert_eq!(origin.file(), "docs/guide.md");
    }
    let heading = root
        .descendants()
        .find(|n| n.node().kind == "heading")
        .unwrap();
    let at = heading.node().origin.position().unwrap();
    assert_eq!(
        (at.span(), at.line(), at.end_line(), at.column()),
        (60..67, 7, 7, 3)
    );
}

#[test]
fn plan_rewrites_each_changed_file_once_against_its_source() {
    let env = Environment::new(UNIX_EPOCH);
    let changes = |tree: &Tree, source: &str| {
        let query = Query::read(source, &Schema::core(), None).unwrap();
        let rows = query.run(tree, &env).unwrap();
        query.changes(&rows, tree, &env.params).unwrap()
    };
    let tree = files(&[("a.md", "# One\n"), ("b.md", "# Two\n\n# Three\n")]);
    let rewrites =
        crate::edit::plan(&changes(&tree, r##"(heading) @h (replace @h "# One")"##)).unwrap();
    let got: Vec<(&str, &str, &str)> = rewrites
        .iter()
        .map(|r| (r.source.name(), r.source.text(), r.text.as_str()))
        .collect();
    assert_eq!(got, [("b.md", "# Two\n\n# Three\n", "# One\n\n# One\n")]);

    let replace = r##"(heading) @h (replace @h "# Z")"##;
    let mut stale = changes(&files(&[("a.md", "# A\n")]), replace);
    stale.extend(changes(&files(&[("a.md", "# B\n")]), replace));
    assert!(
        matches!(
            crate::edit::plan(&stale),
            Err(crate::edit::EditError::ConflictingSources { file }) if file == "a.md"
        ),
        "two texts of a.md must not merge into one rewrite"
    );
}

fn assert_points_into(query: &str, template: &str, error: &ReadError) {
    let start = query
        .find(template)
        .unwrap_or_else(|| panic!("{query} lacks {template}"));
    assert!(
        (start..start + template.len()).contains(&error.offset())
            && error.hint().is_some_and(|hint| !hint.is_empty()),
        "{query}: {:?} / {:?} at {}, want a hint and an offset in {}..{}",
        error.message(),
        error.hint(),
        error.offset(),
        start,
        start + template.len(),
    );
}

fn rewritten(docs: &[(&str, &str)], source: &str) -> BTreeMap<String, String> {
    let tree = files(docs);
    let query = Query::read(source, &Schema::core(), None).unwrap_or_else(|e| panic!("{e}"));
    let env = Environment::new(UNIX_EPOCH);
    let rows = query.run(&tree, &env).unwrap();
    let changes = query.changes(&rows, &tree, &env.params).unwrap();
    crate::edit::plan(&changes)
        .unwrap()
        .into_iter()
        .map(|r| (r.source.name().to_owned(), r.text))
        .collect()
}

mod expression_placeholders {
    use super::*;

    #[test]
    fn edit_templates_compute_arithmetic_over_variables_and_params() {
        assert_eq!(
            edited(
                "## Two\n\n### Three\n",
                r#"(heading :level ?l :text ?t) @h (replace @h "{(- ?l 1)|times:#} {?t}")"#
            ),
            "# Two\n\n## Three\n",
            "each heading loses one #"
        );

        let text = "## Two\n\n### Three\n";
        let tree = files(&[("a.md", text)]);
        let query = Query::read(
            r#"(heading :level ?l) @h (insert-after @h " {(+ (* ?l 2) $bump)} {(/ ?l 2)} [{(/ ?l 0)}]")"#,
            &Schema::core(),
            None,
        )
        .unwrap_or_else(|e| panic!("{e}"));
        let mut env = Environment::new(UNIX_EPOCH);
        env.params = BTreeMap::from([("bump".to_owned(), Value::Number(1.0))]);
        let rows = query.run(&tree, &env).unwrap();
        let changes = query.changes(&rows, &tree, &env.params).unwrap();
        assert_eq!(
            crate::edit::apply(text, &changes).unwrap(),
            "## Two 5 1 []\n\n### Three 7 1.5 []\n",
            "nested expressions and params compute, integral results print without a fraction, division by 0 renders empty"
        );
    }

    #[test]
    fn expression_placeholders_reject_unbound_variables_and_unknown_operators() {
        for (query, template, name) in [
            (
                r#"(heading) @h (replace @h "{(+ ?x 1)}")"#,
                r#""{(+ ?x 1)}""#,
                "?x",
            ),
            (
                r#"(heading :level ?l) @h (replace @h "{(% ?l 2)}")"#,
                r#""{(% ?l 2)}""#,
                "%",
            ),
        ] {
            let error = read_error(query);
            assert!(mentions(&error).contains(name), "{query}: {error:?}");
            assert_points_into(query, template, &error);
        }
    }
}

mod join_aggregate {
    use super::*;

    fn joined(tree: &Tree, source: &str, key: &str, out: &str) -> Vec<(String, Value)> {
        let query = Query::read(source, &Schema::core(), None).unwrap_or_else(|e| panic!("{e}"));
        let rows = query.run(tree, &Environment::new(UNIX_EPOCH)).unwrap();
        rows.iter()
            .map(|row| {
                (
                    row.vars.get(key).cloned().unwrap_or_default(),
                    row.value(out)
                        .cloned()
                        .unwrap_or_else(|| panic!("{source}: no @{out}")),
                )
            })
            .collect()
    }

    fn text(s: &str) -> Value {
        Value::Text(s.to_owned())
    }

    #[test]
    fn join_aggregate_lists_distinct_values_once_in_first_seen_order_as_text() {
        let tree = files(&[
            (
                "a.md",
                "[a](https://b.example/x) [b](https://a.example/) [c](https://b.example/x)\n",
            ),
            ("b.md", "[v](1.10)\n"),
        ]);
        assert_eq!(
            joined(
                &tree,
                "(file :path ?p (link :url ?u)) (group ?p (join ?u @urls))",
                "p",
                "urls"
            ),
            [
                (
                    "a.md".to_owned(),
                    text("https://b.example/x\nhttps://a.example/")
                ),
                ("b.md".to_owned(), text("1.10")),
            ]
        );
    }

    #[test]
    fn join_aggregate_renders_distinct_nodes_in_document_order() {
        let tree = files(&[(
            "a.md",
            "# Doc\n\n## Zeta\n\nSee [c](3) [a](1) [b](2).\n\n## Alpha\n\nNo links.\n",
        )]);
        assert_eq!(
            joined(
                &tree,
                r#"(section :level 2 :title ?t (link)? @l) @s (group (join @s "- {?t}" @toc))"#,
                "",
                "toc"
            ),
            [(String::new(), text("- Zeta\n- Alpha"))],
            "a section matched with three links joins once"
        );
        assert_eq!(
            joined(
                &tree,
                r#"(section :level 2 :title ?t (link)? @l) @s (group (join @s "{?t}" ", " @toc))"#,
                "",
                "toc"
            ),
            [(String::new(), text("Zeta, Alpha"))]
        );
        assert_eq!(
            joined(
                &tree,
                r#"(section :level 2 :title ?t (link)? @l) @s (group ?t (join @l "{@l.url}" @urls))"#,
                "t",
                "urls"
            ),
            [
                ("Zeta".to_owned(), text("3\n1\n2")),
                ("Alpha".to_owned(), text("")),
            ],
            "links join in document order; a group without links joins to the empty text"
        );
        assert_eq!(
            joined(
                &tree,
                "(section :level 2 :title ?t (link)? @l) @s (group ?t (join @l @raw))",
                "t",
                "raw"
            ),
            [
                ("Zeta".to_owned(), text("[c](3)\n[a](1)\n[b](2)")),
                ("Alpha".to_owned(), text("")),
            ],
            "a node item renders its source by default"
        );
    }

    #[test]
    fn join_aggregate_templates_read_only_what_the_item_determines() {
        for (query, template, name) in [
            (
                r#"(file (heading :level ?l) @x (paragraph) @x) (group (join @x "{?l}" @j))"#,
                r#""{?l}""#,
                "?l",
            ),
            (
                r#"[(heading :level ?x) @h (heading :text ?x) @h] (group (join @h "{?x}" @j))"#,
                r#""{?x}""#,
                "?x",
            ),
            (
                r#"(section :title ?t (link :url ?u) @l) @s (group (join @s "{?t} {?u}" @j))"#,
                r#""{?t} {?u}""#,
                "?u",
            ),
            (
                r#"(section (link) @l) @s (group (join @s "{@l.url}" @j))"#,
                r#""{@l.url}""#,
                "@l",
            ),
        ] {
            let error = read_error(query);
            assert!(mentions(&error).contains(name), "{query}: {error:?}");
            assert_points_into(query, template, &error);
        }
        let query = "(code :lang ?l) @c (group ?l (join @c @j (>= 1)))";
        let error = read_error(query);
        assert!(mentions(&error).contains("join"), "{query}: {error:?}");
        assert_points_into(query, "(>= 1)", &error);
    }
}

mod grouped_edits {
    use super::*;

    #[test]
    fn grouped_edits_render_once_per_target_node() {
        assert_eq!(
            rewritten(
                &[
                    ("a.md", "# A\n\n```\nx\n```\n\n```\ny\n```\n"),
                    ("b.md", "# B\n\nText.\n"),
                ],
                r#"(file (heading :level 1) @h (code :inline false)? @c) (group @h (count @c @n)) (insert-after @h "\n\n{@n} code blocks")"#,
            ),
            BTreeMap::from([
                (
                    "a.md".to_owned(),
                    "# A\n\n2 code blocks\n\n```\nx\n```\n\n```\ny\n```\n".to_owned()
                ),
                (
                    "b.md".to_owned(),
                    "# B\n\n0 code blocks\n\nText.\n".to_owned()
                ),
            ])
        );

        let toc = r#"(file (directive :name "toc") @m (section :level 2 :title ?t :id ?id) @s) (group @m (join @s "- [{?t}](#{?id})" @toc)) (replace @m ":::toc\n{@toc}\n:::")"#;
        let stale = "# Doc\n\n:::toc\nstale\n:::\n\n## One\n\nText.\n\n## Two\n\n## Three\n";
        let fresh = "# Doc\n\n:::toc\n- [One](#one)\n- [Two](#two)\n- [Three](#three)\n:::\n\n## One\n\nText.\n\n## Two\n\n## Three\n";
        assert_eq!(
            rewritten(&[("a.md", stale)], toc),
            BTreeMap::from([("a.md".to_owned(), fresh.to_owned())])
        );
        assert_eq!(
            rewritten(&[("a.md", fresh)], toc),
            BTreeMap::new(),
            "a second run changes nothing"
        );
    }

    #[test]
    fn grouped_edits_read_only_keys_aggregates_and_their_target() {
        for (query, template, name) in [
            (
                r#"(heading :level ?l) @h (group @h) (replace @h "{?l|times:#}")"#,
                r#""{?l|times:#}""#,
                "?l",
            ),
            (
                r#"(file (heading) @h (paragraph) @p) (group @h (count @p @n)) (replace @h "{@p.text}")"#,
                r#""{@p.text}""#,
                "@p",
            ),
        ] {
            let error = read_error(query);
            assert!(mentions(&error).contains(name), "{query}: {error:?}");
            assert_points_into(query, template, &error);
        }
    }
}

mod template_reading {
    use super::*;

    fn error_of(source: &str) -> ReadError {
        if source.starts_with("(rule") {
            module_error(source)
        } else {
            read_error(source)
        }
    }

    #[test]
    fn template_errors_point_at_their_placeholder_past_escapes() {
        let query =
            r#"(heading :level ?l) @h (group @h (count @h @n)) (insert-after @h "\n\n{?l}")"#;
        assert_eq!(read_error(query).offset(), query.find("{?l}").unwrap());
        for source in [
            r#"(heading :level ?l) @h (group @h (count @h @n)) (insert-after @h "PRE{?l}")"#,
            r#"(file (heading) @h (paragraph) @p) (group @h (count @p @n)) (replace @h "PRE{@p.text}")"#,
            r#"(heading :level ?l) @h (group @h (count @h @n)) (replace @h "PRE{(+ ?l 1)}")"#,
            r#"(section :title ?t (link :url ?u) @l) @s (group (join @s "PRE{?t} {?u}" @j))"#,
            r#"(section (link) @l) @s (group (join @s "PRE{@l.url}" @j))"#,
            r#"(heading :level ?l) @h (replace @h "PRE{(% ?l 2)}")"#,
            r#"(rule r :message "PRE{?t}" (heading :text ?t) @h (group @h (count @h @n)))"#,
        ] {
            let plain = error_of(&source.replace("PRE", "")).offset();
            let escaped = error_of(&source.replace("PRE", r"\n\t")).offset();
            assert_eq!(escaped, plain + 4, "{source}");
        }
    }

    #[test]
    fn template_errors_point_into_backtick_strings() {
        for string in ["`{?l}`", "``a`{?l}``", "`` `{?l}` ``"] {
            let query = format!(
                "(heading :level ?l) @h (group @h (count @h @n)) (insert-after @h {string})"
            );
            assert_eq!(
                read_error(&query).offset(),
                query.find("{?l}").unwrap(),
                "{query}"
            );
        }
    }

    #[test]
    fn grouped_rule_messages_read_only_group_keys_and_aggregates() {
        for (source, message, name) in [
            (
                r#"(rule r :message "dropped {?t} n={@n}" (heading :text ?t) @h (group @h (count @h @n)))"#,
                r#""dropped {?t} n={@n}""#,
                "?t",
            ),
            (
                r#"(rule r :message "lvl {(+ ?l 1)} n={@n}" (heading :level ?l) @h (group @h (count @h @n)))"#,
                r#""lvl {(+ ?l 1)} n={@n}""#,
                "?l",
            ),
        ] {
            let error = module_error(source);
            assert!(mentions(&error).contains(name), "{source}: {error:?}");
            assert_points_into(source, message, &error);
        }
        let kept = r#"(rule r :message "{?l} {(+ ?l 1)} n={@n} at {@h}" (heading :level ?l) @h (group ?l (count @h @n)))"#;
        assert!(
            Module::read(kept, &schema(), |name: &str| Err(format!(
                "no module {name}"
            )))
            .is_ok(),
            "{kept}"
        );
    }

    #[test]
    fn unclosed_expression_placeholders_are_read_errors() {
        for source in [
            r#"(heading :level ?l) @h (replace @h "\n{(+ ?l 1}")"#,
            r#"(heading :level ?l) @h (replace @h "{(+ ?l 1) }")"#,
            r#"(section :level ?l) @s (group (join @s "{(+ ?l 1}" @j))"#,
            r#"(rule r :message "{(+ ?l 1}" (heading :level ?l) @h)"#,
        ] {
            let error = error_of(source);
            assert_eq!(
                error.offset(),
                source.find("{(").unwrap(),
                "{source}: {error:?}"
            );
            assert!(
                error.hint().is_some_and(|hint| hint.contains("{(+ ?l 1)}")),
                "{source}: {error:?}"
            );
        }
    }

    #[test]
    fn source_placeholder_on_a_data_row_renders_empty() {
        let attrs = BTreeMap::from([
            ("source".to_owned(), "column".to_owned()),
            ("value".to_owned(), "v".to_owned()),
        ]);
        let row = Row {
            captures: BTreeMap::from([("r".to_owned(), Capture::Nodes(vec![Hit::Row(attrs)]))]),
            ..Row::default()
        };
        let tree = files(&[("a.md", "# A\n")]);
        assert_eq!(
            template::render("[{@r.source}|{@r.value}]", &row, &tree, &BTreeMap::new()).unwrap(),
            "[|v]"
        );
    }
}

#[test]
fn queries_say_whether_they_read_prose() {
    let reads = |query: &str| Query::read(query, &Schema::core(), None).unwrap().prose();
    for query in [
        "(sentence) @s",
        "(paragraph (emphasis)) @p",
        "(paragraph :prose /x/) @p",
        "(file :prosewords (> 3)) @f",
        "(heading (strong :lead \"true\")) @h",
        "(file (paragraph)? @p) @f (group @f (sum :prosewords @p @n))",
        "(file (not (sentence))) @f",
        "(define (said @s) (sentence) @s) (said @s)",
    ] {
        assert!(reads(query), "{query}");
    }
    for query in [
        "(paragraph > (link)) @p",
        "(file (paragraph)? @p) @f (group @f (sum :words @p @n))",
    ] {
        assert!(!reads(query), "{query}");
    }
}

#[test]
fn prose_keys_belong_to_their_types() {
    let error = read_error("(file :prose ?p) @f");
    assert!(error.message().contains("prose"), "{}", error.message());
    Query::read("(file :prosewords ?n @n)", &schema(), None).unwrap();
    Query::read("(sentence :index 0 :prose ?p @p) @s", &schema(), None).unwrap();
}

#[cfg(feature = "prose")]
mod prose_aggregates {
    use super::*;
    use crate::tree::Source;

    fn prose_corpus(text: &str) -> Tree {
        let mut tree = Tree::new(Node::new(
            CORPUS,
            Origin::within(&Arc::new(Source::new(CORPUS, "")), None),
        ));
        let root = tree.root().id();
        let file = Markdown::new()
            .with_prose()
            .parse(&Arc::new(Source::new("a.md", text)));
        tree.graft(root, file).unwrap();
        tree
    }

    fn rows(query: &str, text: &str, env: &Environment) -> Vec<Row> {
        let query = Query::read(query, &Schema::core(), None)
            .unwrap_or_else(|e| panic!("read {query:?}: {e}"));
        query.run(&prose_corpus(text), env).unwrap()
    }

    fn number(row: &Row, name: &str) -> Option<f64> {
        match row.value(name)? {
            Value::Number(n) => Some(*n),
            Value::Text(text) => text.parse().ok(),
        }
    }

    #[test]
    fn sentences_with_a_joined_word_repeat_only_where_a_sum_counts_them() {
        let mut env = Environment::new(october_fifth());
        let words = vec![("runs".to_owned(), "2".to_owned())];
        env.data = BTreeMap::from([("words".to_owned(), Table::Map(words))]);
        let text = "It runs. It runs again.\n\nIt stops.\n";
        let (sentence, row) = (
            "(file (sentence :prose (word ?w))) @f",
            r#"(row :table "words" :key ?w :value /.+/ @n) @r"#,
        );
        for joined in [format!("{sentence} {row}"), format!("{row} {sentence}")] {
            assert_eq!(rows(&joined, text, &env).len(), 1);
            for (sum, total) in [
                ("(sum @n @s)", 4.0),
                ("(max @n @s)", 2.0),
                ("(sum :value @r @s)", 2.0),
            ] {
                let found = rows(&format!("{joined} (group @f {sum})"), text, &env);
                assert_eq!(found[0].value("s"), Some(&Value::Number(total)), "{sum}");
            }
        }
    }

    #[test]
    fn a_joined_word_matches_the_sentences_a_written_one_matches() {
        let text = "Isn't it C++? The re-run ISN'T done.\n\nRather  than wait, run it. \
                    Rather, than that.\n\nNaïve K9 users run-on: it is.\n";
        let words = [
            "isn't",
            "isn't it",
            "c++",
            "re-run",
            "run",
            "rather than",
            "naïve",
            "k9",
            "than",
            "it",
            "is",
            "it is",
            "absent",
            "run absent",
            "?",
            "-",
            "",
        ];
        let table = |word: &str| Table::Map(vec![(word.to_owned(), "1".to_owned())]);
        let sentences = |rows: &[Row]| -> Vec<Capture> {
            rows.iter().map(|row| row.captures["s"].clone()).collect()
        };
        let mut found = 0;
        for word in words {
            let mut env = Environment::new(october_fifth());
            env.data = BTreeMap::from([("words".to_owned(), table(word))]);
            let joined = rows(
                r#"(row :table "words" :key ?w) (sentence :prose (word ?w)) @s"#,
                text,
                &env,
            );
            let written = if word.trim().is_empty() {
                Vec::new()
            } else {
                let query = format!("(sentence :prose (word {word:?})) @s");
                rows(&query, text, &Environment::new(october_fifth()))
            };
            assert_eq!(sentences(&joined), sentences(&written), "{word:?}");
            found += joined.len();
        }
        assert!(found > 12, "{found}");
    }

    #[test]
    fn files_run_together_give_the_rows_of_each_alone() {
        let mut tree = prose_corpus("Tea sits here. It sits.\n");
        let root = tree.root().id();
        for (name, text) in [
            (
                "b.md",
                "| Tea | b |\n|---|---|\n| Tea | d |\n\nCoffee and tea sit. Two words.\n",
            ),
            (
                "c.md",
                "# Tea\n\nOne. Two. Three.\n\nThe coffee sits, tea too.\n",
            ),
            ("d.md", "Nothing.\n"),
        ] {
            let file = Markdown::new()
                .with_prose()
                .parse(&Arc::new(Source::new(name, text)));
            tree.graft(root, file).unwrap();
        }
        let entry = |k: &str, v: &str| (k.to_owned(), v.to_owned());
        let mut env = Environment::new(october_fifth());
        env.data = BTreeMap::from([(
            "words".to_owned(),
            Table::Map(vec![
                entry("tea", "2"),
                entry("coffee", "-1"),
                entry("sits", "4"),
            ]),
        )]);
        for (query, found) in [
            (
                r#"(row :table "words" :key ?w) @r (file (sentence :prose (word ?w)) @s) @f"#,
                8,
            ),
            (
                r#"(row :table "words" :key ?w) @r (file (sentence :prose (word ?w))) @f
                   (row :table "words" :key ?w @high :value (>= 2))?
                   (group @f (sum :value @r @n) (join @high "{@high}" " " @words))"#,
                3,
            ),
            (
                r#"(row :table "words" :key ?w :node ?n @n) (file (sentence :prose (word ?w)) @s) @f"#,
                8,
            ),
            (
                "(row :prosewords ?n) @r (file (sentence :prosewords ?n) @s) @f",
                2,
            ),
        ] {
            let query = Query::read(query, &Schema::core(), None).unwrap();
            assert!(query.file_local());
            let alone: Vec<Row> = tree
                .root()
                .children()
                .flat_map(|file| query.run_in_file(&tree, &env, file.id()).unwrap())
                .collect();
            assert_eq!(query.run_by_file(&tree, &env).unwrap(), alone);
            assert_eq!(alone.len(), found, "{alone:?}");
        }
    }

    fn five_hundred_words_three_rather_than_sentences() -> String {
        let mut text = String::from(
            "We chose this rather than that. Use tea rather than coffee rather than juice. Walk rather than run.",
        );
        for _ in 0..48 {
            text.push_str(" One two three four five six seven eight nine ten.");
        }
        text.push_str(" Eleven twelve.\n");
        text
    }

    #[test]
    fn rate_counts_distinct_nodes_per_thousand_prose_words() {
        let env = Environment::new(UNIX_EPOCH);
        let query = "(file (sentence :prose /rather than/) @s) @f (group @f (rate @s @f @r))";
        let found = rows(
            query,
            &five_hundred_words_three_rather_than_sentences(),
            &env,
        );
        assert_eq!(found.len(), 1);
        assert_eq!(number(&found[0], "r"), Some(6.0));
        let none = rows(
            "(file (paragraph)? @s) @f (group @f (rate @s @f @r))",
            "```\ncode\n```\n",
            &env,
        );
        assert_eq!(number(&none[0], "r"), None);
        let filtered = rows(
            "(file (paragraph)? @s) @f (group @f (rate @s @f @r (> 0)))",
            "```\ncode\n```\n",
            &env,
        );
        assert_eq!(filtered.len(), 0);
    }

    #[test]
    fn cv_needs_two_nodes_and_a_mean() {
        let env = Environment::new(UNIX_EPOCH);
        let query = "(file (sentence) @s) @f (group @f (cv :prosewords @s @v))";
        let even = "One two three four five six seven eight nine ten. One two three four five six seven eight nine ten. One two three four five six seven eight nine ten.\n";
        assert_eq!(number(&rows(query, even, &env)[0], "v"), Some(0.0));
        let uneven = "One two. One two three four five six.\n";
        assert_eq!(number(&rows(query, uneven, &env)[0], "v"), Some(0.5));
        assert_eq!(
            number(&rows(query, "Just one sentence.\n", &env)[0], "v"),
            None
        );
    }

    #[test]
    fn filters_compare_against_group_keys() {
        let query = "(row :table baseline :key ?w :value ?h) (file (sentence :prose (contains ?w)) @s) @f (group ?w ?h @f (rate @s @f @r (> (* ?h 10))))";
        let with = |h: &str| {
            let mut env = Environment::new(UNIX_EPOCH);
            env.data.insert(
                "baseline".to_owned(),
                Table::Map(vec![("rather".to_owned(), h.to_owned())]),
            );
            rows(
                query,
                &five_hundred_words_three_rather_than_sentences(),
                &env,
            )
            .len()
        };
        assert_eq!(with("0.02"), 1);
        assert_eq!(with("1"), 0);
        assert_eq!(with("n/a"), 0);
        let error = read_error(
            "(row :table baseline :key ?w :value ?h) (file (sentence :prose (contains ?w)) @s) @f (group ?w @f (rate @s @f @r (> ?h)))",
        );
        assert!(error.message().contains("?h"), "{}", error.message());
    }

    #[test]
    fn words_match_whole_in_prose_and_record_their_range() {
        let env = Environment::new(UNIX_EPOCH);
        let found = rows(
            "(sentence :prose (word \"delve\") @m) @s",
            "Delve, delving and \"delve\".\n",
            &env,
        );
        assert_eq!(found.len(), 1);
        let spans = found[0].spans("m");
        assert_eq!(spans.len(), 1);
        assert_eq!(spans[0].1, 0..5);
        assert_eq!(
            rows("(sentence :prose (word \"delve\")) @s", "Delving.\n", &env).len(),
            0
        );
        let mut env = Environment::new(UNIX_EPOCH);
        env.data.insert(
            "baseline".to_owned(),
            Table::Map(vec![("tapestry".to_owned(), "0.01".to_owned())]),
        );
        let found = rows(
            "(row :table baseline :key ?w :value ?h) (file (sentence :prose (word ?w) @m) @s) @f (group ?w ?h @f (count @s @n))",
            "A rich Tapestry. No. A tapestry again.\n",
            &env,
        );
        assert_eq!(number(&found[0], "n"), Some(2.0));
        assert_eq!(found[0].spans("m").len(), 2);
    }

    #[test]
    fn words_read_only_prose_and_bound_variables() {
        let error = read_error("(sentence :text (word \"x\")) @s");
        assert!(error.message().contains(":prose"), "{}", error.message());
        let error = read_error("(sentence :prose (word ?w)) @s");
        assert!(error.message().contains("?w"), "{}", error.message());
    }

    #[test]
    fn pattern_aggregates_count_matches_below_the_group_node() {
        let env = Environment::new(UNIX_EPOCH);
        let mut text = String::from("I don\u{2019}t know. We can't. Fine.\n\n## Next\n\n");
        for _ in 0..2000 {
            text.push_str("It isn't so. ");
        }
        text.push('\n');
        let query = "(file) @f (group @f (count (sentence :prose /(?<c>\\b\\w+n't\\b)/) @n) (sum :prosewords (sentence) @w) (cv :prosewords (paragraph) @v) (rate (sentence :prose /(?<c>n't)/) @f @r))";
        let found = rows(query, &text, &env);
        assert_eq!(found.len(), 1);
        assert_eq!(number(&found[0], "n"), Some(2002.0));
        assert_eq!(number(&found[0], "w"), Some(8008.0));
        assert!(number(&found[0], "v").is_some_and(|v| v > 0.9));
        let rate = number(&found[0], "r").unwrap_or_default();
        assert!((rate - 2002.0 * 1000.0 / 8009.0).abs() < 1e-9, "{rate}");
    }

    #[test]
    fn a_rate_counts_a_pattern_below_the_key_it_names() {
        let env = Environment::new(UNIX_EPOCH);
        let text = "It can't. ".repeat(400) + "It can.\n";
        let query = "(file (sentence :prose /n't/) @s) @f (group @s @f (rate (sentence :prose /n't/) @f @r))";
        let found = rows(query, &text, &env);
        assert_eq!(found.len(), 400);
        let rate = 400.0 * 1000.0 / 1202.0;
        assert!(
            found
                .iter()
                .all(|row| number(row, "r").is_some_and(|r| (r - rate).abs() < 1e-9))
        );
        let error = read_error("(file (sentence) @s) @f (group @s @f (count (sentence) @n))");
        assert!(
            error.message().contains("2 node keys"),
            "{}",
            error.message()
        );
    }

    #[test]
    fn let_derives_values_from_earlier_outputs() {
        let env = Environment::new(UNIX_EPOCH);
        let text = "We can't. They won't stop. Tea is fine.\n";
        let query = "(file) @f (group @f (count (sentence :prose /(?<c>n't)/) @n) (sum :prosewords (sentence) @w) (let @r (* 1000 (/ @n @w)) (> 100)) (let @h (/ @r 2)))";
        let found = rows(query, text, &env);
        assert_eq!(found.len(), 1);
        let rate = number(&found[0], "r").unwrap_or_default();
        assert!((rate - 2000.0 / 10.0).abs() < 1e-9, "{rate}");
        assert_eq!(number(&found[0], "h"), Some(rate / 2.0));
        let strict = query.replace("(> 100)", "(> 300)");
        assert_eq!(rows(&strict, text, &env).len(), 0);
        let mut env = Environment::new(UNIX_EPOCH);
        env.params.insert("most".to_owned(), Value::Number(1.0));
        let found = rows(
            "(file) @f (group @f (count (sentence) @n) (let @m (- @n $most) (>= @n)))",
            text,
            &env,
        );
        assert_eq!(found.len(), 0);
    }

    #[test]
    fn min_and_max_clip_a_derived_value() {
        let text = "One. Two.\n";
        let query =
            "(file) @f (group @f (count (sentence) @n) (let @z (max -3 (min 3 (* $x @n 0.5)))))";
        for (x, z) in [(7.2, 3.0), (-4.0, -3.0), (1.5, 1.5)] {
            let mut env = Environment::new(UNIX_EPOCH);
            env.params.insert("x".to_owned(), Value::Number(x));
            let found = rows(query, text, &env);
            assert_eq!(found[0].value("z"), Some(&Value::Number(z)), "{x}");
        }
        let env = Environment::new(UNIX_EPOCH);
        let found = rows(
            "(section :level ?a > (section :level (min (+ ?a 1) 2) @s))",
            "# A\n\n## B\n\n### C\n",
            &env,
        );
        assert_eq!(found.len(), 1);
        let params = BTreeMap::new();
        let clip = |x: f64| compute("(max -3 (min 3 ?x))", |_| Some(x), &params);
        assert_eq!((clip(7.2), clip(-4.0)), (Some(3.0), Some(-3.0)));
        let floor = compute("(- (max -0.5 ?x) 1)", |_| Some(-2.0), &params);
        assert_eq!(floor, Some(-1.5));
    }

    #[test]
    fn defined_keys_bind_a_measure_to_a_name() {
        let env = Environment::new(UNIX_EPOCH);
        let found = rows(
            "(define :variety (mattr :prose 3)) (paragraph :variety (> 0) @m) @p",
            "A b a c.\n",
            &env,
        );
        let Some(&Value::Number(m)) = found[0].value("m") else {
            panic!("{:?}", found[0].value("m"));
        };
        assert!((m - 5.0 / 6.0).abs() < 1e-12, "{m}");
        let found = rows("(paragraph :prosewords (> 0) @w) @p", "A b a c.\n", &env);
        assert_eq!(found[0].value("w"), Some(&Value::Number(4.0)));
        let mut env = Environment::new(UNIX_EPOCH);
        env.params.insert("window".to_owned(), Value::Number(2.0));
        let text = "# One two\n\nThree four. Five six.\n\nToo short.\n";
        let found = rows(
            "(define :variety (mattr :prose $window)) (file :variety (>= 1)) @f (group @f (min :variety (paragraph) @m))",
            text,
            &env,
        );
        assert_eq!(number(&found[0], "m"), Some(1.0));
        let found = rows(
            "(define :variety (mattr :prose 50)) (paragraph :variety (> 0)) @p",
            text,
            &env,
        );
        assert_eq!(found.len(), 0);
    }

    #[test]
    fn carry_compares_a_sentence_with_the_one_before() {
        let env = Environment::new(UNIX_EPOCH);
        let text = "The cache holds keys. Keys expire hourly.\n\n## Later\n\nExpire them.\n";
        let found = rows("(sentence :carry (>= 0) @c :prose /./ @p) @s", text, &env);
        let carried: Vec<(String, f64)> = found
            .iter()
            .filter_map(|row| Some((row.value("p")?.to_string(), number(row, "c")?)))
            .collect();
        assert_eq!(
            carried,
            [
                ("Keys expire hourly.".to_owned(), 1.0 / 3.0),
                ("Expire them.".to_owned(), 1.0),
            ]
        );
        let query = "(define :cohesion (carry \"stopwords\")) (sentence :cohesion (>= 0.5)) @s";
        let mut env = Environment::new(UNIX_EPOCH);
        env.data.insert(
            "stopwords".to_owned(),
            Table::List(vec!["The".to_owned(), "hourly".to_owned()]),
        );
        assert_eq!(rows(query, text, &env).len(), 2);
        assert_eq!(rows("(sentence :carry (>= 0.5)) @s", text, &env).len(), 1);
        let read = Query::read(query, &Schema::core(), None).unwrap();
        let missing = read.run(&prose_corpus(text), &Environment::new(UNIX_EPOCH));
        assert!(
            matches!(&missing, Err(RunError::MissingTable(t)) if t == "stopwords"),
            "{missing:?}"
        );
    }

    fn phrases(tables: &[(&str, &[&str])]) -> Environment {
        let mut env = Environment::new(UNIX_EPOCH);
        env.data = tables
            .iter()
            .map(|(name, entries)| {
                let entries = entries.iter().map(|entry| (*entry).to_owned()).collect();
                ((*name).to_owned(), Table::List(entries))
            })
            .collect();
        env
    }

    #[test]
    fn phrase_holds_any_entry_of_a_table() {
        let env = phrases(&[
            (
                "remarks",
                &[
                    "the {grade} {matter}",
                    "^honestly,",
                    "makes it ... clear",
                    "won't do",
                    "both ... *s agree",
                    "un{grade2}ened {matter}s",
                ],
            ),
            ("grade", &["honest", "really {grade2}"]),
            ("grade2", &["hard"]),
            ("matter", &["answer", "question"]),
        ]);
        for (text, holds) in [
            ("So The honest\nanswer is no.", true),
            ("The really hard question is open.", true),
            ("The honest answers differ.", false),
            ("Bathe honest answer.", false),
            ("Honestly, it runs.", true),
            ("It runs, honestly, twice.", false),
            ("It makes it clear.", true),
            ("It makes it all too very clear.", true),
            ("It makes it one two three four clear.", false),
            ("It makes it run, all clear.", false),
            ("That won’t do.", true),
            ("Both of the drafts agree.", true),
            ("Both of the draft agree.", false),
            ("Both s agree.", false),
            ("Unhardened questions remain.", true),
            ("Unhardened question remain.", false),
            ("Unhard questions remain.", false),
        ] {
            let text = format!("{text}\n");
            let found = rows("(sentence :prose (phrase \"remarks\")) @s", &text, &env).len();
            assert_eq!(found == 1, holds, "{text}");
            let without = rows("(sentence :prose (not (phrase remarks))) @s", &text, &env).len();
            assert_eq!(without == 0, holds, "{text}");
        }
    }

    #[test]
    fn phrase_counts_in_an_aggregate_and_points_at_the_phrase() {
        let env = phrases(&[("remarks", &["to be clear"])]);
        let text = "It runs, to be clear. It stops.\n";
        let query = "(define (remark) (sentence :prose (phrase \"remarks\")))
            (file) @f (group @f (count [(remark)] @n))";
        assert_eq!(number(&rows(query, text, &env)[0], "n"), Some(1.0));
    }

    #[test]
    fn phrase_tables_must_exist_and_end() {
        for (tables, want) in [
            (&[][..], "the data table \"a\" is missing"),
            (
                &[("a", &["x {b}"][..])][..],
                "the data table \"b\" is missing",
            ),
            (
                &[("a", &["x {b}"][..]), ("b", &["{a}"][..])][..],
                "the data table \"a\" fills a slot of its own",
            ),
            (
                &[("a", &["x {b"][..])][..],
                "the data table \"a\" has an unclosed { in \"x {b\"",
            ),
        ] {
            let query = Query::read("(sentence :prose (phrase a)) @s", &Schema::core(), None);
            let failed = query
                .unwrap()
                .run(&prose_corpus("It runs.\n"), &phrases(tables));
            assert_eq!(failed.unwrap_err().to_string(), want);
        }
        let empty = phrases(&[("a", &[])]);
        let found = rows("(sentence :prose (phrase a)) @s", "It runs.\n", &empty);
        assert_eq!(found.len(), 0);
        let other = Query::read("(sentence :text (phrase a)) @s", &Schema::core(), None);
        assert!(
            other
                .unwrap_err()
                .to_string()
                .contains("matches words of :prose")
        );
    }

    #[test]
    fn alternatives_in_an_aggregate_bind_what_they_compare() {
        let query = "(file) @f (group @f
            (count [(row :table \"a\" :value ?w) (sentence :prose (word ?w))] @n))";
        let failed = Query::read(query, &Schema::core(), None).unwrap_err();
        assert_eq!(failed.kind(), ReadErrorKind::Unbound, "{failed}");
        let around = "(file) @f (group @f
            (count (paragraph :prose ?p [(sentence :prose ?p) (sentence :prose (not ?p))]) @n))";
        Query::read(around, &Schema::core(), None).unwrap();
    }

    #[test]
    fn gap_counts_sentences_back_to_a_word() {
        let env = Environment::new(UNIX_EPOCH);
        let mut sentences: Vec<String> = (0..20).map(|i| format!("Filler {i}.")).collect();
        sentences[3] = "The ledger grows.".to_owned();
        sentences[19] = "Its Ledger’s size returns.".to_owned();
        let text = sentences.join(" ") + "\n";
        let query = "(sentence :prose /\\b(?<w>[a-z]{4,})\\b/ :prose (gap ?w @d) @m) @s";
        let found = rows(&query.replace("[a-z]", "[A-Za-z]"), &text, &env);
        let gaps: Vec<(String, f64)> = found
            .iter()
            .filter_map(|row| Some((row.vars.get("w")?.clone(), number(row, "d")?)))
            .filter(|(w, _)| w != "Filler")
            .collect();
        assert_eq!(gaps, [("Ledger".to_owned(), 16.0)]);
        assert_eq!(
            found.iter().filter(|r| !r.spans("m").is_empty()).count(),
            found.len()
        );
        let median = rows(
            "(file (sentence :prose /\\b(?<w>Filler)\\b/ :prose (gap ?w @d)) @s) @f (group @f (median @d @g))",
            &text,
            &env,
        );
        assert_eq!(number(&median[0], "g"), Some(1.0));
    }

    #[test]
    fn new_holds_a_word_the_file_did_not_hold_before() {
        let env = Environment::new(UNIX_EPOCH);
        let query = "(sentence :prose /\\bthe (?<w>[a-z]+)/ :prose (new ?w) @m) @s";
        let new = |text: &str| -> Vec<String> {
            let found = rows(query, text, &env);
            assert!(found.iter().all(|row| !row.spans("m").is_empty()));
            let words = found.iter().filter_map(|row| row.vars.get("w").cloned());
            words.collect()
        };
        assert_eq!(new("A queue holds jobs. Then the gate opens.\n"), ["gate"]);
        assert_eq!(
            new("---\ntitle: Runs\n---\nThen the gate opens.\n"),
            ["gate"]
        );
        for known in [
            "# Gates\n\nThen the gate opens.\n",
            "```sh\nopenGate --now\n```\n\nThen the gate opens.\n",
            "Set `max_gates` first. Then the gate opens.\n",
            "| Gate |\n|---|\n| a |\n\nThen the gate opens.\n",
            "With a gate in place, the gate opens.\n",
            "---\ntitle: The gate\n---\nThen the gate opens.\n",
            "Some cases differ. Then the case closes.\n",
        ] {
            assert_eq!(new(known), Vec::<String>::new(), "{known}");
        }
        let query = query.replace("(new ?w)", "(new ?w \"familiar\")");
        let read = Query::read(&query, &Schema::core(), None).unwrap();
        let text = prose_corpus("Then the gates open and the browsers load.\n");
        assert!(matches!(
            read.run(&text, &env),
            Err(RunError::MissingTable(table)) if table == "familiar"
        ));
        let mut env = Environment::new(UNIX_EPOCH);
        env.data.insert(
            "familiar".to_owned(),
            Table::List(vec!["Browser".to_owned()]),
        );
        assert_eq!(read.run(&text, &env).unwrap().len(), 1);
    }

    #[test]
    fn group_forms_reject_what_they_cannot_read() {
        for (query, want) in [
            (
                "(file) @f (group @f (count (sentence) @s @n))",
                ") closing (count",
            ),
            (
                "(file) @f (group @f (count (paragraph (sentence) @s) @n))",
                "captures nothing",
            ),
            ("(file) @f (group (count (sentence) @n))", "node keys"),
            ("(file) @f (group @f (sum (sentence) @n))", ":key"),
            (
                "(file) @f (group @f (count (sentence :prose (word ?w)) @n))",
                "?w",
            ),
            (
                "(file) @f (group @f (let @r (/ @n 2)) (count (sentence) @n))",
                "@n",
            ),
            ("(file :path ?p) @f (group @f (let @r ?p))", "?p"),
            ("(paragraph :prose (gap ?w @d)) @p", "sentence"),
            ("(sentence :text (new ?w)) @s", ":prose"),
            ("(sentence :prose (new \"gate\")) @s", "?variable"),
            ("(file :mattr-50 (> 0.7)) @f", ":mattr-50"),
            ("(define :words (mattr :prose 5)) (file) @f", "schema"),
            ("(define :v (mattr :prose 0)) (file) @f", "positive"),
            ("(define :v (ttr :prose 5)) (file) @f", "unknown measure"),
            (
                "(define :v (carry \"s\")) (paragraph :v (> 0)) @p",
                "no key :v",
            ),
        ] {
            let error = read_error(query);
            assert!(
                error.message().contains(want),
                "{query}: {}",
                error.message()
            );
        }
        let read = |q: &str| Query::read(q, &Schema::core(), None).unwrap();
        assert!(read("(file) @f (group @f (count (sentence) @n))").prose());
        assert!(read("(define :variety (mattr :prose 50)) (file :variety (> 0.7)) @f").prose());
        assert!(read("(file) @f (group @f (count (sentence :carry (< 0.1)) @n))").file_local());
    }

    #[test]
    fn rate_divides_by_a_group_key() {
        let error = read_error("(file (sentence) @s) @f (group (rate @s @f @r))");
        assert!(error.message().contains("@f"), "{}", error.message());
        let error = read_error("(file :path ?p (sentence) @s) (group ?p (rate ?p @s @r))");
        assert!(error.message().contains("?p"), "{}", error.message());
        let query = Query::read(
            "(file (item) @m) @f (group @f (rate @m @f @r))",
            &Schema::core(),
            None,
        )
        .unwrap();
        assert!(query.prose());
    }
}

#[test]
fn queries_say_whether_they_match_file_by_file() {
    let local = |query: &str| {
        Query::read(query, &Schema::core(), None)
            .unwrap()
            .file_local()
    };
    for query in [
        "(file (paragraph) @p) @f",
        "(row :table t :value ?v) (file (paragraph :text (contains ?v)) @p) @f (group @f (count @p @n))",
    ] {
        assert!(local(query), "{query}");
    }
    for query in [
        "(paragraph) @p",
        "(file (paragraph) @p) @f (group (count @p @n))",
        "(file :path ?f (paragraph :norm ?t) @p) (file :path (after ?f) (paragraph :norm ?t) @q)",
    ] {
        assert!(!local(query), "{query}");
    }
}
