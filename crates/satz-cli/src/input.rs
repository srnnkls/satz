//! The files a command reads, parsed into trees by their frontends.
//!
//! A directory walk reads the files a frontend claims by extension, skipping
//! hidden entries, `.git`, `node_modules`, `vendor` and what Git ignores; a
//! file named on the command line goes through the fallback frontend when
//! none claims it. Each file is read once, however the paths overlap.

#![expect(
    clippy::disallowed_methods,
    clippy::print_stderr,
    reason = "adapter: reads the files and warns of those it skips"
)]

use std::collections::HashSet;
use std::fs;
use std::path::{Component, Path, PathBuf};
use std::sync::Arc;

use ignore::WalkBuilder;
use satz::markdown::Markdown;
use satz::plain::Plain;
use satz::tree::Source;
use satz::{Frontend, Frontends, Tree};

use crate::failure::{self, Failure};

const SKIPPED_DIRS: [&str; 3] = [".git", "node_modules", "vendor"];

/// A file read from disk or stdin, and the name of the frontend that
/// claims it.
pub(crate) struct File {
    source: Arc<Source>,
    frontend: String,
}

impl File {
    /// `text` shown as `path`, read by the frontend `path` selects as a
    /// named file.
    pub(crate) fn named(path: &Path, text: String, frontends: &Frontends) -> Option<Self> {
        let frontend = frontends.for_named(path)?.name().to_owned();
        let source = Arc::new(Source::new(clean(path).to_string_lossy(), text));
        Some(Self { source, frontend })
    }

    /// The path the file is shown as.
    pub(crate) fn name(&self) -> &str {
        self.source.name()
    }
}

/// Markdown for `md`, plain text for named files no frontend claims; with
/// `prose`, both read prose trees.
pub(crate) fn frontends(prose: bool) -> Result<Frontends, Failure> {
    let (markdown, plain) = if prose {
        (Markdown::new().with_prose(), Plain::new().with_prose())
    } else {
        (Markdown::new(), Plain::new())
    };
    Frontends::new(vec![Arc::new(markdown), Arc::new(plain)], Some("plain"))
        .map_err(|error| Failure::chain(&error))
}

/// The trees of the files under `roots`, as [`files`] and [`parse`] read
/// them.
pub(crate) fn read(roots: &[PathBuf], frontends: &Frontends) -> Result<Vec<Tree>, Failure> {
    Ok(parse(&files(roots, frontends)?, frontends))
}

/// The trees of `files`, each parsed by the frontend of its name in
/// `frontends`, each file node carrying its `path`.
pub(crate) fn parse(files: &[File], frontends: &Frontends) -> Vec<Tree> {
    files
        .iter()
        .filter_map(|file| {
            let mut tree = frontends.by_name(&file.frontend)?.parse(&file.source);
            let root = tree.root().id();
            if let Some(node) = tree.node_mut(root) {
                node.attrs
                    .insert("path".to_owned(), file.source.name().to_owned());
            }
            Some(tree)
        })
        .collect()
}

/// The files under `roots`, or under the current directory without roots,
/// that a frontend of `frontends` claims. A file that cannot be read is left
/// out and reported on stderr.
pub(crate) fn files(roots: &[PathBuf], frontends: &Frontends) -> Result<Vec<File>, Failure> {
    let roots = if roots.is_empty() {
        &[PathBuf::from(".")][..]
    } else {
        roots
    };
    let missing: Vec<String> = roots
        .iter()
        .filter_map(|root| {
            fs::metadata(root)
                .err()
                .map(|error| format!("{}: {}", root.display(), failure::cause(&error)))
        })
        .collect();
    if !missing.is_empty() {
        return Err(Failure::new(missing.join("\nsatz: ")));
    }
    let mut seen = HashSet::new();
    let mut files = Vec::new();
    for root in roots {
        for (path, frontend) in claimed(root, frontends) {
            let identity = fs::canonicalize(&path).unwrap_or_else(|_| path.clone());
            if seen.insert(identity) {
                files.extend(load(&path, frontend));
            }
        }
    }
    Ok(files)
}

/// The files `root` names: itself, or the claimed files below it in path
/// order.
fn claimed<'f>(root: &Path, frontends: &'f Frontends) -> Vec<(PathBuf, &'f dyn Frontend)> {
    if !root.is_dir() {
        return frontends
            .for_named(root)
            .map(|frontend| (clean(root), frontend))
            .into_iter()
            .collect();
    }
    let walk = WalkBuilder::new(root)
        .hidden(true)
        .ignore(false)
        .follow_links(true)
        .sort_by_file_name(Ord::cmp)
        .filter_entry(|entry| {
            entry.depth() == 0
                || !entry.file_type().is_some_and(|t| t.is_dir())
                || !SKIPPED_DIRS.iter().any(|dir| entry.file_name() == *dir)
        })
        .build();
    let mut found = Vec::new();
    for entry in walk {
        match entry {
            Ok(entry) if entry.file_type().is_some_and(|t| t.is_file()) => {
                if let Some(frontend) = frontends.by_path(entry.path()) {
                    found.push((clean(entry.path()), frontend));
                }
            }
            Ok(_) => {}
            Err(error) => omitted(&error),
        }
    }
    found
}

fn load(path: &Path, frontend: &dyn Frontend) -> Option<File> {
    let display = path.to_string_lossy();
    let bytes = match fs::read(path) {
        Ok(bytes) => bytes,
        Err(error) => {
            eprintln!("satz: {display}: omitted: {}", failure::cause(&error));
            return None;
        }
    };
    Some(File {
        source: Arc::new(Source::new(
            display.as_ref(),
            String::from_utf8_lossy(&bytes),
        )),
        frontend: frontend.name().to_owned(),
    })
}

fn omitted(error: &ignore::Error) {
    match (location(error), cause(error)) {
        (Some(path), Some(cause)) => {
            eprintln!(
                "satz: {}: omitted: {}",
                clean(path).display(),
                failure::cause(cause)
            );
        }
        _ => eprintln!("satz: {error}"),
    }
}

fn location(error: &ignore::Error) -> Option<&Path> {
    match error {
        ignore::Error::WithPath { path, .. } => Some(path),
        ignore::Error::WithDepth { err, .. } | ignore::Error::WithLineNumber { err, .. } => {
            location(err)
        }
        _ => None,
    }
}

fn cause(error: &ignore::Error) -> Option<&std::io::Error> {
    match error {
        ignore::Error::Io(error) => Some(error),
        ignore::Error::WithPath { err, .. }
        | ignore::Error::WithDepth { err, .. }
        | ignore::Error::WithLineNumber { err, .. } => cause(err),
        _ => None,
    }
}

/// `path` without `.` components and with `dir/..` pairs folded, as Go's
/// `filepath.Clean` writes it.
fn clean(path: &Path) -> PathBuf {
    let mut cleaned = PathBuf::new();
    for component in path.components() {
        match component {
            Component::CurDir => {}
            Component::ParentDir
                if matches!(cleaned.components().next_back(), Some(Component::Normal(_))) =>
            {
                cleaned.pop();
            }
            other => cleaned.push(other),
        }
    }
    if cleaned.as_os_str().is_empty() {
        cleaned.push(".");
    }
    cleaned
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn clean_drops_dots_and_folds_parents() {
        for (path, expected) in [
            ("./skills/a.md", "skills/a.md"),
            ("docs/../docs/./guide.md", "docs/guide.md"),
            ("../up.md", "../up.md"),
            ("/abs/./x.md", "/abs/x.md"),
            (".", "."),
        ] {
            assert_eq!(clean(Path::new(path)), Path::new(expected), "{path}");
        }
    }
}
