"""STORY „In dieser Stadt …“ – NEUE SERIE „Profil-Stadt“, TEIL 1: Über deinem Kopf leuchtet, wenn du ein Profil öfter als 3 Mal am Tag besuchst.
Aufruf: /usr/bin/python3 tools/profil1.py  (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py; Figuren wie sprach1/akku1;
Musik = fester Hintergrund-Sound assets/bgm.mp3 über tools/story_musik.py)"""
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
    lab = txt(0, -h / 2 + 52, label, 40, fg) if label else ""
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

S = {}; FX = []
# --- SPLIT (s1 Anfang, s2, Loop): links ICH 14 (rot, blinkt), rechts OMA 0
def split(sfx):
    L = street_bg() + fig(ich_(f"i{sfx}", "panic", arm=("down", "front"), extra=PHONE_R), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 14, .85, "ICH")
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffd6a5') +
          fig(oma_(f"o{sfx}", "laugh", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, 0, .85, "OMA"))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- STADT (s1): Passanten mit Zahlen über dem Kopf
NUMS = (1, 0, 7, 2, 12)
S["STADT"] = street_bg() + "".join(fig(tiny(f"t1{k}", k, ("happy", "neutral", "panic", "happy", "shock")[k]), 130 + k * 205, 1880, .58) + zahl(f"z1{k}", 130 + k * 205, ZY(1880, .58), NUMS[k], .5) for k in range(5))
# --- PROFIL (s1): Handy, Besuchszähler 1-2-3-4 -> leuchtet
S["PROFIL"] = ('<rect width="1080" height="1920" fill="#222"/><rect x="190" y="300" width="700" height="1400" rx="80" fill="#111" stroke="#555" stroke-width="12"/><rect x="230" y="400" width="620" height="1200" rx="30" fill="#f1faee"/>' +
               '<rect x="420" y="480" width="240" height="240" rx="40" fill="#adb5bd" stroke="#111" stroke-width="6"/><rect x="490" y="530" width="100" height="100" rx="20" fill="#6c757d"/><rect x="460" y="640" width="160" height="70" rx="30" fill="#6c757d"/>' +
               txt(540, 800, "PROFIL", 64) + '<rect x="280" y="860" width="520" height="16" rx="8" fill="#ddd"/>' + "".join(f'<rect x="{270 + (k % 3) * 185}" y="{920 + (k // 3) * 185}" width="170" height="170" rx="12" fill="{c}"/>' for k, c in enumerate(("#ffd166", "#8ecae6", "#ff8fab", "#90be6d", "#cdb4db", "#f4a261"))) +
               f'<g transform="translate(540 1440)"><rect id="pz-box" x="-230" y="-70" width="460" height="140" rx="30" fill="#111"/><text id="pz" x="0" y="26" text-anchor="middle" style="font:900 72px {FONT};fill:#fff">BESUCH 1</text></g>' +
               '<g id="pglow" opacity="0"><rect x="150" y="260" width="780" height="1480" rx="100" fill="none" stroke="#e63946" stroke-width="30"/></g>')
# --- ZIMMER (s3): nachts im Bett, Handy, Herzchen
S["ZIMMER"] = (room_bg("#3d405b", "#6d597a", win=True).replace("#8ecae6", "#0b132b") + '<rect x="80" y="1250" width="920" height="300" rx="30" fill="#e5e5e5" stroke="#111" stroke-width="8"/><rect x="80" y="1250" width="260" height="140" rx="30" fill="#fff" stroke="#111" stroke-width="6"/>' +
               fig(ich_("i3", "hope", arm=("front", "front"), extra=PHONE_R), 540, 1500, 1.2) + '<rect x="40" y="1420" width="1000" height="500" rx="40" fill="#e9c46a" stroke="#111" stroke-width="8"/>' +
               '<path d="M40 1520 H1040" stroke="#111" stroke-width="4" opacity=".3"/>' + zahl("z3", 540, ZY(1500, 1.2) + 40, 14, .8) +
               '<g id="hz3">' + heart(820, 900, .7) + heart(900, 760, .45) + heart(760, 680, .35) + '</g>')
# --- MARAPH (s3): Handy-Nahaufnahme Maras Profil
S["MARAPH"] = ('<rect width="1080" height="1920" fill="#2b2d42"/><rect x="140" y="160" width="800" height="1640" rx="90" fill="#111" stroke="#555" stroke-width="12"/><rect x="180" y="260" width="720" height="1440" rx="30" fill="#fff0f6"/>' +
               f'<g transform="translate(540 760) scale(1.25)"><rect x="-140" y="-150" width="280" height="300" rx="40" fill="#cdb4db" stroke="#111" stroke-width="6"/>'
               f'<g transform="translate(0 0) scale(.85)"><rect x="-96" y="-96" width="192" height="192" rx="26" fill="#f2c9a5" stroke="#111" stroke-width="5"/>{HAIR["mara"]("#7b2cbf")}{FACES["shy"]}</g></g>' +
               txt(500, 1070, "MARA · 9B", 84) + heart(830, 1040, .6) +
               f'<g transform="translate(540 1480)"><rect x="-260" y="-80" width="520" height="160" rx="34" fill="#e63946" stroke="#111" stroke-width="6"/><text id="mz" x="0" y="30" text-anchor="middle" style="font:900 84px {FONT};fill:#fff">HEUTE: 13</text></g>')
# --- BEN (s4): stolz mit 2
S["BEN"] = (yard_bg() + fig(ben("b4", "smug", arm=("hip", "hip")), 540, 1550, 1.3) + zahl("z4", 540, ZY(1550, 1.3) + 40, 2, 1.0) +
            '<g id="spk4" opacity="0">' + "".join(txt(x, y, "✦", 90, "#ffd166") for x, y in ((250, 900), (830, 820), (880, 1150))) + '</g>')
# --- KRAUSE (s4): vor dem Bildschirm mit dem eigenen Profil, 31
MON = (f'<g transform="translate(660 760) scale(.75)"><rect x="-330" y="-230" width="660" height="440" rx="20" fill="#111" stroke="#555" stroke-width="10"/><rect x="-300" y="-200" width="600" height="380" fill="#e9ecef"/>'
       f'<g transform="translate(-150 -10) scale(.9)"><rect x="-96" y="-96" width="192" height="192" rx="26" fill="#f2c9a5" stroke="#111" stroke-width="5"/>{HAIR["glatze"]("#555")}{FACES["smug"]}{KR_ACC}</g>'
       + txt(120, -60, "MEIN", 56) + txt(120, 10, "PROFIL", 56) + heart(120, 100, .6) + '<rect x="-40" y="210" width="80" height="110" fill="#555"/><rect x="-160" y="310" width="320" height="30" rx="10" fill="#555"/></g>')
S["KRAUSE"] = (room_bg("#e9f5db", "#b08968", win=False) + MON + fig(krause_("k4", "smug", arm=("down", "front")), 250, 1500, 1.0) + zahl("z4k", 250, ZY(1500, 1.0) + 40, 31, .8))
# --- RATHAUS (s5): Bürgermeister 99
S["RATHAUS"] = ('<rect width="1080" height="1920" fill="#8ecae6"/><rect x="60" y="560" width="960" height="700" fill="#f8f9fa" stroke="#111" stroke-width="8"/><path d="M40 570 L540 380 L1040 570 Z" fill="#ced4da" stroke="#111" stroke-width="8"/>' +
                "".join(f'<rect x="{120 + k * 230}" y="640" width="70" height="560" fill="#e9ecef" stroke="#111" stroke-width="5"/>' for k in range(4)) + txt(540, 530, "RATHAUS", 64) +
                '<rect y="1260" width="1080" height="660" fill="#adb5bd"/>' + fig(bgm_("bm5", "smug", arm=("up", "front")), 540, 1500, 1.15) +
                '<rect x="300" y="1390" width="480" height="530" rx="16" fill="#6b4226" stroke="#111" stroke-width="8"/>' + zahl("z5", 540, ZY(1500, 1.15) - 60, 99, 1.0))
# --- HUND (s5): Hund mit eigenem Profil
DOG = ('<g transform="translate(560 1850)"><ellipse cx="0" cy="10" rx="300" ry="30" fill="#000" opacity=".2"/><rect x="-240" y="-240" width="480" height="230" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/>'
       '<rect x="-210" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/><rect x="150" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/>'
       '<rect x="-300" y="-500" width="300" height="290" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/><rect x="-340" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/><rect x="-30" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/>'
       + E(-200, -380, 14) + E(-100, -380, 14) + '<rect x="-180" y="-330" width="60" height="40" rx="16" fill="#111"/><path d="M-170 -270 Q-150 -240 -130 -270" stroke="#111" stroke-width="6" fill="none"/><rect x="-170" y="-262" width="34" height="44" rx="14" fill="#ff5d8f" stroke="#111" stroke-width="4"/>'
       '<path d="M240 -200 Q330 -260 300 -340" stroke="#111" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M240 -200 Q330 -260 300 -340" stroke="#d4a373" stroke-width="28" fill="none" stroke-linecap="round"/>'
       '<rect x="-280" y="-230" width="260" height="30" rx="10" fill="#e63946" stroke="#111" stroke-width="5"/><g transform="translate(-150 -560)"><path d="M-80 0 L-80 -70 L-40 -30 L0 -90 L40 -30 L80 -70 L80 0 Z" fill="#ffd166" stroke="#111" stroke-width="6"/></g></g>')
S["HUND"] = ('<rect width="1080" height="1920" fill="#fefae0"/>' + "".join(f'<rect x="{(k * 173) % 1060}" y="{(k * 97) % 1900}" width="18" height="18" rx="9" fill="#e9c46a" opacity=".5"/>' for k in range(40)) +
             '<rect y="1760" width="1080" height="160" fill="#90be6d"/>' + DOG +
             f'<g id="dcard" transform="translate(700 620) rotate(6)"><rect x="-240" y="-170" width="480" height="340" rx="34" fill="#fff" stroke="#111" stroke-width="8"/>{txt(0, -70, "@BELLO", 70)}{txt(0, 20, "🦴 PROFIL", 56, "#e63946")}{txt(0, 110, "HUND · 4 J.", 48, "#555")}</g>')
# --- REGEL (s5): 0–3 weiß / ab 4 rot / ab 10 blinkt
S["REGEL"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<rect x="0" y="{k * 80}" width="1080" height="40" fill="#fff" opacity=".03"/>' for k in range(24)) +
              zahl("rg1", 540, 440, 3, .7) + txt(540, 590, "BIS 3: NORMAL", 60, "#fff") + zahl("rg2", 540, 770, 4, .7, vis=False) +
              '<g id="rgt2" opacity="0">' + txt(540, 920, "AB 4: ROT", 60, "#ff4d5a") + '</g>' + zahl("rg3", 540, 1450, 10, .7, vis=False) + '<g id="rgt3" opacity="0">' + txt(540, 1600, "AB 10: BLINKT", 60, "#ff4d5a") + '</g>')
# --- KAPUZE (s6): ich mit Kapuze, Tage abhaken
S["KAPUZE"] = (street_bg() + fig(ich_("i6", "determined", arm=("down", "down"), head_acc=HOOD("hd6")), 540, 1600, 1.5) +
               '<g transform="translate(540 560)"><rect x="-460" y="-80" width="920" height="160" rx="30" fill="#fff" stroke="#111" stroke-width="7"/>' +
               "".join(f'<g transform="translate({-360 + k * 180} 0)">{txt(0, 22, d, 60)}<g id="tk{k}" opacity="0">{txt(42, -16, "✔", 56, "#2dc653")}</g></g>' for k, d in enumerate(("MO", "DI", "MI", "DO", "FR"))) + '</g>')
# --- HOF (s6/s7): Schulhof, Kapuze rutscht, 14 erscheint, alle starren
crowdH = "".join(f'<g id="hc{k}">' + fig(tiny(f"h{k}", k, "shock"), x, fy, s) + '</g>' for k, (x, fy, s) in enumerate(((120, 1900, .62), (330, 1820, .5), (760, 1820, .5), (960, 1900, .62), (230, 1450, .38), (850, 1450, .38))))
S["HOF"] = (yard_bg() + fig(ich_("i7", "neutral", arm=("down", "down"), head_acc=HOOD("hd7")), 540, 1450, 1.0) + crowdH + zahl("z7", 540, ZY(1450, 1.0) + 10, 14, 1.0, vis=False))
# --- RIESE (s7): von unten, riesige 14
S["RIESE"] = ('<rect width="1080" height="1920" fill="#8ecae6"/>' + "".join(f'<path d="M540 700 L{540 + 1500 * __import__("math").cos(k * .5236):.0f} {700 + 1500 * __import__("math").sin(k * .5236):.0f}" stroke="#ffb3b8" stroke-width="80"/>' for k in range(12)) +
              fig(ich_("i7b", "panic", arm=("down", "down")), 540, 2350, 2.1) + zahl("z7b", 540, 560, 14, 1.9))
# --- BENW (s7): Ben flüstert
S["BENW"] = (yard_bg() + fig(ben("b7", "shock", arm=("down", "mic")), 380, 2000, 1.5) + bubble("bub7", ["MANN, 14?", "DAS IST REKORD!"], 600, 700, 720, tail=(-1, 1), size=68) +
             zahl("z7c", 380, ZY(2000, 1.5), 2, .7) + sign("rek", 790, 1420, 380, 130, ["🏆 REKORD"], col="#ffd166", size=60, vis=False, rot=-8))
# --- OMA (s8): Oma am Zaun ruft quer über den Hof
S["OMA"] = (yard_bg() + fig(oma_("o8", "determined", arm=("mic", "mic")), 330, 1600, 1.35) + zahl("z8", 330, ZY(1600, 1.35) + 40, 0, .8) +
            "".join(f'<rect x="{k * 70}" y="1520" width="36" height="400" fill="#e9ecef" stroke="#111" stroke-width="4"/>' for k in range(16)) + '<rect y="1580" width="1080" height="30" fill="#e9ecef" stroke="#111" stroke-width="4"/>' +
            bubble("bub8", ["JUNGE,", "WER IST MARA?!"], 700, 480, 700, tail=(-1, 1), size=80) +
            '<g id="wv8" opacity="0">' + "".join(f'<path d="M{620 + k * 60} {1050 - k * 40} Q{680 + k * 70} {1150} {620 + k * 60} {1250 + k * 40}" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>' for k in range(3)) + '</g>')
# --- SINK (s9): ich versinke im Boden
S["SINK"] = (yard_bg() + '<defs><clipPath id="clsink"><rect x="0" y="0" width="1080" height="1500"/></clipPath></defs>' +
             '<g clip-path="url(#clsink)"><g id="sk9">' + fig(ich_("i9", "panic", arm=("up", "up")), 540, 1650, 1.5) + zahl("z9", 540, ZY(1650, 1.5) + 40, 14, .9) + '</g></g>' +
             '<ellipse cx="540" cy="1500" rx="380" ry="60" fill="#495057" stroke="#111" stroke-width="7"/>')
# --- MARA (s9/s10): Mara von hinten, dreht sich um, Zahl leuchtet
crowdM = "".join(fig(tiny(f"m{k}", k + 2, "neutral"), x, 1900, .5) for k, x in enumerate((130, 950)))
S["MARA"] = (yard_bg() + '<g id="mb">' + fig(mara_back("mbk"), 540, 1550, 1.3) + '</g>' + '<g id="mf" opacity="0">' + fig(mara("mf1", "neutral"), 540, 1550, 1.3) + '</g>' + crowdM +
             zahl("zmq", 540, ZY(1550, 1.3) + 30, "?", .9, vis=False))
# --- ZAHL (s11): Nahaufnahme Mara + 14 + Namensleiste
S["ZAHL"] = (yard_bg() + fig(mara("mf2", "shy"), 540, 2000, 1.4) + zahl("zm", 540, 760, 14, 1.25, name=True))
# --- ZWEI (s11): ich und Mara, beide 14
S["ZWEI"] = (yard_bg() + fig(ich_("i11", "shock", arm=("down", "down")), 280, 1900, 1.2) + zahl("z11i", 280, ZY(1900, 1.2) + 30, 14, .7) +
             fig(mara("mf3", "neutral"), 800, 1900, 1.2) + zahl("z11m", 800, ZY(1900, 1.2) + 30, 14, .7) + txt(540, 1150, "=", 160, "#111"))
# --- SQUINT (s11): ich kneife die Augen zusammen
S["SQUINT"] = (yard_bg() + fig(ich_("i11b", "squint", arm=("down", "down")), 540, 2500, 2.6))
# --- BENG (s12): Ben grinst
S["BENG"] = ('<rect width="1080" height="1920" fill="#ffd166"/>' + "".join(f'<path d="M540 900 L{540 + 1500 * __import__("math").cos(k * .5236 + .26):.0f} {900 + 1500 * __import__("math").sin(k * .5236 + .26):.0f}" stroke="#ffbe0b" stroke-width="90"/>' for k in range(12)) +
             fig(ben("b12", "grin", arm=("down", "down")), 540, 2350, 2.3))
# --- HERZ (s12): EKG – Herz bleibt stehen
S["HERZ"] = ('<rect width="1080" height="1920" fill="#0b132b"/><rect x="90" y="560" width="900" height="760" rx="40" fill="#111" stroke="#adb5bd" stroke-width="12"/>' +
             '<path id="ekg" d="M130 950 H330 L370 830 L410 1070 L450 950 H560 L600 830 L640 1070 L680 950 H950" stroke="#2dc653" stroke-width="12" fill="none" stroke-linejoin="round"/>' +
             '<path id="flat" opacity="0" d="M130 950 H950" stroke="#e63946" stroke-width="12"/>' + heart(540, 1500, 1.4, uid="hz12") + txt(540, 680, "HERZ", 60, "#adb5bd"))
# --- FRAGE (s12): Wessen Profil?
S["FRAGE"] = (yard_bg() + fig(ben("b12b", "grin", arm=("hip", "hip")), 230, 1880, .95) + fig(ich_("i12", "panic", arm=("up", "up")), 850, 1880, .95) +
              sign("fr", 540, 820, 860, 320, ["WESSEN PROFIL?", "B … ?"], col="#fff", size=90))
# --- CTA (s13)
S["CTA"] = (street_bg() + fig(ich_("i13", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 900, 360, ["FOLG MIR +", "SCHREIB", "„TEIL 2“ 👇"], col="#ffd166", size=86))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ICH 14 | OMA 0 ab 0,0 s
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(min(1.7, w("s1", "Kopf,") - .05), 2)
cut(c1, 540, 1500, 1.25); cam(c1 + .05, 540, 1450, 1.0, 1.4, "power1.out"); FX += [("whoosh", c1, .3, .4)]
tpr = w("s1", "wenn") - .1
cut(tpr, 540, 1000, 1.0); cam(tpr + .05, 540, 1100, 1.15, 2.0, "none")
tdr = w("s1", "dreimal")
for k, tt in enumerate((tpr + .3, tdr - .5, tdr - .05)): settext("pz", tt, f"BESUCH {k + 2}", f"BESUCH {k + 1}"); FX += [("tick", tt, .4, .3)]
tbs = w("s1", "besuchst.") - .05
settext("pz", tbs, "BESUCH 4 💡", "BESUCH 4"); J.append(f'tl.set("#pz-box", {{ fill: "#e63946" }}, {F(tbs)}); tl.set("#pglow", {{ opacity: 1 }}, {F(tbs)}); tl.to("#pglow", {{ opacity: .2, duration: .15, yoyo: true, repeat: 9, ease: "steps(1)" }}, {F(tbs)});')
cut(tbs, 540, 1300, 1.3); FX += [("chime", tbs, .5, .6)]
# s2 Split: Ich 14 / Oma 0
t2 = t["s2"]; cut(t2, 270, 1000, 1.45); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "vierzehn") , .4, .4)]
tom = w("s2", "Oma:") - .15
cut(tom, 810, 1000, 1.45); FX += [("swoosh", tom, .4, .4), ("boing", w("s2", "null.") , .4, .3)]
cut(w("s2", "null.") + .35, 540, 960, 1.0)
# s3 Geheimnis Mara
t3 = t["s3"]; cut(t3, 540, 1200, 1.15); cam(t3 + .05, 540, 1000, 1.35, 1.8, "none"); wobble("#hz3", t3, 7, 4, .3, "y")
tmr = w("s3", "Mara") - .1; FX += [("chime", tmr, .35, .6)]
tkn = w("s3", "Ich") - .1
cut(tkn, 540, 1000, 1.0); cam(tkn + .05, 540, 1150, 1.2, 2.0, "none")
settext("mz", w("s3", "auswendig.") - .1, "HEUTE: 14", "HEUTE: 13"); FX += [("tick", w("s3", "auswendig.") - .1, .4, .3)]
# s4 Ben 2 / Krause 31
t4 = t["s4"]; cut(t4, 540, 1300, 1.0); FX += [("whoosh", t4, .3, .4)]
tsz = w("s4", "stolz.") - .3; cut(tsz, 540, 900, 1.5); J.append(f'tl.set("#spk4", {{ opacity: 1 }}, {F(tsz)}); tl.to("#spk4", {{ opacity: .2, duration: .15, yoyo: true, repeat: 7 }}, {F(tsz)});'); FX += [("chime", tsz, .35, .5)]
tkr = w("s4", "Herr") - .1; cut(tkr, 400, 1000, 1.0); FX += [("whoosh", tkr, .3, .4)]
teb = w("s4", "eigenes") - .3; cut(teb, 450, 1050, 1.6); FX += [("boing", teb + .3, .4, .3)]
# s5 Bürgermeister 99 / Hund / Regel
t5 = t["s5"]; cut(t5, 540, 1100, 1.2); cam(t5 + .05, 540, 950, 1.2, 1.5, "power2.out"); FX += [("hit", w("s5", "Neunundneunzig.") - .1, .5, .5)]
thd = w("s5", "Sein") - .1; cut(thd, 540, 1100, 1.0); pop("#dcard", thd + .3, .25, "50% 50%"); FX += [("pop", thd + .3, .45, .3)]
tab = w("s5", "Ab") - .1; cut(tab, 540, 960, 1.0)
pop("#rg2", tab + .1, .25, "50% 50%"); J.append(f'tl.set("#rgt2", {{ opacity: 1 }}, {F(tab + .1)});'); FX += [("pop", tab + .1, .4, .3)]
tzb = w("s5", "zehn") - .1; pop("#rg3", tzb, .25, "50% 50%"); J.append(f'tl.set("#rgt3", {{ opacity: 1 }}, {F(tzb)});'); FX += [("blips", tzb, .3, .8)]; cut(tzb, 540, 1060, 1.1)
# s6 Kapuze, dann Schulhof
t6 = t["s6"]; cut(t6, 540, 1200, 1.1); FX += [("whoosh", t6, .3, .4)]
for k in range(5): J.append(f'tl.set("#tk{k}", {{ opacity: 1 }}, {F(w("s6", "Jeden") - .4 + k * .18)});')
cut(w("s6", "Tief.") - .1, 540, 1000, 1.5); FX += [("tick", w("s6", "Jeden") - .4, .4, 1.0)]
cut(w("s6", "Jeden") - .1, 540, 700, 1.0)
tab6 = w("s6", "Aber") - .1; cut(tab6, 540, 1100, 1.0); cam(tab6 + .05, 540, 900, 1.5, w("s6", "runter,") - tab6, "power1.in")
trt = w("s6", "runter,") + .1
J.append(f'tl.to("#hd7", {{ y: 220, opacity: 0, duration: .35, ease: "power2.in" }}, {F(trt)});')
pop("#z7", trt + .3, .3, "50% 50%"); FX += [("swoosh", trt, .4, .4), ("hit", trt + .3, .7, .6)]; shake(trt + .3, 8, 14)
expr("i7", "neutral", "panic", trt + .3)
cut(w("s6", "mitten") - .1, 540, 1150, 1.05)
# s7 Alle starren / riesige 14 / Ben
t7 = t["s7"]; cut(t7, 540, 1300, 1.0); cam(t7 + .05, 540, 1250, 1.15, 1.2, "none")
for k in range(6): J.append(f'tl.to("#hc{k}", {{ x: {(-1) ** k * 12}, duration: .1, yoyo: true, repeat: 5 }}, {F(t7 + k * .05)});')
tub = w("s7", "Über") - .1; cut(tub, 540, 960, 1.0); cam(tub + .05, 540, 800, 1.15, 2.0, "none"); FX += [("riser", tub, .35, 1.0)]
tbf = w("s7", "Ben") - .1; cut(tbf, 540, 960, 1.0); J.append('tl.set("#bub7", { opacity: 0 }, 0);'); pop("#bub7", tbf + .2, .25, "50% 50%"); FX += [("pop", tbf + .2, .4, .3)]
trk = w("s7", "Rekord!") - .1; pop("#rek", trk, .3, "50% 50%"); cut(trk, 640, 1100, 1.25); FX += [("chime", trk, .45, .6)]
# s8 Oma ruft
t8 = t["s8"]; cut(t8, 400, 1200, 1.15); J.append('tl.set("#bub8", { opacity: 0 }, 0);')
tjg = w("s8", "Junge,") - .1; pop("#bub8", tjg, .25, "50% 50%"); J.append(f'tl.set("#wv8", {{ opacity: 1 }}, {F(tjg)}); tl.to("#wv8", {{ opacity: .2, duration: .12, yoyo: true, repeat: 15 }}, {F(tjg)});')
cut(tjg, 540, 960, 1.0); shake(w("s8", "Mara?"), 10, 18); FX += [("hit", w("s8", "Mara?"), .6, .6), ("boing", tjg, .4, .3)]
# s9 versinken / Mara
t9 = t["s9"]; cut(t9, 540, 1100, 1.1); J.append(f'tl.to("#sk9", {{ y: 900, duration: {F(w("s9", "Da") - t9 - .1)}, ease: "power1.in" }}, {F(t9 + .3)});'); FX += [("splat", t9 + .3, .35, .5)]
tda = w("s9", "Da") - .1; cut(tda, 540, 1200, 1.0); cam(tda + .05, 540, 1000, 1.35, t["s10"] - tda, "power1.inOut")
J.append(f'tl.set("#mb", {{ opacity: 1 }}, 0); tl.set("#mf", {{ opacity: 0 }}, 0);')
# s10 Mara dreht sich um, Zahl leuchtet -> Trommelwirbel
t10 = t["s10"]; tdr10 = w("s10", "um.") - .1
J.append(f'tl.to("#mb", {{ scaleX: 0, svgOrigin: "540 1000", duration: .15 }}, {F(tdr10)}); tl.set("#mb", {{ opacity: 0 }}, {F(tdr10 + .15)}); tl.set("#mf", {{ opacity: 1 }}, {F(tdr10 + .15)}); tl.fromTo("#mf", {{ scaleX: 0, svgOrigin: "540 1000" }}, {{ scaleX: 1, duration: .15, immediateRender: false }}, {F(tdr10 + .15)});')
cut(tdr10, 540, 1150, 1.2); FX += [("swoosh", tdr10, .35, .4)]
tzl = w("s10", "Zahl.") - .3; pop("#zmq", w("s10", "leuchtet") - .1, .3, "50% 50%"); FX += [("chime", w("s10", "leuchtet") - .1, .4, .5)]
cut(tzl, 540, 760, 1.35); cam(tzl + .05, 540, 780, 1.7, t["s11"] - tzl, "power1.in"); FX += [("wirbel", tzl, .55, min(3.0, t["s11"] - tzl + .4))]
J.append(f'tl.to("#zmq-in", {{ opacity: .3, duration: .1, yoyo: true, repeat: 15, ease: "steps(1)" }}, {F(tzl)});')
# s11 Finale 14 + Name
t11 = t["s11"]; cut(t11, 540, 900, 1.0); FX += [("hit", t11, .8, .8)]; shake(t11 + .05, 8, 16); pop("#zm", t11, .3, "50% 50%")
tgw = w("s11", "Genau") - .1; cut(tgw, 540, 1000, 1.0); FX += [("chime", tgw, .4, .5)]
tun = w("s11", "Und") - .1; cut(tun, 540, 950, 1.5); FX += [("tick", tun, .35, .6)]
tkf = w("s11", "Ich") - .1; cut(tkf, 540, 900, 1.15); cam(tkf + .05, 540, 950, 1.3, 1.5, "none")
tbu = w("s11", "Der") - .1; cut(tbu, 540, 960, 1.6); cam(tbu + .05, 500, 880, 2.0, w("s11", "B.") - tbu, "power1.in"); FX += [("riser", tbu, .35, 1.2)]
tb = w("s11", "B.") - .05; J.append(f'tl.set("#zm-B", {{ opacity: 1 }}, {F(tb)});'); pop("#zm-B", tb, .3, "50% 50%"); FX += [("hit", tb, .8, .8)]; shake(tb, 8, 14)
# s12 Ben grinst / Herz / Frage
t12 = t["s12"]; cut(t12, 540, 950, 1.0); cam(t12 + .05, 540, 950, 1.15, 1.0, "none"); FX += [("boing", t12 + .1, .4, .3)]
thz = w("s12", "Mein") - .1; cut(thz, 540, 950, 1.0)
J.append(f'tl.to("#hz12", {{ scale: 1.15, svgOrigin: "540 1500", duration: .15, yoyo: true, repeat: 3 }}, {F(thz)}); tl.set("#ekg", {{ opacity: 0 }}, {F(thz + .7)}); tl.set("#flat", {{ opacity: 1 }}, {F(thz + .7)}); tl.set("#hz12 path", {{ fill: "#555" }}, {F(thz + .7)});')
FX += [("klong", thz + .7, .5, .6)]
twe = w("s12", "Wessen") - .1; cut(twe, 540, 1100, 1.0); cam(twe + .05, 540, 1000, 1.2, t["s13"] - twe, "none"); FX += [("riser", twe, .3, 1.0)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(twe + .3)});')
# s13 Aufruf, dann Loop aufs Split-Bild
t13 = t["s13"]; cut(t13, 540, 1100, 1.1); cam(t13 + .05, 540, 1100, 1.2, 1.5, "none"); FX += [("whoosh", t13, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t13 + .3)});')
tdn = w("s13", "dann") - .1
cut(tdn, 270, 1100, 1.5); cam(tdn + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", tdn, .3, .4)]

# Dauer-Blinken aller Zahlen ab 10
J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);')

sets = [("SPLIT", 0, c1), ("STADT", c1, tpr), ("PROFIL", tpr, t2), ("SPLIT", t2, t3), ("ZIMMER", t3, tkn), ("MARAPH", tkn, t4), ("BEN", t4, tkr), ("KRAUSE", tkr, t5),
        ("RATHAUS", t5, thd), ("HUND", thd, tab), ("REGEL", tab, t6), ("KAPUZE", t6, tab6), ("HOF", tab6, tub), ("RIESE", tub, tbf), ("BENW", tbf, t8), ("OMA", t8, t9),
        ("SINK", t9, tda), ("MARA", tda, t11), ("ZAHL", t11, tgw), ("ZWEI", tgw, tun), ("ZAHL", tun, tkf), ("SQUINT", tkf, tbu), ("ZAHL", tbu, t12),
        ("BENG", t12, thz), ("HERZ", thz, twe), ("FRAGE", twe, t13), ("CTA", t13, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"ÜBER 3 BESUCHE = {R}LEUCHTET{X}"), (t2, f"ICH {R}14{X} | OMA {G_}0{X}"), (t3, "MEIN GEHEIMNIS 🤫"), (t4, f"BEN: {G_}2{X} 😎"), (tkr, f"KRAUSE: {R}31{X} (SICH SELBST)"),
        (t5, f"BÜRGERMEISTER: {R}99{X}"), (thd, "🐶 HAT EIN PROFIL"), (tab, f"AB 4 {R}ROT{X} · AB 10 BLINKT"), (t6, "KAPUZE · JEDEN TAG"), (tab6, "SCHULHOF 😳"),
        (t7, f"{R}14{X} = REKORD"), (t8, "OMA: WER IST MARA?!"), (t9, "IM BODEN VERSINKEN 🫠"), (t10, "MARA …"), (t11, f"MARA: {R}14{X}"), (tbu, "ERSTER BUCHSTABE: B"),
        (t12, "B = ? 💔"), (t13, "SCHREIB „TEIL 2“ 👇")]
HOT = {"MARA", "OMA", "BEN", "KRAUSE", "BÜRGERMEISTER", "HUND", "KAPUZE", "SCHULHOF", "REKORD", "PROFIL", "ROT", "BLINKT", "B", "HERZ", "TEIL", "STADT", "NAME", "GEHEIMNIS"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
