# Forge Grundplatine V4.0 – KiCad-Nachbau

Hauptplatine des 96ELN mit PCB 4.0: Prozessor, erster DSP, zwei Abtastratenwandler, Netzteil, alle Buchsen und die Steckplätze für die übrigen Karten.

> **Stand:** Schaltplan und Layout sind fertig und am Rechner geprüft. Die Platine ist **nicht gefertigt und nicht am Gerät gemessen**. Offene Prüfungen: [#36](https://github.com/forge-dsp-community/hardware/issues/36).

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_board_v40-3d-top.png) | ![Unterseite](images/forge_board_v40-3d-bottom.png) |

Cinch-, RJ45- und Toslink-Buchsen, die Buchse X105, Schalter, Trimmer, LEDs, Elkos und DC/DC-Wandler sind in den Bildern vereinfachte Modelle aus `tools/modelle.py`: Lage und Umriss nach dem Original, Höhen geschätzt. Unbestückte Plätze sind leer. Die LEDs sind im Gerät glasklar, hier zeigen sie ihre Leuchtfarbe.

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

Umriss, Bauteilplätze, Leiterbahnführung, Netze und Werte stammen aus den Originalbildern und dem Original-Schaltplan. Von uns gewählt sind die Herstellernummern, der Wert der kleinen Ferrite (600 Ω bei 100 MHz), D-NT-5 (MBRS140), D-NT-6 (MBRA340) und C10 (100 µF).

Anders als im Original oder leicht zu übersehen:

- **Werksdrähte:** Die Drähte, mit denen das Originalgerät ab Werk nachgebessert ist, sind hier Leiterbahnen ([unten](#werksdrähte)). Dort und bei den [Dioden des Schaltreglers](#dioden-und-snubber-am-schaltregler) weicht das Kupfer bewusst vom Original ab.
- **Doppelplätze:** Wo das Original dieselbe Brücke in zwei Bauformen übereinander vorsieht (A/B), hat der Nachbau einen Platz.
- **C-OZ-3** steht im Original-Schaltplan, hat auf der Originalplatine aber keinen Platz und fehlt deshalb auch hier.
- **SCLKIN von DSP 1** ist auf der Originalplatine nicht angeschlossen, der Nachbau folgt dem Kupfer.
- **R-IN-3, 6, 9, 12, 15, 18** (22 Ω, 2 W) sitzen auf der Unterseite.
- **IC-NT-2** (5 V), **IC-NT-3 und IC-NT-4** (±12 V) liegen flach auf der Unterseite und geben ihre Wärme über Wärmeleitpads ans Gehäuse ab. Bei IC-NT-2 lässt sich das aus den Lötstellen und dem Pad auf den Fotos schließen, das Bauteil selbst ist verdeckt. Die Fahnen führen Spannung und müssen isoliert bleiben.
- **Nachträgliche Änderungen** des Originals (`TOP_CHANGES`, `BOTTOM_CHANGES`) sind nicht übernommen.

### Werksdrähte

Bestimmt anhand von Fotos zweier Geräte, mit den Originalbildern zur Deckung gebracht.

| Draht im Gerät | Verbindet | Im Nachbau |
|---|---|---|
| rot, Unterseite | W2 mit W1: 7,5 V zur Taktplatine | Leiterbahn 0,8 mm auf der Unterseite |
| dünner Kupferdraht | R10 mit dem Ausgangselko C-NT-26: Rückführung der 3,3 V vor statt hinter P-NT-5 | Leiterbahn, die alte Verbindung hinter P-NT-5 entfällt |
| Bügel neben C12 | C12 mit den Durchkontaktierungen des Eingangs (VSW) | breite Leiterbahn, Pads ohne Wärmestege |
| Bügel am Stromeingang | zusätzliche Diode in Reihe mit P-NT-6 | **D-NT-6** auf dem Platz von P-NT-6 |
| dick (1,4 mm), Oberseite | GND mit der Aufsatzplatine an X-EXT_AUDIO | Bohrung **W4** an der Stelle des Originals (dort ein Via mit 1,4 mm), auf 1,6 mm vergrößert, damit der Draht hineinpasst |
| braun, Unterseite | GND mit dem Gehäuse | bleibt ein Draht: Lötfläche **W3** (Gehäusemasse) |

**D-NT-6:** Typ und Aufdruck sind nicht bekannt. Lage in Reihe und Stromrichtung sprechen für einen Verpolschutz, die Richtung ergibt sich daraus. Angenommen ist eine MBRA340 (Schottky, 3 A, 40 V), derselbe Typ wie D1 und D2. Das zweite Bauteil auf diesem Platz (schwarz, 1210, ohne Aufdruck) entfällt.

Der Draht von der Cinch-Buchse zu den Elkos auf der Oberseite ist eine nachgerüstete Audiomasse und gehört nicht zum Original.

### Dioden und Snubber am Schaltregler

Im Original haben D1 und D2 Lötflächen für die Bauform SMC. Bestückt ist ab Werk die kleinere MBRA340 (SMA, Aufdruck A34), daneben auf freigekratztem Kupfer und mit je einem Kondensator und einem Widerstand 3,3 Ω in Reihe parallel zur Diode (RC-Snubber gegen Schaltspitzen). Im Nachbau hat beides eigene Lötflächen an derselben Stelle:

| Zweig | Diode | Snubber | Leer, wie im Gerät |
|---|---|---|---|
| 7,5 V | D2 | C4A, R6A | C4, R6 |
| 3,3 V | D1 | C2A, R4A | C2, R4 |

- **Kondensator:** Er trägt keinen Aufdruck. Der Nachbau nimmt 1 nF / 50 V C0G, den Wert der Plätze C2 und C4 im Original-Schaltplan. Dass im Gerät derselbe Wert sitzt, ist eine Annahme. Das Datenblatt des TPS54283 empfiehlt 330 pF bis 1 nF.
- **Verlustleistung am Widerstand:** C · U² · f, bei 1 nF und 300 kHz sind das 62 mW bei 14,4 V und 77 mW bei 16 V. Bauform 0805 verträgt 125 mW.
- **Durchkontaktierungen** zu den Drosseln L-NT-4 und L-NT-5: Statt sechs großer unter der Diode sind es je Zweig fünf mit 0,4 mm Bohrung daneben, damit beim maschinellen Löten kein Zinn abfließt.

### Bestückung

- **DC/DC-Wandler:** Auf DC-NT-1A sitzt ein Mean Well **DCW08A-12** (9–18 V auf ±12 V, ±335 mA). Ein zweites Gerät hat den **DCW05A-12** (±230 mA), er passt auf denselben Platz. DC-NT-1B und DC-NT-2 (SIP-8) bleiben frei. Das Datenblatt des DCW08 nennt höchstens 100 µF Last je Ausgang, im Original-Schaltplan hängen 330 µF daran (C-NT-13, C-NT-15). Der Nachbau folgt dem Original, der Anlauf ist am Aufbau zu prüfen.
- **SW102** ist im Gerät nicht bestückt. Er würde AGND und GND direkt verbinden, ohne ihn koppelt hier nur C-NT-24.
- **R1, R2:** stehende Trimmer, Schraube oben (Bourns 3269W, 10 kΩ).
- **LEDs:** LED103 grün, LED102 gelb, LED101 rot, 3 mm, bedrahtet. **Nicht auf die Platine aufsetzen:** Sie stehen auf langen Beinen, die Spitze liegt **26,0 mm über der Oberseite der Platine** und schließt bündig mit dem Gehäusedeckel ab (am Gerät gesehen, Höhe aus den Gehäusemaßen berechnet, etwa ±0,3 mm). Der Kragen sitzt dann rund 21 mm über der Platine. Die Bohrungen im Deckel haben 3,3 mm, die LEDs müssen also senkrecht stehen.
- **Werte nach dem Gerät statt nach dem Original-Schaltplan:**

| Teil | Schaltplan | Gerät und Nachbau |
|---|---|---|
| C-NT-10, C-NT-26 | 330 µF / 16 V | 270 µF / 16 V, Polymer |
| C-NT-4 | 150 µF / 25 V | 470 µF / 16 V, Polymer |
| C-NT-21, C-NT-23 | 560 µF / 35 V | 470 µF / 16 V, Polymer |
| C-NT-17, C-NT-19 | 10 µF / 25 V | 56 µF / 25 V, Polymer (Aufdruck SEPF) |
| L-NT-1 | 68 µH | 47 µH (Aufdruck 470) |
| IC105 | TLP281-4 | TLP291-4 |

- **Elkos:** Die Polymer-Typen haben einen blanken Aluminiumbecher. C-NT-1 (Nichicon, 1500 µF / 25 V), C-NT-11, C-NT-13 und C-NT-15 sind gewöhnliche Elkos mit schwarzem Mantel.
- **JP-IN-1 bis 3** sind von der **Unterseite** gesteckt und zeigen zum Rand, X-IN sitzt darüber auf der Oberseite. Auf den Fotos steckt je eine Brücke auf 5–6.
- **Q-OZ-2** ist leer, der Takt für die CT7302 kommt über das Koaxkabel an MCLK-SPDIF. Q-OZ-1 ist auf den Fotos verdeckt.
- R14 bleibt frei, R13 hält CTRL auf Masse. Unbestückt sind außerdem C6 bis C9, C11, R7 und R8.

### Lötbrücken

| Brücke | Ab Werk | Bedeutung |
|---|---|---|
| JP1 (sec.spdif) | Stellung I | Optischer Port 2: **I** Eingang, **O** Ausgang, **B** Port 1 durchschleifen (unten) |
| SJ-PLL | nach 3V3 | PLL-Einstellung von DSP 1 für 24,576 MHz |
| SJ-CLK | offen | geschlossen kommt der DSP-Takt von der Taktplatine. Dann darf Q-OZ-1 nicht laufen |
| SJ-AD1–3 | 2-3 | Analogeingänge der Wandlerkarte. 1-2 nimmt statt dessen den zweiten CT7302 |
| SJ-CM | zu | Empfangsleitung des zweiten RS-422-Bausteins |
| SJ-DS3 | offen | EEPROM-Adresse, geschlossen liegt A0 auf 3V3 |
| SJ-OPT1–5 | offen | Optionen für die Firmware, geschlossen liegt der Eingang auf Masse |

JP1 ist ein Lötfeld für **Drahtbrücken**, keine Stiftleiste. Die Brücken werden von Hand gesetzt, ohne sie ist Port 2 ohne Funktion. Die Legende O/B/I steht daneben auf der Platine.

| Stellung | Brücken | Modul an Port 2 |
|---|---|---|
| **I** (ab Werk) | 2–4, 1–3, 5–7 | Empfänger |
| **O** | 1–2, 3–5, 7–8 | Sender |
| **B** | 1–2, 3–5, 6–7 | Sender |

Nie 1–3 und 3–5 gleichzeitig brücken, das verbindet 3,3 V mit Masse. Für den Umbau auf Ausgang sind noch Kondensatoren zu entfernen: [mods/spdif-out](../mods/spdif-out).

### Leisten

- **Buchsenleisten:** X-COM und JP2 (USB-Platine), X-EXT_AUDIO (Aufsatzplatine) und X108 (DSP-Karte). Die Aufsteckplatinen haben die Stifte.
- **Buchsenleiste in X109:** 1×20, Raster 2,0 mm, 4,5 mm hoch (am Gerät gemessen). Sie steckt in den halben Bohrungen zwischen Mainboard und AD/DA-Träger, wird beim Zusammenlöten der beiden Platinen mit verlötet und nimmt X1 der DSP-Karte auf. Deshalb steht sie nicht in der Stückliste dieser Platine. Für X108 ist dieselbe Höhe angenommen, damit die Karte gerade sitzt.
- **Stiftleisten:** X-PDI (Programmierstecker) und JP-IN-1 bis 3 (abgewinkelt, von unten).
- **Wannenstecker:** U$8 (2×5, abgewinkelt). Das Gehäuse darf höchstens 15 mm breit sein (am Gerät gemessen). Eine übliche Wanne mit 20,3 mm stößt an die USB-B-Buchse der USB-Platine.
- **Nicht bestückt:** X-CM-2 (IR).

### Platz im Originalgehäuse

Aus dem Gehäuse ausgemessen, Höhen ab Oberseite der Platine: bis zu den Rippen des Deckels 22,2 mm, unter der Platine 6,7 mm bis zu den Rippen des Bodens.

- **C-NT-1** darf höchstens 22 mm hoch sein.
- **Unter der Platine** liegen die Drosseln mit rund 6 mm am tiefsten. Die Beine von T-NT-4 müssen gekürzt sein.
- Die Cinch-Buchsen haben ihre Achse 8,4 mm über der Platine.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine offenen Verbindungen, keine Abstandsfehler. 35 Meldungen, die alle aus dem Original stammen (unten) |
| Bauteillage | Umrisse, Drehung und Polung auf beiden Seiten gegen den Bestückungsdruck des Originals und Fotos zweier Geräte verglichen |
| Netze | jedes Pad liegt auf dem Originalkupfer, die Netze lassen sich bis auf die [Werksdrähte](#werksdrähte) und die [Snubber](#dioden-und-snubber-am-schaltregler) 1:1 zuordnen |
| Kupfer | 98 / 99 / 99 / 99 % des Originalkupfers gedeckt (F / In1 / In2 / B) |

Die 35 DRC-Meldungen:

- 30 mal überlappende Belegungsflächen: die wahlweise bestückten DC/DC-Wandler, Widerstände unter stehenden TO-220-Gehäusen, die liegenden Regler auf der Unterseite über den Stiften der Cinch-Buchsen und einige sehr eng stehende Teile
- 4 mal freies Kupfer: Streifen am linken und rechten Rand, im Original ohne Verbindung
- 1 Via ohne Fortsetzung am Ausgang SPDIFO des ersten CT7302

![Kupfervergleich](images/vergleich-kupfer.png)

Grau: beide, rot: nur Original, blau: nur Nachbau. Rote Säume an Leiterbahnen heißen, dass die Bahn hier schmaler ist als im Original. Die roten Stücke im großen Ausschnitt sind Kupfer, das beim Fräsen des Originals wegfällt.

## Fertigung

4 Lagen, 1,6 mm, 160,0 × 119,3 mm. Kleinste Bahn 0,15 mm, kleinster Abstand 0,127 mm, kleinste Bohrung 0,3 mm. Beim Fertiger **halbe Bohrungen an der Kante** (castellated holes) mitbestellen, sie sitzen rund um den großen Ausschnitt.

Die Lagendicke und das Kupfergewicht des Originals sind nicht überliefert.

## Am Aufbau zu prüfen

1. Unbestückte Platine: Passform im Gehäuse, Buchsen, Steckplätze und Ausschnitt für die Wandlerkarte.
2. Netzteil zuerst allein bestücken und mit Strombegrenzung einschalten: 7,5 V, 5 V, 3,3 V, 1,2 V. Mit R1 und R2 die Analogspannungen einstellen, bevor eine Karte steckt. Volle ±12 V sind nicht erreichbar: Der Wandler liefert ±12 V, davon gehen der Abfall an 4,7 Ω (R-NT-11, R-NT-12) und am Regler ab. Den Sollwert am Originalgerät messen.
3. 7,5 V an W1 messen, bevor die Taktplatine steckt. W3 mit dem Gehäuse verbinden.
4. Prozessor über X-PDI programmieren, dann DSP 1, beide CT7302 und beide EEPROMs am I²C-Bus suchen.

## Dateien

`forge_board_v40.kicad_*` ist das KiCad-10-Projekt, die übrigen `.kicad_sch` sind seine Blätter, `forge_board.kicad_sym`, `forge_board.pretty/` und `forge_board.3dshapes/` sind Symbole, Footprints und eigene 3D-Modelle, `stueckliste.csv` ist die Stückliste.
Alles wird aus `tools/board.py` erzeugt, Anleitung in [`tools/nachbau`](../tools/nachbau). Ein neuer Lauf überschreibt Handänderungen in KiCad.
