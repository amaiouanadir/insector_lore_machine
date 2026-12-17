---
name: team-docs-no-method
description: "Team-facing documents never reveal the user's working methods (agents, reviewer personas, models, scripts); simple decision-oriented content, no byline"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 36fdd963-d66d-43b1-8092-a2d8e9435b15
  modified: 2026-11-23T00:55:39.227Z
---

Documents for the team never mention how the work was done: no sub-agents, no reviewer personas, no models, no review scores, no scripts, no `_ops`. A file sent always comes from the user (Claude as main assistant). Keep documents sober: the decision, the choices, what changes, what is open. No byline at all (user, 2026-11-22: drop "Préparé par Nadir").

**Why:** on 2026-11-22 the user saw that review v0.9 said "two reviewers, a writer and a player" and asked for this rule.

**How to apply:** before building any export, grep its source for agent, Opus, Sonnet, relecteur, relecture, écrivain, opérateur. Also stated in CLAUDE.md, "Documents for the team". Related: [[en-sheets-frozen]].
