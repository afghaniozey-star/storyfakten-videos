"""STORY „In dieser Stadt …“ – „Ladekabel-Stadt“, TEIL 1: Jeder darf nur 1 Ladekabel besitzen, ein verliehenes Kabel kommt nie wieder zurück.
Aufruf: /usr/bin/python3 tools/ladekabel1.py  (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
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
# ---------- Ladekabel-Stadt: Kabel, Handy, Schublade ----------
YEL = "#ffd166"
def cable(uid, x, y, s=1.0, col=YEL, rot=0, vis=True, w=130):
    p = f"M{-w} 10 Q{-w // 2} -90 0 0 T{w} -10"
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="{p}" stroke="#111" stroke-width="26" fill="none" stroke-linecap="round"/>'
            f'<path d="{p}" stroke="{col}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<rect x="{-w - 34}" y="-12" width="44" height="44" rx="8" fill="#e9ecef" stroke="#111" stroke-width="6"/><rect x="{w - 10}" y="-32" width="48" height="40" rx="8" fill="#e9ecef" stroke="#111" stroke-width="6"/>'
            f'<rect x="{w + 38}" y="-26" width="22" height="28" rx="4" fill="#adb5bd" stroke="#111" stroke-width="5"/></g>')
CAB_HAND = f'<g transform="translate(200 -340) rotate(-70) scale(.38)">{cable("x", 0, 0, 1.0, vis=True).replace(chr(34) + "x" + chr(34), chr(34) + "xh" + chr(34))}</g>'
def phone_small(pct="1%"):
    return ('<g transform="translate(196 -330)"><rect x="-30" y="-56" width="60" height="104" rx="12" fill="#222" stroke="#111" stroke-width="4"/><rect x="-22" y="-46" width="44" height="80" rx="6" fill="#2b2d42"/>'
            f'<rect x="-14" y="-38" width="28" height="12" rx="3" fill="#e63946"/><text x="0" y="12" text-anchor="middle" style="font:900 22px {FONT};fill:#e63946">{pct}</text></g>')
def bigphone(uid, x, y, s=1.0, pct="1%"):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><rect x="-230" y="-380" width="460" height="760" rx="60" fill="#222" stroke="#111" stroke-width="10"/>'
            '<rect x="-200" y="-340" width="400" height="680" rx="36" fill="#14213d"/>'
            '<rect x="-90" y="-250" width="180" height="90" rx="16" fill="none" stroke="#fff" stroke-width="10"/><rect x="90" y="-224" width="14" height="38" rx="5" fill="#fff"/>'
            f'<rect id="{uid}-bar" x="-80" y="-240" width="30" height="70" rx="8" fill="#e63946"/>'
            f'<text id="{uid}-t" x="0" y="130" text-anchor="middle" style="font:900 190px {FONT};fill:#e63946;stroke:#111;stroke-width:6px;paint-order:stroke">{pct}</text></g>')
def hands(uid, x, y, s):  # kleine Bittsteller (Kabel-Frage)
    return fig(tiny(uid, int(uid[-1]), "happy", ("out", "down")), x, y, s)
def drawer_unit(open_=False):
    return ('<rect x="590" y="900" width="420" height="560" rx="16" fill="#9c6644" stroke="#111" stroke-width="8"/><rect x="590" y="900" width="420" height="40" rx="12" fill="#b08968" stroke="#111" stroke-width="6"/>'
            '<rect x="620" y="980" width="360" height="200" rx="10" fill="#7f5539" stroke="#111" stroke-width="6"/><rect x="760" y="1060" width="80" height="26" rx="10" fill="#ffd166" stroke="#111" stroke-width="4"/>'
            '<rect x="620" y="1220" width="360" height="200" rx="10" fill="#7f5539" stroke="#111" stroke-width="6"/><rect x="760" y="1300" width="80" height="26" rx="10" fill="#ffd166" stroke="#111" stroke-width="4"/>')
def stickers(uid, x, y, s=1.0, txt_="?", sub="EIGENTUM VON"):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})" opacity="1"><rect x="-300" y="-170" width="600" height="340" rx="30" fill="#fff" stroke="#111" stroke-width="10" transform="rotate(-3)"/>'
            f'<text x="0" y="-70" text-anchor="middle" transform="rotate(-3)" style="font:900 62px {FONT};fill:#555">{sub}</text>'
            f'<text id="{uid}-t" x="0" y="90" text-anchor="middle" transform="rotate(-3)" style="font:900 170px {FONT};fill:#c1121f">{txt_}</text></g>')
CROWD_ = [("#3d2b1f", "mann"), ("#f4d35e", "lena"), ("#e76f51", "mia")]

S = {}; FX = []
# --- SPLIT: links ICH 5 (rot, Handy 1%), rechts OMA 1 (Kabel seit 2012)
def split(sfx):
    L = (street_bg() + fig(ich_(f"i{sfx}", "panic", arm=("down", "front"), extra=phone_small()), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 5, .85, "VERLIEHEN") +
         sign(f"zr{sfx}", 270, 1730, 480, 130, ["0 ZURÜCK"], col="#e63946", fg="#fff", size=64))
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffd6a5') +
          fig(oma_(f"o{sfx}", "happy", arm=("down", "front"), extra=CAB_HAND.replace('"xh"', f'"xh{sfx}"')), 810, 1500, 1.15) + zahl(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, 1, .85, "SEIT 2012") +
          sign(f"zs{sfx}", 810, 1730, 480, 130, ["1 KABEL ✔"], col="#2dc653", fg="#111", size=60))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- STADT (s1): Passanten, je 1 Kabel
S["STADT"] = street_bg() + "".join(fig(person(f"t1{k}", ("mann", "lena", "oma", "ich", "mia")[k], ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#e76f51")[k], ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b")[k],
                                           exprs=("happy",), start="happy", arm=("down", "front"), extra=f'<g transform="translate(196 -340) rotate(-60) scale(.36)">{cable("c" + str(k), 0, 0)}</g>'), 130 + k * 205, 1880, .58) +
                                      sign(f"n1{k}", 130 + k * 205, 1450, 130, 130, ["1"], col="#f8f9fa", size=100) for k in range(5))
# --- NEIN (s3): ich verleiht, Schlange wartet
S["NEIN"] = (street_bg() + fig(ich_("i3", "happy", arm=("front", "front"), extra=CAB_HAND.replace('"xh"', '"xh3"')), 270, 1550, 1.3) +
             "".join(fig(tiny(f"q{k}", k + 1, "happy", ("out", "down")), 650 + k * 190, 1700 - k * 40, .7 - k * .06) for k in range(3)) +
             bubble("bq", ["HAST DU MAL", "EIN KABEL?"], 740, 940, 640, tail=(0, 1), size=70))
S["AKKU"] = (room_bg("#2b2d42", "#3d405b", win=False) + bigphone("bp3", 540, 1000, 1.2) + sign("lowb", 540, 1560, 760, 170, ["IMMER 1 %"], col="#e63946", fg="#fff", size=100, vis=False, rot=-3))
# --- BEN (s4)
S["BEN"] = (street_bg() + fig(ben("b4", "smug", arm=("front", "hip"), extra=CAB_HAND.replace('"xh"', '"xh4"')), 700, 1550, 1.3) + fig(ich_("i4", "sad", arm=("down", "down")), 230, 1650, 1.05) +
            sign("kurz", 700, 760, 760, 160, ["NUR KURZ!"], col="#fff", size=100, vis=False, rot=-4) +
            '<g id="mai" opacity="0" transform="translate(300 880) rotate(5)"><rect x="-190" y="-130" width="380" height="260" rx="18" fill="#fff" stroke="#111" stroke-width="8"/><rect x="-190" y="-130" width="380" height="80" rx="18" fill="#e63946" stroke="#111" stroke-width="8"/>' +
            txt(0, -68, "MAI", 66, "#fff") + txt(0, 70, "5.", 150, "#111") + '</g>')
# --- KRAUSE (s5): 12 Kabel
cabs = "".join(cable(f"kc{k}", 130 + (k % 4) * 270, 600 + (k // 4) * 170, .55, ("#ffd166", "#4cc9f0", "#ff8fab", "#95d5b2", "#ffffff", "#ffb703")[k % 6], rot=(-1) ** k * 6) for k in range(12))
S["KRAUSE"] = (room_bg("#e9f5db", "#b08968", win=False) + '<rect x="40" y="440" width="1000" height="640" rx="20" fill="#7f5539" stroke="#111" stroke-width="10"/>' + cabs +
               fig(krause_("k5", "smug", arm=("down", "front")), 540, 1750, 1.35) + zahl("zk", 540, ZY(1750, 1.35) + 20, 12, .8, "") +
               sign("bew", 540, 540, 880, 200, ["BEWEISMITTEL"], col="#e63946", fg="#fff", size=104, vis=False, rot=-5))
# --- BAHNHOF (s6)
S["BAHNHOF"] = (street_bg(night=True) + '<rect x="40" y="1020" width="500" height="80" rx="10" fill="#fff" stroke="#111" stroke-width="6"/>' + txt(290, 1085, "BAHNHOF", 62) +
                fig(bgm_("bm6", "smug", arm=("front", "hip")), 380, 1650, 1.3) + bubble("bps", ["PSSST …", "KABEL?"], 700, 1020, 560, tail=(-1, 1), size=84) +
                sign("e10", 760, 1450, 420, 190, ["10 €"], col=YEL, size=130, vis=False, rot=6))
# --- VERSCHWINDEN (s7)
S["WEG"] = ('<rect width="1080" height="1920" fill="#14213d"/><rect y="1300" width="1080" height="620" fill="#0b132b"/>' +
            "".join(cable(f"vc{k}", 200 + (k % 3) * 340, 760 + (k // 3) * 340, .9, ("#ffd166", "#4cc9f0", "#ff8fab", "#95d5b2", "#ffffff")[k], rot=(-1) ** k * 8) for k in range(5)) +
            sign("fragez", 540, 1500, 360, 360, ["?"], col="#fff", size=300, vis=False, rot=-6))
# --- MARKT (s8)
S["MARKT"] = (street_bg() + fig(ich_("i8", "panic", arm=("up", "up")), 260, 1700, 1.2) + bigphone("bp8", 760, 1230, .9, "1%") +
              sign("off", 540, 700, 900, 220, ["OFFLINE ✖"], col="#111", fg="#e63946", size=120, vis=False, rot=-3))
# --- OMA / Kommode (s9)
S["OMA9"] = (room_bg("#fff0db", "#c8a27c") + drawer_unit() + fig(oma_("o9", "happy", arm=("down", "out")), 330, 1750, 1.35) +
             '<g id="ichrun">' + fig(ich_("i9", "panic", arm=("down", "down")), 130, 1750, 1.0) + '</g>')
S["SCHUB"] = (room_bg("#fff0db", "#c8a27c", win=False) + '<rect x="40" y="560" width="1000" height="820" rx="30" fill="#7f5539" stroke="#111" stroke-width="12"/><rect x="90" y="610" width="900" height="720" rx="20" fill="#5e3a22"/>' +
              cable("gk", 540, 1100, 2.0, YEL) + '<g id="stk" opacity="0">' + stickers("stkr", 540, 760, .8) + '</g>')
S["NAME"] = (room_bg("#fff0db", "#c8a27c", win=False) + stickers("nm", 540, 900, 1.45, "?") + cable("gk2", 540, 1500, 1.5, YEL))
# --- ZWEI / RÜCKBLICK (s12)
S["ZWEI"] = (room_bg("#fff0db", "#c8a27c") + fig(ich_("i12", "shock", arm=("up", "up")), 280, 1900, 1.2) + fig(oma_("o12", "happy", arm=("down", "front"), extra=CAB_HAND.replace('"xh"', '"xh12"')), 810, 1900, 1.2) +
            sign("mk", 540, 700, 900, 230, ["MEIN KABEL!"], col="#fff", size=120, rot=-3))
S["RUECK"] = ('<rect width="1080" height="1920" fill="#ffe8a3"/>' + '<rect y="1250" width="1080" height="670" fill="#e0b88a"/>' +
              fig(ich_("i12b", "happy", arm=("front", "down"), extra=CAB_HAND.replace('"xh"', '"xh12b"')), 270, 1850, .8) + fig(oma_("o12b", "laugh", arm=("down", "out")), 800, 1850, 1.1) +
              sign("j12", 540, 520, 760, 260, ["2012"], col="#fff", size=180, rot=-3) + sign("f5", 270, 1000, 400, 130, ["ICH: 5"], col=YEL, size=76, rot=4))
# --- OMA lächelt (s13)
S["OMAL"] = (room_bg("#fff0db", "#c8a27c") + fig(oma_("o13", "laugh", arm=("down", "front")), 540, 2050, 1.7) +
             bubble("ba", ["NUR KURZ,", "HAST DU", "GESAGT!"], 540, 600, 700, tail=(0, 1), size=84) + bubble("bb2", ["DU KANNST ES", "JEDERZEIT", "BESUCHEN!"], 540, 600, 760, tail=(0, 1), size=80))
S["ENDE"] = (room_bg("#fff0db", "#c8a27c") + fig(ich_("i14", "sad", arm=("down", "down")), 260, 1880, 1.1) + fig(oma_("o14", "grin", arm=("down", "front")), 820, 1880, 1.1) +
             cable("gk3", 540, 1500, 1.2, YEL) + sign("mko", 540, 880, 900, 270, ["MEIN KABEL", "LIEGT BEI OMA"], col="#fff", size=90))
S["FRAGE"] = (room_bg("#fff0db", "#c8a27c") + fig(oma_("o15", "happy", arm=("down", "front")), 230, 1880, .95) + fig(ich_("i15", "panic", arm=("up", "up")), 850, 1880, .95) +
              sign("fr", 540, 820, 900, 330, ["WO IST", "DEIN KABEL?"], col="#fff", size=100))
S["CTA"] = (street_bg() + fig(ich_("i16", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=YEL, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ICH 5 | OMA 1 ab 0,0 s
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Und") - .05, 2)
cut(c1, 540, 1500, 1.25); cam(c1 + .05, 540, 1450, 1.0, 1.4, "power1.out"); FX += [("whoosh", c1, .3, .4)]
tsa = w("s1", "nie") - .1; cam(tsa, 540, 1500, 1.35, 2.0, "none")
# s2 Split
t2 = t["s2"]; cut(t2, 270, 1000, 1.45); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "fünf") + .2, .4, .4)]
tom = w("s2", "Meine") - .15
cut(tom, 810, 1000, 1.45); FX += [("swoosh", tom, .4, .4), ("chime", w("s2", "Seit"), .4, .4)]
cut(w("s2", "Seit") + .6, 540, 960, 1.0)
# s3 Nein sagen / Akku
t3 = t["s3"]; cut(t3, 400, 1250, 1.2); cam(t3 + .05, 450, 1200, 1.4, 2.0, "none"); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#bq", { opacity: 0 }, 0);'); pop("#bq", w("s3", "Nein") - 1.2, .25, "50% 50%"); FX += [("pop", w("s3", "Nein") - 1.2, .4, .3)]
tak = w("s3", "Und") - .1; cut(tak, 540, 1000, 1.0); FX += [("whoosh", tak, .3, .4)]
J.append('tl.set("#lowb", { opacity: 0 }, 0);'); pop("#lowb", w("s3", "immer") - .05, .3, "50% 50%"); FX += [("hit", w("s3", "immer"), .6, .6)]
blink("#bp3-bar", w("s3", "immer"), 7, .15, .2)
# s4 Ben
t4 = t["s4"]; cut(t4, 560, 1250, 1.15); FX += [("whoosh", t4, .3, .4)]
tku = w("s4", "Nur") - .1; cut(tku, 700, 1000, 1.4); pop("#kurz", tku + .1, .3, "50% 50%"); FX += [("boing", tku + .1, .45, .3)]
tma = w("s4", "Mai") - .25; hide("#kurz", tma, .08); cut(tma, 300, 1100, 1.35); pop("#mai", tma + .1, .3, "50% 50%"); FX += [("klong", tma + .2, .5, .5)]
J.append('tl.set("#kurz", { opacity: 0 }, 0);'); J.append('tl.set("#mai", { opacity: 0 }, 0);')
# s5 Krause
t5 = t["s5"]; cut(t5, 540, 1150, 1.1); cam(t5 + .05, 540, 1100, 1.25, 1.5, "none"); FX += [("whoosh", t5, .3, .4)]
tbw = w("s5", "Beweismittel") - .15; J.append('tl.set("#bew", { opacity: 0 }, 0);'); pop("#bew", tbw, .25, "50% 50%"); cut(tbw, 540, 1000, 1.2); FX += [("hit", tbw + .1, .8, .7)]; shake(tbw + .1, 8, 14)
# s6 Bahnhof
t6 = t["s6"]; cut(t6, 450, 1250, 1.1); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#bps", { opacity: 0 }, 0);'); tps = w("s6", "Pssst") - .1; pop("#bps", tps, .25, "50% 50%"); cut(tps, 540, 1150, 1.25); FX += [("pop", tps, .45, .3)]
tz = w("s6", "Zehn") - .1; J.append('tl.set("#e10", { opacity: 0 }, 0);'); pop("#e10", tz, .3, "50% 50%"); cut(tz, 640, 1250, 1.3); FX += [("chime", tz, .4, .5)]
tpo = w("s6", "Polizei") - .3; cut(tpo, 450, 1250, 1.0); FX += [("tick", tpo, .3, .5)]
# s7 Verschwinden
t7 = t["s7"]; cut(t7, 540, 1000, 1.0); cam(t7 + .05, 540, 1000, 1.15, 2.5, "none"); FX += [("whoosh", t7, .3, .4)]
tkn = w("s7", "Keiner") - .1
for k in range(5): J.append(f'tl.to("#vc{k}", {{ y: -1500, rotation: {(-1) ** k * 90}, opacity: 0, duration: .8, ease: "power2.in" }}, {F(tkn + k * .1)});')
FX += [("swoosh", tkn, .5, .5), ("riser", tkn, .3, 1.0)]
J.append('tl.set("#fragez", { opacity: 0 }, 0);'); twh = w("s7", "wohin") - .1; pop("#fragez", twh, .3, "50% 50%"); FX += [("hit", twh, .6, .6)]; shake(twh, 8, 14)
# s8 Marktplatz
t8 = t["s8"]; cut(t8, 540, 1250, 1.05); FX += [("whoosh", t8, .3, .4)]
tp8 = w("s8", "Handy") - .1; cut(tp8, 760, 1150, 1.35)
tda = w("s8", "Dann") - .1; cut(tda, 540, 1100, 1.2)
settext("bp8-t", tda + .3, "0%", "1%"); FX += [("klong", tda + .3, .5, .5)]; shake(tda + .3, 8, 14)
J.append('tl.set("#off", { opacity: 0 }, 0);'); tof = w("s8", "offline") - .15; pop("#off", tof, .3, "50% 50%"); cut(tof, 540, 1000, 1.0); FX += [("hit", tof, .8, .7)]
# s9 zu Oma, Schublade
t9 = t["s9"]; cut(t9, 330, 1250, 1.1); FX += [("whoosh", t9, .3, .4)]
J.append(f'tl.fromTo("#ichrun", {{ x: -500 }}, {{ x: 0, duration: .5, ease: "power2.out", immediateRender: false }}, {F(t9)});')
tei = w("s9", "Einzige") - .1; cut(tei, 540, 1150, 1.2); FX += [("chime", tei, .4, .5)]
tsl = w("s9", "Schublade") - .1; cut(tsl, 760, 1100, 1.5); FX += [("klong", tsl + .2, .4, .6)]
# s10 Schublade offen
t10 = t["s10"]; cut(t10, 540, 1050, 1.0); cam(t10 + .05, 540, 1050, 1.3, 2.0, "none"); FX += [("riser", t10, .3, 1.2)]
J.append('tl.set("#stk", { opacity: 0 }, 0);'); tau = w("s10", "Aufkleber") - .1; pop("#stk", tau, .3, "50% 50%"); cut(tau, 540, 900, 1.3); FX += [("pop", tau, .45, .3)]
tvb = w("s10", "verblasst") - .5; cam(tvb, 540, 760, 1.6, .9, "power1.in"); FX += [("wirbel", tvb, .55, min(3.0, t["s11"] - tvb + .4))]
# s11 Name
t11 = t["s11"]; cut(t11, 540, 900, 1.0); FX += [("hit", t11, .8, .8)]; shake(t11 + .05, 8, 16)
tla = w("s11", "ganz") - .1; settext("nm-t", tla + .25, "L …", "?"); FX += [("tick", tla + .25, .35, .6)]
tle = w("s11", "Leo") - .05; settext("nm-t", tle, "LEO", "L …"); FX += [("hit", tle, .8, .8), ("chime", tle, .4, .5)]; shake(tle, 8, 14); cut(tle, 540, 950, 1.25)
tdas = w("s11", "Das") - .1; cut(tdas, 540, 1300, 1.2); FX += [("boing", tdas, .4, .3)]
# s12 mein Kabel / Rückblick
t12 = t["s12"]; cut(t12, 540, 900, 1.0); cam(t12 + .05, 540, 900, 1.15, 1.2, "none"); FX += [("boing", t12 + .1, .4, .3)]; J.append('tl.set("#mk", { opacity: 1 }, 0);')
trb = w("s12", "Ich") - .1; cut(trb, 540, 1000, 1.0); FX += [("whoosh", trb, .3, .4)]
tj = w("s12", "Zweitausendzwölf") - .1; cut(tj, 540, 800, 1.3); FX += [("chime", tj, .4, .5)]
tfu = w("s12", "Ich", 2) - .1; cut(tfu, 270, 1250, 1.4); FX += [("pop", tfu, .45, .3)]
# s13 Oma lächelt
t13 = t["s13"]; cut(t13, 540, 1250, 1.1); cam(t13 + .05, 540, 1250, 1.3, 1.8, "none"); FX += [("whoosh", t13, .3, .4)]
J.append('tl.set("#ba", { opacity: 0 }, 0); tl.set("#bb2", { opacity: 0 }, 0);')
tnu = w("s13", "Nur") - .1; pop("#ba", tnu, .25, "50% 50%"); FX += [("pop", tnu, .45, .3)]
tdu = w("s13", "Du") - .1; hide("#ba", tdu, .05); pop("#bb2", tdu + .05, .25, "50% 50%"); cut(tdu, 540, 1150, 1.0); FX += [("boing", tdu + .05, .45, .3)]
# s14 Ende
t14 = t["s14"]; cut(t14, 540, 1100, 1.0); cam(t14 + .05, 540, 1100, 1.08, 1.5, "none"); FX += [("klong", t14 + .2, .5, .6)]
tun = w("s14", "Und") - .1; cut(tun, 540, 1500, 1.4); FX += [("hit", tun, .8, .7)]; shake(tun, 8, 14)
J.append(f'tl.to("#gk3", {{ rotation: 8, duration: .2, yoyo: true, repeat: 5, svgOrigin: "540 1500" }}, {F(tun)});')
# s15 Frage
t15 = t["s15"]; cut(t15, 540, 1000, 1.1); cam(t15 + .05, 540, 1000, 1.25, 1.5, "none"); FX += [("whoosh", t15, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t15 + .2)});')
# s16 CTA
t16 = t["s16"]; cut(t16, 540, 960, 1.0); FX += [("whoosh", t16, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t16 + .3)});')
tdn = w("s16", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);') if BLINK else None

sets = [("SPLIT", 0, c1), ("STADT", c1, t2), ("SPLIT", t2, t3), ("NEIN", t3, tak), ("AKKU", tak, t4), ("BEN", t4, t5), ("KRAUSE", t5, t6), ("BAHNHOF", t6, t7), ("WEG", t7, t8),
        ("MARKT", t8, t9), ("OMA9", t9, t10), ("SCHUB", t10, t11), ("NAME", t11, t12), ("ZWEI", t12, trb), ("RUECK", trb, t13), ("OMAL", t13, t14), ("ENDE", t14, t15),
        ("FRAGE", t15, t16), ("CTA", t16, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"NUR {R}1 KABEL{X} PRO PERSON"), (t2, f"ICH: {R}5 WEG{X}, 0 ZURÜCK"), (tom, f"OMA: {G_}1 KABEL{X} SEIT 2012"), (t3, "MEINE SCHWÄCHE 😬"), (tak, f"AKKU: IMMER {R}1 %{X}"),
        (t4, "KUMPEL BEN 📅"), (t5, "HERR KRAUSE 🔌"), (t6, "AM BAHNHOF 🤫"), (t7, "VERLIEHEN = WEG 🌀"), (t8, "MARKTPLATZ · HEUTE"), (t9, "BEI OMA"), (t10, "DIE SCHUBLADE …"),
        (t11, "EIGENTUM VON: ?"), (t12, f"{R}MEIN{X} KABEL!"), (trb, "ZURÜCK ZU 2012"), (t13, "OMA LÄCHELT 😊"), (t14, f"{R}0{X} ZURÜCK 💔"), (t15, "DEINE ANTWORT 👇"), (t16, "SCHREIB „TEIL 2“ 👇")]
HOT = {"OMA", "BEN", "KRAUSE", "BÜRGERMEISTER", "KABEL", "LADEKABEL", "SCHUBLADE", "LEO", "AUFKLEBER", "BEWEISMITTEL", "PSSST", "OFFLINE", "NIE", "TEIL", "ZURÜCK", "NAME", "MEIN", "MAI"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

# Untertitel-Lage anpassen (nicht auf Gesichter)
import re as _re
_c = open("compositions/caps.html", encoding="utf-8").read()
def _top(t0):
    if 24.5 <= t0 < 26.0 or 39.0 <= t0 < 40.4: return 1560
    if t16 <= t0 < tdn: return 1040
    if t0 >= tdn: return 1440
    return None
def _rep(m):
    tp = _top(float(m.group(2)))
    return m.group(0) if tp is None else f'<div id="{m.group(1)}" style="top:{tp}px" class="wd clip" data-start="{m.group(2)}"'
_c = _re.sub(r'<div id="(w\d+)" class="wd clip" data-start="([0-9.]+)"', _rep, _c)
open("compositions/caps.html", "w", encoding="utf-8").write(_c)
