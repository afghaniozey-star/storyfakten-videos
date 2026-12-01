"""STORY „In dieser Stadt …“ – NEUE SERIE „Geschenke-Stadt“, TEIL 1 (Advent 1.12.2026): Wer ein Geschenk toll nennt und lügt,
bekommt es nochmal – ab 10 Lügen 10-mal. Ich 7 Lügen (Omas Socken), Oma 0. Twist: 7 Pakete Socken rutschen den Kamin runter + ein kleines 8.
Aufruf: /usr/bin/python3 tools/geschenke1.py  (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py;
Musik = fester Hintergrund-Sound assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

# ---------- Mimik / Haare / Zubehör ----------
FACES["smug"] = ('<path d="M-46 -6 H-14" stroke="#111" stroke-width="8" stroke-linecap="round"/>' + E(30, -5) +
                 '<path d="M-24 34 Q4 48 30 28" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
FACES["fake"] = (FACES["grin"] + '<path d="M70 -60 q-12 22 0 30 q12 -8 0 -30" fill="#4cc9f0" stroke="#111" stroke-width="2"/>'
                 '<path d="M-48 -30 L-14 -22 M48 -30 L14 -22" stroke="#111" stroke-width="6" stroke-linecap="round"/>')
FACES["sick"] = ('<rect x="-96" y="-96" width="192" height="192" rx="26" fill="#80b918" opacity=".45"/>' + FACES["tired"] +
                 '<path d="M-26 50 Q-13 40 0 50 Q13 60 26 50" stroke="#111" stroke-width="6" fill="none"/>')
FACES["pale"] = ('<rect x="-96" y="-96" width="192" height="192" rx="26" fill="#fff" opacity=".6"/>' + WEYE(-30, -8, 0, 0) + WEYE(30, -8, 0, 0) +
                 '<ellipse cx="0" cy="42" rx="12" ry="14" fill="#5a1a1a" stroke="#111" stroke-width="3"/>')
HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
HAIR["hut"] = lambda c: ('<path d="M-100 -30 V-90 L-80 -70 H80 L100 -90 V-30 Z" fill="#ccc"/><rect x="-140" y="-120" width="280" height="30" rx="10" fill="#111"/><rect x="-80" y="-250" width="160" height="140" rx="10" fill="#111"/><rect x="-80" y="-150" width="160" height="26" fill="#e63946"/>')
HAIR["beanie"] = lambda c: (f'<path d="M-104 -40 V-110 Q-104 -150 -60 -152 H60 Q104 -150 104 -110 V-40 Z" fill="{c}" stroke="#111" stroke-width="5"/>'
                            '<rect x="-110" y="-62" width="220" height="40" rx="12" fill="#fff" stroke="#111" stroke-width="5"/><rect x="-24" y="-186" width="48" height="40" rx="16" fill="#fff" stroke="#111" stroke-width="4"/>')
KR_ACC = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
SASH = '<path d="M-90 -290 L90 -80" stroke="#e63946" stroke-width="34"/><rect x="-24" y="-240" width="48" height="48" rx="24" fill="#ffd166" stroke="#111" stroke-width="4"/>'
XMAS = '<path d="M-98 -230 L-60 -200 L-20 -230 L20 -200 L60 -230 L98 -200" stroke="#fff" stroke-width="12" fill="none"/>'   # Weihnachtspulli-Zickzack
SCARF = '<rect x="-80" y="-312" width="160" height="34" rx="14" fill="#e63946" stroke="#111" stroke-width="4"/><rect x="30" y="-300" width="38" height="110" rx="10" fill="#e63946" stroke="#111" stroke-width="4"/>'
TIE = lambda c="#2d6a4f", dy=0: f'<path d="M0 {-296 + dy} L-18 {-270 + dy} L0 {-150 + dy} L18 {-270 + dy} Z" fill="{c}" stroke="#111" stroke-width="4"/>'

ICH_EX = ("happy", "fake", "shock", "panic", "smug", "grin", "neutral", "sad")
def ich(uid, start="happy", arm=("down", "down"), extra="", exprs=ICH_EX):
    return person(uid, "ich", "#6b3e26", "#118ab2", exprs=exprs, start=start, arm=arm, extra=XMAS + extra)
OMA_EX = ("happy", "laugh", "pale", "shock", "wink", "smug")
def oma(uid, start="happy", arm=("down", "front"), extra="", exprs=OMA_EX):
    return person(uid, "oma", "#e0e0e0", "#9d4edd", exprs=exprs, start=start, arm=arm, head_acc=OMA_ACC, extra=extra)
def tim(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "mann", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("happy", "grin", "shock", "panic"), start=start, arm=arm, extra=SCARF + extra)
def krause(uid, start="neutral", arm=("down", "front"), extra="", exprs=("neutral", "happy", "sick", "smug", "shock")):
    return person(uid, "glatze", "#555", "#adb5bd", exprs=exprs, start=start, arm=arm, head_acc=KR_ACC, extra=TIE() + extra)
def bgm_(uid, start="happy", arm=("front", "front"), extra=""):
    return person(uid, "hut", "#ccc", "#264653", exprs=("happy", "grin", "shock"), start=start, arm=arm, extra=SASH + extra)
def ben(uid, start="laugh", arm=("up", "hip"), extra=""):
    return person(uid, "ben", "#111", "#f77f00", skin="#8d5524", exprs=("laugh", "happy", "grin"), start=start, arm=arm, extra=extra)
def tiny(uid, k, ex="happy", arm=("up", "up")):
    hair = ("mann", "lena", "oma", "ich", "beanie", "mann")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#7b2cbf", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)
def txt(x, y, s, size=60, col="#111", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font:900 {size}px {FONT};fill:{col};stroke:#111;stroke-width:{3 if col != "#111" else 0}px;paint-order:stroke">{s}</text>'
def lies(uid, n, col=RED, y=-640, size=64, vis=True):   # Lügen-Zähler über dem Kopf
    return badge(uid, f"{n} LÜGEN", col=col, fg="#fff", y=y, size=size, chars=7, vis=vis)

# ---------- Requisiten (Klötzchen-Look) ----------
def gift(x, y, wd, h, col="#e63946", rib="#ffd166", uid=None, vis=True, rot=0):
    g = (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-wd/2 + 8}" y="{-h + 8}" width="{wd}" height="{h}" rx="10" fill="#000" opacity=".25"/>'
         f'<rect x="{-wd/2}" y="{-h}" width="{wd}" height="{h}" rx="10" fill="{col}" stroke="#111" stroke-width="6"/>'
         f'<rect x="{-wd/2 - 8}" y="{-h}" width="{wd + 16}" height="{h * .22:.0f}" rx="8" fill="{col}" stroke="#111" stroke-width="6"/>'
         f'<rect x="{-wd * .08:.0f}" y="{-h}" width="{wd * .16:.0f}" height="{h}" fill="{rib}" stroke="#111" stroke-width="4"/>'
         f'<path d="M0 {-h} q{-wd*.3:.0f} {-h*.35:.0f} {-wd*.25:.0f} 0 Z M0 {-h} q{wd*.3:.0f} {-h*.35:.0f} {wd*.25:.0f} 0 Z" fill="{rib}" stroke="#111" stroke-width="5"/></g>')
    return f'<g id="{uid}" opacity="{1 if vis else 0}">{g}</g>' if uid else g
def sock(x, y, s=1.0, rot=0, col="#9a9a9a", uid=None, vis=True):
    g = (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
         f'<path d="M-50 -170 H50 V20 Q50 60 90 60 H130 Q175 60 175 105 Q175 150 130 150 H-10 Q-50 150 -50 105 Z" fill="{col}" stroke="#111" stroke-width="7"/>'
         '<rect x="-58" y="-190" width="116" height="44" rx="10" fill="#6c757d" stroke="#111" stroke-width="6"/>'
         '<rect x="-30" y="-80" width="60" height="56" rx="12" fill="#8d5524" stroke="#111" stroke-width="4"/>'
         '<path d="M-20 -80 L-34 -118 L-48 -112 M-34 -118 L-26 -132 M20 -80 L34 -118 L48 -112 M34 -118 L26 -132" stroke="#5a3825" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<rect x="-14" y="-12" width="28" height="22" rx="10" fill="#e63946" stroke="#111" stroke-width="3"/>'
         '<rect x="-18" y="-64" width="10" height="10" fill="#111"/><rect x="8" y="-64" width="10" height="10" fill="#111"/></g>')
    return f'<g id="{uid}" opacity="{1 if vis else 0}">{g}</g>' if uid else g
def beanie(x, y, s=1.0, rot=0, col="#3a86ff"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-80 0 V-60 Q-80 -110 0 -110 Q80 -110 80 -60 V0 Z" fill="{col}" stroke="#111" stroke-width="6"/>'
            '<rect x="-88" y="-24" width="176" height="34" rx="10" fill="#fff" stroke="#111" stroke-width="5"/><rect x="-22" y="-150" width="44" height="44" rx="18" fill="#fff" stroke="#111" stroke-width="5"/></g>')
def apple(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-55" y="-100" width="110" height="100" rx="40" fill="#e63946" stroke="#111" stroke-width="6"/>'
            '<rect x="-4" y="-130" width="10" height="34" fill="#6b4226"/><path d="M6 -118 q30 -24 44 0 q-26 12 -44 0" fill="#2dc653" stroke="#111" stroke-width="3"/>'
            '<rect x="-36" y="-84" width="18" height="30" rx="8" fill="#fff" opacity=".5"/></g>')
def tie_item(x, y, s=1.0, rot=0, col="#2d6a4f"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -150 L-30 -110 L0 60 L30 -110 Z" fill="{col}" stroke="#111" stroke-width="6"/><rect x="-24" y="-160" width="48" height="30" rx="8" fill="{col}" stroke="#111" stroke-width="5"/></g>'
def drop(uid, inner):   # Fall-Gruppe (Bewegung auf äußerer Gruppe, Position innen)
    return f'<g id="{uid}" opacity="0">{inner}</g>'
def bub(uid, lines, x, y, wd, tail=(0, 1), size=58): return bubble(uid, lines, x, y, wd, tail=tail, size=size)

def winter_bg(night=False):
    g = street_bg(night=night).replace('fill="#c9c9c9"', 'fill="#f1f5f9"').replace('fill="#6c757d"', 'fill="#dfe7ef"').replace('fill="#8ecae6"', 'fill="#6d9dc5"')
    caps = "".join(f'<path d="M{-40 + k * 240 - 15} 650 L{-40 + k * 240 + 110} 520 L{-40 + k * 240 + 235} 650 L{-40 + k * 240 + 200} 640 L{-40 + k * 240 + 110} 560 L{-40 + k * 240 + 20} 640 Z" fill="#fff" stroke="#111" stroke-width="3"/>' for k in range(5))
    lights = "".join(f'<rect x="{k * 54 + 8}" y="{612 + (k % 2) * 10}" width="16" height="22" rx="6" fill="{("#ffd166", "#e63946", "#2dc653", "#4cc9f0")[k % 4]}" stroke="#111" stroke-width="2"/>' for k in range(20))
    return g + caps + '<path d="M0 610 Q270 650 540 610 Q810 650 1080 610" stroke="#111" stroke-width="3" fill="none"/>' + lights + '<rect y="1080" width="1080" height="40" rx="18" fill="#fff"/>'
def tree(x, y, s=1.0):
    t = "".join(f'<path d="M{-200 + k * 40} {-k * 150} L0 {-k * 150 - 260} L{200 - k * 40} {-k * 150} Z" fill="#2d6a4f" stroke="#111" stroke-width="6"/>' for k in range(3))
    balls = "".join(f'<rect x="{bx - 14}" y="{by - 14}" width="28" height="28" rx="10" fill="{c}" stroke="#111" stroke-width="3"/>' for bx, by, c in ((-110, -30, "#e63946"), (90, -60, "#ffd166"), (-40, -190, "#4cc9f0"), (70, -230, "#e63946"), (-60, -330, "#ffd166"), (30, -400, "#e63946")))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="0" width="60" height="70" fill="#6b4226" stroke="#111" stroke-width="5"/>{t}{balls}<path d="M0 -600 l16 36 l38 4 l-28 26 l8 38 l-34 -20 l-34 20 l8 -38 l-28 -26 l38 -4 Z" fill="#ffd166" stroke="#111" stroke-width="4"/></g>'
def kamin(x, y, s=1.0, uid="km"):   # x = Mitte, y = Boden
    bricks = "".join(f'<rect x="{-220 + (c * 88) + (r % 2) * 44}" y="{-560 + r * 44}" width="84" height="40" fill="#b5651d" stroke="#7f3f12" stroke-width="3"/>' for r in range(12) for c in range(5) if -220 + c * 88 + (r % 2) * 44 + 84 <= 220)
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><rect x="-220" y="-560" width="440" height="560" fill="#b5651d" stroke="#111" stroke-width="7"/>{bricks}'
            '<rect x="-130" y="-300" width="260" height="300" rx="20" fill="#1a1a1a" stroke="#111" stroke-width="7"/>'
            '<path d="M-80 0 Q-60 -120 -20 -80 Q0 -170 30 -90 Q70 -130 80 0 Z" fill="#fb8500"/><path d="M-40 0 Q-20 -70 0 -40 Q20 -90 40 0 Z" fill="#ffd60a"/>'
            '<rect x="-260" y="-360" width="520" height="50" rx="10" fill="#6b4226" stroke="#111" stroke-width="7"/>'
            + "".join(sock(-170 + k * 120, -290, .35, 0, ("#e63946", "#2dc653", "#3a86ff", "#ffd166")[k]) for k in range(4)) + '</g>')
def wohnzimmer(win_snow=True):
    return (room_bg("#ffe8d6", "#a26b45", win=True) + '<rect x="700" y="330" width="280" height="300" fill="#334e68" stroke="#111" stroke-width="8"/><path d="M840 330 V630 M700 480 H980" stroke="#111" stroke-width="8"/>'
            + "".join(f'<rect x="{720 + (k * 53) % 240}" y="{350 + (k * 37) % 260}" width="10" height="10" fill="#fff"/>' for k in range(14)) +
            '<path d="M0 120 Q135 170 270 120 Q405 170 540 120 Q675 170 810 120 Q945 170 1080 120" stroke="#2d6a4f" stroke-width="22" fill="none"/>'
            + "".join(f'<rect x="{k * 90 + 30}" y="{138 + (k % 2) * 14}" width="20" height="26" rx="8" fill="{("#ffd166", "#e63946", "#4cc9f0")[k % 3]}" stroke="#111" stroke-width="2"/>' for k in range(12)))

S = {}; FX = []
# --- SPLIT: links ich (7 Lügen), rechts Oma (0)
def split(sfx, ni):
    L = winter_bg() + fig(ich(f"i{sfx}", "fake" if ni == 7 else "panic", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{sock(0, 60, .45)}</g>'), 270, 1560, 1.1) + fig(lies(f"li{sfx}", ni), 270, 1560, 1.1)
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + winter_bg().replace('fill="#6d9dc5"', 'fill="#f4a261"') +
          fig(oma(f"o{sfx}", "laugh" if ni == 7 else "smug", arm=("down", "front"), extra=f'<g transform="translate(196 -300)">{gift(0, 60, 110, 100, "#2dc653")}</g>'), 800, 1560, 1.1) + fig(lies(f"lo{sfx}", 0, col=GREEN), 800, 1560, 1.1))
    names = txt(270, 1880, "ICH", 90, "#fff") + txt(800, 1880, "OMA", 90, "#fff")
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>{names}')
S["SPLIT"] = split("a", 7)
S["LOOP"] = split("z", 8)
# s1: Geschenk toll nennen -> nochmal
S["TOLL"] = (winter_bg() + fig(tiny("t1", 1, "happy", arm=("front", "front")), 420, 1600, 1.3) + gift(670, 1200, 200, 170, "#3a86ff", uid="g1a") +
             gift(560, 1000, 170, 150, "#3a86ff", uid="g1b", vis=False) + bub("bb1", ["TOLL!"], 330, 470, 360, tail=(.3, 1), size=90) +
             '<g id="x1" opacity="0">' + txt(860, 700, "2×", 150, "#ffd166") + '</g>')
rain = "".join(drop(f"r1{k}", gift(110 + (k % 5) * 215, 1450 - (k // 5) * 190, 170, 150, ("#e63946", "#2dc653", "#ffd166", "#3a86ff", "#9d4edd")[k % 5], rot=(-8, 6, -4, 9, -6)[k % 5])) for k in range(10))
S["REGEN"] = (winter_bg() + fig(tiny("t1r", 3, "happy", arm=("up", "up")), 540, 1640, 1.0) + rain + '<g id="x1r" opacity="0">' + txt(540, 470, "10×", 190, "#ffd166") + '</g>')
# s3: Geheimnis Socken
S["SOCKE"] = (room_bg("#cdb4db", "#9a8c98", win=False) + fig(ich("i3", "smug", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{sock(0, 60, .75)}</g>'), 470, 1550, 1.35) +
              bub("bb3", ["SCHRECKLICH!"], 560, 380, 640, tail=(-.4, 1), size=80))
# s4: Tim
mutzen = "".join(drop(f"m4{k}", beanie(130 + (k % 5) * 205, 1640 - (k // 5) * 140, 1.0, (-12, 8, -5, 14, -9)[k % 5], ("#3a86ff", "#e63946", "#2dc653", "#ffbe0b", "#9d4edd")[k % 5])) for k in range(10))
S["TIM"] = (winter_bg() + fig(tim("tm4", "happy", arm=("down", "front"), extra=f'<g transform="translate(196 -300)">{beanie(0, 40, .6)}</g>'), 540, 1600, 1.3) +
            fig(lies("lt4", 9), 540, 1600, 1.3) + bub("bb4", ["KRASSE", "MÜTZE!"], 290, 560, 420, tail=(.5, 1), size=70) + mutzen)
# s5: Herr Krause + Apfel
S["KLASSE"] = (room_bg("#e9f5db", "#b08968", win=False) + '<rect x="90" y="220" width="900" height="360" rx="16" fill="#2d6a4f" stroke="#6b4226" stroke-width="18"/>' +
               txt(540, 430, "2 + 2 = 🍎", 100, "#fff") + fig(krause("k5", "neutral", arm=("down", "front")), 330, 1500, 1.15) +
               fig(tiny("t5", 4, "happy", arm=("down", "front")), 820, 1560, .9) + '<g id="sa5">' + apple(820 + 196 * .9, 1560 - 330 * .9, .8) + '</g>' +
               '<rect x="120" y="1380" width="840" height="60" rx="10" fill="#bc6c25" stroke="#111" stroke-width="7"/>' +
               "".join(drop(f"ap5{k}", apple(200 + k * 120, 1385, .9, (-8, 6, -4, 10)[k])) for k in range(4)) +
               bub("bb5", ["WOW!"], 300, 520, 340, tail=(0, 1), size=96) + '<g transform="translate(470 0)">' + badge("bw5", "🤢 BAUCHWEH", col="#80b918", fg="#111", y=760, size=60, chars=10) + '</g>')
# s6: Bürgermeister
ties = "".join(drop(f"ti6{k}", f'<g transform="translate({540 + (k % 5 - 2) * 34} {1500 - 300 * 1.25 + 150 + (k // 5) * 60})">{tie_item(0, 0, .85, (k % 5 - 2) * 6, ("#2d6a4f", "#e63946", "#ffd166", "#3a86ff", "#9d4edd")[k % 5])}</g>') for k in range(10))
S["RATHAUS"] = (winter_bg() + '<rect x="250" y="270" width="580" height="170" fill="#e9ecef" stroke="#111" stroke-width="6"/>' + txt(540, 385, "RATHAUS", 80) +
                fig(bgm_("bm6", "happy", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{tie_item(0, 60, .7, 10, "#e63946")}</g>'), 540, 1500, 1.25) + ties +
                fig(lies("lb6", 9), 540, 1500, 1.25))
# s7: Chaos
crowd = "".join(fig(tiny(f"c7{k}", k, ("shock", "happy", "panic", "happy", "shock")[k], arm=("up", "up")), 110 + k * 215, 1920, .66) +
                fig(badge(f"lc7{k}", str((14, 23, 57, 31, 99)[k]), col=RED, fg="#fff", y=-640, size=90, chars=2, vis=True), 110 + k * 215, 1920, .66) for k in range(5))
flyers = "".join(drop(f"f7{k}", (beanie, apple, tie_item)[k % 3](80 + (k * 173) % 940, 300 + (k * 211) % 700, .7, (k * 37) % 40 - 20)) for k in range(15))
S["CHAOS"] = winter_bg() + crowd + flyers + '<g id="x7" opacity="0">' + badge("ch7", "CHAOS!", col="#ffd166", y=1000, size=110, chars=6, vis=True) + '</g>'
# s8: Bescherung
S["BESCH"] = (wohnzimmer() + tree(200, 1260, 1.0) + kamin(800, 1240, .8, "km8") +
              fig(oma("o8", "laugh", arm=("front", "front")), 380, 1640, 1.2) + '<g id="gp8">' + gift(380 + 0, 1640 - 300 * 1.2 + 40, 300, 260, "#e63946", "#ffd166") + '</g>' +
              fig(ich("i8", "happy", arm=("down", "down")), 820, 1700, 1.0) + fig(lies("li8", 7), 820, 1700, 1.0))
# s9: Auspacken
S["AUSP"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<path d="M540 900 L{540 + 1400 * __import__("math").cos(k * .5236):.0f} {900 + 1400 * __import__("math").sin(k * .5236):.0f} L{540 + 1400 * __import__("math").cos(k * .5236 + .26):.0f} {900 + 1400 * __import__("math").sin(k * .5236 + .26):.0f} Z" fill="#fff" opacity=".07"/>' for k in range(12)) +
             gift(540, 1500, 520, 300, "#e63946", "#ffd166") + sock(460, 1100, 2.2, -8))
S["TOLL9"] = (wohnzimmer() + tree(130, 1260, .8) + fig(ich("i9", "fake", arm=("up", "front"), extra=f'<g transform="translate(196 -330)">{sock(0, 60, .6)}</g>'), 330, 1560, 1.15) +
              fig(lies("li9", 7), 330, 1560, 1.15) + fig(oma("o9", "laugh", arm=("up", "up")), 820, 1560, 1.15) + bub("bb9", ["DIE SIND", "TOLL!"], 560, 560, 520, tail=(-.6, 1), size=74))
# s10: Kamin
pk = [(-150, 0, 150, "#e63946"), (0, 0, 150, "#2dc653"), (150, 0, 150, "#3a86ff"), (-80, -150, 140, "#ffd166"), (80, -150, 140, "#9d4edd"), (0, -290, 130, "#e63946"), (220, -150, 130, "#2dc653")]
pak = "".join(drop(f"p10{k}", gift(540 + dx, 1560 + dy, wd, wd * .85, col)) for k, (dx, dy, wd, col) in enumerate(pk))
S["KAMIN"] = (wohnzimmer() + tree(130, 1300, .8) + kamin(540, 1560, 1.5, "km10") + pak +
              drop("p10s", gift(860, 1600, 70, 60, "#ffd60a", "#e63946")) + '<g id="q10" opacity="0">' + txt(860, 1480, "8", 90, "#ffd166") + '</g>' +
              '<g id="x10" opacity="0">' + txt(540, 470, "RUMMS!", 150, "#ffd166") + '</g>')
# s11: Sockenberg
socks11 = "".join(drop(f"s11{k}", sock((60 + (k * 41) % 250) if k % 2 else (760 + (k * 37) % 260), 800 + (k * 97) % 700, .7, (k * 53) % 70 - 35, ("#9a9a9a", "#adb5bd", "#8d99ae")[k % 3])) for k in range(16))
S["BERG"] = (wohnzimmer() + "".join(gift(130 + k * 137, 1840, 130, 110, ("#e63946", "#2dc653", "#3a86ff", "#ffd166", "#9d4edd", "#e63946", "#2dc653")[k]) for k in range(7)) +
             "".join(sock(130 + k * 137, 1700, .55, (k % 3 - 1) * 20) for k in range(7)) +
             fig(ich("i11", "panic", arm=("up", "up")), 540, 1500, 1.15) + fig(lies("li11", 7), 540, 1500, 1.15) + socks11)
# s12: Ben lacht / Krause flüstert
S["BEN"] = wohnzimmer() + fig(ben("b12", "laugh", arm=("up", "up")), 540, 1650, 1.4) + '<g id="ha12" opacity="0">' + txt(230, 600, "HA", 110, "#ffd166") + txt(850, 520, "HAHA", 110, "#ffd166") + '</g>'
S["KRAUSE"] = (wohnzimmer() + fig(krause("k12", "smug", arm=("down", "front")), 420, 1650, 1.35) + bub("bb12", ["WIE VIELE", "WIRKLICH?"], 640, 420, 560, tail=(-.5, 1), size=70))
# s13: Oma blass + Paket 8
S["OMA13"] = (wohnzimmer() + tree(150, 1300, .8) + fig(oma("o13", "happy", arm=("down", "down")), 540, 1650, 1.4) + bub("bb13", ["ICH LÜGE", "NIE!"], 540, 380, 520, tail=(0, 1), size=78))
S["P8"] = ('<rect width="1080" height="1920" fill="#14213d"/><g id="glow8"><rect x="290" y="650" width="500" height="500" rx="250" fill="#ffd166" opacity=".55"/></g>' +
           gift(540, 1200, 300, 260, "#ffd60a", "#e63946") + txt(540, 1060, "8", 120, "#fff") + '<g id="qq8" opacity="0">' + txt(540, 600, "?", 220, "#ffd166") + '</g>')

# Schnee-Ebene (nur draußen sichtbar)
FL = [((k * 97) % 1080, (k * 53) % 1920, 8 + (k % 3) * 5, 5 + (k % 4) * 1.5) for k in range(45)]
snow_html = (f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="left:0;top:0;width:1080px;height:1920px;pointer-events:none"><svg viewBox="0 0 1080 1920" width="1080" height="1920"><g id="snow" opacity="0">'
             + "".join(f'<rect id="fl{k}" x="{x}" y="0" width="{s}" height="{s}" rx="2" fill="#fff" opacity=".85"/>' for k, (x, y, s, d) in enumerate(FL)) + '</g></svg></div>')
for k, (x, y, s, d) in enumerate(FL):
    J.append(f'tl.fromTo("#fl{k}", {{ y: {y} }}, {{ y: {y + 1960 * END / d:.0f}, duration: {F(END)}, ease: "none", immediateRender: true, modifiers: {{ y: v => (parseFloat(v) % 1960 - 40) + "px" }} }}, 0);')

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ab 0,0 s, Punch-Zoom
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#loa-in", { scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }, .3);')
c1 = round(min(2.2, w("s1", "Geschenk") - .1), 2)
cut(c1, 480, 1150, 1.0); cam(c1 + .05, 480, 1100, 1.15, 1.0, "none"); FX += [("whoosh", c1, .3, .4)]
ttoll = w("s1", "toll") - .1; pop("#bb1", ttoll, .25, "50% 50%"); FX += [("pop", ttoll, .5, .3)]
tno = w("s1", "nochmal.") - .15; pop("#g1b", tno, .3); pop("#x1", tno, .25, "50% 50%"); cut(tno, 620, 1000, 1.3); FX += [("boing", w("s1", "nochmal.") + .35, .3, .3)]
tab = w("s1", "Ab") - .1; cut(tab, 540, 1000, 1.0); FX += [("whoosh", tab, .3, .4)]
for k in range(10):
    fly(f"#r1{k}", tab + .2 + k * .12, {"y": -1700, "opacity": 1}, {"y": 0, "opacity": 1}, .45, "bounce.out")
tzm = w("s1", "zehnmal.") - .1; pop("#x1r", tzm, .3, "50% 50%"); shake(tzm + .2, 6, 12); FX += [("hit", tzm + .2, .5, .5)]
# s2 Split: ich 7 / Oma 0
t2 = t["s2"]; cut(t2, 270, 1000, 1.4); FX += [("swoosh", t2, .4, .4)]
J.append(f'tl.to("#lia-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(t2 + .2)});')
tom = w("s2", "Oma:") - .15; cut(tom, 800, 1000, 1.4); FX += [("swoosh", tom, .4, .4), ("chime", tom + .4, .4, .6)]
# s3 Geheimnis
t3 = t["s3"]; cut(t3, 520, 1100, 1.0); cam(t3 + .05, 520, 1050, 1.2, 1.5, "none"); 
tsch = w("s3", "schrecklich.") - .2; pop("#bb3", tsch, .25, "50% 50%"); cut(tsch, 500, 800, 1.15); FX += [("splat", tsch, .4, .4)]
expr("i3", "smug", "sad", tsch)
tlt = w("s3", "trotzdem.") - .5; cut(tlt, 470, 1010, 1.8); expr("i3", "sad", "fake", tlt); FX += [("boing", tlt, .35, .3)]
# s4 Tim
t4 = t["s4"]; cut(t4, 540, 1050, 1.2); FX += [("whoosh", t4, .3, .4)]
tz4 = w("s4", "zehnte") - .1; settext("lt4-t", tz4, "10 LÜGEN", "9 LÜGEN"); pop("#lt4-in", tz4, .25, "50% 50%"); FX += [("tick", tz4, .4, .4)]
tkm = w("s4", "Krasse") - .1; pop("#bb4", tkm, .25, "50% 50%"); cut(tkm, 450, 900, 1.25); expr("tm4", "happy", "grin", tkm)
tzk = w("s4", "Zack,") - .1; cut(tzk, 540, 1100, 1.0); FX += [("whoosh", tzk, .4, .5)]
for k in range(10):
    fly(f"#m4{k}", tzk + .1 + k * .1, {"y": -1900, "opacity": 1}, {"y": 0, "opacity": 1}, .5, "bounce.out")
expr("tm4", "grin", "shock", tzk + .3); hide("#bb4", tzk, .1); shake(tzk + .9, 6, 12); FX += [("splat", tzk + .7, .4, .4), ("hit", tzk + 1.0, .4, .5)]
# s5 Krause
t5 = t["s5"]; cut(t5, 560, 1150, 1.0); cam(t5 + .05, 600, 1150, 1.15, 1.6, "none")
tw5 = w("s5", "Wow!") - .1; pop("#bb5", tw5, .25, "50% 50%"); expr("k5", "neutral", "happy", tw5); cut(tw5, 360, 900, 1.3); FX += [("pop", tw5, .5, .3)]
tj5 = w("s5", "Jetzt") - .1; hide("#bb5", tj5, .1); hide("#sa5", tj5, .1); cut(tj5, 540, 1150, 1.05); FX += [("boing", tj5 + .1, .4, .3)]
for k in range(4):
    fly(f"#ap5{k}", tj5 + .1 + k * .15, {"y": -1500, "opacity": 1}, {"y": 0, "opacity": 1}, .4, "bounce.out")
tbw = w("s5", "Bauchweh.") - .2; expr("k5", "happy", "sick", tbw); pop("#bw5", tbw, .25, "50% 50%"); cut(tbw, 400, 950, 1.4); FX += [("splat", tbw, .4, .4)]
# s6 Bürgermeister
t6 = t["s6"]; cut(t6, 540, 950, 1.0); cam(t6 + .05, 540, 900, 1.15, 1.5, "none"); FX += [("chime", t6 + .3, .3, .6)]
tz6 = w("s6", "Zehn") - .1; settext("lb6-t", tz6, "10 LÜGEN", "9 LÜGEN"); pop("#lb6-in", tz6, .25, "50% 50%"); cut(tz6, 540, 700, 1.4); FX += [("tick", tz6, .4, .4)]
tj6 = w("s6", "Jetzt") - .1; cut(tj6, 540, 1080, 1.35); FX += [("riser", tj6, .3, .8)]
for k in range(10):
    pop(f"#ti6{k}", tj6 + .15 + k * .08, .2, "50% 0%")
expr("bm6", "happy", "shock", tj6 + .9); FX += [("boing", tj6 + 1.0, .4, .3)]
# s7 Chaos
t7 = t["s7"]; cut(t7, 540, 1300, 1.1); cam(t7 + .05, 540, 1100, 1.0, 1.2, "power1.inOut"); FX += [("whoosh", t7, .3, .4)]
for k in range(15):
    J.append(f'tl.fromTo("#f7{k}", {{ y: -1500, rotation: 0, opacity: 1, transformOrigin: "50% 50%" }}, {{ y: 900, rotation: {(k % 2 * 2 - 1) * 200}, opacity: 1, duration: 1.8, ease: "none", repeat: 2, immediateRender: false }}, {F(t7 + .2 + (k % 5) * .3)});')
tub = w("s7", "Überall") - .1; cut(tub, 300, 1000, 1.3); cam(tub + .05, 800, 1000, 1.3, 1.6, "none")
tch = w("s7", "Chaos") - .2; cut(tch, 540, 1050, 1.0); pop("#x7", tch, .3, "50% 50%"); shake(tch + .1, 10, 16); FX += [("hit", tch, .6, .6)]
# s8 Bescherung
t8 = t["s8"]; cut(t8, 540, 1100, 1.0); cam(t8 + .05, 480, 1100, 1.15, 1.6, "none"); FX += [("chime", t8 + .1, .45, .8)]
tom8 = w("s8", "Oma") - .1; cut(tom8, 380, 900, 1.4)
tpk8 = w("s8", "Paket.") - .4; J.append(f'tl.to("#gp8", {{ x: 300, y: -60, duration: .5, ease: "power2.inOut" }}, {F(tpk8)});'); cut(tpk8, 640, 1100, 1.15); FX += [("swoosh", tpk8, .4, .4)]
# s9 Auspacken
t9 = t["s9"]; cut(t9, 540, 1100, 1.0); FX += [("splat", t9 + .2, .4, .4)]
tgr = w("s9", "Grau.") - .1; cut(tgr, 440, 900, 1.4); FX += [("klong", tgr, .35, .4)]
tre = w("s9", "Rentier.") - .2; cut(tre, 460, 870, 2.0); FX += [("boing", tre, .4, .3)]
tsa = w("s9", "sage:") - .3; cut(tsa, 560, 1000, 1.0); cam(tsa + .05, 560, 950, 1.1, 1.2, "none")
tw9 = w("s9", "Wow,") - .1; pop("#bb9", tw9, .25, "50% 50%"); FX += [("pop", tw9, .5, .3)]
ttl9 = w("s9", "toll!") + .15
settext("li9-t", ttl9, "8 LÜGEN", "7 LÜGEN"); pop("#li9-in", ttl9, .3, "50% 50%"); cut(ttl9, 330, 800, 1.6); FX += [("hit", ttl9, .6, .6)]
J.append(f'tl.to("#li9-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .15, yoyo: true, repeat: 5 }}, {F(ttl9 + .35)});')
# s10 Kamin
t10 = t["s10"]; cut(t10, 540, 1000, 1.0); shake(t10 + .05, 14, 18); pop("#x10", t10 + .05, .25, "50% 50%"); FX += [("hit", t10, .7, .8), ("klong", t10 + .3, .5, .5)]
J.append(f'tl.to("#km10", {{ x: "+=8", duration: .05, yoyo: true, repeat: 11 }}, {F(t10)}); tl.set("#km10", {{ x: 0 }}, {F(t10 + .65)});')
ts10 = w("s10", "Sieben") - .1; hide("#x10", ts10, .1); cut(ts10, 540, 1250, 1.15)
for k in range(7):
    fly(f"#p10{k}", ts10 + .1 + k * .28, {"y": -600, "opacity": 1, "scale": .4, "transformOrigin": "50% 100%"}, {"y": 0, "opacity": 1, "scale": 1}, .35, "bounce.out")
    FX.append(("pop", ts10 + .3 + k * .28, .35, .3))
tac = w("s10", "achtes,") - .2; cut(tac, 760, 1450, 1.6)
fly("#p10s", tac + .05, {"y": -700, "x": -320, "opacity": 1}, {"y": 0, "x": 0, "opacity": 1}, .6, "bounce.out"); pop("#q10", tac + .7, .25, "50% 50%")
tkl = w("s10", "klein.") - .1; cam(tkl, 860, 1520, 2.4, .8, "power2.out"); FX += [("chime", tkl, .35, .6)]
# s11 Sockenberg
t11 = t["s11"]; cut(t11, 540, 1300, 1.05); FX += [("splat", t11 + .1, .4, .4)]
for k in range(16):
    fly(f"#s11{k}", t11 + .1 + k * .06, {"y": 400, "opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"y": 0, "opacity": 1, "scale": 1}, .35, "back.out(2)")
tme = w("s11", "Meine") - .1; cut(tme, 540, 950, 1.35); FX += [("tick", tme, .4, .6)]
tau = w("s11", "auf") - .2; cut(tau, 540, 1150, 1.0); shake(tau + .1, 8, 14); FX += [("hit", tau + .1, .5, .5)]
# s12 Ben / Krause
t12 = t["s12"]; cut(t12, 540, 1100, 1.0); cam(t12 + .05, 540, 1000, 1.2, 1.4, "none"); pop("#ha12", t12 + .2, .25, "50% 50%"); FX += [("boing", t12 + .2, .4, .3)]
J.append(f'tl.to("#b12", {{ rotation: 6, transformOrigin: "50% 100%", duration: .12, yoyo: true, repeat: 11 }}, {F(t12)});')
thk = w("s12", "Herr") - .1; cut(thk, 520, 1000, 1.05); pop("#bb12", w("s12", "Wie") - .1, .25, "50% 50%"); FX += [("whoosh", thk, .3, .4)]
cam(w("s12", "wirklich?") - .3, 420, 1050, 1.35, .8, "power2.out")
# s13 Oma blass + Paket 8 (Trommelwirbel)
t13 = t["s13"]; cut(t13, 540, 1050, 1.15); expr("o13", "happy", "pale", w("s13", "blass.") - .2); FX += [("klong", t13 + .2, .4, .5)]
tsw = w("s13", "schwört:") - .1; cut(tsw, 540, 800, 1.3); pop("#bb13", w("s13", "Ich") - .1, .25, "50% 50%")
twa = w("s13", "Was") - .1; cut(twa, 540, 1000, 1.0); cam(twa + .05, 540, 1050, 1.5, en("s13") - twa - .1, "power1.in")
pop("#qq8", w("s13", "acht?") - .1, .3, "50% 50%"); FX += [("wirbel", twa, .5, min(3.0, en("s13") - twa))]
J.append(f'tl.to("#glow8", {{ opacity: .35, duration: .2, yoyo: true, repeat: 15 }}, {F(twa)});')
# s14 Loop: Split ICH 8 | OMA 0 – Omas 0 zuckt
t14 = t["s14"]; cut(t14, 540, 960, 1.12); cam(t14 + .3, 540, 960, 1.0, 1.0, "power2.inOut"); FX += [("whoosh", t14 - .2, .25, .3)]
J.append(f'tl.fromTo("#loz-in", {{ rotation: -7, transformOrigin: "50% 50%" }}, {{ rotation: 7, duration: .09, yoyo: true, repeat: 7, ease: "none", immediateRender: false }}, {F(t14 + 1.0)}); tl.set("#loz-in", {{ rotation: 0 }}, {F(t14 + 1.75)});')
J.append(f'tl.fromTo("#loz-in", {{ rotation: -7, transformOrigin: "50% 50%" }}, {{ rotation: 7, duration: .09, yoyo: true, repeat: 7, ease: "none", immediateRender: false }}, {F(t14 + 3.2)}); tl.set("#loz-in", {{ rotation: 0 }}, {F(t14 + 3.95)});')
J.append(f'tl.to("#liz-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t14 + .2)});')
FX += [("glitch", en("s14") - 1.6, .25, .4)]  # nicht über "Teil zwei" legen
tk14 = w("s14", "Kommentare,") - .1; cut(tk14, 800, 1000, 1.3); cut(w("s14", "Fortsetzung!") - .1, 540, 960, 1.0)

sets = [("SPLIT", 0, c1), ("TOLL", c1, tab), ("REGEN", tab, t2), ("SPLIT", t2, t3), ("SOCKE", t3, t4), ("TIM", t4, t5), ("KLASSE", t5, t6), ("RATHAUS", t6, t7),
        ("CHAOS", t7, t8), ("BESCH", t8, t9), ("AUSP", t9, tsa), ("TOLL9", tsa, t10), ("KAMIN", t10, t11), ("BERG", t11, t12), ("BEN", t12, thk), ("KRAUSE", thk, t13),
        ("OMA13", t13, twa), ("P8", twa, t14), ("LOOP", t14, END)]
OUT = {"SPLIT", "TOLL", "REGEN", "TIM", "RATHAUS", "CHAOS", "LOOP"}
for k, a, b in sets:
    if k in OUT: show("#snow", a, b)
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"🎁 AB {R}10 LÜGEN{X} = {R}10×{X}"), (tab, f"AB 10 LÜGEN: {R}10×{X}"), (t2, f"ICH {R}7 LÜGEN{X} | OMA {G_}0{X}"), (t3, "🤫 MEIN GEHEIMNIS"),
        (t4, f"TIM: {R}10. LÜGE{X}"), (t5, "🍎 = 4 ÄPFEL"), (t6, f"BÜRGERMEISTER: {R}10{X}"), (t7, "DIE GANZE STADT LÜGT"), (t8, "🎄 BESCHERUNG"),
        (t9, "🧦 SOCKEN …"), (ttl9, f"LÜGE NR. {R}8{X}"), (t10, "🧱 DER KAMIN"), (t11, "7 LÜGEN · 7 JAHRE"), (t12, "😂"), (t13, f"OMA: {G_}0 LÜGEN{X}?"),
        (twa, "📦 PAKET 8 = ?"), (t14, "FOLG + SCHREIB „TEIL 2“ 💬")]
HOT = {"LÜGEN", "LÜGE", "TOLL", "TOLL!", "NOCHMAL", "OMA", "OMA:", "SOCKEN", "MÜTZE", "MÜTZEN", "ÄPFEL", "KRAWATTEN", "CHAOS", "PAKET", "PAKETE", "KAMIN", "WOW", "GEHEIMNIS", "SIEBEN", "ACHTES", "NIE", "TEIL", "FOLG", "BESCHERUNG", "ZACK"}
try:
    from clampcam import clamp_cam; clamp_cam(J)
except Exception as e:
    print("clampcam übersprungen:", e)
finish(S, sets, OBEN, FX, HOT, tag, extra_ui=snow_html, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1250, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
_h = _h.replace(snow_html, "", 1).replace('<div id="ob0"', snow_html + '<div id="ob0"', 1)  # Schnee hinter die Einblendungen
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
