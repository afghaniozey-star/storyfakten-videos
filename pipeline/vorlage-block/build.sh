#!/bin/bash
# Block-3D-Video bauen. Aufruf: bash pipeline/vorlage-block/build.sh <arbeitsordner mit story.json> [ausgabe.mp4]
# Schritte: Voice -> Wort-Timing -> Frames (2 Prozesse parallel) -> Mix mit Musik. Dauer ca. 12-15 min (Rechenzeit, kein Modell-Limit).
set -e
B="$(cd "$(dirname "$0")" && pwd)";P="$(cd "$B/.." && pwd)";W="${1:?Arbeitsordner}";OUT="${2:-out.mp4}"
mkdir -p "$W";cd "$W";W="$(pwd)"
[ -f story.json ] || { echo "story.json fehlt"; exit 1; }
[ -d "$B/node_modules/three" ] || (cd "$B" && npm install --silent)
python3 -c "import playwright" 2>/dev/null || pip install --quiet --break-system-packages playwright
python3 -c "from playwright.sync_api import sync_playwright as s;p=s().start();p.chromium.executable_path;p.stop()" 2>/dev/null && ls ~/.cache/ms-playwright/chromium-* >/dev/null 2>&1 || python3 -m playwright install chromium >/dev/null 2>&1 || true
python3 "$B/tools/make_voice.py" .
/opt/omni/venv/bin/python "$P/stimme-omni/omni_synth.py" .
python3 "$P/vorlage-story/tools/piper_flow.py" . || /usr/bin/python3 "$P/vorlage-story/tools/piper_flow.py" .
N=$(python3 -c "import json;t=json.load(open('assets/vo/timing.json'));print(int(sum(v['slot'] for v in t.values())*24)+1)")
H=$((N/2))
export BLOCK_DIR="$B" TM=assets/vo/timing.json
PORT=8771 python3 "$B/tools/render.py" video 0 $H &
PORT=8772 python3 "$B/tools/render.py" video $H $N &
wait
python3 "$B/tools/mix.py" "$OUT"
