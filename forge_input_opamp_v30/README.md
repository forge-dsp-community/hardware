# Forge Eingangskarte V3.0 – KiCad-Nachbau

Symmetrischer Eingangsverstärker mit OPA4132, Pegelsteller und Treiber für den ADC. In einem 96ELN stecken sechs Stück davon in den Schlitzen der [AD/DA-Platine](../forge_es9018_pcm4202_ad_v40).

> **Stand:** Schaltplan und Layout sind fertig und am Rechner geprüft. Die Platine ist **nicht gefertigt und nicht am Gerät gemessen**.

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_input_opamp_v30-3d-top.png) | ![Unterseite](images/forge_input_opamp_v30-3d-bottom.png) |

Original: Mark Duprau, `input/V30` in [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Der Nachbau steht unter derselben Lizenz.

## Was ist Original, was ist gewählt?

Umriss, Steckzunge, Bauteilplätze, Leiterbahnführung, Netze und alle Werte stammen aus den Originalbildern und dem Original-Schaltplan. Die Herstellernummern sind von uns gewählt.

* **C111–C114** (10 µF, 16 V): Es passen nur SMD-Elkos mit 3 mm Durchmesser (Sockel 3,3 × 3,3 mm). Der Typ ist in der Stückliste offen, weil hier keiner mit Lagerbestand geprüft wurde.
* **T101**: Bourns 3296P. Bohrbild und Gehäuse passen zum Original, der Typ steht dort nicht.

Steckzunge von links nach rechts, Bauteilseite oben: I+, I−, −15 V, AGND, +15 V, O−, O+. Die Eingänge liegen auf der Oberseite, die Ausgänge auf der Unterseite, die Versorgung auf beiden.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine Meldung, keine offenen Verbindungen |
| Netze | jedes Pad liegt auf dem Originalkupfer, die Netze lassen sich 1:1 zuordnen |
| Kupfer | 95 / 100 % des Originalkupfers gedeckt (F / B) |

![Kupfervergleich](images/vergleich-kupfer.png)

Grau: beide, rot: nur Original, blau: nur Nachbau. Rote Säume an Leiterbahnen heißen, dass die Bahn hier schmaler ist als im Original.

## Fertigung

2 Lagen, 1,6 mm, 25,0 × 24,7 mm. Kleinste Bahn 0,15 mm, kleinster Abstand 0,127 mm, kleinste Bohrung 0,3 mm.

## Am Aufbau zu prüfen

1. Passform der Zunge in den Schlitzen J11–J16. Dafür genügt eine unbestückte Platine.
2. Drehrichtung und Regelbereich von T101.
3. Rauschen und Klirrfaktor im Vergleich zur Originalkarte.

## Dateien

`forge_input_opamp_v30.kicad_*` ist das KiCad-10-Projekt, `forge_input.kicad_sym` und `forge_input.pretty/` sind Symbole und Footprints, `stueckliste.csv` ist die Stückliste.
Alles wird aus `tools/board.py` erzeugt, Anleitung in [`tools/nachbau`](../tools/nachbau). Ein neuer Lauf überschreibt Handänderungen in KiCad.
