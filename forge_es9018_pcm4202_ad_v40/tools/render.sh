#!/bin/sh
# Bilder für die README; braucht die KiCad-3D-Bibliothek (KICAD10_3DMODEL_DIR)
B=forge_es9018_pcm4202_ad_v40; mkdir -p images
for s in "top -35,0,30" "bottom -35,0,-30"; do set -- $s
kicad-cli pcb render --side $1 --rotate "$2" --zoom 0.9 --width 1600 --height 1080 --quality high --background opaque -o images/$B-3d-$1.png $B.kicad_pcb & done; wait
