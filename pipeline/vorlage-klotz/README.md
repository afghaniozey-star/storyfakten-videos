# Vorlage KLOTZ-LOOK (ab 11.12.2026 Standard für TikTok/Instagram – Wunsch des Nutzers)

Freigegeben vom Nutzer am 10.12.2026 (erstes Video: `videos/2026-12-10-schulwoche-stadt-t1-klotz.mp4`, 21:00).
Gezeichnet mit **cairo in Python** (`pip install --break-system-packages cairocffi`), NICHT mehr mit HyperFrames.

## Look
- Figuren = 3D-Klötze (Kopf, Körper, Arme, Beine als schattierte Boxen mit Vorder-, Seiten- und Oberseite),
  eckige Augen mit Glanzpunkt + eckige Augenbrauen, Arme/Beine schwingen beim Laufen. Spiele-Vibe.
- EIGENES Design: keine Roblox-Logos/-Namen, kein Original-Avatar, kein „klassisches“ Lächeln-Gesicht, keine Standardfarben eines echten Spiels.
- Bunte Hintergründe (Schule, Klassenzimmer, Stadt), große Zahlen-Schilder, Einzelwort-Untertitel unten (Schlüsselwörter gelb).
- Bausteine: `tools/blocky.py` (box, blocky, Looks), `tools/render.py` (text_box, Himmel, Häuser, Easing),
  `tools/schul.py` = komplettes Beispiel (Szenen-Funktion pro Abschnitt, Menge `crowd`, `counter`, `clock`, `bell`, `note`, `desk`, Extras Brille/Krawatte/Schärpe).
  Für jede Geschichte `schul.py` kopieren und die Szenen + CHUNKS neu schreiben.

## Stimme (Nutzer: „perfekt so“)
1. Stimme wie bisher sauber erzeugen (omni-mann, OmniVoice) – OHNE Musik.
2. NUR die Stimme verändern: `ffmpeg -i stimme.wav -af "rubberband=pitch=1.3:tempo=1.12:formant=shifted,highpass=f=100" -ar 44100 stimme_suess.wav`
   (höher, süßer, etwas schneller).
3. Wortzeiten (piper_flow / whisper) durch 1.12 teilen (oder Whisper direkt auf stimme_suess.wav laufen lassen).
4. Musik `assets/bgm.mp3` in NORMALER Geschwindigkeit darunterlegen (Lautstärke ~0.18, Stimme ~1.3, alimiter 0.9). Musik NIE mit verändern.
Länge nach dem Beschleunigen: 65–80 s (nie unter 62 s) → Text entsprechend länger schreiben.

## Ideen (Nutzer)
Sehr kreative, lustige, absurde Ideen, die Kinder und Jugendliche (ab ca. 10) lustig finden und teilen wollen; jugendfrei, keine Gewalt, nichts Gemeines.

## Rendern
`python3 tools/<story>.py` → rohes Video (1080x1920, 30 fps), dann mit ffmpeg Stimme + Musik mischen (siehe Ende von schul.py / Kommandos oben).
Vorher 4–6 Standbilder prüfen (`python3 tools/<story>.py 3.5 12 30 ...`).
