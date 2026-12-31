# UsbAudioPCB_NG: Hub und galvanische Trennung

Weiterentwicklung der [USB-Audio/COM-Platine](../UsbAudioPCB), passt an dieselbe Stelle: USB-Hub an der USB-B-Buchse (Audio und Seriell
über ein Kabel), Seriell schaltet beim Einstecken auf Micro-USB um, USB-Seite galvanisch vom Mainboard getrennt, CP2102N
([#13](https://github.com/forge-dsp-community/hardware/issues/13), [#17](https://github.com/forge-dsp-community/hardware/issues/17), [#23](https://github.com/forge-dsp-community/hardware/issues/23)).

> **Stand:** Entwurf, nicht gefertigt, nicht am Gerät geprüft. Die Platine ist vollständig geroutet. Der KiCad-DRC meldet als Fehler
> nur Überlappungen der Bauteilhöfe, dazu Hinweise zum Bestückungsdruck. Vor einer Bestellung fehlen noch die Punkte aus [#13](https://github.com/forge-dsp-community/hardware/issues/13) und [#17](https://github.com/forge-dsp-community/hardware/issues/17).

| Seite F (KiCad vorne) | Seite B (KiCad hinten) |
|---|---|
| ![UsbAudioPCB_NG Seite F](images/UsbAudioPCB_NG-3d-top.png) | ![UsbAudioPCB_NG Seite B](images/UsbAudioPCB_NG-3d-bottom.png) |

3D-Renderings aus KiCad (`kicad-cli pcb render --rotate '-35,0,±30' --zoom 0.9`, + für Seite F, − für Seite B). Die Platine sitzt im Forge mit **Seite B nach oben**: Seite F zeigt zum Mainboard, die Stiftleisten X101/X104 stecken von B durch die Platine ins Mainboard. Auf F sitzen microSD-Halter, USB-B-Buchse und ein Teil der kleinen Bauteile.

## Aufbau

```
          USB-Seite, versorgt aus VBUS                                          ║ Mainboard-Seite, 3V3 vom Mainboard
                                                                                ║
USB-B (X102) ─ Drossel ─ Hub USB2422 ─┬─ Port 1 ─ XU316 (USB-Audio, High Speed) ╫ IC104: I²S, S/PDIF, Takt ─ X104, Taktwahl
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
  IC118 macht daraus 3,3 V, IC110 daraus 0,9 V für den Kern des XMOS und IC120 1,8 V für Takt, Reset, JTAG und den USB-Teil des XMOS. Beide Wandler arbeiten auch bei kleiner Last mit fester Frequenz (2,4 MHz), weit über dem Hörbereich. Die 3V3 des Mainboards versorgt nur noch microSD, Taktwahl und eine Seite der Isolatoren.
- **Forge ausgeschaltet:** IC119 hält XMOS und CP2102N im Reset, solange das Mainboard keine 3V3 hat. Am PC bleibt dann nur der Hub sichtbar. In das
  ausgeschaltete Mainboard kann nichts zurückspeisen. Das Original (V4.0i) lässt den XMOS aus demselben Grund auf die 3V3 des Mainboards warten.
- **Flash des XMOS vom Mainboard aus:** nur ohne Host an X102, ohne microSD-Karte und mit USB-Versorgung an X105.
- **Takt:** Der XMOS bekommt den Audiotakt weiter vom Mainboard, jetzt über IC104. Der Isolator fügt laut Datenblatt typisch etwa 1 ns Jitter hinzu,
  der Empfänger CT7302 taktet die Daten neu.
- **USB-Paar zum XMOS:** D+ und D- liegen am XU316 andersherum als am Hub. D- läuft deshalb unter der 0-Ω-Brücke R133 durch, das spart zwei Durchkontaktierungen je Leitung.
- **Programmieren:** Prüfpunkte TP1 bis TP7 auf Seite B führen JTAG (TCK, TMS, TDI, TDO), Reset, 1,8 V und Masse für einen XMOS-XTAG heraus. Die Pegel sind **1,8 V**,
  der Adapter muss sich danach richten. Der zweite Weg ist das Flash vom Mainboard aus, siehe oben.
- **Micro-USB X105:** gleiche Stelle wie im Original. Am Original sind die Lötflächen des Gehäuses abgerissen, deshalb hat der Footprint jetzt vier durchkontaktierte
  Löcher für die Haltelaschen des Molex 105017-0001. Die Lötflächen des bisherigen 47346-0001 liegen deckungsgleich, er passt also weiterhin.
  Vor der Bestellung die Höhe der Öffnung beider Typen in den Molex-Zeichnungen vergleichen.
- **Umriss:** 52,1 × 38,1 mm, das sind 11,4 mm weniger Breite als beim Original (63,5 × 38,1 mm). Der Ausleger rechts entfällt: Der CP2102N sitzt neben X101,
  die Versorgung hinter dem microSD-Halter. Stecker, Taster und die Aussparung über X-PDI liegen wie im Original.
- **Taster SW101:** Panasonic EVPAEBB2A in der Aussparung der Platinenkante wie im Original (siehe oben).
- **Bauhöhe auf Seite F:** Die Platine liegt rechnerisch 11,1 mm über dem Mainboard (Buchsenleiste 8,5 mm und Kunststoff der Stiftleiste 2,5 mm). Das höchste neue Teil hat 1,75 mm.
  Über den 9,7 mm hohen Toslink-Buchsen (am Gerät gemessen) dürfen Bauteile höchstens 1,0 mm hoch sein. Deshalb sind C25 und C27 flache Typen (höchstens 0,95 und 1,0 mm, GRM219R61C475KE15D und GRM219R61C226ME15L),
  L1 hat laut Hersteller höchstens 1,0 mm. Damit bleiben rund 0,4 mm. Übliche 0805-Kondensatoren mit 1,25 mm hätten nur rund 0,1 mm Luft, beim Bestücken also **nicht ersetzen**.
- **Frontblende des Originalgehäuses** (ausgemessen): Die Platine ragt vorn in den Ausschnitt der Blende, deren Innenseite rechnerisch bei y = 2,5 mm liegt. Neben Micro-USB und Taster endet der Ausschnitt 0,7 mm
  über der Platine. Auf Seite B dürfen dort keine höheren Bauteile stehen, L2 und C39 sitzen deshalb dahinter.
- **Lagenaufbau:** JLC04161H-7628, vier Lagen: F, In1 = Masse der jeweiligen Seite, In2 = Versorgungen, B. Unter den High-Speed-Paaren ist In2 Masse.
  Die Paare (0,25 mm breit, 0,15 mm Abstand, rechnerisch etwa 90 Ω) liegen auf B ohne Lagenwechsel.
  **Impedanzkontrolle mitbestellen**, die Werte sind nicht vom Fertiger bestätigt.
- **DRC:** Gemeldet werden 8 Überlappungen der Bauteilhöfe rund um X102, X103, X105 und SW101, die wie im Original eng beieinander liegen.

## Bauteilwahl

Stand 31.12.2026. Abgekündigte, auslaufende und knappe Teile sind durch aktuelle ersetzt:

| Teil | bisher | jetzt | Grund |
|---|---|---|---|
| IC114 XMOS | XU208-128-TQ64 | XU316-1024-QF60B-I24 | neuere Generation (xcore.ai), günstiger und besser lieferbar. Braucht eine eigene Firmware, siehe [unten](#firmware-für-den-xu316) |
| IC102 Flash | IS25LQ016B | IS25LP016D-JNLE | abgekündigt. Gleiche Anschlüsse, von XMOS für den Start freigegeben, gleiche Herstellerkennung 9Dh, die die Forge-Firmware prüft |
| IC111 Reset des XMOS | ADM1085 | TPS3808G01DBVR | letzte Bestellung beim Hersteller am 29.7.2027. Reset unter 0,81 V Kernspannung, rund 13 ms Verzögerung |
| IC110, IC118 Wandler | LM3674 | TPS62A01ADRLR | 1 A statt 0,6 A, feste Frequenz auch bei kleiner Last, deutlich besser lieferbar. Dazu 1 µH und 22 µF statt 2,2 µH und 10 µF, drei Kondensatoren entfallen |
| L101 USB-Drossel | ACM2012-900-2P | DLW21SN900SQ2L | vom Hersteller nicht mehr für neue Entwicklungen empfohlen. Gleiche Lötflächen, 90 Ω |
| P1 Ferrit am VBUS | BLM21BB050SN1 (5 Ω) | BLM21PG221SN1D (220 Ω) | filtert Störungen des Hosts deutlich besser |
| Q101, Y101 | ohne Typ | OT322524MJBA4SL, X322524MOB4SI | beide −40 bis 85 °C. Q101 läuft jetzt an 1,8 V, mehr verträgt der Takteingang des XU316 nicht |
| IC105 Inverter | 74LVC1G04 | SN74LV1T04DBVR | erkennt den 1,8-V-Pegel der Resetleitung bei 3,3 V Versorgung |
| IC120 | gibt es neu | TLV75518PDBVR | 1,8 V für den XU316 |

Bewusst geblieben sind die Isolatoren ISO77xx. Für IC103 und IC117 gibt es
mit ISO6041H/ISO6042H neuere Typen auf denselben Lötflächen, für IC104 (sechs Kanäle) nicht in dieser Größe. Der ISO7742 (IC117) war am 31.12.2026
weder bei LCSC noch bei DigiKey lagernd. Anschlussgleich sind ISO6042HDBQR, ISO6442DBQR und CA-IS3742HB. Typen mit Ruhepegel Low (Endung F oder L) passen dort nicht.

**Temperaturbereich:** Das Datenblatt des XU316 (Stand 25.06.2021) nennt nur 0 bis 70 °C und verweist für andere Bereiche an XMOS. Ob die Variante I24 bis −40 °C freigegeben ist, ist vor
einer Bestellung bei XMOS oder dem Händler zu klären.

Die geprüfte Fassung mit dem XU208 steht im Commit [dd85ee6](https://github.com/forge-dsp-community/hardware/tree/dd85ee6/UsbAudioPCB_NG).

## Firmware für den XU316

Die Firmware des Originals (XHRA oder XU208) läuft auf dem XU316 **nicht**. Ohne eigene Firmware bleibt der XMOS stumm, Hub und serielle Schnittstelle arbeiten trotzdem.

- Grundlage ist die Referenz [sw_usb_audio](https://github.com/xmos/sw_usb_audio) von XMOS. Version 9.2.0 unterstützt den XU316 auf den Platinen XK-AUDIO-316-MC und XK-EVK-XU316, gebaut wird mit den XTC Tools 15.3.1.
- Anzupassen sind die Platinenbeschreibung (XN-Datei) und die Einstellungen: 2 Kanäle Wiedergabe, I²S-Master, Takt von außen.
- Das Flash hat dieselbe Herstellerkennung wie bisher. Der Forge schreibt nur dann in das Flash, wenn dort eine XHRA-Kennung steht. Die neue Firmware darf bei Adresse 0x80000 nichts ablegen, was so aussieht.

| Signal | Kachel, Port | Pin |
|---|---|---|
| MCLK (22,5792 oder 24,576 MHz vom Mainboard) | 1: 1D und 0: 1D | 14, 7 |
| BCLK | 1: 1C | 13 |
| LRCK | 1: 1G | 39 |
| SDATA | 1: 1K | 53 |
| S/PDIF-Ausgang | 1: 1F | 32 |
| Taktwahl | 1: 4D, Bit 3 | 37 |
| LED Audio Stream, LED USB Host | 0: 4F, Bit 2 und 3 | 54, 55 |
| Flash CS, CLK, D0 bis D3 | 0: 1B, 1C, 4B | 3, 5, 59, 1, 60, 2 |

Keine Firmware ist bisher gebaut oder erprobt.

## Erzeugen

Schaltplan und Platine entstehen aus Python-Skripten, Änderungen also dort machen und nicht in KiCad. In diesem Ordner, mit KiCad 10:

- `tools/build.sh` baut alles neu, mit dem gespeicherten Router-Ergebnis, und prüft es mit ERC und DRC.
- Nach einer kleinen Änderung nur das Betroffene neu verlegen: `tools/router/keep.py` behält das übrige Kupfer, der Router braucht dann wenige Sekunden. Der Ablauf
  steht am Anfang der Datei. So sind die Wandler, der Reset-Baustein und der XU316 entstanden.
- `ROUTE="12 1" tools/build.sh` routet alles neu (braucht `g++`, rund 1 min). Die Zahlen sind die Startwerte für Mainboard- und USB-Seite. Nicht jeder
  findet eine vollständige Lösung: Mit der Fassung vor dem XU316 blieb auf der USB-Seite bei den Startwerten 1 bis 12 immer mindestens eine Verbindung offen, seither ist es nicht erneut versucht.
  Das gespeicherte Ergebnis ist an CP2102N und IC119 von Hand nachgebessert.

| Datei in `tools/` | Inhalt |
|---|---|
| `parts.py` | Schaltung: Bauteile, Netze, Footprints |
| `placement.py` | Positionen, Kupferflächen, Bereiche der beiden getrennten Seiten |
| `gen_sch.py`, `gen_pcb.py` | erzeugen Schaltplan und Platine |
| `route_fixed.py` | von Hand gelegte Leitungen: USB-Paare, Quarz und Versorgung am Hub, Eingang von IC110, kurze Anschlüsse am XU316 |
| `router/` | Raster-Router (0,05 mm) für alle übrigen Netze, `result.txt` ist das geprüfte Ergebnis. Neu routen ergibt eine andere Lösung |
| `render.sh` | Bilder in `images/`, gleicher Blickwinkel wie bei den anderen Platinen |
| `models3d.py` | vereinfachte 3D-Körper für `3d/` (braucht `cadquery`) |

## 3D-Modelle

`3d/` enthält **selbst gezeichnete, vereinfachte Körper** für USB-B-Buchse, Micro-USB, microSD-Halter, Taster und IC116, weil die
KiCad-Bibliothek dafür keine Modelle hat. Die Höhen stehen in `tools/models3d.py`, die Form des Tasters ist nach Fotos geschätzt.
Die übrigen Modelle kommen aus der KiCad-Bibliothek, der XU316 ist dort durch ein QFN-56 mit gleichem Körper vertreten.

## Lizenz

Abgeleitet vom Nachbau der Platine `pcbs/usb/com_audio/V40i` von **Mark Duprau** (Forge DSP). Sie steht wie das Original unter [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
Abweichungen vom Original sind in den Skripten unter `tools/` mit `PORT` markiert.
