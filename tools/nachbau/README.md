# Werkzeug für die KiCad-Nachbauten

Die Originaldaten von [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs) sind nur Bilder (Eagle-Lagen mit 300 dpi). Diese Skripte machen daraus mit einer abgelesenen Bauteilliste ein vollständiges KiCad-Projekt.
Benutzt von `forge_input_opamp_v30`, `forge_board_clock_v40`, `forge_x_core_v30` und `forge_board_v40`. Die AD/DA-Platine und die USB-Platinen haben eigene, ältere Skripte.

| Datei | Aufgabe |
|---|---|
| `<Projekt>/tools/board.py` | Bauteile, Netze, Umriss und Schaltplanzeichnung **einer** Platine, einzige Stelle zum Ändern |
| `rek.py` | liest die Bilder: Kupferinseln, Vias, Pads, Bauteilkreuze |
| `match.py` | setzt die Bauteile auf ihre Plätze und prüft jedes Pad gegen das Originalkupfer |
| `layout.py` | zieht das Originalkupfer als Leiterbahnen und Flächen nach |
| `fp.py`, `sch.py`, `pcb.py` | schreiben Footprints, Schaltplan und Platine |
| `zuordnung.py` | nur die Netzprüfung, dauert Sekunden |
| `vergleich.py` | Bild und Prozentwert: Nachbau gegen Originalkupfer |

```sh
tools/nachbau/build.sh forge_x_core_v30            # Projekt neu erzeugen, dann ERC und DRC
export FORGE_PCBS=/pfad/zu/forge-dsp-pcbs
tools/nachbau/build.sh forge_x_core_v30 layout     # zusätzlich das Kupfer neu aus den Bildern
tools/nachbau/render.sh forge_x_core_v30           # Bilder für die README
```

Nötig sind KiCad 10 (`kicad-cli`, `KPY` = Python mit `pcbnew`) und für `layout` Python mit numpy, scipy, opencv, numba und Pillow.

Einstellungen in `board.py` für schwierige Bilder und große Platinen:

| Name | Wirkung |
|---|---|
| `REK = dict(arm=, heal={Lage: px}, cut=[...])` | Größe der Bauteilkreuze, abgerissene Trennlinien automatisch schließen, einzelne Trennlinien von Hand nachziehen |
| `SOLVE = dict(near=, extra=)` | Teil gehört in die Nähe eines anderen, Padpaare deren Kreuz unter anderem Druck liegt |
| `cast=1` an einem Pad | halbe Bohrung an der Platinenkante, wird innen angeschlossen |
| `neu=(x, y, Drehung)` an einem Teil | Platz in mm, den es im Original nicht gibt. Das Teil bleibt bei der Netzprüfung außen vor |
| `orig={Pad: Netz}` an einem Teil | Netz des Pads auf der Originalplatine, wenn der Nachbau bewusst abweicht |
| `aenderung(J)` | ändert das nachgezogene Kupfer an diesen Stellen |
| `ITER = {Lage: n}` | Zahl der Durchläufe beim Nachziehen einer Lage (Vorgabe 4) |
| `SOLID`, `SOLIDFP` | Pads ohne Wärmestege, wenn sie nur an einem schmalen Steg der Fläche hängen |

Einzelne Lagen neu rechnen: im Projektordner `python3 ../tools/nachbau/nachbau.py . layout In2.Cu`, danach `build.sh` ohne `layout`.
