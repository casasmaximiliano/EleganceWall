#!/bin/bash
# Deja listo un contenedor nuevo (se puede correr siempre: si ya está todo, tarda un segundo).
cd "$(dirname "$0")/.." || exit 1
[ -f node_modules/three/package.json ] || npm install --prefix . --no-save --no-package-lock three@0.160.0 >/dev/null 2>&1
python3 -c 'import numpy, mido, pocketsphinx' 2>/dev/null || pip install -q numpy mido pocketsphinx >/dev/null 2>&1
{ command -v fluidsynth && [ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ]; } >/dev/null || { apt-get update && apt-get install -y fluidsynth fluid-soundfont-gm; } >/dev/null 2>&1
[ -f musica/tema_verano.wav ] || (cd musica && python3 componer.py >/dev/null 2>&1)
mkdir -p out/qa
f=""; [ -f node_modules/three/package.json ] || f="$f three"; python3 -c 'import numpy, mido, pocketsphinx' 2>/dev/null || f="$f pip"; [ -f musica/tema_verano.wav ] || f="$f musica"
[ -z "$f" ] && echo "entorno listo" || { echo "FALTA:$f"; exit 1; }
