# Forge DSP Hardware

Hardware-Erweiterungen für Forge DSP 96ELN/96ELN-3/96LN und ETON CORE D8, entworfen mit KiCad 10.

| Ordner | Inhalt | Issue |
|---|---|---|
| [`ExtensionPCB/`](ExtensionPCB) | Aufsatzplatine an Position 1 über X-EXT_AUDIO: Modulsteckplatz als Platinenrandstecker Samtec MEC1-120-02-F-D-EM2 (38 Kontakte, Module als 1,6-mm-Steckkarte), U.FL für S/PDIF, liegende FFC-Buchse für X105 (SPI), Lötpad für 12 V vom Meanwell-Netzteil, abgesichert (PTC, TVS) und über Ferrit und Elko gefiltert als VAUX an Kontakt 39/40 | [#1](https://github.com/forge-dsp-community/hardware/issues/1) |
| [`Modulkarte/`](Modulkarte) | Vorlage für Einschubmodule im Steckplatz der ExtensionPCB: Umriss, Kontaktfinger und Belegung der Steckkarte | [#14](https://github.com/forge-dsp-community/hardware/issues/14) |
| [`UsbAudioPCB/`](UsbAudioPCB) | **Originalnachbau** der USB-Audio/COM-Platine V4.0i: XMOS XU208 (USB-Audio, I²S/S/PDIF an X104), CP2102 (USB-COM), microSD, QSPI-Flash, Stecker X101/X104 zum Mainboard. Schaltung wie im Original, einzige Änderung am Umriss ist die Aussparung über X-PDI für einen Dupont-Stecker. Als Referenz und Ersatz für die Originalplatine | [#3](https://github.com/forge-dsp-community/hardware/issues/3) |
| [`UsbAudioPCB_NG/`](UsbAudioPCB_NG) | **Weiterentwicklung** derselben Platine, passt an dieselbe Stelle: USB-Hub an der USB-B-Buchse (Audio und Seriell über ein Kabel), Seriell schaltet beim Einstecken auf Micro-USB um, USB-Seite galvanisch vom Mainboard getrennt, CP2102N | [#13](https://github.com/forge-dsp-community/hardware/issues/13), [#17](https://github.com/forge-dsp-community/hardware/issues/17), [#23](https://github.com/forge-dsp-community/hardware/issues/23) |
| [`forge_es9018_iv_opa_v30/`](forge_es9018_iv_opa_v30) | KiCad-Rekonstruktion der I/V-Ausgangsplatine V3.0 (96ELN) des Originals aus den Eagle-Renderings: LME49740 (I/V-Wandler) und LME49720 (Differenzverstärker), steckt in J1–J4 der [AD/DA-Trägerplatine](forge_es9018_pcm4202_ad_v40). Netzliste, Platine mit Leiterbahnen, lesbarer Schaltplan | – |
| [`forge_es9018_pcm4202_ad_v40/`](forge_es9018_pcm4202_ad_v40) | Vollständiger KiCad-Nachbau der AD/DA-Trägerplatine V4.0 (96ELN, CORE D8): 3× PCM4202 (ADC), ES9018S (8-Kanal-DAC), PCA9554A. Schaltplan, Layout und Stückliste, ERC/DRC ohne Fehler, Regler und Puffer des ES9018 selbst gewählt | [#29](https://github.com/forge-dsp-community/hardware/issues/29) |

Geplante Einschubmodule: Bluetooth ([#2](https://github.com/forge-dsp-community/hardware/issues/2)),
CAN über MCP2515 ([firmware#73](https://github.com/forge-dsp-community/firmware/issues/73)).

**Stand:** Entwürfe, nicht gefertigt, nicht am Gerät geprüft. Beide USB-Audio-Platinen sind vollständig geroutet. Der KiCad-DRC meldet als Fehler nur Überlappungen der Bauteilhöfe, dazu Hinweise zum Bestückungsdruck, beim Originalnachbau außerdem Abweichungen bei den Netznamen (Einzelheiten unten). Vor einer Bestellung der UsbAudioPCB_NG fehlen noch die Punkte aus [#13](https://github.com/forge-dsp-community/hardware/issues/13) und [#17](https://github.com/forge-dsp-community/hardware/issues/17). Der Nachbau des AD/DA-Trägers ist vollständig, die [Prüfungen am Aufbau](forge_es9018_pcm4202_ad_v40#inbetriebnahme) stehen noch aus.

## Umbauten

| Ordner | Inhalt |
|---|---|
| [`mods/spdif-out/`](mods/spdif-out) | Optischer Port 2 als S/PDIF-Ausgang: Sendemodul TOTX147PL, zwei Kondensatoren an Pin 3 auslöten, Lötjumper JP1 auf O. Mit Fotos, am 96ELN PCB 4.0 geprüft ([firmware#82](https://github.com/forge-dsp-community/firmware/issues/82)) |

## Ansichten

| | Seite F (KiCad vorne) | Seite B (KiCad hinten) |
|---|---|---|
| ExtensionPCB | ![ExtensionPCB Seite F](ExtensionPCB/images/ExtensionPCB-3d-top.png) | ![ExtensionPCB Seite B](ExtensionPCB/images/ExtensionPCB-3d-bottom.png) |
| UsbAudioPCB (Original) | ![UsbAudioPCB Seite F](UsbAudioPCB/images/UsbAudioPCB-3d-top.png) | ![UsbAudioPCB Seite B](UsbAudioPCB/images/UsbAudioPCB-3d-bottom.png) |
| UsbAudioPCB_NG | ![UsbAudioPCB_NG Seite F](UsbAudioPCB_NG/images/UsbAudioPCB_NG-3d-top.png) | ![UsbAudioPCB_NG Seite B](UsbAudioPCB_NG/images/UsbAudioPCB_NG-3d-bottom.png) |
| I/V-Ausgang V3.0 | ![V3.0 Seite F](forge_es9018_iv_opa_v30/images/forge_es9018_iv_opa_v30-3d-top.png) | ![V3.0 Seite B](forge_es9018_iv_opa_v30/images/forge_es9018_iv_opa_v30-3d-bottom.png) |
| AD/DA-Träger V4.0 | ![AD/DA V4.0 Seite F](forge_es9018_pcm4202_ad_v40/images/forge_es9018_pcm4202_ad_v40-3d-top.png) | ![AD/DA V4.0 Seite B](forge_es9018_pcm4202_ad_v40/images/forge_es9018_pcm4202_ad_v40-3d-bottom.png) |

3D-Renderings aus KiCad, alle im selben Blickwinkel (`kicad-cli pcb render --rotate '-35,0,±30' --zoom 0.9`, + für Seite F, − für Seite B). Beide USB-Audio-Platinen sitzen im Forge mit **Seite B nach oben**:
Seite F zeigt zum Mainboard, die Stiftleisten X101/X104 stecken von B durch die Platine ins Mainboard. Der Originalnachbau trägt auf F nur microSD-Halter
und USB-B-Buchse, die UsbAudioPCB_NG dazu einen Teil der kleinen Bauteile. Beim Originalnachbau fehlen im Bild USB-B-Buchse und microSD-Halter,
weil die KiCad-Bibliothek dafür keine Modelle hat.

## ExtensionPCB: Einbau und Anschlüsse

![Lage der ExtensionPCB auf der Grundplatine V4.0](ExtensionPCB/images/ExtensionPCB-lage.png)

- **Lage:** um 180° gedreht über Position 1, Seite F oben, Modulstecker zur Gehäuseseite. J4 sitzt genau auf dem GND-Lötpad der Grundplatine
  (links die Grundplatine V4.0, rechts mit der ExtensionPCB darüber; Bild der Grundplatine: Mark Duprau, CC BY-NC-SA 4.0).
- **J1:** Pin n = Pin n von X-EXT_AUDIO (1 = GND, 2 = 3V3). Die Stiftleiste sitzt auf Seite B.
- **J5 zu X105 (FFC, 16-polig, 0,5 mm):** Pin n = Pin n. J5 hat die Kontakte unten, also zeigen die blanken Kontakte des Kabels zur Platine.
  In X105 (stehend) zeigen sie von der Verriegelungsklappe weg. Die Klappe zeigt geöffnet von der ExtensionPCB und Position 1 weg
  (am Gerät nachgesehen). Nötig ist also ein Kabel mit den **Kontakten an beiden Enden auf derselben Seite (Typ A)**, ohne Verdrehen verlegt.
  J5.1 und J5.16 sind nicht angeschlossen, damit ein gedrehtes Kabel 3V3 nicht mit GND verbindet. Die 3V3 kommt über J1.
- **J6 (12 V vom Meanwell):** Sicherung F1 (PTC, 0,5 A Haltestrom), D1 (SMAJ16A) gegen Spitzen und Verpolung, dann FB1 und C1.
  Bei 70 °C hält F1 nur noch grob 0,3 A, ein Modul sollte also darunter bleiben.
- **Fertigungsdaten:** `ExtensionPCB/fab.sh` erzeugt Gerber, Bohrdaten, Bestückung und Stückliste nach `fab/ExtensionPCB-<commit>/`.
  Der Ordner ist nicht eingecheckt, die Daten vor jeder Bestellung neu erzeugen.

## UsbAudioPCB: Nachbau des Originals

Schaltung und Lage der Bauteile folgen der Platine V4.0i. Abweichungen sind in den Skripten unter `tools/` mit `PORT` markiert.

**Bekannte Punkte:** Sie sind in der UsbAudioPCB_NG behoben, hier aber unverändert ([#26](https://github.com/forge-dsp-community/hardware/issues/26)):

- Das High-Speed-Paar zum XU208 ist nicht gekoppelt geroutet, und in der Platine ist kein Lagenaufbau eingetragen
  ([#10](https://github.com/forge-dsp-community/hardware/issues/10)). Vor einer Bestellung nachbessern.
- REGIN des CP2102 ist offen wie im Original, und an den USB-Buchsen fehlt ein Schutz gegen Überspannung.
- Der DRC meldet 3 Überlappungen der Bauteilhöfe um X102, X103, X105 und SW101. Der Abgleich mit dem Schaltplan meldet 199 Abweichungen,
  weil die Netznamen dort mit „/“ beginnen.

**Taster SW101:** Wie im Original sitzt er in der Aussparung der Platinenkante und stützt sich dort ab, der Druck geht nicht in die Lötstellen. Nach Fotos und
Kupferbild des Originals ist es ein Panasonic EVPAE, eingetragen ist der EVPAEBB2A (LCSC C79149). Der Footprint ist aus dem Kupfer der V4.0i abgeleitet und
noch nicht mit der Zeichnung von Panasonic verglichen ([#17](https://github.com/forge-dsp-community/hardware/issues/17)).

**Erzeugen:** Alles unter `UsbAudioPCB/tools/`, pcbnew-Python von KiCad 10 (`/usr/bin/python3`):

1. `gen_sch.py`, `gen_pcb.py`: Schaltplan und Platine aus `parts.py`/`placement.py`.
2. `fanout.py`: Durchkontaktierungen der Ebenennetze (GND auf In1, +3V3/XMOS.3V3/XMOS.1V0 auf In2).
3. `route_nc.py UsbAudioPCB.kicad_pcb 40 routed.kicad_pcb`: Raster-Router (0,1 mm, 45°) mit PathFinder-Verhandlung,
   gibt je Runde die Konfliktstellen aus und speichert den besten Stand (rund 70 min).
4. `cleanup.py routed.kicad_pcb`: Netze mit DRC-Fehlern neu routen (half beim aktuellen Stand nicht).
5. `fix_route.py`: Handkorrekturen für genau diesen Lauf, danach Zonen füllen und `kicad-cli pcb drc`.

`opt_place.py` sucht Drehungen und Tausche nach Ratsnest-Kreuzungen, `netmap.py` zeichnet Prüfbilder mit Netznamen.

## UsbAudioPCB_NG: Hub und galvanische Trennung

```
          USB-Seite, versorgt aus VBUS                                          ║ Mainboard-Seite, 3V3 vom Mainboard
                                                                                ║
USB-B (X102) ─ Drossel ─ Hub USB2422 ─┬─ Port 1 ─ XU208 (USB-Audio, High Speed) ╫ IC104: I²S, S/PDIF, Takt ─ X104, Taktwahl
                                      │                     └─ Flash ───────────╫ IC103: SPI ─ X101
                                      └─ Port 2 ─┐                              ║
                                                 ├─ Umschalter ─ CP2102N ───────╫ IC117: Seriell, DTR ─ X101
Micro-USB (X105) ────────────────────────────────┘                              ║ microSD, Taster ─ X101
```

- **Seriell:** ohne Kabel an X105 läuft es über den Hub, mit Kabel über X105. Mit R113/R114 (nicht bestückt) lässt sich eine Seite erzwingen.
- **Galvanische Trennung ([#18](https://github.com/forge-dsp-community/hardware/issues/18)):** Zwischen USB und Mainboard gibt es keine leitende
  Verbindung mehr, auch keine gemeinsame Masse. Alle Signale laufen über drei digitale Isolatoren (ISO7761, ISO7741, ISO7742). Auf jeder Lage hält das Kupfer
  der beiden Seiten mindestens 1,0 mm Abstand (DRC-Regel „Trennabstand“). Nur unter dem microSD-Halter liegen beide Seiten übereinander, dort mit dem
  1,1 mm dicken Kern dazwischen und zusammen etwa 4 pF. Das Kupfer der Mainboard-Seite ist dort auf einen Ring um die Lötflächen des Halters begrenzt.
  Zwischen den Pads von Taster (Mainboard-Seite) und X105 (USB-Seite) sind es 0,84 mm. Die Trennung dient der Störarmut und ist **keine Schutztrennung** gegen Netzspannung.
- **Was die Trennung bewirkt:** Sie unterbricht die Masseschleife über das USB-Kabel und hält Störungen der USB-Versorgung vom Gerät fern. Über die Sperre
  koppeln rechnerisch noch etwa 9 pF, das sind bei 8 kHz rund 2 MΩ. Ob damit die gemessenen 6 bis 7 dB verschwinden, zeigt erst die Messung am Gerät.
- **Beim Einbau:** Die Schirme von X102 und X105 gehören zur USB-Seite. Berühren sie ein mit der Gerätemasse verbundenes Gehäuse oder den Blechdeckel des
  microSD-Halters (Abstand zu X102 nur etwa 0,5 mm), ist die Trennung überbrückt. Auch der Metallrahmen des Tasters liegt nur Zehntelmillimeter neben X105, er ist selbst
  nirgends angeschlossen. Ein Streifen Kapton dazwischen beugt vor.
- **Versorgung:** Hub, XMOS und CP2102N laufen aus dem VBUS: IC109 nimmt X102, wenn dort Spannung anliegt, sonst X105, und sperrt den Weg zurück.
  IC118 macht daraus 3,3 V. Die 3V3 des Mainboards versorgt nur noch microSD, Taktwahl und eine Seite der Isolatoren.
- **Forge ausgeschaltet:** IC119 hält XMOS und CP2102N im Reset, solange das Mainboard keine 3V3 hat. Am PC bleibt dann nur der Hub sichtbar. In das
  ausgeschaltete Mainboard kann nichts zurückspeisen. Das Original (V4.0i) lässt den XMOS aus demselben Grund auf die 3V3 des Mainboards warten.
- **Flash des XMOS vom Mainboard aus:** nur ohne Host an X102, ohne microSD-Karte und mit USB-Versorgung an X105.
- **Takt:** Der XMOS bekommt den Audiotakt weiter vom Mainboard, jetzt über IC104. Der Isolator fügt laut Datenblatt typisch etwa 1 ns Jitter hinzu,
  der Empfänger CT7302 taktet die Daten neu.
- **Micro-USB X105:** gleiche Stelle wie im Original. Am Original sind die Lötflächen des Gehäuses abgerissen, deshalb hat der Footprint jetzt vier durchkontaktierte
  Löcher für die Haltelaschen des Molex 105017-0001. Die Lötflächen des bisherigen 47346-0001 liegen deckungsgleich, er passt also weiterhin.
  Vor der Bestellung die Höhe der Öffnung beider Typen in den Molex-Zeichnungen vergleichen.
- **Umriss:** 52,1 × 38,1 mm, das sind 11,4 mm weniger Breite als beim Original (63,5 × 38,1 mm). Der Ausleger rechts entfällt: Der CP2102N sitzt neben X101,
  die Versorgung hinter dem microSD-Halter. Stecker, Taster und die Aussparung über X-PDI liegen wie im Original.
- **Taster SW101:** Panasonic EVPAEBB2A in der Aussparung der Platinenkante wie im Original (siehe oben).
- **Bauhöhe auf Seite F:** Als Platz zum Mainboard sind 6 mm angenommen (freie Stiftlänge der Stiftleisten ohne Kunststoffsockel). Das höchste neue Teil hat 1,75 mm.
- **Lagenaufbau:** JLC04161H-7628, vier Lagen: F, In1 = Masse der jeweiligen Seite, In2 = Versorgungen, B. Unter den High-Speed-Paaren ist In2 Masse.
  Die Paare (0,25 mm breit, 0,15 mm Abstand, rechnerisch etwa 90 Ω) liegen auf B ohne Lagenwechsel.
  **Impedanzkontrolle mitbestellen**, die Werte sind nicht vom Fertiger bestätigt.
- **DRC:** Gemeldet werden 8 Überlappungen der Bauteilhöfe rund um X102, X103, X105 und SW101, die wie im Original eng beieinander liegen.

### UsbAudioPCB_NG erzeugen

Schaltplan und Platine entstehen aus Python-Skripten, Änderungen also dort machen und nicht in KiCad. In `UsbAudioPCB_NG/`, mit KiCad 10:

- `tools/build.sh` baut alles neu, mit dem gespeicherten Router-Ergebnis, und prüft es mit ERC und DRC.
- `ROUTE="12 15" tools/build.sh` routet neu (braucht `g++`, rund 1 min). Die Zahlen sind die Startwerte für Mainboard- und USB-Seite. Nicht jeder
  findet eine vollständige Lösung, nach einer Änderung mehrere probieren. Das gespeicherte Ergebnis ist an CP2102N und IC119 von Hand nachgebessert.

| Datei in `tools/` | Inhalt |
|---|---|
| `parts.py` | Schaltung: Bauteile, Netze, Footprints |
| `placement.py` | Positionen, Kupferflächen, Bereiche der beiden getrennten Seiten |
| `gen_sch.py`, `gen_pcb.py` | erzeugen Schaltplan und Platine |
| `route_fixed.py` | von Hand gelegte Leitungen: USB-Paare, Quarz und Versorgung am Hub |
| `router/` | Raster-Router (0,05 mm) für alle übrigen Netze, `result.txt` ist das geprüfte Ergebnis. Neu routen ergibt eine andere Lösung |
| `render.sh` | Bilder in `images/`, gleicher Blickwinkel wie bei den anderen Platinen |
| `models3d.py` | vereinfachte 3D-Körper für `3d/` (braucht `cadquery`) |

## Anschlüsse der Grundplatine

Belegung von X-EXT_AUDIO, X105 und EXT-SPDIF sowie die Versorgung stehen in
[#1](https://github.com/forge-dsp-community/hardware/issues/1).

## 3D-Modelle

- `ExtensionPCB/Straddle.pretty/FH12-16S-0.5SH.stp` (liegend, eingebaut) und `FH12-16S-0.5SV.stp` (stehend, frühere
  Fassung): FFC-Buchsen von **Hirose Electric Co., Ltd.** (© Hirose, von [hirose.com](https://www.hirose.com/)).
- `ExtensionPCB/Straddle.pretty/MEC1-120-02-F-D-EM2-TR.stp`: Platinenrandstecker MEC1-120-02-F-D-EM2 von
  **Samtec, Inc.** (© Samtec, über [samtec.com](https://www.samtec.com/products/mec1)/TraceParts).

Für beide gelten die Nutzungsbedingungen der Hersteller, nicht die Lizenz dieses Repos. `UsbAudioPCB_NG/3d/` und `UsbAudioPCB/3d/` enthalten **selbst gezeichnete, vereinfachte Körper**
für USB-B-Buchse, Micro-USB, microSD-Halter, Taster und IC116, weil die KiCad-Bibliothek dafür keine Modelle hat. Die Höhen stehen in `tools/models3d.py`,
die Form des Tasters ist nach Fotos geschätzt. Die übrigen Modelle kommen aus der KiCad-Bibliothek.

Der Footprint `Samtec_MEC1-120-02-F-D-EM2` ist nach der Samtec-Zeichnung „Recommended PCB layout
MEC1-1XX-XX-XX-D-EMX-XX“ (Rev. H) gezeichnet; die Zeichnung selbst liegt nicht im Repo.

## Lizenz der USB-Audio-Platinen

`UsbAudioPCB/` ist ein Nachbau der Platine `pcbs/usb/com_audio/V40i` von **Mark Duprau** (Forge DSP), `UsbAudioPCB_NG/` ist daraus abgeleitet.
Beide stehen wie das Original unter [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Abweichungen vom Original sind jeweils in
den Skripten unter `tools/` mit `PORT` markiert.
