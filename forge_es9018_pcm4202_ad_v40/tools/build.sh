#!/bin/sh
# Baut Footprints, Schaltplan und Platine aus tools/parts.py und prüft sie. Im Projektordner starten, KiCad 10 nötig.
#   tools/build.sh           nutzt das gespeicherte Layout tools/layout.json
#   ROUTE=1 tools/build.sh   berechnet das Layout neu aus rekonstruktion/ (numpy, scipy, opencv, numba; rund 2 min)
set -e
PY=${PY:-/usr/bin/python3}; N=forge_es9018_pcm4202_ad_v40; T=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1
$PY tools/fps.py .
$PY tools/gen_sch.py .
kicad-cli sch upgrade $N.kicad_sch >/dev/null
[ -z "$ROUTE" ] || $PY tools/layout.py rekonstruktion tools/layout.json
$PY tools/build_pcb.py .
kicad-cli sch erc --severity-all -o "$T/erc.rpt" $N.kicad_sch
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --severity-all -o "$T/drc.rpt" $N.kicad_pcb
grep -hE '^\[|^\*\*' "$T/erc.rpt" "$T/drc.rpt" | sort | uniq -c
kicad-cli sch export bom --fields 'Reference,Value,MPN,Footprint,${QUANTITY}' --labels 'Bauteile,Wert,MPN,Bauform,Anzahl' --group-by 'Value,MPN,Footprint' --exclude-dnp -o stueckliste.csv $N.kicad_sch
