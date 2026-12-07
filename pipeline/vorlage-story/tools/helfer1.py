"""Gemeinsame Teil-1-Helfer (aus ladekabel1.py, 7.12.2026): Mimik, Haare, Figuren-Kürzel, Zähler-Schild (zahl), Schilder (sign), Schulhof.
Benutzt von winter1.py / plaetzchen1.py: from helfer1 import *"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

# ---------- Mimik / Haare ----------
FACES["smug"] = ('<path d="M-46 -6 H-14" stroke="#111" stroke-width="8" stroke-linecap="round"/>' + E(30, -5) +
                 '<path d="M-24 34 Q4 48 30 28" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
FACES["squint"] = ('<path d="M-48 -2 H-14 M14 -2 H48" stroke="#111" stroke-width="9" stroke-linecap="round"/><path d="M-50 -26 L-12 -14 M50 -26 L12 -14" stroke="#111" stroke-width="7" stroke-linecap="round"/>'
                   '<path d="M-14 40 Q0 32 14 40" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/>')
FACES["shy"] = (E(-30, -2) + E(30, -2) + '<path d="M-20 34 Q0 44 20 34" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/>'
                '<rect x="-78" y="10" width="40" height="24" rx="10" fill="#ff5d8f" opacity=".8"/><rect x="38" y="10" width="40" height="24" rx="10" fill="#ff5d8f" opacity=".8"/>')
FACES["back"] = ''  # Hinterkopf: Haare decken den ganzen Kopf (siehe mara_back)
HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
HAIR["hut"] = lambda c: '<path d="M-100 -30 V-90 L-80 -70 H80 L100 -90 V-30 Z" fill="#ccc"/><rect x="-140" y="-120" width="280" height="30" rx="10" fill="#111"/><rect x="-80" y="-250" width="160" height="140" rx="10" fill="#111"/><rect x="-80" y="-150" width="160" height="26" fill="#e63946"/>'
HAIR["mara"] = lambda c: (f'<path d="M-100 -10 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-10 L76 -66 L-20 -76 L-76 -50 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
                          f'<rect x="-116" y="-70" width="34" height="200" rx="10" fill="{c}" stroke="#111" stroke-width="4"/><rect x="82" y="-70" width="34" height="200" rx="10" fill="{c}" stroke="#111" stroke-width="4"/>'
                          '<rect x="54" y="-128" width="46" height="30" rx="10" fill="#ffd166" stroke="#111" stroke-width="4"/>')
HAIR["maraback"] = lambda c: (f'<rect x="-104" y="-116" width="208" height="250" rx="28" fill="{c}" stroke="#111" stroke-width="5"/>'
                              '<path d="M-60 -80 V110 M-20 -90 V120 M20 -90 V120 M60 -80 V110" stroke="#111" stroke-width="3" opacity=".25"/>'
                              '<rect x="54" y="-128" width="46" height="30" rx="10" fill="#ffd166" stroke="#111" stroke-width="4"/>')
KR_ACC = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
CURLERS = "".join(f'<rect x="{x - 22}" y="-132" width="44" height="34" rx="12" fill="{c}" stroke="#111" stroke-width="4"/>' for x, c in ((-60, "#ff8fab"), (0, "#4cc9f0"), (60, "#ffd166")))
TIE = '<path d="M0 -296 L-18 -270 L0 -150 L18 -270 Z" fill="#2d6a4f" stroke="#111" stroke-width="4"/>'
SASH = '<path d="M-90 -290 L90 -80" stroke="#e63946" stroke-width="34"/><rect x="-24" y="-240" width="48" height="48" rx="24" fill="#ffd166" stroke="#111" stroke-width="4"/>'
PHONE_R = '<g transform="translate(196 -330)"><rect x="-30" y="-56" width="60" height="104" rx="12" fill="#222" stroke="#111" stroke-width="4"/><rect x="-22" y="-46" width="44" height="80" rx="6" fill="#8ecae6"/></g>'
HOODIE = "#4361ee"
EXI = ("happy", "smug", "shock", "panic", "determined", "neutral", "grin", "sad", "squint", "hope")
def ich_(uid, start="happy", arm=("down", "down"), extra="", exprs=EXI, head_acc=""):
    return person(uid, "ich", "#6b3e26", HOODIE, exprs=exprs, start=start, arm=arm, extra=extra, head_acc=head_acc)
def oma_(uid, start="happy", arm=("down", "front"), extra="", exprs=("happy", "laugh", "grin", "determined", "shock")):
    return person(uid, "oma", "#e0e0e0", "#9d4edd", exprs=exprs, start=start, arm=arm, head_acc=OMA_ACC + CURLERS, extra=extra)
def ben(uid, start="smug", arm=("hip", "hip"), extra="", exprs=("smug", "grin", "shock", "happy", "laugh")):
    return person(uid, "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=exprs, start=start, arm=arm, extra=extra)
def krause_(uid, start="smug", arm=("down", "front"), extra="", exprs=("smug", "happy", "shock")):
    return person(uid, "glatze", "#555", "#adb5bd", exprs=exprs, start=start, arm=arm, head_acc=KR_ACC, extra=TIE + extra)
def bgm_(uid, start="smug", arm=("up", "front"), extra="", exprs=("smug", "happy")):
    return person(uid, "hut", "#ccc", "#264653", exprs=exprs, start=start, arm=arm, extra=SASH + extra)
def mara(uid, start="neutral", arm=("down", "down"), exprs=("neutral", "shy", "smug")):
    return person(uid, "mara", "#7b2cbf", "#ffd166", skin="#f2c9a5", exprs=exprs, start=start, arm=arm)
def mara_back(uid):
    return person(uid, "maraback", "#7b2cbf", "#ffd166", exprs=("back",), start="back", arm=("down", "down"))
def tiny(uid, k, ex="happy", arm=("down", "down")):
    hair = ("mann", "lena", "oma", "ich", "mia", "mann")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#e76f51", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)
def txt(x, y, s, size=60, col="#111", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
def sign(uid, x, y, wd, h, lines, col="#fff", fg="#111", size=70, vis=True, rot=0):
    t = "".join(txt(0, -h / 2 + 30 + (k + .85) * size * 1.15 - 10, l, size, fg) for k, l in enumerate(lines))
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) rotate({rot})"><g id="{uid}-in"><rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="26" fill="#000" opacity=".25"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="26" fill="{col}" stroke="#111" stroke-width="8"/>{t}</g></g>')
# ---------- Leucht-Zahl über dem Kopf (0–3 weiß, ab 4 rot, ab 10 blinkt) ----------
BLINK = []
def zahl(uid, x, y, n, s=1.0, label="", vis=True, name=None):
    ns = str(n); big = isinstance(n, int) and n >= 4
    col, fg = ("#e63946", "#fff") if big else ("#f8f9fa", "#111")
    wd = 150 + 70 * len(ns) + (40 if label else 0); h = 150 + (50 if label else 0)
    lab = txt(0, -h / 2 + 52, label, min(40, int((wd - 30) / (len(label) * .74))), fg) if label else ""
    ny = h / 2 - 34
    nm = ""
    if name is not None:  # Namensleiste unter der Zahl (Finale)
        nm = (f'<g id="{uid}-nm"><rect x="-200" y="{h / 2 + 24}" width="400" height="110" rx="20" fill="#111" stroke="#fff" stroke-width="6"/>' +
              "".join(f'<rect x="{-170 + k * 90}" y="{h / 2 + 46}" width="70" height="66" rx="12" fill="#555"/>' for k in range(4)) +
              f'<g id="{uid}-B" opacity="0">{txt(-135, h / 2 + 108, "B", 74, "#ffd166")}</g></g>')
    if isinstance(n, int) and n >= 10: BLINK.append(f"#{uid}-in")
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{col}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{col}" stroke="#111" stroke-width="8"/>{lab}'
            f'<text id="{uid}-t" x="0" y="{ny:.0f}" text-anchor="middle" style="font:900 130px {FONT};fill:{fg};stroke:#111;stroke-width:{6 if big else 0}px;paint-order:stroke">{ns}</text></g>{nm}</g></g>')
ZY = lambda fy, s: fy - 680 * s  # Zahl-Mitte über einer Figur (Füße fy, Maßstab s)
def heart(x, y, s=1.0, col="#ff006e", uid=None):
    i = f' id="{uid}"' if uid else ""
    return f'<g{i} transform="translate({x} {y}) scale({s})"><path d="M0 40 L-60 -20 Q-90 -60 -50 -80 Q-15 -90 0 -55 Q15 -90 50 -80 Q90 -60 60 -20 Z" fill="{col}" stroke="#111" stroke-width="6"/></g>'
HOOD = lambda uid: (f'<g id="{uid}"><path d="M-128 130 V-100 Q-128 -176 0 -176 Q128 -176 128 -100 V130 H100 V-70 Q100 -112 60 -112 H-60 Q-100 -112 -100 -70 V130 Z" fill="{HOODIE}" stroke="#111" stroke-width="6"/>'
                    '<path d="M-100 -70 Q-100 -112 -60 -112 H60 Q100 -112 100 -70 V-30 H-100 Z" fill="#000" opacity=".35"/></g>')
def yard_bg():  # Schulhof
    return ('<rect width="1080" height="1920" fill="#8ecae6"/><rect x="0" y="420" width="1080" height="700" fill="#e76f51" stroke="#111" stroke-width="6"/>' +
            "".join(f'<rect x="{60 + k * 200}" y="590" width="130" height="150" fill="#bde0fe" stroke="#111" stroke-width="5"/><rect x="{60 + k * 200}" y="820" width="130" height="150" fill="#bde0fe" stroke="#111" stroke-width="5"/>' for k in range(5)) +
            '<rect x="380" y="450" width="320" height="100" rx="12" fill="#fff" stroke="#111" stroke-width="6"/>' + txt(540, 520, "SCHULE", 60) +
            '<rect y="1100" width="1080" height="820" fill="#adb5bd"/>' + "".join(f'<rect x="{k * 120}" y="1100" width="8" height="820" fill="#000" opacity=".06"/>' for k in range(10)))

DOGSVG = ('<g transform="translate(560 1850)"><ellipse cx="0" cy="10" rx="300" ry="30" fill="#000" opacity=".2"/><rect x="-240" y="-240" width="480" height="230" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/>'
       '<rect x="-210" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/><rect x="150" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/>'
       '<rect x="-300" y="-500" width="300" height="290" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/><rect x="-340" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/><rect x="-30" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/>'
       + E(-200, -380, 14) + E(-100, -380, 14) + '<rect x="-180" y="-330" width="60" height="40" rx="16" fill="#111"/><path d="M-170 -270 Q-150 -240 -130 -270" stroke="#111" stroke-width="6" fill="none"/><rect x="-170" y="-262" width="34" height="44" rx="14" fill="#ff5d8f" stroke="#111" stroke-width="4"/>'
       '<path d="M240 -200 Q330 -260 300 -340" stroke="#111" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M240 -200 Q330 -260 300 -340" stroke="#d4a373" stroke-width="28" fill="none" stroke-linecap="round"/>'
       '<rect x="-280" y="-230" width="260" height="30" rx="10" fill="#e63946" stroke="#111" stroke-width="5"/><g transform="translate(-150 -560)"><path d="M-80 0 L-80 -70 L-40 -30 L0 -90 L40 -30 L80 -70 L80 0 Z" fill="#ffd166" stroke="#111" stroke-width="6"/></g></g>')

FACES["grin"] = E(-30, -14) + E(30, -14) + FACES["grin"]
FACES["grinwink"] = FACES["grinwink"]

# ---------- Winter-Straße (Schnee auf Dächern, Flocken) ----------
def snowbg(night=False, tint=None):
    g = street_bg(night=night)
    if tint: g = g.replace("#8ecae6", tint)
    cap = "".join(f'<path d="M{-40 + k * 240 + 18} 628 L{-40 + k * 240 + 110} 548 L{-40 + k * 240 + 202} 628 Z" fill="#fff" stroke="#111" stroke-width="3"/>' for k in range(5))
    flakes = "".join(f'<circle cx="{(k * 197) % 1080}" cy="{(k * 313) % 1900}" r="{5 + k % 4 * 2}" fill="#fff" opacity=".85"/>' for k in range(46))
    return g + cap + '<rect y="1100" width="1080" height="190" fill="#f1f5f9" opacity=".85"/><rect y="1090" width="1080" height="16" fill="#fff"/>' + flakes
