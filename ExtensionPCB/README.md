# ExtensionPCB

Aufsatzplatine für die Grundplatine des Forge DSP, an Position 1 über X-EXT_AUDIO ([#1](https://github.com/forge-dsp-community/hardware/issues/1)):

- Modulsteckplatz als Platinenrandstecker Samtec MEC1-120-02-F-D-EM2 (38 Kontakte, Module als 1,6-mm-Steckkarte, Vorlage: [Modulkarte](../Modulkarte))
- U.FL für S/PDIF
- liegende FFC-Buchse für X105 (SPI)
- Lötpad für 12 V vom Meanwell-Netzteil, abgesichert (PTC, TVS) und über Ferrit und Kondensator gefiltert als VAUX an Kontakt 39/40

| Seite F (KiCad vorne) | Seite B (KiCad hinten) |
|---|---|
| ![ExtensionPCB Seite F](images/ExtensionPCB-3d-top.png) | ![ExtensionPCB Seite B](images/ExtensionPCB-3d-bottom.png) |

3D-Renderings aus KiCad (`kicad-cli pcb render --rotate '-35,0,±30' --zoom 0.9`, + für Seite F, − für Seite B).

## Einbau und Anschlüsse

![Lage der ExtensionPCB auf der Grundplatine V4.0](images/ExtensionPCB-lage.png)

- **Lage:** um 180° gedreht über Position 1, Seite F oben, Modulstecker zur Gehäuseseite. J4 sitzt genau über der GND-Bohrung W4 der Grundplatine
  (links die Grundplatine V4.0, rechts mit der ExtensionPCB darüber; Bild der Grundplatine: Mark Duprau, CC BY-NC-SA 4.0).
- **Höhe:** Die Unterseite muss mindestens 15,9 mm über der Grundplatine liegen, also 2,6 mm über den 13,3 mm hohen RJ45-Buchsen (am Gerät gemessen).
  Direkt auf den RJ45-Buchsen stößt J2, das 2,6 mm unter die Platine ragt, an den DC/DC-Wandler (laut Datenblatt 12,2 mm hoch). Mit 15,9 mm bleiben rechnerisch rund 0,6 mm.
- **Deckel und Seitenausschnitt des Originalgehäuses** (ausgemessen, Höhen rechnerisch): Der Ausschnitt in der Seitenwand des Deckels liegt 12,9 bis 19,4 mm über der Grundplatine und ist 39,3 mm breit.
  Mit 15,9 mm Einbauhöhe sitzt die 1,6 mm dicke Modulkarte darin mit 2,9 mm Platz darunter und 2,0 mm darüber. Direkt auf den RJ45-Buchsen (13,3 mm) blieben unten nur 0,3 mm.
  Zwischen Platine und den Rippen des Deckels sind 4,8 mm frei. C1 ist deshalb ein Keramikkondensator (höchstens 2,7 mm), ein stehender Elko mit 5,8 mm stößt an.
- **Massedraht (J4):** Ein 1,4 mm dicker Draht geht durch J4 und durch W4 der Grundplatine und wird auf beiden Platinen verlötet. Bei 15,9 mm Einbauhöhe ist er rund 21 mm lang.
- **Masse an den RJ45-Buchsen (J7, J8):** Die abgeschrägten Kanten werden mit den Schirmgehäusen verlötet. Die 2,6 mm dazwischen überbrückt ein Blechstreifen oder Draht.
- **J1:** Pin n = Pin n von X-EXT_AUDIO (1 = GND, 2 = 3V3). Die Stiftleiste sitzt auf Seite B und braucht mindestens 11 mm Stiftlänge unter der Platine
  (7,4 mm bis zur 8,5 mm hohen Buchsenleiste und 3,7 mm Einstecktiefe). Eine übliche Stiftleiste (8,5 mm) reicht nicht.
- **J5 zu X105 (FFC, 16-polig, 0,5 mm):** Pin n = Pin n. J5 hat die Kontakte unten, also zeigen die blanken Kontakte des Kabels zur Platine.
  In X105 (stehend) zeigen sie von der Verriegelungsklappe weg. Die Klappe zeigt geöffnet von der ExtensionPCB und Position 1 weg
  (am Gerät nachgesehen). Nötig ist also ein Kabel mit den **Kontakten an beiden Enden auf derselben Seite (Typ A)**, ohne Verdrehen verlegt.
  J5.1 und J5.16 sind nicht angeschlossen, damit ein gedrehtes Kabel 3V3 nicht mit GND verbindet. Die 3V3 kommt über J1.
- **J6 (12 V vom Meanwell):** Sicherung F1 (PTC, 0,5 A Haltestrom), D1 (SMAJ16A) gegen Spitzen und Verpolung, dann FB1 und C1 (22 µF, X7R).
  Bei 70 °C hält F1 nur noch grob 0,3 A, ein Modul sollte also darunter bleiben.
- **Fertigungsdaten:** `fab.sh` erzeugt Gerber, Bohrdaten, Bestückung und Stückliste nach `fab/ExtensionPCB-<commit>/` im Hauptordner des Repos.
  Der Ordner ist nicht eingecheckt, die Daten vor jeder Bestellung neu erzeugen.

Die Belegung von X-EXT_AUDIO, X105 und EXT-SPDIF auf der Grundplatine sowie ihre Versorgung stehen in [#1](https://github.com/forge-dsp-community/hardware/issues/1).

## 3D-Modelle

- `Straddle.pretty/FH12-16S-0.5SH.stp` (liegend, eingebaut) und `FH12-16S-0.5SV.stp` (stehend, frühere
  Fassung): FFC-Buchsen von **Hirose Electric Co., Ltd.** (© Hirose, von [hirose.com](https://www.hirose.com/)).
- `Straddle.pretty/MEC1-120-02-F-D-EM2-TR.stp`: Platinenrandstecker MEC1-120-02-F-D-EM2 von
  **Samtec, Inc.** (© Samtec, über [samtec.com](https://www.samtec.com/products/mec1)/TraceParts).

Für beide gelten die Nutzungsbedingungen der Hersteller, nicht die Lizenz dieses Repos. Die übrigen Modelle kommen aus der KiCad-Bibliothek.

Der Footprint `Samtec_MEC1-120-02-F-D-EM2` ist nach der Samtec-Zeichnung „Recommended PCB layout
MEC1-1XX-XX-XX-D-EMX-XX“ (Rev. H) gezeichnet; die Zeichnung selbst liegt nicht im Repo.
