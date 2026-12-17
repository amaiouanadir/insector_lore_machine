# D003 — Local `analysis` branch for testing and analysis

- **Date:** 2026-10-25
- **Decided by:** User

## Decision
All testing and analysis work happens on a local branch `analysis`, created from `main` @ 56598d9. It is not pushed. `main` gets no direct commits.

## Why
Lets us experiment freely without affecting the shared repo or colleagues.

## Consequence
- Team updates come in by merging `origin/main` into `analysis`, on request.
- The branch has no backup on GitHub until the user approves a push.
