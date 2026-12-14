# vorlage-block – 3D-Block-Look (Brain-Rot-/Monster-Stories) für TikTok/Instagram

Ziel: pro Video NUR eine `story.json` schreiben (ca. 1,5k Token). Alles andere (Stimme, Zeiten, Bilder, Mix) macht `build.sh`.

## Ablauf (3 Befehle)
1. `story.json` in einen Arbeitsordner schreiben, z. B. `/tmp/v1/story.json` (Vorbild: `story.beispiel.json`).
2. `bash pipeline/vorlage-block/build.sh /tmp/v1 /tmp/v1/out.mp4` (ca. 12–15 min Rechenzeit, im Hintergrund starten, kein Modell-Limit). Danach 3 Standbilder prüfen: `ffmpeg -ss 5 -i out.mp4 -frames:v 1 c.jpg`; Dauer `ffprobe` (65–80 s), Ton vorhanden.
3. Datei als `videos/JJJJ-MM-TT-<thema>-block.mp4` in den Zweig `videos` (Pull mit `git fetch origin +refs/heads/videos:refs/remotes/origin/videos`, dann rebase, dann push), raw-Link HTTP 200, per Buffer einplanen.
Voraussetzung: huggingface.co UND cas-server.xethub.hf.co erreichbar (Stimme), `npm`, `playwright` + Chromium (build.sh installiert fehlendes).

## story.json
```
{"titel":"…","keywords":["Wörter","die gelb werden"],
 "scenes":[ {"id":"s1","text":"…","set":"street|night|living","shot":"…","cast":[…],"props":{…},"badges":[…],"quote":{…},"tail":0.4} ]}
```
- **text**: gesprochener Text der Szene (5–9 s, ca. 15–25 Wörter). Gesamt 175–205 Wörter ⇒ 65–80 s. Zahlen als Wort („drei“), keine Abkürzungen.
- **set** + **shot** (Kamera):
  - street: wide, medium, closeL, closeR, roof, roofclose, hall
  - night (Kinderzimmer): wide, bed, mid, duo, close, wardrobe, wardrobewide
  - living (Wohnzimmer): wide, mid, close, floor
- **cast**: Liste `{"who":"narr|ben|papa|mon","slot":…,"pose":…}`; optional `"enter":0.3,"at":0.28,"from":6` (läuft von rechts herein).
  - Plätze street: L, C, R, L2, R2 (Monster zusätzlich: roof). night: bed (Erzähler im Bett), L, C, R, R2 (Monster: near, L, C, R). living: couchL, couchC, couchR, L, C, R.
  - Figuren-Posen: stand, scared, happy, smile, angry, flat, dance, cheer, point. Monster-Posen: sleep, wake, blink5, grin, dance, lean, loom, idle.
- **sprecher**: Standard = Erzähler (`narr`). Andere Stimme/Figur für einen Satzteil: `"quote":{"who":"mon","from":12,"to":15}` (Wort-Nummern ab 0 innerhalb des Szenentexts; das spricht die gleiche Stimme, nur der Mund der Figur bewegt sich).
- **props**: counter ("3 / 3", street), counterColor, wardrobe ("opening"|"open"), wardEyes (true), shake ([von,bis] Bruchteil der Szene), dark (true = dunkleres Licht).
- **badges**: Einblendungen `{"text":"…","at":0.2,"until":0.6,"x":0.5,"y":170,"size":64,"color":"#ffe600"}` (y in Pixel bei 720 Breite; Untertitel stehen unten).

## Regeln (gleich wie ABLAUF.md)
Einstieg „In dieser Stadt …“ + Zahlengrenze in den ersten 2 s, Alltagsthema, „Ich“ gegen zweite Person mit Zahlen, Twist trifft den Erzähler, offenes Ende mit Frage, Loop, Schluss immer: „Folg mir und schreib Teil 2 in die Kommentare, dann kommt die Fortsetzung!“. Brain-Rot-Wörter (Sigma, Ohio, Rizz, Aura, Skibidi, Gyatt …) in jugendfreiem Ton, Monster/Grusel leicht und lustig (Zielgruppe ab ca. 10). Keine Roblox-Logos/Namen, keine Figuren/Orte aus fremden Videos.
Stimme/Musik wie immer: omni-mann, bgm-in-this-town (build.sh macht das automatisch).
