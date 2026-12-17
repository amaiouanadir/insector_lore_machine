---
name: doc-version-after-sent
description: "A team document keeps its version until the user says it was sent; merge new work into it, never start v+1 or drop content before \"envoyé\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: 36fdd963-d66d-43b1-8092-a2d8e9435b15
  modified: 2026-11-23T01:09:03.377Z
---

A document for the team keeps its version number until the user says "envoyé" (sent). New work goes into the same version, and no content of the unsent version may be lost. After "envoyé", archive the version and start the next one. `archives/` holds sent versions only; unsent drafts go to `_design/_archives/brouillons/`.

**Why:** on 2026-11-22 the review jumped v0.7 → v0.9 while nothing had been sent since the meeting of 2026-11-21 (~10:00). v0.9 lost the 20 skill-0 names and the team's to-do list.

**How to apply:** before editing a team document, check the "last sent" line in `_ops/STATUS.md`. Related: [[team-docs-no-method]].
