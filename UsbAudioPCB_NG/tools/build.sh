#!/bin/sh
# Builds schematic and board from the Python sources, run in UsbAudioPCB_NG/ with pcbnew-Python and kicad-cli of KiCad 10.
#   tools/build.sh                 uses the stored router result (tools/router/result.txt)
#   ROUTE="<seed mainboard side> <seed USB side>" tools/build.sh
#                                  routes again (needs g++, about 1 min; gives another solution than the stored one, not every seed is complete)
set -e
PY=${PY:-/usr/bin/python3}; B=UsbAudioPCB_NG; T=$(mktemp -d)
$PY tools/gen_sch.py
$PY tools/gen_pcb.py
$PY tools/route_fixed.py $B.kicad_pcb
if [ -n "$ROUTE" ]; then
    $PY tools/router/export.py $B.kicad_pcb "$T/in.txt"
    g++ -O3 -march=native -w -o "$T/router" tools/router/router.cpp
    set -- $ROUTE
    # the two galvanically separated sides share no copper, so each gets its own run
    MAXSTAGE=1 "$T/router" "$T/in.txt" "$T/mb.txt" tools/router/stages.txt 60 "$1" &
    SKIP=1 "$T/router" "$T/in.txt" "$T/usb.txt" tools/router/stages.txt 114 "${2:-$1}"; wait
    $PY tools/router/join.py "$T/mb.txt" "$T/usb.txt" tools/router/result.txt
fi
$PY tools/router/import.py $B.kicad_pcb tools/router/result.txt
kicad-cli sch erc --severity-error --exit-code-violations -o "$T/erc.rpt" $B.kicad_sch
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --severity-all -o "$T/drc.rpt" $B.kicad_pcb
grep -E '^\[|^\*\*' "$T/drc.rpt" | sort | uniq -c
