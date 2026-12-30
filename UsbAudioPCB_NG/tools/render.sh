#!/bin/sh
# Renders both sides into images/, same view as the other boards in the README. Run in UsbAudioPCB_NG/ after tools/build.sh.
# Needs the KiCad 3D model library (KICAD10_3DMODEL_DIR).
set -e
B=UsbAudioPCB_NG
render() {
    kicad-cli pcb render --side "$1" --rotate "$2" --zoom 0.9 --width 1600 --height 1080 --quality high --background opaque \
        -o "images/$B-3d-$1.png" $B.kicad_pcb
}
render top "-35,0,30"
render bottom "-35,0,-30"
