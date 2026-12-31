# Originalgehäuse (Nachzeichnung)

Die vier Teile des Originalgehäuses als STEP, nachgezeichnet nach 600-dpi-Scans der echten Teile. Gedacht zum Prüfen, ob Platinen und Anschlüsse passen.

![Platinen im Gehäuse, Deckel abgenommen](images/zusammenbau.png)

| Datei | Teil | Maße (mm) |
|---|---|---|
| [`gehaeuse-unterteil.step`](gehaeuse-unterteil.step) | untere Hälfte mit Befestigungsflanschen und Nuten für die Grundplatine | 190,4 × 120 × 24,5 |
| [`gehaeuse-deckel.step`](gehaeuse-deckel.step) | obere Hälfte mit Löchern über LEDs, Taster und Trimmern und dem Seitenausschnitt für die ExtensionPCB | 165,3 × 120 × 18,2 |
| [`blende-eingang.step`](blende-eingang.step) | Blende auf der Seite mit Strom, USB, Toslink und Cinch-Eingängen | 164,9 × 38,8 × 2 |
| [`blende-ausgang.step`](blende-ausgang.step) | Blende auf der Seite mit RJ45 und Cinch-Ausgängen | 164,7 × 38,8 × 2 |

**Koordinaten:** Alle vier Dateien liegen im selben System und passen beim Öffnen direkt zusammen: x wie in KiCad bei der [Grundplatine](../forge_board_v40), y = −KiCad-y, z = 0 an der Unterseite der Grundplatine.

**Platz innen**, ab Oberseite der Grundplatine: 22,2 mm bis zu den Rippen des Deckels. Unter der Platine 6,7 mm bis zu den Rippen des Bodens. Der Seitenausschnitt liegt 12,9 bis 19,4 mm über der Grundplatine und ist 39,3 mm breit.

## Genauigkeit

- Aus den Scans: etwa 0,1 bis 0,3 mm, an Kanten und Rundungen einzelne Stellen bis 0,9 mm.
- **Angenommen, nicht gemessen:** Dicke der Blenden (2 mm).
- **Vereinfacht:** Senkungen, Gewinde und Schraubkanäle sind nur als glatte Löcher gezeichnet. Die Befestigungslöcher in den Flanschen des Unterteils fehlen.
- Das runde Loch mit 8,7 mm in der Ausgangsblende ist im vorliegenden Gerät vorhanden, wurde aber vielleicht nachträglich gebohrt.

Zum Nachfertigen die Maße vorher am Gehäuse prüfen.
