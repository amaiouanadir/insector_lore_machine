# Dépôt privé (design, ops, règles Claude)

Dépôt git séparé qui suit uniquement : `_design/`, `_ops/`, `CLAUDE.md`, `.claude/` (agents, réglages, mémoire Claude).
Le dépôt de l'équipe les ignore via `.git/info/exclude`.

- Dépôt (bare) : `D:/Repos/insector-private.git`, arbre de travail : `D:/Repos/Insector`
- Commande : `git --git-dir=D:/Repos/insector-private.git --work-tree=D:/Repos/Insector <cmd>` (alias `gp`)
- Mémoire Claude : `.claude/memory/`, reliée par jonction depuis
  `C:\Users\<user>\.claude\projects\<chemin-du-projet>\memory`

## Sur un autre ordinateur
1. `git clone git@github.com:Jouraki/insector.git <dossier>`
2. `git clone --bare git@github.com:amaiouanadir/insector_lore_machine.git <dossier>-private.git`
3. `git --git-dir=<dossier>-private.git --work-tree=<dossier> checkout -f`
   puis `... config status.showUntrackedFiles no`
4. Ajouter à `<dossier>/.git/info/exclude` :
   ```
   CLAUDE.md
   _ops/
   .claude/
   ~*.dll
   _design/
   ```
5. Mémoire : créer la jonction (PowerShell) — le nom du dossier projet dépend du chemin (ex. `d--Repos-Insector`) :
   `New-Item -ItemType Junction -Path "$HOME\.claude\projects\<chemin-du-projet>\memory" -Target "<dossier>\.claude\memory"`
6. Vérifier les chemins des outils dans `CLAUDE.md` (Godot, Python).
