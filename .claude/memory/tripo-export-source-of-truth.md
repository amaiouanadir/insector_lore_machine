---
name: tripo-export-source-of-truth
description: tripo_export/ images are the ONLY source of truth for models; ignore in-game models; may read tripo_export anytime
metadata:
  node_type: memory
  type: feedback
  originSessionId: 36fdd963-d66d-43b1-8092-a2d8e9435b15
  modified: 2026-11-16T02:46:52.773Z
---

The user's only source of truth for models is the images in `tripo_export/<name>/`. A model is DONE in the bible, roster or sheets only if its views are there. Describe sheets from those images only — do not look at or reason from the in-game models (`assets/`, commits, `production/assets_src/`, game data): they lag behind.

The user granted standing permission (2026-11-08) to read `tripo_export/` at any time, images included (no need to ask before making thumbnails/reduced copies from it).

**Why:** 2026-11-07 Tectotom had a mole-cricket model in the game but no views in `tripo_export/`; the user said not to adapt the bible. 2026-11-08: "ne t'attarde pas sur les modèles du tout dans le jeu, ils ont du retard".

**Path moved (2026-11-15, main @ 198e491):** the folder is now `nadir/tripo_export/<name>/` (Hamza made a `nadir/` folder for the user; root `tripo_export/` is gone). Same rule, new path. `nadir/cards/` holds the 133 card PNGs.

**How to apply:** before marking DONE, check `tripo_export/<name>/` has the views; write the model section from what the views show. The Read tool denies `*.png`, so view images via a PIL script that writes JPG copies to the scratchpad.
