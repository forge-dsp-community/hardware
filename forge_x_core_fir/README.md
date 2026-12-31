# Forge DSP-Karte mit FIR (ADSP-21565) – Entwurf

Steckkarte für den Platz der [DSP-Karte V3.0](../forge_x_core_v30). Ein ADSP-21565 ersetzt die beiden TAS3108 (DSP 2 und DSP 3) und kann zusätzlich FIR-Filter auf allen 8 Ausgängen rechnen. DSP 1 bleibt auf dem Mainboard.

> **Wird nicht weiterverfolgt:** Für den ADSP-21565 gibt es keine dauerhaft kostenlose Entwicklungsumgebung, die Lizenz kostet rund 1.460 USD. Als Ersatz ist der TMS320C6747 von Texas Instruments vorgeschlagen, dafür gibt es noch keinen Entwurf. Dieser Ordner bleibt als Vorlage für Umriss, Stiftleisten und Skripte.
>
> **Stand:** Erster Entwurf aus einer Machbarkeitsprüfung. Schaltplan und Layout sind am Rechner geprüft. Die Karte ist **nicht gefertigt und nicht gemessen**, Firmware für den ADSP-21565 gibt es noch nicht. Bitte nicht bestellen, bevor die offenen Punkte unten geklärt sind.

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_x_core_fir-3d-top.png) | ![Unterseite](images/forge_x_core_fir-3d-bottom.png) |

Umriss und Stiftleisten stammen von der Originalkarte `x_core/V30`, Mark Duprau, [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Dieser Entwurf steht unter derselben Lizenz.

## Aufbau

| Teil | Bauteil | Aufgabe |
|---|---|---|
| U1 | ADSP-21565BSWZ8 (LQFP-120, 800 MHz, Industrietemperatur) | EQ, Delay, Pegel und FIR für 8 Kanäle |
| U2 | W25Q32JV | SPI-Flash, daraus startet der DSP |
| U3, U4 | 24LC512 | EEPROMs an 0xA0 und 0xA2, wie auf der alten Karte |
| U5 | TPS62A02A | Kernspannung 1,0 V |
| U6 | TLV75518P | 1,8 V |
| U7 | TPS22918 | schaltet 3,3 V für die Ein- und Ausgänge erst nach den 1,8 V zu |
| U8 | TPS3808G01 | Reset, wenn die Kernspannung fehlt oder das Mainboard Reset hält |
| Y1 | 25 MHz | Takt des DSP |
| X5 | 2 × 5, Raster 1,27 mm | JTAG |
| TP1–TP3 | Testflächen | GND und UART |

Die Karte braucht vom Mainboard nur 3,3 V. MCLK und das alte Koaxkabel werden nicht benutzt.

## Firmware

Der Mikrocontroller prüft beim Start die beiden EEPROMs und spricht dann die DSPs an 0x68 und 0x6A an. Der ADSP-21565 kann beide Adressen gleichzeitig bedienen (zwei I²C-Einheiten) und die Register der TAS3108 nachbilden. EQ, Delay und Pegel sollten dann ohne Änderung an Firmware und GUI laufen. Das ist aus dem Quelltext abgeleitet und nicht erprobt. Für das Laden von FIR-Filtern braucht es neue Befehle.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine Meldung, keine offenen Verbindungen |
| Pinbelegung U1 | jeder Pin genau einmal belegt, zwei Tabellen des Datenblatts stimmen überein |
| Maße | Umriss und Stiftleisten von der [DSP-Karte V3.0](../forge_x_core_v30) übernommen, nicht am Gerät gemessen |

## Vor einer Bestellung zu klären

1. Reserve der 3,3 V auf dem Mainboard messen, am Widerstand P-NT-5. Die Karte braucht rechnerisch rund 0,4 bis 0,55 A, die alte höchstens 0,23 A.
2. Freie Höhe über und unter der Karte messen. Auf der Unterseite sitzen Kondensatoren bis etwa 0,9 mm Höhe.
3. U5 bei heißem Gehäuse: Der Kern braucht dann bis etwa 1,4 A. Das Datenblatt warnt bei Dauerlast nahe 2 A und über 85 °C vor thermischer Abschaltung. Ein 3-A-Wandler wäre sicherer.
4. X5 Pin 9 (TRST) mit dem Handbuch des Emulators ICE-1000 vergleichen.
5. R17 an SYS_FAULT: Das Datenblatt widerspricht sich bei der Richtung des Widerstands.
6. Schaltplan von einer zweiten Person gegen das Datenblatt prüfen lassen.

## Dateien

`tools/parts.py` ist die einzige Quelle für Bauteile, Netze und Positionen. `tools/build.sh` erzeugt daraus Schaltplan und Platine neu und ruft ERC und DRC auf, `tools/render.sh` erzeugt die Bilder. Änderungen von Hand in KiCad gehen dabei verloren.
