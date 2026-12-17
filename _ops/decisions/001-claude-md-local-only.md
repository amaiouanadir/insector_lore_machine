# D001 — CLAUDE.md and `_ops/` stay local

- **Date:** 2026-10-24
- **Decided by:** User

## Decision
`CLAUDE.md` and `_ops/` are personal to the user and never committed. They are excluded through `.git/info/exclude`, not `.gitignore`.

## Why
The repo is shared with colleagues. Editing the shared `.gitignore` would show up in their history. `.git/info/exclude` works the same way but exists only on this machine.

## Consequence
Re-cloning the repo elsewhere requires copying these files and re-adding the exclude lines.
