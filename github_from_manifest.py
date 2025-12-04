#!/usr/bin/env python3
"""
Clean the current Git branch using a manifest of allowed paths.

Usage:
    python clean_using_manifest.py deliver.manifest

What it does (Option A style):

1. Reads a manifest file, which lists files/directories that are allowed
   to exist in the customer-facing branch.
2. Uses `git ls-files` to list all tracked files in the current branch.
3. Computes which tracked files are *not* allowed by the manifest.
4. Runs `git rm` on those disallowed files.
5. Optionally commits the result with a standard message.

This is meant to be run on your customer branch (e.g. `main`), AFTER
you've merged from your internal branch.
"""

import argparse
import subprocess
import sys
from pathlib import Path
from typing import List, Set


def run_git(args: List[str], check: bool = True, capture_output: bool = True) -> subprocess.CompletedProcess:
    """Run a git command and return the CompletedProcess."""
    result = subprocess.run(
        ["git"] + args,
        check=check,
        text=True,
        capture_output=capture_output,
    )
    return result


def get_tracked_files() -> List[str]:
    """Return a list of all tracked files in the current branch."""
    result = run_git(["ls-files"])
    files = result.stdout.splitlines()
    return [f for f in files if f.strip()]


def load_manifest(manifest_path: Path) -> List[str]:
    """
    Load manifest entries, ignoring blank lines and comments (# ...).

    Each line is interpreted as either:
      - a file path, e.g. `README.md`
      - a directory path, e.g. `src/` or `docs`
    """
    if not manifest_path.exists():
        raise FileNotFoundError(f"Manifest file not found: {manifest_path}")

    entries: List[str] = []
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        entries.append(line)
    return entries


def build_keep_predicate(entries: List[str], manifest_path: Path):
    """
    Build a predicate function that returns True if a given file
    should be kept based on the manifest.

    Rules:
      - If file path exactly matches an entry, keep it.
      - If an entry is a directory (with or without trailing '/'),
        keep all files under that directory.
      - Always keep the manifest file itself (so you don't delete it accidentally).
    """
    # Normalize entries
    normalized: List[str] = []
    for e in entries:
        # Remove leading ./ if present
        if e.startswith("./"):
            e = e[2:]
        normalized.append(e)

    # For directory matching, we'll consider both with and without trailing slash
    def is_under_dir(file_path: str, dir_entry: str) -> bool:
        # Normalize directory entry to no trailing slash
        d = dir_entry.rstrip("/")
        return file_path == d or file_path.startswith(d + "/")

    manifest_rel = str(manifest_path)

    def keep(file_path: str) -> bool:
        # Always keep the manifest file itself
        if file_path == manifest_rel:
            return True

        for e in normalized:
            # Exact match or directory prefix
            if file_path == e or is_under_dir(file_path, e):
                return True
        return False

    return keep


def remove_files(files_to_remove: List[str], dry_run: bool = False) -> None:
    """Run `git rm` on a list of files. If dry_run, only print what would be removed."""
    if not files_to_remove:
        print("No files to remove; branch already matches manifest.")
        return

    print("Files to be removed (not in manifest):")
    for f in files_to_remove:
        print(f"  {f}")

    if dry_run:
        print("\nDry run enabled: not actually removing anything.")
        return

    # `git rm` can handle multiple paths; might need chunking if huge, but
    # for normal repos this is fine.
    cmd = ["rm", "-r", "--ignore-unmatch"] + files_to_remove
    print("\nRunning: git " + " ".join(cmd))
    run_git(cmd, check=True, capture_output=False)


def has_staged_changes() -> bool:
    """
    Return True if there are staged changes.

    `git diff --cached --quiet` returns:
      - exit code 0 if no differences
      - exit code 1 if there are differences
    """
    result = subprocess.run(
        ["git", "diff", "--cached", "--quiet"],
        text=True,
    )
    return result.returncode == 1


def commit_changes(message: str) -> None:
    """Commit staged changes with the given message, if any."""
    if not has_staged_changes():
        print("No staged changes to commit.")
        return

    print(f"Committing changes with message: {message!r}")
    run_git(["commit", "-m", message], check=True, capture_output=False)


def get_current_branch() -> str:
    result = run_git(["rev-parse", "--abbrev-ref", "HEAD"])
    return result.stdout.strip()


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Clean current Git branch using a manifest of allowed paths."
    )
    parser.add_argument(
        "manifest",
        type=str,
        help="Path to the manifest file listing allowed files/directories.",
    )
    parser.add_argument(
        "--expect-branch",
        type=str,
        default=None,
        help="Optional: fail if not on this branch (e.g. 'main').",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be removed, but do not actually change anything.",
    )
    parser.add_argument(
        "--no-commit",
        action="store_true",
        help="Do not create a commit after cleaning; leave changes staged.",
    )
    parser.add_argument(
        "--commit-message",
        type=str,
        default="Apply manifest cleanup",
        help="Commit message to use if changes are committed (default: %(default)s).",
    )

    args = parser.parse_args(argv)

    manifest_path = Path(args.manifest)
    branch = get_current_branch()
    print(f"Current branch: {branch}")

    if args.expect_branch and branch != args.expect_branch:
        print(
            f"ERROR: Expected to be on branch '{args.expect_branch}', "
            f"but current branch is '{branch}'.",
            file=sys.stderr,
        )
        return 1

    try:
        entries = load_manifest(manifest_path)
    except FileNotFoundError as e:
        print(str(e), file=sys.stderr)
        return 1

    print(f"Loaded {len(entries)} manifest entries from {manifest_path}")

    tracked_files = get_tracked_files()
    print(f"Found {len(tracked_files)} tracked files in repo.")

    keep_predicate = build_keep_predicate(entries, manifest_path)
    to_remove: List[str] = [f for f in tracked_files if not keep_predicate(f)]

    remove_files(to_remove, dry_run=args.dry_run)

    if args.dry_run:
        return 0

    # Stage removals are already done by git rm; now maybe commit.
    if not args.no_commit:
        commit_changes(args.commit_message)
    else:
        print("Changes left staged (no commit).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))