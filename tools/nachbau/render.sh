#!/bin/sh
# Bilder für die README.   tools/nachbau/render.sh <Projektordner>   (KiCad-3D-Bibliothek nötig, KICAD10_3DMODEL_DIR)
cd "$1"; N=$(sed -n "s/^NAME, LIB = '\([^']*\)'.*/\1/p" tools/board.py); mkdir -p images
for s in "top -35,0,30" "bottom -35,0,-30"; do set -- $s
kicad-cli pcb render --side $1 --rotate "$2" --zoom 0.9 --width 1600 --height 1080 --quality ${Q:-high} --background opaque -o images/$N-3d-$1.png $N.kicad_pcb >/dev/null & done; wait
