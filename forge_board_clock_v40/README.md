# Forge Taktplatine V4.0 – KiCad-Nachbau

Erzeugt mit einem Si5338 alle Takte des Geräts aus einem Quarzoszillator. Die Platine steckt im Schlitz MCLK des Mainboards und versorgt über Koaxkabel DAC, S/PDIF-Empfänger und USB-Platine.

> **Stand:** Schaltplan und Layout sind fertig und am Rechner geprüft. Die Platine ist **nicht gefertigt und nicht am Gerät gemessen**.

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_board_clock_v40-3d-top.png) | ![Unterseite](images/forge_board_clock_v40-3d-bottom.png) |

Original: Mark Duprau, `m_clock/V40` in [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Der Nachbau steht unter derselben Lizenz.

## Was ist Original, was ist gewählt?

Umriss, Steckzunge, Bauteilplätze, Leiterbahnführung und Netze stammen aus den Originalbildern und dem Original-Schaltplan. **Werte für Widerstände und Kondensatoren nennt der Original-Schaltplan nicht.** Sie sind hier nach den Datenblättern gewählt:

| Teil | Gewählt | Grund |
|---|---|---|
| R1–R4, R6 | 0 Ω | Die CMOS-Ausgänge des Si5338 haben selbst rund 50 Ω (AN408) |
| R101 | 33 Ω | Serienwiderstand am Oszillator |
| R5 | nicht bestückt | Abschluss am Takteingang, nur bei Bedarf |
| P1, P101 | Ferrit 600 Ω bei 100 MHz | Filter der Zuleitungen |
| Kondensatoren | 100 nF und 10 µF, C107 10 nF | Stützung, C107 am Rauschfilter des Reglers |
| IC102 | 24,576 MHz, 3,3 V, DIP-14 | Frequenz aus der Firmware (`BAS_SI5338_MCLK_INIT`). Der 96ELN-3 braucht 49,152 MHz |

**Versorgung:** Der Kontakt heißt im Original-Schaltplan „5V0“, das Mainboard liefert dort aber **7,5 V** (im Gerät ab Werk über einen roten Draht). An diesem Netz hängen nur P101, C102, C106 und IC101, alle vertragen 7,5 V.

**Offen ist IC101:** Im Original-Schaltplan steht „LT1761-5V0“. Mit 7,5 V am Eingang ist das möglich. Dann liefe der Oszillator mit 5 V, und R101 mit R5 müsste den Takt als Teiler auf höchstens 3,73 V bringen, mehr verträgt der Eingang des Si5338 nicht. Der Nachbau nimmt den LT1761-**3.3** mit einem 3,3-V-Oszillator, damit braucht er keinen Teiler. Klären lässt es sich am Originalgerät: Spannung am Oszillator zwischen Pin 14 und Pin 7 messen.

Der Oszillator steht wie im Original über den Bauteilen des Reglers. Er braucht deshalb etwas Abstand zur Platine.

| Buchse | Ziel |
|---|---|
| X-CLK-1 | USB-Audio-Platine |
| X-CLK-2 | zweiter USB-Takt |
| X-CLK-3 | S/PDIF-Empfänger |
| X-CLK-4 | DAC (X103 der AD/DA-Platine) |

Der Takt für die DSPs geht über die Steckzunge. I²C-Adresse des Si5338: 0x70.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine Meldung, keine offenen Verbindungen |
| Netze | jedes Pad liegt auf dem Originalkupfer, die Netze lassen sich 1:1 zuordnen |
| Kupfer | 99 / 100 / 100 / 98 % des Originalkupfers gedeckt (F / In1 / In2 / B) |

![Kupfervergleich](images/vergleich-kupfer.png)

Grau: beide, rot: nur Original, blau: nur Nachbau. Rote Säume an Leiterbahnen heißen, dass die Bahn hier schmaler ist als im Original.

## Fertigung

4 Lagen, 1,6 mm, 34,7 × 24,6 mm. Kleinste Bahn 0,15 mm, kleinster Abstand 0,127 mm, kleinste Bohrung 0,3 mm.

## Am Aufbau zu prüfen

1. Spannung am Oszillator einer Originalplatine (Pin 14 gegen Pin 7): 3,3 V oder 5 V?
2. Passform der Steckzunge und der Höhe von IC102.
3. 3,3 V am Oszillator, bevor der Si5338 bestückt wird.
4. Alle fünf Takte mit dem Oszilloskop: Frequenz, Pegel, Überschwingen.

## Dateien

`forge_board_clock_v40.kicad_*` ist das KiCad-10-Projekt, `forge_clock.kicad_sym` und `forge_clock.pretty/` sind Symbole und Footprints, `stueckliste.csv` ist die Stückliste.
Alles wird aus `tools/board.py` erzeugt, Anleitung in [`tools/nachbau`](../tools/nachbau). Ein neuer Lauf überschreibt Handänderungen in KiCad.
