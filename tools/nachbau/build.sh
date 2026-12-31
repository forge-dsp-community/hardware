#!/bin/sh
# Baut und prüft einen Nachbau.   tools/nachbau/build.sh <Projektordner> [layout]
#   ohne 'layout' wird das gespeicherte tools/layout.json benutzt, mit 'layout' neu berechnet (FORGE_PCBS setzen; numpy, scipy, opencv, numba, Pillow)
#   KPY = Python mit pcbnew (KiCad 10)
set -e
H=$(cd "$(dirname "$0")" && pwd); P=$(cd "$1" && pwd); shift; cd "$P"; export PYTHONDONTWRITEBYTECODE=1; T=${T:-$(mktemp -d)}
N=$(sed -n "s/^NAME, LIB = '\([^']*\)'.*/\1/p" tools/board.py)
python3 "$H/nachbau.py" . "$@"
for s in *.kicad_sch; do kicad-cli sch upgrade "$s" >/dev/null; done
${KPY:-/usr/bin/python3} "$H/pcb.py" .
rm -f tools/.sheets.json
kicad-cli sch erc --severity-all -o "$T/erc.rpt" $N.kicad_sch >/dev/null
kicad-cli pcb drc --refill-zones --save-board --schematic-parity --severity-all -o "$T/drc.rpt" $N.kicad_pcb >/dev/null
grep -hE '^\[|^\*\*' "$T/erc.rpt" "$T/drc.rpt" | sort | uniq -c
kicad-cli sch export bom --fields 'Reference,Value,MPN,Footprint,${QUANTITY}' --labels 'Bauteile,Wert,MPN,Bauform,Anzahl' --group-by 'Value,MPN,Footprint' --exclude-dnp -o stueckliste.csv $N.kicad_sch >/dev/null
sed -i 's/?//g' stueckliste.csv                            # KiCad hängt an Bezeichner ohne Endziffer ein Fragezeichen
