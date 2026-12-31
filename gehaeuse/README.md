# Originalgehäuse (Nachzeichnung)

Die vier Teile des Originalgehäuses als STEP, nachgezeichnet nach 600-dpi-Scans der echten Teile. Gedacht zum Prüfen, ob Platinen und Anschlüsse passen.

![Platinen im Gehäuse, Deckel abgenommen](images/zusammenbau.png)

| Datei | Teil | Maße (mm) |
|---|---|---|
| [`gehaeuse-unterteil.step`](gehaeuse-unterteil.step) | untere Hälfte mit Befestigungsflanschen und Nuten für die Grundplatine | 190,4 × 120 × 24,5 |
| [`gehaeuse-deckel.step`](gehaeuse-deckel.step) | obere Hälfte mit Löchern über LEDs, Taster und Trimmern und dem Seitenausschnitt für die ExtensionPCB | 165,3 × 120 × 18,2 |
| [`blende-eingang.step`](blende-eingang.step) | Blende auf der Seite mit Strom, USB, Toslink und Cinch-Eingängen | 164,9 × 38,8 × 3 |
| [`blende-ausgang.step`](blende-ausgang.step) | Blende auf der Seite mit RJ45 und Cinch-Ausgängen | 164,7 × 38,8 × 3 |

**Koordinaten:** Alle vier Dateien liegen im selben System und passen beim Öffnen direkt zusammen: x wie in KiCad bei der [Grundplatine](../forge_board_v40), y = −KiCad-y, z = 0 an der Unterseite der Grundplatine.

**Platz innen**, ab Oberseite der Grundplatine: 22,2 mm bis zu den Rippen des Deckels. Unter der Platine 6,7 mm bis zu den Rippen des Bodens. Der Seitenausschnitt liegt 12,9 bis 19,4 mm über der Grundplatine und ist 39,3 mm breit.

Die Blenden sitzen außen auf den Stirnflächen der beiden Hälften.

## Bohrungen und Gewinde

| Stelle | Gezeichnet | Herkunft |
|---|---|---|
| Schraubkanäle an den Stirnseiten (je 4) für die Blenden | M3, Kernloch 2,5 mm | M3 am Gerät festgestellt |
| 2 Löcher neben dem Seitenausschnitt im Deckel | M2, Kernloch 1,6 mm | M2 am Gerät festgestellt. **Offen:** Im Scan sind die Löcher rund 2,1 mm weit offen, das passt eher zum Kernloch von M2,5 |
| Ecklöcher der Blenden | 3,5 mm, Senkung 5,2 mm | Scan |
| Löcher zwischen den Cinch-Buchsen | 3,2 bis 3,4 mm, Senkung 5,2 mm | Scan |
| 4 offene Schlitze in den Flanschen des Unterteils | 6,5 mm breit, 9,3 mm tief, Mitte 25,2 mm von jedem Ende | Scan |

## Genauigkeit

- Aus den Scans: etwa 0,1 bis 0,3 mm, an Kanten und Rundungen einzelne Stellen bis 0,9 mm.
- **Gemessen:** Dicke der Blenden 3 mm.
- **Angenommen:** Die Senkungen sind als 90°-Kegel gezeichnet. Form und Tiefe sind im Scan nicht zu erkennen.
- **Nicht gezeichnet:** Gewindegänge und Gewindetiefe (die Kernlöcher der Schraubkanäle gehen durch), die abgeschrägten Außenkanten der Blenden, die Beschriftung.
- **Weggelassen:** Die gescannte Ausgangsblende hat zusätzlich ein rundes Loch mit 8,7 mm (x = 172,4 mm, z = 19,6 mm). Es wurde nachträglich gebohrt und gehört nicht zum Original.

Zum Nachfertigen die offenen Punkte vorher am Gehäuse prüfen.
