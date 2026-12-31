#!/bin/sh
# Erzeugt Schaltplan und Platine neu, im Ordner forge_x_core_fir/ mit KiCad 10 aufrufen (danach sind Handänderungen weg).
#   tools/build.sh                gespeichertes Ergebnis des Routers (tools/leitungen.txt)
#   ROUTE=<Startzahl> tools/build.sh   Leitungen neu legen (braucht g++, Router aus UsbAudioPCB_NG)
set -e
B=forge_x_core_fir; T=$(mktemp -d); PY=${PY:-python3}
$PY tools/gen_sch.py; $PY tools/gen_pcb.py
if [ -n "$ROUTE" ]; then
    $PY tools/route_io.py export $B.kicad_pcb "$T/in.txt"
    [ -x "$ROUTER" ] || { ROUTER=$T/router; sed "s/X0=-20.5/X0=-0.5/; s/NX=1720, NY=780/NX=720, NY=880/; s/{\"GNDU\",\"GND\"}/{\"GND\"}/; s/CLR=0.155/CLR=0.13/; s/VR=0.25, DR=0.125/VR=0.225, DR=0.1/; s/0.1,0.25}; \/\/ last/0.1,0.225}; \/\/ last/; s/LC[3]={1.0,10.0,1.0}/LC[3]={1.0,1.0,1.0}/; s/drill=0.25/drill=0.2/g" ../UsbAudioPCB_NG/tools/router/router.cpp > "$T/router.cpp"; g++ -O3 -march=native -w -o "$ROUTER" "$T/router.cpp"; }
    "$ROUTER" "$T/in.txt" tools/leitungen.txt /dev/null 60 "$ROUTE"
fi
$PY tools/route_io.py import $B.kicad_pcb tools/leitungen.txt
kicad-cli sch erc --severity-all -o "$T/erc.rpt" $B.kicad_sch
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --severity-all -o "$T/drc.rpt" $B.kicad_pcb
cp "$T"/*.rpt "${RPT:-$T}/" 2>/dev/null || true
grep -hE '^\[' "$T/erc.rpt" "$T/drc.rpt" | sort | uniq -c; grep -h '^\*\*' "$T/drc.rpt"
