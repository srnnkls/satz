//! Edits on disk: applied in place, or shown as a unified diff.

#![expect(clippy::disallowed_methods, reason = "adapter: rewrites files")]

use std::fs;
use std::io::{self, Write};
use std::path::Path;

use satz::edit::{self, Change, Rewrite};

use crate::failure::Failure;

/// Writes `changes` to their files, or prints their diff; returns how many
/// files change.
pub(crate) fn emit(
    changes: &[Change],
    write: bool,
    out: &mut impl Write,
) -> Result<usize, Failure> {
    let rewrites = edit::plan(changes).map_err(|error| Failure::chain(&error))?;
    if !write {
        for Rewrite { source, .. } in &rewrites {
            let file = source.name();
            let changes: Vec<Change> = changes
                .iter()
                .filter(|change| change.file() == file)
                .cloned()
                .collect();
            let diff = edit::diff(file, source.text(), &changes)
                .map_err(|error| Failure::chain(&error))?;
            out.write_all(diff.as_bytes())?;
        }
        return Ok(rewrites.len());
    }
    for Rewrite { source, .. } in &rewrites {
        let file = source.name();
        let disk = fs::read(file).map_err(|error| Failure::from(error).context(file))?;
        if disk != source.text().as_bytes() {
            return Err(Failure::new(format!(
                "{file}: changed on disk since it was read; no file written"
            )));
        }
    }
    for Rewrite { source, text } in &rewrites {
        let file = source.name();
        replace(Path::new(file), text).map_err(|error| Failure::from(error).context(file))?;
        writeln!(out, "edited {file}")?;
    }
    Ok(rewrites.len())
}

/// Replaces the file `path` resolves to through a temporary file beside it.
fn replace(path: &Path, text: &str) -> io::Result<()> {
    let target = fs::canonicalize(path)?;
    let mut name = target.file_name().unwrap_or_default().to_owned();
    name.push(".satz-tmp");
    let temp = target.with_file_name(name);
    fs::write(&temp, text)?;
    let renamed = fs::metadata(&target)
        .and_then(|meta| fs::set_permissions(&temp, meta.permissions()))
        .and_then(|()| fs::rename(&temp, &target));
    if renamed.is_err() {
        let _ = fs::remove_file(&temp);
    }
    renamed
}
