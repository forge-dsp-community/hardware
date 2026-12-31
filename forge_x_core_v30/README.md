# Forge DSP-Karte x_core V3.0 – KiCad-Nachbau

Zusatzkarte mit zwei TAS3108. Sie steckt mit drei Stiftleisten über dem Mainboard und bringt DSP 2 und DSP 3 mit je einem EEPROM.

> **Stand:** Schaltplan und Layout sind fertig und am Rechner geprüft. Die Platine ist **nicht gefertigt und nicht am Gerät gemessen**.

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_x_core_v30-3d-top.png) | ![Unterseite](images/forge_x_core_v30-3d-bottom.png) |

Original: Mark Duprau, `x_core/V30` in [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Der Nachbau steht unter derselben Lizenz.

## Was ist Original, was ist gewählt?

Umriss, Bauteilplätze, Leiterbahnführung, Netze und Werte stammen aus den Originalbildern und dem Original-Schaltplan. Die Herstellernummern sind von uns gewählt, ebenso der Wert der Ferrite P1 und P101 (600 Ω bei 100 MHz), den der Schaltplan nicht nennt.

| | IC106 (DSP 2) | IC1 (DSP 3) |
|---|---|---|
| Lage auf der Karte | unten | oben |
| CS0 | GND | 3V3 |
| Dateneingänge | DSP.IN.1–4 | DSP.IN.3 und 4 |
| Ausgänge | DSP.2.OUT.1–4 | DSP.3.OUT.1 und 2 |
| EEPROM, A0 | IC107, GND | IC2, 3V3 |

### Lötbrücken

| Brücke | Ab Werk | Bedeutung |
|---|---|---|
| JP1, JP2 | zu | Ausgänge 3 und 4 kommen von IC106 |
| JP3, JP4 | offen | Ausgänge 3 und 4 kommen von IC1. Vorher JP1 und JP2 auftrennen, sonst treiben zwei Ausgänge gegeneinander |
| JP5 | zu | MCLK kommt von der Stiftleiste. Für den Takt über das Koaxkabel an X3 auftrennen |

Die Stiftleisten X1, X2 und X4 (Raster 2,0 mm) werden von unten eingesteckt. Pin 15 von X1 heißt im Original BCLK.2 und ist auf der Karte nicht angeschlossen.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine Meldung, keine offenen Verbindungen |
| Netze | jedes Pad liegt auf dem Originalkupfer, die Netze lassen sich 1:1 zuordnen |
| Kupfer | 96 / 99 / 99 / 100 % des Originalkupfers gedeckt (F / In1 / In2 / B) |

![Kupfervergleich](images/vergleich-kupfer.png)

Grau: beide, rot: nur Original, blau: nur Nachbau. Rote Säume an Leiterbahnen heißen, dass die Bahn hier schmaler ist als im Original.

## Fertigung

4 Lagen, 1,6 mm, 34,6 × 42,9 mm. Kleinste Bahn 0,15 mm, kleinster Abstand 0,127 mm, kleinste Bohrung 0,3 mm. Die Kühlflächen der TAS3108 haben Vias im Pad, bei maschineller Bestückung füllen und überdeckeln lassen.

## Am Aufbau zu prüfen

1. Passform auf dem Mainboard und Höhe der Stiftleisten.
2. 3V3 auf Kurzschluss prüfen, bevor die Karte gesteckt wird.
3. Beide DSPs melden sich am I²C-Bus und starten mit der Firmware.

## Dateien

`forge_x_core_v30.kicad_*` ist das KiCad-10-Projekt, `forge_x_core.kicad_sym` und `forge_x_core.pretty/` sind Symbole und Footprints, `stueckliste.csv` ist die Stückliste.
Alles wird aus `tools/board.py` erzeugt, Anleitung in [`tools/nachbau`](../tools/nachbau). Ein neuer Lauf überschreibt Handänderungen in KiCad.
