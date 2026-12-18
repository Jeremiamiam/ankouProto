# Ankou — proto (Tromenie)

- `blender/build_rig.py` : construit le rig (18 os noms UE + IK + tête détachable) depuis ankouMod_Clean_v3.blend.
  `python3 -c "import sys,runpy;sys.argv=[\"x\",\"src.blend\",\"out\"];runpy.run_path(\"blender/build_rig.py\")"`
- `blender/ankou_rig.glb` : export (os de déformation seuls).
- `web/` : proto Three.js (marche/course + coup de tête). Servir le dossier : `python3 -m http.server`.

## Banc de test (QA)
Joue tout le moveset sans écran (idle, marche, course, virages, combo à l'arme, coup de tête…) et mesure à chaque frame :
flèche ou bras dans le corps, pieds/flèche sous le sol, genoux à l'envers, saccades (os qui accélère d'un coup).
`python3 -m http.server 8765` à la racine, puis `python3 tools/qa.py` (Playwright + Chromium) → tableau + `qa_report.json`.
Dans le navigateur : `web/index.html?qa` puis `QA.run()` dans la console.
