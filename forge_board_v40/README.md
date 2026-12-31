# Forge Grundplatine V4.0 – KiCad-Nachbau

Hauptplatine des 96ELN mit PCB 4.0: Prozessor, erster DSP, zwei Abtastratenwandler, Netzteil, alle Buchsen und die Steckplätze für die übrigen Karten.

> **Stand:** Schaltplan und Layout sind fertig und am Rechner geprüft. Die Platine ist **nicht gefertigt und nicht am Gerät gemessen**. Offene Prüfungen: [#36](https://github.com/forge-dsp-community/hardware/issues/36).

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_board_v40-3d-top.png) | ![Unterseite](images/forge_board_v40-3d-bottom.png) |

Cinch-, RJ45- und Toslink-Buchsen, die Buchse X105, Schalter, Trimmer und DC/DC-Wandler sind in den Bildern vereinfachte Modelle aus `tools/modelle.py`: Lage und Umriss nach dem Original, Höhen geschätzt. Nicht dargestellt sind DC-NT-1A (Alternative zu DC-NT-1B) und die Stiftleisten JP-IN-1 bis 3.

Original: Mark Duprau, `board/V40` („FORGE_BASE_II“) in [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Der Nachbau steht unter derselben Lizenz.

## Schaltplan

| Blatt | Inhalt |
|---|---|
| `prozessor` | ATxmega IC101, Stecker, Leuchtdioden, EEPROM |
| `bedienung` | Stecker zum Bedienteil, Optokoppler, Lautstärkeeingänge |
| `dsp` | TAS3108 (DSP 1), Takt, Verbindung zur Wandlerkarte |
| `spdif`, `spdif_buchsen` | zwei CT7302, optische und koaxiale Eingänge |
| `eingaenge`, `ausgaenge` | Cinch-Buchsen, Steckplätze, Fernbus (RS-422) |
| `netzteil`, `netzteil_analog` | Einschaltung, 7,5 V, 5 V, 3,3 V, 1,2 V und ±12 V |

## Steckplätze

| Platz | Karte |
|---|---|
| SL-IN-1 bis 6 | [Eingangskarte V3.0](../forge_input_opamp_v30) |
| SL-OU-1 bis 4 | [I/V-Ausgangsplatine V3.0](../forge_es9018_iv_opa_v30) |
| X-MCLK | [Taktplatine V4.0](../forge_board_clock_v40) |
| großer Ausschnitt | [AD/DA-Träger V4.0](../forge_es9018_pcm4202_ad_v40), an halben Bohrungen angelötet (X109, KR1–KR8, AL1–AL4) |

## Was ist Original, was ist gewählt?

Umriss, Bauteilplätze, Leiterbahnführung, Netze und Werte stammen aus den Originalbildern und dem Original-Schaltplan. Von uns gewählt sind die Herstellernummern, der Wert der kleinen Ferrite (600 Ω bei 100 MHz), D-NT-5 (MBRS140) und C10 (100 µF).

Anders als im Original oder leicht zu übersehen:

- **Draht für 7,5 V:** Die Versorgung der Taktplatine hat im Original keine Leiterbahn. Ein Draht führt von W2 zu W1. Ohne ihn läuft die Taktplatine nicht.
- **Doppelplätze:** Wo das Original dieselbe Brücke in zwei Bauformen übereinander vorsieht (A/B), hat der Nachbau einen Platz.
- **C-OZ-3** steht im Original-Schaltplan, hat auf der Originalplatine aber keinen Platz und fehlt deshalb auch hier.
- **SCLKIN von DSP 1** ist auf der Originalplatine nicht angeschlossen, der Nachbau folgt dem Kupfer.
- **R-IN-3, 6, 9, 12, 15, 18** (22 Ω, 2 W) sitzen auf der Unterseite.
- **IC-NT-3 und IC-NT-4** (±12 V) liegen flach auf der Unterseite.
- **Nachträgliche Änderungen** des Originals (`TOP_CHANGES`, `BOTTOM_CHANGES`) sind nicht übernommen.

### Bestückung

- DC/DC-Wandler: **entweder** DC-NT-1A **oder** DC-NT-1B, dazu DC-NT-2. Die Plätze von 1A überlappen die anderen beiden.
- Cinch-Eingänge: X-IN und die abgewinkelten Stiftleisten JP-IN liegen im Original übereinander. Nach den Umrissen passt nur eines von beiden.
- R14 bleibt frei, R13 hält CTRL auf Masse. Unbestückt sind außerdem C6 bis C9, C11, R7 und R8.

### Lötbrücken

| Brücke | Ab Werk | Bedeutung |
|---|---|---|
| SJ-PLL | nach 3V3 | PLL-Einstellung von DSP 1 für 24,576 MHz |
| SJ-CLK | offen | geschlossen kommt der DSP-Takt von der Taktplatine. Dann darf Q-OZ-1 nicht laufen |
| SJ-AD1–3 | 2-3 | Analogeingänge der Wandlerkarte. 1-2 nimmt statt dessen den zweiten CT7302 |
| SJ-CM | zu | Empfangsleitung des zweiten RS-422-Bausteins |
| SJ-DS3 | offen | EEPROM-Adresse, geschlossen liegt A0 auf 3V3 |
| SJ-OPT1–5 | offen | Optionen für die Firmware, geschlossen liegt der Eingang auf Masse |

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine offenen Verbindungen, keine Abstandsfehler. 38 Meldungen, die alle aus dem Original stammen (unten) |
| Bauteillage | Umrisse, Drehung und Polung auf beiden Seiten gegen den Bestückungsdruck des Originals verglichen |
| Netze | jedes Pad liegt auf dem Originalkupfer, die Netze lassen sich 1:1 zuordnen |
| Kupfer | 98 / 99 / 99 / 99 % des Originalkupfers gedeckt (F / In1 / In2 / B) |

Die 38 DRC-Meldungen:

- 33 mal überlappende Belegungsflächen: die wahlweise bestückten DC/DC-Wandler, Widerstände unter stehenden TO-220-Gehäusen, die liegenden Regler auf der Unterseite über den Stiften der Cinch-Buchsen und einige sehr eng stehende Teile
- 4 mal freies Kupfer: Streifen am linken und rechten Rand, im Original ohne Verbindung
- 1 Via ohne Fortsetzung am Ausgang SPDIFO des ersten CT7302

![Kupfervergleich](images/vergleich-kupfer.png)

Grau: beide, rot: nur Original, blau: nur Nachbau. Rote Säume an Leiterbahnen heißen, dass die Bahn hier schmaler ist als im Original. Die roten Stücke im großen Ausschnitt sind Kupfer, das beim Fräsen des Originals wegfällt.

## Fertigung

4 Lagen, 1,6 mm, 160,0 × 119,3 mm. Kleinste Bahn 0,15 mm, kleinster Abstand 0,127 mm, kleinste Bohrung 0,3 mm. Beim Fertiger **halbe Bohrungen an der Kante** (castellated holes) mitbestellen, sie sitzen rund um den großen Ausschnitt.

Die Lagendicke und das Kupfergewicht des Originals sind nicht überliefert.

## Am Aufbau zu prüfen

1. Unbestückte Platine: Passform im Gehäuse, Buchsen, Steckplätze und Ausschnitt für die Wandlerkarte.
2. Netzteil zuerst allein bestücken und mit Strombegrenzung einschalten: 7,5 V, 5 V, 3,3 V, 1,2 V. Mit R1 und R2 die −12 V und +12 V einstellen, bevor eine Karte steckt.
3. Draht W2 nach W1 setzen.
4. Prozessor über X-PDI programmieren, dann DSP 1, beide CT7302 und beide EEPROMs am I²C-Bus suchen.

## Dateien

`forge_board_v40.kicad_*` ist das KiCad-10-Projekt, die übrigen `.kicad_sch` sind seine Blätter, `forge_board.kicad_sym`, `forge_board.pretty/` und `forge_board.3dshapes/` sind Symbole, Footprints und eigene 3D-Modelle, `stueckliste.csv` ist die Stückliste.
Alles wird aus `tools/board.py` erzeugt, Anleitung in [`tools/nachbau`](../tools/nachbau). Ein neuer Lauf überschreibt Handänderungen in KiCad.
