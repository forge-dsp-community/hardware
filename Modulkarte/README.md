# Modulkarte (Vorlage)

Vorlage für Einschubmodule im Steckplatz J2 der [ExtensionPCB](../ExtensionPCB) (Samtec MEC1-120-02-F-D-EM2):
Bluetooth ([#2](https://github.com/forge-dsp-community/hardware/issues/2)), CAN ([firmware#73](https://github.com/forge-dsp-community/firmware/issues/73)).
Ordner kopieren, das Projekt umbenennen und die Schaltung ergänzen.

![Seite F links, Seite B rechts](images/Modulkarte.png)

- **Kontaktfinger:** Footprint `MEC1-120_Steckkarte`, Maße nach Samtec-Zeichnung „MEC1-1XX-XX-XX-D-EMX-X-FOOTPRINT“ Rev. E, Blatt 3:
  Raster 1,0 mm, Finger 0,61 × 4,45 mm, Kartenbreite 21,75 mm, Kodierschlitz 0,914 × 8,89 mm an Stelle der Kontakte 15/16.
  Der Umriss am Kartenrand gehört zum Footprint, die drei übrigen Kanten zur Platine.
- **Lage:** ungerade Kontakte auf Seite F. Seite F zeigt im Gerät nach oben, wie bei der ExtensionPCB.
- **Länge:** 45 mm ist nur ein Startwert. Den Platz im Gehäuse vor dem Entwurf messen, eine Halterung ist noch offen
  ([#13](https://github.com/forge-dsp-community/hardware/issues/13)).

- **Bauhöhe:** Damit die Karte durch den Seitenausschnitt des Originalgehäuses passt, dürfen Bauteile rechnerisch höchstens 2,0 mm über Seite F und 2,9 mm unter Seite B hinausragen
  (bei 15,9 mm Einbauhöhe der ExtensionPCB). Ein Rest von 0,3 mm Luft ist sinnvoll. Der Ausschnitt ist 39,3 mm breit.

- **ID-EEPROM:** Jedes Modul trägt U1 (24xx256, 32 KB, SOIC-8) an I2C2, Adresse 0xAE. Daran erkennt die Firmware das Modul
  ([#16](https://github.com/forge-dsp-community/hardware/issues/16)). U1, R1, C1 und JP1 sind schon gezeichnet und bleiben auf jedem Modul.
  R1 hält den Schreibschutz aktiv, zum Schreiben der Kennung JP1 schließen. Nur Typen mit 2-Byte-Adressen verwenden, ein 24C02 passt nicht.

## Belegung

Nummern und Signale wie J2 der ExtensionPCB, alle übrigen Kontakte sind GND.

| Kontakt | Signal | Bemerkung |
|---|---|---|
| 1, 2, 21, 22 | +3.3V | vom Mainboard |
| 5 | EXT.SPDIF | 3,3-V-Logik, Ausgang des Moduls |
| 6 / 9 | EXT.BT.ON_OFF / EXT.BT.PAIRING | |
| 10 | RST.2.DEVICES | low-aktiv |
| 13 / 14 | RTX.BT.TX / RTX.BT.RX | aus Sicht der MCU: sie sendet auf 13 und empfängt auf 14 |
| 25 / 30 | I2C2.SCL / I2C2.SDA | |
| 26 | EXT.INT | |
| 29, 33, 34, 37 | EXT.SPI.CS, SPI1.MISO, SPI1.MOSI, SPI1.SCK | |
| 38 | Reserve | nicht verbunden |
| 39, 40 | VAUX | etwa 12 V, mit 0,5 A abgesichert, eigener Regler auf dem Modul nötig |

## Bestellen

1,6 mm Dicke, Hartgold auf den Fingern (mindestens 0,76 µm / 30 µin) und beidseitige Fase: 1,4 mm lang bis auf 0,2 mm Kantendicke
(rund 26° je Seite, beim Fertiger als 30° wählen). Keine Vias und kein Kupfer der Flächen in den unteren 6 mm.
Für galvanisches Hartgold zieht der Fertiger die Finger selbst an die Galvanikleitung heran, dafür ist nichts gezeichnet.

Geprüft mit KiCad 10.0.9: DRC ohne Meldung, ERC nur mit Hinweisen auf Netze ohne Gegenstelle (die Schaltung fehlt ja noch).
Nicht gefertigt, nicht in einem Steckverbinder probiert.
