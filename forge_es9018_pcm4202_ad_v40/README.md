# Forge ES9018/PCM4202 AD/DA V4.0 – KiCad-Nachbau

Vollständiger Nachbau der zentralen AD/DA-Trägerplatine der Forge DSP 96ELN / ETON CORE D8 (V4.0) in KiCad 10:
3× PCM4202 (6 Eingangskanäle), ES9018S (8 Ausgangskanäle), PCA9554A (I²C-Portexpander).
Die I/V-Ausgangskarten ([V3.0](../forge_es9018_iv_opa_v30)) stecken in J1–J4, die Eingangskarten in den Schlitzen J11–J16.

> **Stand:** Schaltplan und Layout sind fertig und am Rechner geprüft. Die Platine ist **noch nicht gefertigt und nicht am Gerät gemessen**.
> Was vor und nach dem Aufbau zu prüfen ist, steht unter [Inbetriebnahme](#inbetriebnahme).

| Unterseite (Bauteile) | Oberseite |
|---|---|
| ![AD/DA V4.0 Unterseite](images/forge_es9018_pcm4202_ad_v40-3d-bottom.png) | ![AD/DA V4.0 Oberseite](images/forge_es9018_pcm4202_ad_v40-3d-top.png) |

Original: Mark Duprau, `ad_da/eln_ad_da/V40` in [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Der Nachbau steht unter derselben Lizenz.

## Vor dem ersten Einschalten

| Teil | Einstellung | Warum |
|---|---|---|
| **JP1 (FS0)** | Mitte mit **H** verlöten | ADC im Dual-Rate-Betrieb für 96 kHz (Slave, FS2/1/0 = 001) |
| **JP2 (FS1)** | Mitte mit **L** verlöten | wie oben |
| **JP3 (HPFD)** | Mitte mit **L** verlöten | Hochpass der ADC an (H = aus) |
| **X102** | Drahtbrücke auf **1–2**, auf der Oberseite eingelötet | versorgt den AVCC-Puffer U203. Ohne Brücke hat der ES9018 keine Analogversorgung. Fremdspeisung an Pin 2 höchstens 5,5 V |
| JP4, JP5 | nichts tun | Regler sind in Kupfer eingeschaltet (1–2) |
| JP6 | offen lassen | GND und AGND treffen sich auf dem Mainboard (SW102) |
| R201–R204 | nicht bestücken | nur für einstellbare Regler |

JP1–JP3 sind auch auf der Originalplatine offen und wurden dort beim Bestücken gelötet.

## Was ist Original, was ist gewählt?

**Aus den Originaldaten übernommen:** Umriss, Schlitze, Randkontakt, alle Bauteilplätze, Bohrungen, Lagenaufbau, Leiterbahnführung und Netze, dazu alle Bauteile mit Namen im Original-Schaltplan.
Die Originaldaten bestehen nur aus Bildern mit 300 dpi (Eagle-Lagen, Schaltplan, Eurocircuits-PDF). Echte Gerber- oder Eagle-Dateien gibt es nicht.

**Selbst gewählt:** Die Spannungsversorgung des ES9018 fehlt im Original-Schaltplan. Die Schaltung ist aus dem Kupfer abgelesen, Typen und Werte sind passend zu Gehäuse und Anschlussbelegung gewählt. Diese Teile heißen hier 2xx:

| Ref | Gewählt | Aufgabe |
|---|---|---|
| U201 | TPS7A2012PDBVR | 1,2 V für VDD_L/R des ES9018 |
| U202 | MCP1700T-1202E/MB | 1,2 V für den Digitalkern |
| U204 | TPS7A2033PDBVR | 3,3-V-Referenz |
| U203 | OPA2365AIDR | zwei Folger, je einer für AVCC_L und AVCC_R |
| C213, C214 | 47 µF Tantal, ESR 110 mΩ (TPSC476K016R0110) | Ausgangskondensator der Folger. **Nicht durch Keramik ersetzen**, der ESR hält den Folger stabil |
| R207–R210 | 1 kΩ 0,1 % | halbe AVCC als Bezug für die I/V-Karten |
| FB201–FB203 | 600 Ω bei 100 MHz | Filter der drei Zuleitungen |
| D201 | grüne LED 0603 | leuchtet durch eine Bohrung zur Oberseite, also **kopfüber** einlöten |

Auch die Bauteilwerte, die im Original-Schaltplan nicht stehen (etwa die 100-nF-Stützkondensatoren am ES9018), folgen den Datenblättern. Alle Typen stehen in [`stueckliste.csv`](stueckliste.csv).

**Bewusste Abweichungen vom Original**

* Die Lötkontakte an den Schlitzen haben rund 0,2 mm Abstand zur Fräskante, im Original enden sie bündig.
* Vias sind mit Lötstopp abgedeckt, außer den Messpunkten LOCK und A.MUTE.
* Bauteilnamen sind aufgedruckt. C48 fand keinen Platz.

Pin 2, 10, 12, 17–20 und 24 des Randkontakts sind wie im Original nicht angeschlossen. Die DAC-Daten kommen vom x_core-Modul über X101 (Buchsenleiste 1×4 auf der Oberseite, 4,5 mm hoch wie die 1×20-Leiste in X109 des [Mainboards](../forge_board_v40)), der MCLK des ES9018 über das Koaxkabel an X103.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine Fehler, keine offenen Verbindungen, keine Abweichung zwischen Schaltplan und Platine. 7 Warnungen: Vias mit nur einer angeschlossenen Lage. Sie sind im Original ebenso (6× VCOM, Messpunkt A.MUTE) |
| Netze | jedes Pad liegt auf dem Originalkupfer, die Netze lassen sich 1:1 zuordnen |
| Kupfer | 97 / 96 / 97 / 92 % des Originalkupfers gedeckt (F / In1 / In2 / B) |

Zwei Regeln in der `.kicad_dru` nehmen Stellen aus, die im Original so gebaut sind: Der Randkontakt reicht über die Platinenkante, und R201/R202 teilen sich ein Pad.

![Kupfervergleich](images/vergleich-kupfer.png)

Grau: beide, rot: nur Original, blau: nur Nachbau. Größere rote Flächen sind vor allem die zurückgesetzten Schlitzkanten, blaue Säume kommen vom engeren Abstand der Flächen.

## Fertigung

4 Lagen, 1,6 mm, 52,9 × 56,1 mm. Kleinste Bahn 0,15 mm, kleinster Abstand 0,127 mm, kleinste Bohrung 0,25 mm.
**Halblöcher** (castellated holes) am linken Rand und an den Ecken ausdrücklich mitbestellen.

Wie im Original liegen einige Vias in Lötpads. Bei maschineller Bestückung sollten sie gefüllt und überdeckelt werden, von Hand ist das kein Problem.

## Inbetriebnahme

Diese Punkte lassen sich erst an der aufgebauten Platine klären:

1. **Passform** auf dem Mainboard und mit den I/V- und Eingangskarten. Dafür genügt eine unbestückte Platine.
2. Vor dem Einbau auf Kurzschluss prüfen: 3V3, 5V0, 1V2 und AVCC gegen Masse.
3. **Spannungen**, am besten vor dem Bestücken des ES9018: AVCC_L und AVCC_R 3,3 V, 1V2_AVCC und 1V2_DVCC 1,2 V, I.1-VREF und I.2-VREF 1,65 V.
4. **AVCC_L und AVCC_R mit dem Oszilloskop** auf Schwingen prüfen. Die Stabilität der Folger ist nur gerechnet (rund 76° Phasenreserve).
5. LOCK (Messpunkt) und Erkennung der Wandler durch die Firmware: ES9018 auf 0x90, Portexpander auf 0x3F (7 Bit).
6. Rauschen und Klirrfaktor im Vergleich zur Originalplatine.

## Dateien

| Datei | Inhalt |
|---|---|
| `forge_es9018_pcm4202_ad_v40.kicad_*` | KiCad-10-Projekt |
| `forge_ad_da.kicad_sym`, `forge_ad_da.pretty/` | Symbole und Footprints des Projekts |
| `stueckliste.csv` | Stückliste mit Herstellernummern |
| `tools/` | erzeugt das Projekt: `parts.py` (Bauteile, Netze, Padlagen), `gen_sch.py`, `layout.py`, `build_pcb.py`, `build.sh`, `render.sh`, `vergleich.py` |
| `rekonstruktion/` | aus den Originalbildern gewonnene Daten (`model.json`, `polys.json`) und die Skripte dazu |

Schaltplan und Platine werden aus `tools/parts.py` erzeugt (`tools/build.sh`). Wer in KiCad von Hand ändert, sollte das Skript danach nicht mehr laufen lassen, es überschreibt beide Dateien.
