# 002 — Tooling: Godot, Python env, Graphify

- **Date:** 2026-10-25
- **Status:** done
- **Approved by user:** 2026-10-25 ("install godot on C. Approved for graphify. Python with anaconda")

## Goal
Make headless tests and Graphify navigation possible on this machine.

## Who did what
| Step | Who (model) | Result |
|------|-------------|--------|
| Godot 4.7.2-stable (official GitHub release, SHA512 verified) → `C:\Godot` | Operator (Opus) | `4.7.2.stable.official.ed1daf0bf` |
| Conda env `insector` (Python 3.12.15) | Operator (Opus) | Created |
| `pip install graphifyy numpy` in `insector` env | Operator (Opus) | Installed, imports OK |

## Tool paths (nothing added to PATH)
- Godot (editor): `C:\Godot\Godot_v4.7.2-stable_win64.exe`
- Godot (headless / CLI): `C:\Godot\Godot_v4.7.2-stable_win64_console.exe`
- Python: `C:\Users\nadir\anaconda3\envs\insector\python.exe`
- Graphify: `C:\Users\nadir\anaconda3\envs\insector\Scripts\graphify.exe`

## Files changed
None in the repo.

## Open
- Not done yet (needs approval): first project import, test run, and graph build.
- Project declares 4.7; we run 4.7.2 (patch release, compatible).
