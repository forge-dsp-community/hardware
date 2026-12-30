#!/bin/bash
# Fertigungsdaten der ExtensionPCB aus dem eingecheckten Stand erzeugen (KiCad 10, kicad-cli).
# Aufruf: ExtensionPCB/fab.sh   ->  fab/ExtensionPCB-<commit>/ und .zip (fab/ ist in .gitignore)
# Bricht ab, wenn die Platine uncommittete Änderungen hat oder der DRC mehr meldet als die bekannte Überlappung J1/J4.
set -e
cd "$(dirname "$0")"
N=ExtensionPCB
[ -z "$(git status --porcelain -- $N.kicad_pcb $N.kicad_sch)" ] || { echo "Erst committen: $N hat offene Änderungen." >&2; exit 1; }
REV=$(git log -1 --format=%h -- $N.kicad_pcb $N.kicad_sch)
OUT=$(cd .. && pwd)/fab/$N-$REV; rm -rf "$OUT" "$OUT.zip"; mkdir -p "$OUT/gerber"

kicad-cli pcb drc --schematic-parity --refill-zones --severity-error -o "$OUT/drc.rpt" $N.kicad_pcb >/dev/null
ERR=$(grep '^\[' "$OUT/drc.rpt" | grep -vc '^\[courtyards_overlap\]' || true)
OV=$(grep -c '^\[courtyards_overlap\]' "$OUT/drc.rpt" || true)
[ "$ERR" = 0 ] && [ "$OV" -le 1 ] || { echo "DRC-Fehler, siehe $OUT/drc.rpt" >&2; exit 1; }

kicad-cli pcb export gerbers --no-netlist --subtract-soldermask \
  -l F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts -o "$OUT/gerber/" $N.kicad_pcb >/dev/null
kicad-cli pcb export drill --excellon-separate-th --generate-map --map-format gerberx2 -o "$OUT/gerber/" $N.kicad_pcb >/dev/null
kicad-cli pcb export pos --format csv --units mm --side both -o "$OUT/$N-cpl.csv" $N.kicad_pcb >/dev/null
kicad-cli sch export bom --fields 'Reference,Value,Footprint,QUANTITY,LCSC,MPN' --labels 'Designator,Comment,Footprint,Qty,LCSC,MPN' \
  --group-by Value,Footprint --ref-range-delimiter '' -o "$OUT/$N-bom.csv" $N.kicad_sch >/dev/null
(cd "$OUT/.." && python3 -m zipfile -c $N-$REV.zip $N-$REV)
echo "$OUT.zip"
