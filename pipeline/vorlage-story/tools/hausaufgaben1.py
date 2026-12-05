"""STORY „In dieser Stadt …“ – „Hausaufgaben-Stadt“, TEIL 1: Wer öfter als 1 Mal pro Woche abschreibt, trägt die Antwort samt Fehler des anderen auf der Stirn.
Aufruf: /usr/bin/python3 tools/hausaufgaben1.py  (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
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

DOGSVG = ('<g transform="translate(560 1850)"><ellipse cx="0" cy="10" rx="300" ry="30" fill="#000" opacity=".2"/><rect x="-240" y="-240" width="480" height="230" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/>'
       '<rect x="-210" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/><rect x="150" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/>'
       '<rect x="-300" y="-500" width="300" height="290" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/><rect x="-340" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/><rect x="-30" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/>'
       + E(-200, -380, 14) + E(-100, -380, 14) + '<rect x="-180" y="-330" width="60" height="40" rx="16" fill="#111"/><path d="M-170 -270 Q-150 -240 -130 -270" stroke="#111" stroke-width="6" fill="none"/><rect x="-170" y="-262" width="34" height="44" rx="14" fill="#ff5d8f" stroke="#111" stroke-width="4"/>'
       '<path d="M240 -200 Q330 -260 300 -340" stroke="#111" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M240 -200 Q330 -260 300 -340" stroke="#d4a373" stroke-width="28" fill="none" stroke-linecap="round"/>'
       '<rect x="-280" y="-230" width="260" height="30" rx="10" fill="#e63946" stroke="#111" stroke-width="5"/><g transform="translate(-150 -560)"><path d="M-80 0 L-80 -70 L-40 -30 L0 -90 L40 -30 L80 -70 L80 0 Z" fill="#ffd166" stroke="#111" stroke-width="6"/></g></g>')

FACES["grin"] = E(-30, -14) + E(30, -14) + FACES["grin"]
FACES["grinwink"] = FACES["grinwink"]
# ---------- Hausaufgaben-Stadt: Mia, Stirn-Zettel, Bus, Klassenzimmer ----------
def mia(uid, start="neutral", arm=("down", "down"), exprs=("neutral", "grin", "smug", "shy", "happy"), head_acc=""):
    return person(uid, "mia", "#e76f51", "#fb6f92", skin="#f2c9a5", exprs=exprs, start=start, arm=arm, head_acc=head_acc)
def mia_back(uid):
    return person(uid, "maraback", "#e76f51", "#fb6f92", exprs=("back",), start="back", arm=("down", "down"))
def STIRN(u, s="7×8=65", fs=34, vis=True, col="#fff"):
    return (f'<g id="{u}-st" opacity="{1 if vis else 0}"><rect x="-86" y="-100" width="172" height="62" rx="10" fill="{col}" stroke="#111" stroke-width="4" transform="rotate(-3)"/>'
            f'<text x="0" y="-57" text-anchor="middle" transform="rotate(-3)" style="font:900 {fs}px {FONT};fill:#c1121f">{s}</text></g>')
def bus_bg():
    g = '<rect width="1080" height="1920" fill="#dde5b6"/><rect y="0" width="1080" height="260" fill="#ffd60a" stroke="#111" stroke-width="6"/>'
    g += "".join(f'<rect x="{40 + k * 340}" y="330" width="300" height="360" rx="20" fill="#8ecae6" stroke="#111" stroke-width="8"/><rect x="{70 + k * 340}" y="560" width="120" height="110" fill="#e9c46a"/><rect x="{200 + k * 340}" y="500" width="70" height="170" fill="#e76f51"/>' for k in range(3))
    g += '<rect y="1150" width="1080" height="770" fill="#6c757d"/><rect y="1150" width="1080" height="14" fill="#111"/>'
    g += '<rect x="60" y="760" width="960" height="14" fill="#adb5bd" stroke="#111" stroke-width="3"/>' + "".join(f'<rect x="{150 + k * 260}" y="770" width="12" height="180" fill="#adb5bd"/>' for k in range(4))
    return g
def class_bg():
    return (room_bg("#cfe1b9", "#b08968", win=False) + '<rect x="120" y="260" width="840" height="420" rx="14" fill="#2d6a4f" stroke="#7f5539" stroke-width="16"/>' +
            txt(540, 420, "MATHE", 90, "#fff") + txt(540, 560, "7 × 8 = ?", 100, "#ffd166"))
S = {}; FX = []
# --- SPLIT: links ICH 5 (rot, Stirn-Zettel), rechts MIA 0 (freie Stirn)
def split(sfx):
    L = (street_bg() + fig(ich_(f"i{sfx}", "panic", arm=("down", "front"), extra=PHONE_R, head_acc=STIRN(f"i{sfx}")), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 5, .85, "ICH"))
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffd6a5') +
          fig(mia(f"m{sfx}", "grin", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zm{sfx}", 810, ZY(1500, 1.15) - 20, 0, .85, "MIA"))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- STADT (s1): Passanten mit Zettel-Stirn
ANS = ("12×3=35", "6×6=36", "9×9=18", "5+7=11", "8×4=32")
S["STADT"] = street_bg() + "".join(fig(person(f"t1{k}", ("mann", "lena", "oma", "ich", "mia")[k], ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#e76f51")[k], ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b")[k],
                                           exprs=(("happy", "neutral", "panic", "happy", "shock")[k],), start=("happy", "neutral", "panic", "happy", "shock")[k], head_acc=STIRN(f"t1{k}", ANS[k], 30, k != 1)), 130 + k * 205, 1880, .58) for k in range(5))
# --- BUS (s3)
HEFT = lambda u, x, y, txt_, rot=0: (f'<g id="{u}" transform="translate({x} {y}) rotate({rot})"><rect x="-190" y="-120" width="380" height="240" rx="14" fill="#fff" stroke="#111" stroke-width="7"/>'
                                     f'<path d="M-190 -60 H190 M-190 0 H190 M-190 60 H190" stroke="#8ecae6" stroke-width="4"/>{txt(0, 22, txt_, 62, "#1d3557")}</g>')
S["BUS"] = (bus_bg() + fig(ben("bb", "smug", arm=("hip", "hip")), 800, 1500, 1.1) + HEFT("hb", 780, 1000, "BENS HEFT", -4) +
            fig(ich_("ib", "determined", arm=("front", "front")), 300, 1500, 1.1) + HEFT("hi", 320, 1000, "ABSCHREIBEN", 4) + '<g id="blk">' + '</g>')
# --- KRAUSE (s4)
S["KRAUSE"] = (room_bg("#e9f5db", "#b08968", win=False) +
               fig(person("k4", "glatze", "#555", "#adb5bd", exprs=("smug", "happy", "shock"), start="smug", arm=("down", "front"), head_acc=KR_ACC + STIRN("k4", "SEITE 94", 28), extra=TIE), 380, 1600, 1.3) +
               '<g transform="translate(790 1500) rotate(-6)"><rect x="-190" y="-130" width="380" height="260" rx="16" fill="#e63946" stroke="#111" stroke-width="8"/>' + txt(0, -20, "LÖSUNGS-", 62, "#fff") + txt(0, 56, "HEFT", 72, "#fff") + '</g>')
# --- BÜRGERMEISTER + Hund (s4)
S["BM"] = (street_bg() + fig(person("bm", "hut", "#ccc", "#264653", exprs=("smug", "happy"), start="smug", arm=("up", "front"), extra=SASH, head_acc=STIRN("bm", "WUFF!", 36)), 250, 1600, 1.15) + '<g transform="translate(330 790) scale(.62)">' + DOGSVG + '</g>')
# --- KAPUZE (s5)
S["KAPUZE"] = (street_bg() + fig(ich_("i6", "determined", arm=("down", "down"), head_acc=STIRN("i6", "7×8=65") + HOOD("hd6")), 540, 1600, 1.5) +
               '<g transform="translate(540 560)"><rect x="-460" y="-80" width="920" height="160" rx="30" fill="#fff" stroke="#111" stroke-width="7"/>' +
               "".join(f'<g transform="translate({-360 + k * 180} 0)">{txt(0, 22, d, 60)}<g id="tk{k}" opacity="0">{txt(42, -16, "✔", 56, "#2dc653")}</g></g>' for k, d in enumerate(("MO", "DI", "MI", "DO", "FR"))) + '</g>')
S["MIAS"] = (street_bg() + fig(mia("m5", "grin", arm=("down", "front")), 540, 1650, 1.5) + sign("mz", 540, 560, 760, 170, ["STIRN FREI ✨"], col="#fff", size=74) +
             sign("eins", 800, 1000, 260, 170, ["1,0"], col="#ffd166", size=100, vis=False, rot=8))
# --- HOF/BUS heute (s6): Vollbremsung, Kapuze rutscht
S["BUS2"] = (bus_bg() + fig(ich_("i7", "neutral", arm=("front", "front"), head_acc=STIRN("i7", "7×8=65", 34, True) + HOOD("hd7")), 540, 1550, 1.3) + HEFT("h7", 540, 1300, "BENS HEFT", 0) +
             "".join(f'<path d="M{80 + k * 250} {760 + k * 7} h{110}" stroke="#fff" stroke-width="10" opacity=".0"/>' for k in range(3)))
# --- KLASSE (s7): alle starren
crowdH = "".join(f'<g id="hc{k}">' + fig(tiny(f"h{k}", k, "shock"), x, fy, s) + '</g>' for k, (x, fy, s) in enumerate(((120, 1900, .62), (330, 1820, .5), (760, 1820, .5), (960, 1900, .62), (230, 1450, .38), (850, 1450, .38))))
S["KLASSE"] = (class_bg() + fig(ich_("i8", "panic", arm=("down", "down"), head_acc=STIRN("i8", "7×8=65", 34, False)), 540, 1500, 1.0) + crowdH)
S["STIRN"] = (class_bg() + fig(ich_("i8b", "panic", arm=("down", "down")), 540, 2050, 2.3) +
              sign("big", 540, 880, 900, 230, ["7 × 8 = 65"], col="#fff", fg="#c1121f", size=128, vis=False, rot=-3))
S["BENW"] = (class_bg() + fig(ben("b7", "shock", arm=("down", "mic")), 380, 2000, 1.5) + bubble("bub7", ["ALTER, ICH", "HATTE 56!"], 640, 760, 700, tail=(-1, 1), size=76) +
             sign("rek", 790, 1420, 400, 130, ["ICH: 65 ✗"], col="#ffd166", size=58, vis=False, rot=-8))
S["KRAUSEF"] = (class_bg() + fig(krause_("k8", "shock", arm=("mic", "mic")), 330, 1650, 1.35) + bubble("bub8", ["MIA, BEI WEM", "HAST DU", "ABGESCHRIEBEN?"], 690, 760, 760, tail=(-1, 1), size=70))
S["SINK"] = (class_bg() + '<defs><clipPath id="clsink"><rect x="0" y="0" width="1080" height="1500"/></clipPath></defs>' +
             '<g clip-path="url(#clsink)"><g id="sk9">' + fig(ich_("i9", "panic", arm=("up", "up"), head_acc=STIRN("i9", "7×8=65")), 540, 1650, 1.5) + '</g></g>' +
             '<ellipse cx="540" cy="1500" rx="380" ry="60" fill="#495057" stroke="#111" stroke-width="7"/>')
crowdM = "".join(fig(tiny(f"m{k}", k + 2, "neutral"), x, 1900, .5) for k, x in enumerate((130, 950)))
S["MIA"] = (class_bg() + '<g id="mb">' + fig(mia_back("mbk"), 540, 1550, 1.3) + '</g>' + '<g id="mf" opacity="0">' + fig(mia("mf1", "neutral", head_acc=STIRN("mf1", "7×8=65")), 540, 1550, 1.3) + '</g>' + crowdM)
S["ZAHL"] = (class_bg() + fig(mia("mf2", "smug"), 540, 2050, 1.4) + sign("zb", 540, 640, 900, 230, ["7 × 8 = 65"], col="#fff", fg="#c1121f", size=128, rot=-2) +
             f'<g id="nm" opacity="0"><rect x="190" y="800" width="700" height="130" rx="26" fill="#111" stroke="#fff" stroke-width="6"/><text id="nmt" x="540" y="896" text-anchor="middle" style="font:900 80px {FONT};fill:#ffd166">VON: ?</text></g>')
S["ZWEI"] = (class_bg() + fig(ich_("i11", "shock", arm=("down", "down"), head_acc=STIRN("i11")), 280, 1900, 1.2) + fig(mia("mf3", "neutral", head_acc=STIRN("mf3")), 800, 1900, 1.2) + txt(540, 1150, "=", 160, "#111"))
S["SQUINT"] = (class_bg() + fig(ich_("i11b", "squint", arm=("down", "down"), head_acc=STIRN("i11b", "7×8=65", 34)), 540, 2750, 2.6))
S["MIAG"] = ('<rect width="1080" height="1920" fill="#ffd166"/>' + "".join(f'<path d="M540 900 L{540 + 1500 * __import__("math").cos(k * .5236 + .26):.0f} {900 + 1500 * __import__("math").sin(k * .5236 + .26):.0f}" stroke="#ffbe0b" stroke-width="90"/>' for k in range(12)) +
             fig(mia("m12", "grin"), 540, 2650, 2.3))
S["HERZ"] = ('<rect width="1080" height="1920" fill="#0b132b"/><rect x="90" y="560" width="900" height="760" rx="40" fill="#111" stroke="#adb5bd" stroke-width="12"/>' +
             '<path id="ekg" d="M130 950 H330 L370 830 L410 1070 L450 950 H560 L600 830 L640 1070 L680 950 H950" stroke="#2dc653" stroke-width="12" fill="none" stroke-linejoin="round"/>' +
             '<path id="flat" opacity="0" d="M130 950 H950" stroke="#e63946" stroke-width="12"/>' + heart(540, 1500, 1.4, uid="hz12") + txt(540, 680, "HERZ", 60, "#adb5bd"))
S["MIR"] = (class_bg() + fig(mia("m12b", "grin", head_acc=STIRN("m12b", "7×8=65")), 280, 1900, 1.2) + fig(ich_("i12", "panic", arm=("up", "up")), 800, 1900, 1.2) +
            sign("mir", 540, 700, 900, 260, ["MIA HAT BEI", "MIR ABGESCHRIEBEN"], col="#fff", size=80, vis=False))
S["FRAGE"] = (class_bg() + fig(mia("m12c", "grin"), 230, 1880, .95) + fig(ich_("i12c", "panic", arm=("up", "up")), 850, 1880, .95) +
              sign("fr", 540, 820, 900, 330, ["VON WEM", "SCHREIBST DU AB?"], col="#fff", size=88))
S["CTA"] = (street_bg() + fig(ich_("i13", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 900, 360, ["FOLG MIR +", "SCHREIB", "„TEIL 2“ 👇"], col="#ffd166", size=86))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ICH 5 | MIA 0 ab 0,0 s
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Sonst") - .05, 2)
cut(c1, 540, 1500, 1.25); cam(c1 + .05, 540, 1450, 1.0, 1.4, "power1.out"); FX += [("whoosh", c1, .3, .4)]
tsa = w("s1", "Antwort,") - .1; cam(tsa, 540, 1500, 1.35, 2.2, "none")
# s2 Split
t2 = t["s2"]; cut(t2, 270, 1000, 1.45); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "fünfmal") + .2, .4, .4)]
tmi = w("s2", "Streber") - .15
cut(tmi, 810, 1000, 1.45); FX += [("swoosh", tmi, .4, .4), ("boing", w("s2", "Mal.") if False else w("s2", "null"), .4, .3)]
cut(w("s2", "null") + .5, 540, 960, 1.0)
# s3 Bus
t3 = t["s3"]; cut(t3, 540, 1200, 1.1); cam(t3 + .05, 540, 1100, 1.3, 2.0, "none"); FX += [("whoosh", t3, .3, .4), ("tick", t3 + 1.0, .3, .4)]
tvb = w("s3", "Von") - .1; cut(tvb, 780, 1100, 1.5); FX += [("pop", tvb, .4, .3)]
# s4 Krause / Bürgermeister
t4 = t["s4"]; cut(t4, 450, 1200, 1.1); FX += [("whoosh", t4, .3, .4)]
ts1 = w("s4", "Stirn:", 1) - .1; cut(ts1, 380, 1050, 1.7); FX += [("chime", ts1 + .2, .4, .5)]
tbm = w("s4", "Der") - .1; cut(tbm, 500, 1250, 1.0); FX += [("whoosh", tbm, .3, .4)]
ts2 = w("s4", "Wuff!") - .35; cut(ts2, 250, 1050, 1.7); FX += [("boing", w("s4", "Wuff!"), .45, .3)]
# s5 Kapuze / Mia frei
t5 = t["s5"]; cut(t5, 540, 1000, 1.0); FX += [("whoosh", t5, .3, .4)]
for k in range(5): J.append(f'tl.set("#tk{k}", {{ opacity: 1 }}, {F(w("s5", "Jeden") - .5 + k * .18)});')
FX += [("tick", w("s5", "Jeden") - .5, .4, 1.0)]
cut(w("s5", "Tief.") - .1, 540, 1000, 1.2)
tmia = w("s5", "Mia") - .1; cut(tmia, 540, 1100, 1.0); pop("#mz", tmia + .15, .25, "50% 50%"); FX += [("chime", tmia + .2, .4, .6)]
tn = w("s5", "freier") - .1; cut(tn, 540, 1000, 1.15)
# s6 Bus heute, Vollbremsung
t6 = t["s6"]; cut(t6, 540, 1150, 1.1); FX += [("whoosh", t6, .3, .4)]
tvo = w("s6", "Vollbremsung!") - .1; shake(tvo, 12, 26); FX += [("hit", tvo + .1, .8, .6), ("splat", tvo + .1, .3, .4)]
cut(tvo, 540, 1000, 1.0)
J.append(f'tl.to("#h7", {{ x: 60, rotation: 8, svgOrigin: "540 1300", duration: .25 }}, {F(tvo)});')
tmk = w("s6", "Meine") - .1; cut(tmk, 540, 1000, 1.0); cam(tmk + .05, 540, 900, 1.5, w("s6", "runter.") - tmk, "power1.in")
trt = w("s6", "runter.") - .15
J.append(f'tl.to("#hd7", {{ y: 220, opacity: 0, duration: .35, ease: "power2.in" }}, {F(trt)});')
expr("i7", "neutral", "panic", trt + .3); FX += [("swoosh", trt, .4, .4), ("hit", trt + .3, .7, .6)]; shake(trt + .3, 8, 14)
# s7 Klasse
t7 = t["s7"]; cut(t7, 540, 1300, 1.0); cam(t7 + .05, 540, 1250, 1.15, 1.2, "none"); FX += [("whoosh", t7, .3, .4)]
for k in range(6): J.append(f'tl.to("#hc{k}", {{ x: {(-1) ** k * 12}, duration: .1, yoyo: true, repeat: 5 }}, {F(t7 + k * .05)});')
tst = w("s7", "Stirn.") - .1; pop("#i8-st", tst, .3, "50% 100%"); FX += [("chime", tst, .4, .5)]
tdt = w("s7", "Dort") - .1; cut(tdt, 540, 960, 1.0); J.append('tl.set("#big", { opacity: 0 }, 0);')
pop("#big", tdt + .5, .3, "50% 50%"); FX += [("riser", tdt, .35, 1.0), ("hit", tdt + .5, .7, .6)]; shake(tdt + .5, 8, 14)
tbf = w("s7", "Ben") - .1; cut(tbf, 540, 960, 1.0); J.append('tl.set("#bub7", { opacity: 0 }, 0);'); pop("#bub7", tbf + .2, .25, "50% 50%"); FX += [("pop", tbf + .2, .4, .3)]
trk = w("s7", "sechsundfünfzig!") - .1; pop("#rek", trk, .3, "50% 50%"); cut(trk, 640, 1100, 1.25); FX += [("boing", trk, .45, .6)]
# s8 Krause ruft Mia
t8 = t["s8"]; cut(t8, 400, 1200, 1.15); J.append('tl.set("#bub8", { opacity: 0 }, 0);')
tsg = w("s8", "Sag") - .1; pop("#bub8", tsg, .25, "50% 50%"); cut(tsg, 540, 960, 1.0); shake(w("s8", "abgeschrieben?"), 10, 18); FX += [("hit", w("s8", "abgeschrieben?"), .6, .6), ("boing", tsg, .4, .3)]
# s9 versinken / Mia
t9 = t["s9"]; cut(t9, 540, 1100, 1.1); J.append(f'tl.to("#sk9", {{ y: 900, duration: {F(w("s9", "Da") - t9 - .1)}, ease: "power1.in" }}, {F(t9 + .3)});'); FX += [("splat", t9 + .3, .35, .5)]
tda = w("s9", "Da") - .1; cut(tda, 540, 1200, 1.0); cam(tda + .05, 540, 1000, 1.35, t["s10"] - tda, "power1.inOut")
J.append(f'tl.set("#mb", {{ opacity: 1 }}, 0); tl.set("#mf", {{ opacity: 0 }}, 0);')
# s10 Mia dreht sich um
t10 = t["s10"]; tdr10 = w("s10", "um.") - .1
J.append(f'tl.to("#mb", {{ scaleX: 0, svgOrigin: "540 1000", duration: .15 }}, {F(tdr10)}); tl.set("#mb", {{ opacity: 0 }}, {F(tdr10 + .15)}); tl.set("#mf", {{ opacity: 1 }}, {F(tdr10 + .15)}); tl.fromTo("#mf", {{ scaleX: 0, svgOrigin: "540 1000" }}, {{ scaleX: 1, duration: .15, immediateRender: false }}, {F(tdr10 + .15)});')
cut(tdr10, 540, 1150, 1.2); FX += [("swoosh", tdr10, .35, .4)]
tzl = w("s10", "Antwort.") - .5; cut(tzl, 540, 760, 1.35); cam(tzl + .05, 540, 780, 1.7, t["s11"] - tzl, "power1.in"); FX += [("wirbel", tzl, .55, min(3.0, t["s11"] - tzl + .4)), ("riser", w("s10", "leuchtet") - .1, .3, 1.2)]
J.append(f'tl.to("#mf1-st", {{ opacity: .3, duration: .1, yoyo: true, repeat: 15, ease: "steps(1)" }}, {F(tzl)});')
# s11 Finale
t11 = t["s11"]; cut(t11, 540, 900, 1.0); FX += [("hit", t11, .8, .8)]; shake(t11 + .05, 8, 16); pop("#zb", t11, .3, "50% 50%")
tgw = w("s11", "Genau") - .1; cut(tgw, 540, 1000, 1.0); FX += [("chime", tgw, .4, .5)]
tdn = w("s11", "Den") - .1; cut(tdn, 540, 2250, 1.0); cut(tdn + .02, 540, 1900, 1.0); FX += [("tick", tdn, .35, .6)]
tda2 = w("s11", "Darunter") - .1; cut(tda2, 540, 960, 1.4); pop("#nm", tda2 + .2, .3, "50% 50%"); FX += [("pop", tda2 + .2, .45, .3)]
tkf = w("s11", "Der") - .1; cut(tkf, 540, 900, 1.3); cam(tkf + .05, 540, 880, 1.35, w("s11", "I.") - tkf, "power1.in"); FX += [("riser", tkf, .35, 1.2)]
tI = w("s11", "I.") - .05; settext("nmt", tI, "VON: I …", "VON: ?"); FX += [("hit", tI, .8, .8)]; shake(tI, 8, 14)
# s12
t12 = t["s12"]; cut(t12, 540, 950, 1.0); cam(t12 + .05, 540, 950, 1.15, 1.0, "none"); FX += [("boing", t12 + .1, .4, .3)]
thz = w("s12", "Mein") - .1; cut(thz, 540, 950, 1.0)
J.append(f'tl.to("#hz12", {{ scale: 1.15, svgOrigin: "540 1500", duration: .15, yoyo: true, repeat: 3 }}, {F(thz)}); tl.set("#ekg", {{ opacity: 0 }}, {F(thz + .7)}); tl.set("#flat", {{ opacity: 1 }}, {F(thz + .7)}); tl.set("#hz12 path", {{ fill: "#555" }}, {F(thz + .7)});')
FX += [("klong", thz + .7, .5, .6)]
tmir = w("s12", "Mia", 2) - .1; cut(tmir, 540, 1100, 1.0); pop("#mir", tmir + .15, .3, "50% 50%"); FX += [("hit", tmir + .2, .8, .6)]; shake(tmir + .2, 8, 14)
twe = w("s12", "Von") - .1; cut(twe, 540, 1100, 1.0); cam(twe + .05, 540, 1000, 1.2, t["s13"] - twe, "none"); FX += [("riser", twe, .3, 1.0)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(twe + .3)});')
# s13
t13 = t["s13"]; cut(t13, 540, 1100, 1.1); cam(t13 + .05, 540, 1100, 1.2, 1.5, "none"); FX += [("whoosh", t13, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t13 + .3)});')
tdn13 = w("s13", "dann") - .1
cut(tdn13, 270, 1100, 1.5); cam(tdn13 + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", tdn13, .3, .4)]

J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);') if BLINK else None

sets = [("SPLIT", 0, c1), ("STADT", c1, t2), ("SPLIT", t2, t3), ("BUS", t3, t4), ("KRAUSE", t4, tbm), ("BM", tbm, t5), ("KAPUZE", t5, tmia), ("MIAS", tmia, t6),
        ("BUS2", t6, t7), ("KLASSE", t7, tdt), ("STIRN", tdt, tbf), ("BENW", tbf, t8), ("KRAUSEF", t8, t9), ("SINK", t9, tda), ("MIA", tda, t11),
        ("ZAHL", t11, tgw), ("ZWEI", tgw, tdn), ("SQUINT", tdn, tda2), ("ZAHL", tda2, t12), ("MIAG", t12, thz), ("HERZ", thz, tmir), ("MIR", tmir, twe), ("FRAGE", twe, t13),
        ("CTA", t13, tdn13), ("LOOP", tdn13, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"ÜBER 1× PRO WOCHE = {R}STIRN{X}"), (t2, f"ICH {R}5×{X} | MIA {G_}0×{X}"), (t3, "MEIN GEHEIMNIS 🤫"), (t4, "HERR KRAUSE 📖"), (tbm, "BÜRGERMEISTER 🐶"),
        (t5, "KAPUZE · JEDEN TAG"), (tmia, f"MIA: {G_}0×{X} ABGESCHRIEBEN"), (t6, "IM BUS · HEUTE"), (t7, "KLASSENZIMMER 😳"), (tdt, f"{R}7×8=65{X} 😬"), (t8, "HERR KRAUSE FRAGT …"),
        (t9, "IM BODEN VERSINKEN 🫠"), (t10, "MIA …"), (t11, f"MIA: {R}7×8=65{X}"), (tdn, "WER MACHT SO EINEN FEHLER?"), (tda2, "ERSTER BUCHSTABE: I"),
        (t12, "I = ICH 💔"), (twe, "DEINE ANTWORT 👇"), (t13, "SCHREIB „TEIL 2“ 👇")]
HOT = {"MIA", "BEN", "KRAUSE", "BÜRGERMEISTER", "STIRN", "KAPUZE", "BUS", "ZAHLENDREHER", "I", "HERZ", "TEIL", "ABSCHREIBEN", "ABGESCHRIEBEN", "WUFF", "LÖSUNGSHEFT", "NAME", "GEHEIMNIS", "EINS"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
