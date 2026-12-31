# UsbAudioPCB: Originalnachbau der USB-Audio/COM-Platine V4.0i

XMOS XU208 (USB-Audio, I²S/S/PDIF an X104), CP2102 (USB-COM), microSD, QSPI-Flash, Stecker X101/X104 zum Mainboard.
Schaltung wie im Original, einzige Änderung am Umriss ist die Aussparung über X-PDI für einen Dupont-Stecker.
Als Referenz und Ersatz für die Originalplatine ([#3](https://github.com/forge-dsp-community/hardware/issues/3)). Die Weiterentwicklung liegt in [UsbAudioPCB_NG](../UsbAudioPCB_NG).

> **Stand:** Entwurf, nicht gefertigt, nicht am Gerät geprüft. Die Platine ist vollständig geroutet. Der KiCad-DRC meldet als Fehler
> nur Überlappungen der Bauteilhöfe, dazu Hinweise zum Bestückungsdruck und Abweichungen bei den Netznamen (siehe unten).

| Seite F (KiCad vorne) | Seite B (KiCad hinten) |
|---|---|
| ![UsbAudioPCB Seite F](images/UsbAudioPCB-3d-top.png) | ![UsbAudioPCB Seite B](images/UsbAudioPCB-3d-bottom.png) |

3D-Renderings aus KiCad (`kicad-cli pcb render --rotate '-35,0,±30' --zoom 0.9`, + für Seite F, − für Seite B). Die Platine sitzt im Forge mit **Seite B nach oben**: Seite F zeigt zum Mainboard, die Stiftleisten X101/X104 stecken von B durch die Platine ins Mainboard. Auf F trägt sie nur microSD-Halter und USB-B-Buchse; beide fehlen im Bild, weil die KiCad-Bibliothek dafür keine Modelle hat.

Schaltung und Lage der Bauteile folgen der Platine V4.0i. Abweichungen sind in den Skripten unter `tools/` mit `PORT` markiert.

**Bekannte Punkte:** Sie sind in der [UsbAudioPCB_NG](../UsbAudioPCB_NG) behoben, hier aber unverändert ([#26](https://github.com/forge-dsp-community/hardware/issues/26)):

- Das High-Speed-Paar zum XU208 ist nicht gekoppelt geroutet, und in der Platine ist kein Lagenaufbau eingetragen
  ([#10](https://github.com/forge-dsp-community/hardware/issues/10)). Vor einer Bestellung nachbessern.
- REGIN des CP2102 ist offen wie im Original, und an den USB-Buchsen fehlt ein Schutz gegen Überspannung.
- Der DRC meldet 3 Überlappungen der Bauteilhöfe um X102, X103, X105 und SW101. Der Abgleich mit dem Schaltplan meldet 199 Abweichungen,
  weil die Netznamen dort mit „/“ beginnen.

**Taster SW101:** Wie im Original sitzt er in der Aussparung der Platinenkante und stützt sich dort ab, der Druck geht nicht in die Lötstellen. Nach Fotos und
Kupferbild des Originals ist es ein Panasonic EVPAE, eingetragen ist der EVPAEBB2A (LCSC C79149). Der Footprint ist aus dem Kupfer der V4.0i abgeleitet und
noch nicht mit der Zeichnung von Panasonic verglichen ([#17](https://github.com/forge-dsp-community/hardware/issues/17)).

**Erzeugen:** Alles unter `tools/`, pcbnew-Python von KiCad 10 (`/usr/bin/python3`):

1. `gen_sch.py`, `gen_pcb.py`: Schaltplan und Platine aus `parts.py`/`placement.py`.
2. `fanout.py`: Durchkontaktierungen der Ebenennetze (GND auf In1, +3V3/XMOS.3V3/XMOS.1V0 auf In2).
3. `route_nc.py UsbAudioPCB.kicad_pcb 40 routed.kicad_pcb`: Raster-Router (0,1 mm, 45°) mit PathFinder-Verhandlung,
   gibt je Runde die Konfliktstellen aus und speichert den besten Stand (rund 70 min).
4. `cleanup.py routed.kicad_pcb`: Netze mit DRC-Fehlern neu routen (half beim aktuellen Stand nicht).
5. `fix_route.py`: Handkorrekturen für genau diesen Lauf, danach Zonen füllen und `kicad-cli pcb drc`.

`opt_place.py` sucht Drehungen und Tausche nach Ratsnest-Kreuzungen, `netmap.py` zeichnet Prüfbilder mit Netznamen.

## 3D-Modelle

`3d/` enthält **selbst gezeichnete, vereinfachte Körper** für Bauteile, für die die KiCad-Bibliothek keine Modelle hat.
Die Höhen stehen in [`../UsbAudioPCB_NG/tools/models3d.py`](../UsbAudioPCB_NG/tools/models3d.py), die Form des Tasters ist nach Fotos geschätzt.
Die übrigen Modelle kommen aus der KiCad-Bibliothek.

## Lizenz

Nachbau der Platine `pcbs/usb/com_audio/V40i` von **Mark Duprau** (Forge DSP). Er steht wie das Original unter [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
Abweichungen vom Original sind in den Skripten unter `tools/` mit `PORT` markiert.
