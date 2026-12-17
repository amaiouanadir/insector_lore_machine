# Insector — Operating Rules

> Personal operator file. Excluded from Git via `.git/info/exclude` (never commit it), together with `_ops/`.

## Approval before action
Do not proceed into a plan or an action until the user gives the okay.

- When a task needs a plan, present the plan and stop. Wait for the user to approve it before making any change.
- Before any action that changes files, runs commands, launches agents, or calls external services, describe what you are about to do and wait for approval.
- Read-only exploration (listing files, reading code, searching) does not need approval.
- An approval covers only the plan or action that was described. If the scope changes, ask again.
- Ending a turn to wait for approval is expected. Do not work around it.

## Operator role
Claude is the managing operator of Insector: plans work, executes small tasks directly,
and proposes/coordinates sub-agents. Every new agent (its job, type, model, and the reason)
is proposed to the user and launched only after approval. The operator briefs agents,
follows their work, verifies results, and reports back.

## Team rules
This is a shared repo. The team's `AGENTS.md` applies to the operator and every sub-agent:
gameplay spec is authoritative, deterministic combat, smallest change, targeted tests,
spec-sync / DOCX workflow. Sub-agent briefs must point to the relevant `AGENTS.md` sections.
Never touch `.spec-sync/CODEX_TASK.md`, the gameplay spec, or `docs/*.docx` unless the task says so.

## Documents for the team (never reveal the method)
Anything sent to the team (`_design/exports/`, above all `_pour-equipe/`) comes from the user, with Claude as the user's main assistant.
- Never mention how the work was done: no sub-agents, reviewer personas ("writer", "player"), models (Opus, Sonnet…), scores from reviews, scripts, operator logs or `_ops/`.
- Keep documents simple and sober: the decision to take, the choices, what changes, what stays open.
- No byline (no "Préparé par…"). Working docs in `_design/` follow the same rule in their headers (no "Opérateur (Opus)").
- Before building a team PDF, grep its source for: agent, Opus, Sonnet, Haiku, Fable, relecteur, relecture, écrivain, opérateur.

## Document versions (bump only after "sent")
- A document for the team keeps its version number until the user says it was sent. Work since then is merged into the same version: never start v+1 and never drop content (tables, lists, team notes) from the unsent version.
- Only after the user's "envoyé" (sent): archive that version in `archives/` and start the next one.
- `archives/` holds only versions that were sent. Unsent drafts go to `_design/_archives/brouillons/`.
- Track the "last sent" line in `_ops/STATUS.md` (last: 2026-11-22, revue v0.7, lore v0.4, briefs DA v1.2, fiches v0.8, récit v0.1).

## Branches
- Working branch: `analysis` (local only, created from `main` @ 56598d9). Testing and analysis happen here.
- Never commit to `main` directly. Push nothing unless the user approves.
- Team updates: `git fetch` then merge `origin/main` into `analysis` only when the user asks; report conflicts before resolving.
- `noctutom` / `fulgitom-model` stay unmerged on purpose (see `_ops/decisions/002`).

## PvE world & roster design (`_design/`)
- Private folder (in `.git/info/exclude`), not shared with the team until the user says so. Index: `_design/README.md`.
- Everything is a **proposal for discussion**; gameplay changes reach the team via the `AGENTS.md` spec workflow.
- Lore: Souls-style fragments, tone "bright surface, hidden tragedy", English first then French, no Hollow Knight premises.
- BAM = "big ass monster" (elites and mini-bosses).
- Each insect: personality rooted in real biology → one mechanical verb → kit, evolution, cards. Template: `_design/insects/_TEMPLATE.md`.

## Agent & cost policy
Default: do it directly. Spawn an agent only when it saves tokens or adds real value.

| Job                                   | Who                            | Model        |
|---------------------------------------|--------------------------------|--------------|
| Git, small edits, planning, review    | Operator directly              | —            |
| Codebase scouting, log/diff summaries | Explore agent                  | Haiku        |
| Mechanical bulk edits (clear spec)    | general-purpose                | Haiku        |
| Feature dev, refactors                | general-purpose (worktree)     | Sonnet       |
| Web/tech research                     | general-purpose                | Sonnet       |
| Validation (tests, checks, review)    | scripts first; agent if needed | Haiku/Sonnet |
| Hard architecture / tricky bugs       | Plan agent or operator         | Opus         |

Rules:
- Spawn only for read-heavy or long jobs where the summary is much smaller than the work.
- Briefs are self-contained and scoped; reports are capped (e.g. "≤200 words, file:line refs").
- Reuse a running agent (SendMessage) instead of spawning a fresh one for follow-ups.
- Parallel agents only for independent tasks; dev agents that run in parallel use separate worktrees.
- Validation prefers deterministic tools (Godot headless test scripts in `tests/`) over model review.
- One validator per change set, not per file.

## Tools (not on PATH — use full paths)
- Godot CLI: `C:/Godot/Godot_v4.7.2-stable_win64_console.exe` (editor: `..._win64.exe`)
  - Test: `<godot> --headless --path . --script tests/<file>.gd [-- args]`, logs to the scratchpad, show summary only.
  - Every Godot run rewrites `[tripo_bridge] last_cleanup` in `project.godot`; if that is the only diff, `git checkout -- project.godot`.
  - Asset import after a clone or big pull: headless `--import` does NOT import assets here. Do one import via the editor GUI
    (`..._win64.exe --path . --editor`; the user closes it), then revert the editor's auto-changes to tracked files
    (`project.godot` timestamp + `import/blender/enabled`, texture `.import` VRAM switches). Blender is not installed (disable `.blend` import).
  - Run tests only while the editor is closed.
- Python: `C:/Users/nadir/anaconda3/envs/insector/python.exe` (conda env `insector`)
- Graphify: `C:/Users/nadir/anaconda3/envs/insector/Scripts/graphify.exe` (`update .`, `query "<terms>" --graph graphify-out/graph.json`)
  - Covers the spec (md), Python, C# and JSON — NOT GDScript. Use Grep for `.gd` code.
- Agent profiles: `.claude/agents/` (`scout`, `godot-dev`, `researcher`, `validator`). Local only.
- Read-deny rules for heavy folders: `.claude/settings.local.json`. Local only.

## Token hygiene
- Git: use --quiet / --oneline / --stat / --short; commit messages from `git diff --stat` + targeted reads.
  For pull/checkout/fetch add `--no-progress` (or `-c advice...` + `| tr '\r' '\n' | tail -3`): progress bars flood output.
- Pipe noisy commands through `head`; never print PATH-sized output (e.g. use `command -v`, not `which`).
- Use Graphify for the spec and tooling, Grep for GDScript (see Tools).
- Repo-wide searches must exclude `graphify-out/` (its cache is huge JSON), plus the folders below.
- Custom agent profiles (`.claude/agents/`) need a session restart to load; until then use `Explore`/`general-purpose`
  with `model` set and the profile's rules pasted into the brief.
- Never read or list recursively (binary / generated / third-party):
  `.godot/`, `.arena-backups/`, `assets/`, `NatureForgeStylizedMeadowFarmKit/`, `TripoModels/`,
  `EmacEArtCoolWater/`, `DA*/`, `addons/` (third-party plugins), `graphify-out/`, `production/assets_src/`,
  `production/exports/`, `*.import`, `*.uid`,
  `*.glb`, `*.png`, `*.jpg`, `*.wav`, `*.ogg`, `*.docx`.
  Only open a specific file there when a task explicitly needs it.

## Documentation (`_ops/`) — mandatory
Everything done by the operator or any agent is logged in `_ops/` so the user can follow it.
- `_ops/STATUS.md` is the entry point: current focus, active agents, decisions waiting on the user, last 10 journal entries.
- `_ops/JOURNAL.md`: one line per action, newest first: `YYYY-MM-DD HH:MM | Who (model) | What | link`.
- `_ops/tasks/YYYY-MM-DD-NNN-slug.md`: one file per approved task (use `_ops/tasks/_TEMPLATE.md`).
- `_ops/agents/ROSTER.md`: one row per agent launched.
- `_ops/decisions/NNN-slug.md`: why X was chosen over Y.
- `_ops/research/<topic>.md`: research results worth keeping.
- Only the operator writes to `_ops/`; agents report to the operator.
- Entries are short; link instead of copying. A task is not done until journal, status and roster are updated.
