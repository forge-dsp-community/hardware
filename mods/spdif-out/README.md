# Umbau: optischer Port 2 als S/PDIF-Ausgang

Für Forge DSP 96ELN mit Grundplatine V4.0 („V4.0 96-Serie“). Am 21.11.2026 an einem 96ELN PCB 4.0 umgebaut, gemessen
und gehört.

Ab Werk ist der optische Port 2 ein Eingang. Nach dem Umbau sendet er, was der zweite S/PDIF-Baustein (CT7302 an
I²C 0x22) ausgibt. Mit der Port-Firmware ab 2.7.0 (`system.spdif.out=1`) ist das ein Signal aus dem DSP. Firmware,
Signalweg und Einstellungen: [firmware/docs/spdif-out.md](https://github.com/forge-dsp-community/firmware/blob/main/docs/spdif-out.md),
Hintergrund: [firmware#82](https://github.com/forge-dsp-community/firmware/issues/82).

## Teile

| Teil | Typ | Hinweis |
|---|---|---|
| Sendemodul | **Toshiba TOTX147PL** | 3,3-V-Typ, gleiche Bauform und Haltestifte wie der ab Werk bestückte Empfänger TORX147PL. Pin 1 GND, Pin 2 Vcc (2,7–3,6 V, max. 4,5 V), Pin 3 Signaleingang. Kein 5-V-Modul einsetzen: Port 2 wird mit 3,3 V versorgt |
| Draht | versilberter Kupferdraht oder Bauteilbeinchen | für die drei Brücken an JP1 |

Werkzeug: Lötkolben mit feiner Spitze, Entlötlitze oder -pumpe, Multimeter mit Durchgangsprüfer.

## 1. Modul tauschen

Forge stromlos machen. Den Empfänger **TORX147PL** an Port 2 auslöten und den Sender **TOTX147PL** einsetzen. Port 2 ist
das Modul, dessen Anschlüsse zu JP1 („sec.spdif“) führen; im Foto unten das untere der beiden Module.

## 2. Zwei Kondensatoren an Pin 3 auslöten

Die Bestückung von Port 2 ist auf den Empfänger ausgelegt. Beim TORX ist **Pin 3 die Versorgung**, deshalb hängen dort
zwei Abblockkondensatoren gegen GND. Beim TOTX ist Pin 3 der **Signaleingang**. Bleiben die Kondensatoren drin, glätten
sie das S/PDIF-Signal zu einer Gleichspannung: Die LED im Modul leuchtet dauerhaft, an JP1 Pad 8 liegen rund 1,4 V,
und kein Empfänger erkennt einen Strom.

Die beiden Kondensatoren an **Pin 2** bleiben drin. In Stellung O ist Pin 2 die Versorgung des TOTX, und sie blocken sie ab.

![Schaltplan Port 2: rot die Kondensatoren an Pin 3 (auslöten), grün die an Pin 2 (bleiben)](images/schaltplan-port2.png)

Am Gerät sitzen sie hochkant direkt neben dem Modul von Port 2, auf Höhe der Brücke 7–8:

![Port 2 nach dem Umbau: die zwei rot markierten Kondensatoren auslöten, JP1 in Stellung O](images/port2-umbau.jpg)

Vor dem Auslöten mit dem Durchgangsprüfer bestätigen: Jeder der beiden hat ein Ende an **Pin 3 des Moduls** (bzw. an
JP1 Pad 7) und das andere an **GND** (Pad 1). Fürs spätere Zurückbauen aufheben.

## 3. Lötjumper JP1 („sec.spdif“) auf O

JP1 hat 2 × 4 Pads. Neben den Pads steht die Legende **O / B / I**, jede Zeile zeigt die Brücken der Stellung. Im
Werkszustand ist **I** gebrückt:

![JP1 im Werkszustand I mit Legende O/B/I](images/jp1-legende-werkszustand.jpg)

Pin-Nummern im Werksfoto: obere Reihe 2, 4, 6, 8, untere Reihe 1, 3, 5, 7, jeweils von links nach rechts.

| Pin | Signal |
|---|---|
| 1 | GND |
| 2 | Modul Port 2, Pin 1 |
| 3 | Modul Port 2, Pin 2 |
| 4 | `IN.SPDIF.3` (S/PDIF IN-3 der CT7302, über R23) |
| 5 | 3,3 V (über P-SP-2) |
| 6 | Ausgang des Empfängers an Port 1 |
| 7 | Modul Port 2, Pin 3 |
| 8 | `OUT.SPDIF.1` (S/PDIF-Ausgang des CT7302 an 0x22) |

| Stellung | Brücken | Modul | Wirkung |
|---|---|---|---|
| **I** (ab Werk) | 2–4, 1–3, 5–7 | TORX147PL | Port 2 ist Eingang (`IN.SPDIF.3`) |
| **O** | **1–2, 3–5, 7–8** | **TOTX147PL** | Port 2 sendet `OUT.SPDIF.1` |
| B | 1–2, 3–5, 6–7 | TOTX147PL | Port 2 sendet direkt, was an Port 1 ankommt (optisches Durchschleifen) |

Für den Ausgang: die Brücken **2–4, 1–3 und 5–7 entfernen**, **1–2, 3–5 und 7–8 setzen**.
**Nie gleichzeitig 1–3 und 3–5 brücken**: Das verbindet 3,3 V mit GND.

## 4. Prüfen

Vor dem Einschalten mit dem Durchgangsprüfer: Brücke 1–2 an GND (z. B. Schirm der USB-Buchse), kein Durchgang zwischen
Brücke 3–5 und GND.

Nach dem Einschalten:

- **Spannung:** Brücke 3–5 gegen 1–2 etwa 3,3 V. An Brücke 7–8 gegen 1–2 eine Gleichspannung zwischen 0 und 3,3 V;
  dauerhaft 3,3 V oder 0 V heißt kein Signal.
- **Firmware:** in der GUI unter Geräteeinstellungen › S/PDIF-Ausgang „Signal hinter dem DSP“ und 48 kHz wählen
  (`set system.spdif.out=1`, `set system.spdif.rate=48`).
- **Schleifentest ohne Empfänger:** Port 2 mit einem Toslink-Kabel auf Port 1 stecken, in der GUI als Eingang
  „S/PDIF optisch 1“ wählen (`mixer.in=3`). Lockt der Empfänger, meldet `get i2c.1.32.137` den Wert `&HA3` (48 kHz).
  Die Digitaleingänge G7/G8 dabei nicht auf Ausgänge routen, sonst entsteht eine Rückkopplung.
- **Versorgung:** Das Netzteil muss die volle Spannung liefern. Bricht es ein (am Testgerät auf 10 V), fallen die
  Analogeingänge aus, während DSP und S/PDIF weiterlaufen. Am Ausgang kommen dann nur Fetzen an.

## 5. Was auf S/PDIF ankommt

Der Ausgang greift im ersten DSP-Kern ab (Mixer-Ausgang 1/2), vor den Ausgangsketten. Auf S/PDIF wirken Eingangsdelay,
Eingangspegel, Mixer und die beiden Summen-Ketten A/B mit je 72 Filterplätzen, aber nicht Filter, Laufzeit, Pegel und
Mute der Ausgänge. Routing für Stereo mit Filtern: Summe A nur links, Summe B nur rechts, Ausgang 1 aus Summe A,
Ausgang 2 aus Summe B. Details in der [Firmware-Doku](https://github.com/forge-dsp-community/firmware/blob/main/docs/spdif-out.md#3-signal-auf-spdif-legen).

## Zurückbauen

TOTX gegen TORX tauschen, die zwei Kondensatoren wieder an Pin 3 einlöten, JP1 zurück auf I (2–4, 1–3, 5–7) und in der
GUI „Eingänge abtasten“ wählen.

## Quellen und Lizenz

Der Schaltplan-Ausschnitt stammt aus der Grundplatine V4.0 des Forge DSP von **Mark Duprau**
(`pcbs/board/V40`, CC BY-NC-SA 4.0). Pinbelegung von JP1 aus diesem Schaltplan, am Gerät mit der Legende auf der
Platine abgeglichen.
