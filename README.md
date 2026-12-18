# Ankou — proto (Tromenie)

- `blender/build_rig.py` : construit le rig (18 os noms UE + IK + tête détachable) depuis ankouMod_Clean_v3.blend.
  `python3 -c "import sys,runpy;sys.argv=[\"x\",\"src.blend\",\"out\"];runpy.run_path(\"blender/build_rig.py\")"`
- `blender/ankou_rig.glb` : export (os de déformation seuls).
- `web/` : proto Three.js (marche/course + coup de tête). Servir le dossier : `python3 -m http.server`.
