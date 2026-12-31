# Forge DSP-Karte mit FIR (TMS320C6747) – Entwurf

Steckkarte für den Platz der [DSP-Karte V3.0](../forge_x_core_v30). Ein TMS320C6747 mit SDRAM ersetzt die beiden TAS3108 (DSP 2 und DSP 3) und kann zusätzlich lange FIR-Filter auf allen 8 Ausgängen rechnen. DSP 1 bleibt auf dem Mainboard.

> **Stand:** Entwurf aus einer Machbarkeitsprüfung. Schaltplan und Layout sind am Rechner geprüft. Die Karte ist **nicht gefertigt und nicht gemessen**, Firmware für den C6747 gibt es noch nicht. Bitte nicht bestellen, bevor die offenen Punkte unten geklärt sind.

| Oberseite | Unterseite |
|---|---|
| ![Oberseite](images/forge_x_core_fir-3d-top.png) | ![Unterseite](images/forge_x_core_fir-3d-bottom.png) |

Umriss und Stiftleisten stammen von der Originalkarte `x_core/V30`, Mark Duprau, [forge-dsp/pcbs](https://bitbucket.org/forge-dsp/pcbs), Lizenz CC BY-NC-SA 4.0. Dieser Entwurf steht unter derselben Lizenz.

## Warum der C6747

- Compiler und Code Composer Studio sind kostenlos und ohne Zeit- oder Größengrenze. Ein früherer Entwurf mit dem ADSP-21565 wurde verworfen, weil dessen Entwicklungsumgebung rund 1.460 USD kostet.
- Er passt auf die Fläche der alten Karte (34,6 × 42,9 mm). Der C6745 im Gehäuse mit Beinen ist mit 26 × 26 mm zu groß und hat nur einen 16 Bit breiten SDRAM-Anschluss.
- Das BGA-Gehäuse hat ein Raster von 1,0 mm. Die Karte ist für die Bestückung durch einen Fertiger gedacht.

## Aufbau

| Teil | Bauteil | Aufgabe |
|---|---|---|
| U1 | TMS320C6747DZKBT3 (BGA-256, 375 MHz, −40 bis 125 °C) | EQ, Delay, Pegel und FIR für 8 Kanäle |
| U9 | AS4C2M32S-6BIN (TFBGA-90, 8 MByte, 32 Bit) | SDRAM für Filter und Verzögerungen |
| U2 | W25Q32JV | SPI-Flash, daraus startet der DSP |
| U3, U4 | 24LC512 | EEPROMs an 0xA0 und 0xA2, wie auf der alten Karte |
| U5 | TPS62A02A | Kernspannung 1,2 V |
| U7 | TPS22918 | schaltet die 3,3 V für DSP, SDRAM und Flash erst nach den 1,2 V zu |
| U8 | TPS3808G01 | Reset, wenn die Kernspannung fehlt oder das Mainboard Reset hält |
| Y1 | 25 MHz | Takt des DSP |
| X5 | cTI-20, 2 × 10, Stiftabstand 1,27 mm, Reihenabstand 2,54 mm | JTAG für XDS110 oder XDS200 |
| TP1–TP3 | Testflächen | UART und GND |

Die Karte hat 6 Kupferlagen. Als Versorgung genügen die 3,3 V vom Mainboard. Audio mit BCLK und LRCLK, I²C und Reset kommen wie bisher über die Stiftleisten. Der Systemtakt MCLK wird nicht gebraucht, weil der DSP einen eigenen Quarz hat. Deshalb entfällt auch die U.FL-Buchse X3 der alten Karte, über die sich MCLK wahlweise per Koaxkabel zuführen ließ.

Auf den Platz von U9 passen auch größere SDRAMs mit derselben Belegung, zum Beispiel AS4C4M32S, IS42S32800J und W9812G2KB. Die Datenleitungen sind innerhalb der Bytes vertauscht und die Bytes untereinander auch. Das ist bei SDRAM zulässig und macht die Leitungen kürzer.

## Filterlängen (gerechnet, nicht gemessen)

8 Kanäle bei 96 kHz, partitionierte FFT-Faltung:

| Koeffizienten je Kanal | Filterlänge | Auflösung | Zusätzliche Blockverzögerung |
|---|---|---|---|
| 4096 | 43 ms | 23,4 Hz | 3 bis 5 ms |
| 8192 | 85 ms | 11,7 Hz | 5 bis 11 ms |
| 16384 | 171 ms | 5,9 Hz | 11 bis 21 ms |
| 32768 | 341 ms | 2,9 Hz | 21 bis 43 ms |

Das belegt 11 bis 13 % der Rechenzeit. Die Grenze setzt das Tempo des SDRAM.

## Firmware

Der Mikrocontroller prüft beim Start die beiden EEPROMs und spricht dann die DSPs an 0x68 und 0x6A an. Der C6747 kann beide Adressen gleichzeitig bedienen (zwei I²C-Einheiten) und die Register der TAS3108 nachbilden. EQ, Delay und Pegel sollten dann ohne Änderung an Firmware und GUI laufen. Das ist aus dem Quelltext abgeleitet und nicht erprobt. Für das Laden von FIR-Filtern braucht es neue Befehle.

Vorgesehen ist außerdem eine Rolle je Ausgang: Ein als Woofer eingestellter Ausgang läuft über einen Filterweg mit reduzierter Abtastrate (4096 Koeffizienten bei 6 kHz ergeben 683 ms Filterlänge), die übrigen Ausgänge werden auf gleiche Laufzeit verzögert. Ein zweiter Chip ist dafür nicht nötig.

## Prüfstand

| Prüfung | Ergebnis |
|---|---|
| ERC | keine Meldung |
| DRC mit Schaltplanabgleich | keine Meldung, keine offenen Verbindungen |
| Pinbelegung U1 | alle 256 Bälle einmal belegt, Namen aus den Tabellen des Datenblatts SPRS377F |
| Pinbelegung U9 | Datenblatt ISSI IS42S32800G, für die Reihen F bis R auch AS4C2M32S |
| Leitungen zum SDRAM | längste 38 mm, Takt 10 mm, Laufzeiten nicht simuliert |
| Maße | Umriss und Stiftleisten von der [DSP-Karte V3.0](../forge_x_core_v30) übernommen, nicht am Gerät gemessen |

## Vor einer Bestellung zu klären

1. Reserve der 3,3 V auf dem Mainboard messen, am Widerstand P-NT-5. Die Karte braucht rechnerisch rund 0,2 bis 0,3 A, die alte höchstens 0,23 A.
2. Freie Höhe über und unter der Karte messen. Auf der Unterseite sitzen Kondensatoren und der Quarz mit bis zu etwa 0,9 mm Höhe.
3. Bestand von U1 und U9 beim Fertiger klären. 32 Bit breite SDRAMs sind Ende 2026 bei vielen Händlern vergriffen.
4. Mit dem Fertiger klären: Via 0,2/0,45 mm, Abstände ab 0,13 mm, 0,3 bis 0,5 mm Abstand zwischen Bauteilen und BGA. Die Höfe der BGAs sind dafür kleiner als in der KiCad-Bibliothek.
5. Belegung der Bälle A bis E von U9 im Datenblatt des gekauften Herstellers nachsehen.
6. Schaltplan von einer zweiten Person gegen das Datenblatt prüfen lassen.

## Dateien

`tools/parts.py` ist die einzige Quelle für Bauteile, Netze und Positionen. `tools/build.sh` erzeugt daraus Schaltplan und Platine neu und ruft ERC und DRC auf, `tools/render.sh` erzeugt die Bilder. Änderungen von Hand in KiCad gehen dabei verloren.
