#!/bin/sh
# Bilder beider Seiten nach images/, nach tools/build.sh aufrufen. Braucht die 3D-Modelle von KiCad (KICAD10_3DMODEL_DIR).
set -e
B=forge_x_core_fir
for s in top bottom; do
    [ $s = top ] && r="-35,0,30" || r="-35,0,-30"
    kicad-cli pcb render --side $s --rotate "$r" --zoom 0.9 --width 1600 --height 1080 --quality ${Q:-high} --background opaque -o "images/$B-3d-$s.png" $B.kicad_pcb
done
