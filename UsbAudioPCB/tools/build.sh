#!/bin/sh
# Builds schematic and board from the Python sources, run in UsbAudioPCB/ with pcbnew-Python and kicad-cli of KiCad 10.
#   tools/build.sh                 uses the stored router result (tools/router/result.txt)
#   ROUTE=<seed> tools/build.sh    routes again (needs g++, about 2 min, not every seed finds a complete solution)
set -e
PY=${PY:-/usr/bin/python3}; B=UsbAudioPCB; T=$(mktemp -d)
$PY tools/gen_sch.py
$PY tools/gen_pcb.py
$PY tools/route_fixed.py $B.kicad_pcb
if [ -n "$ROUTE" ]; then
    $PY tools/router/export.py $B.kicad_pcb "$T/in.txt"
    g++ -O3 -march=native -w -o "$T/router" tools/router/router.cpp
    "$T/router" "$T/in.txt" tools/router/result.txt tools/router/stages.txt 140 "$ROUTE"
fi
$PY tools/router/import.py $B.kicad_pcb tools/router/result.txt
kicad-cli sch erc --severity-error --exit-code-violations -o "$T/erc.rpt" $B.kicad_sch
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --severity-all -o "$T/drc.rpt" $B.kicad_pcb
grep -E '^\[|^\*\*' "$T/drc.rpt" | sort | uniq -c
