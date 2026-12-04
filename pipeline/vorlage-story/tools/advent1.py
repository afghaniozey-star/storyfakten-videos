"""STORY „In dieser Stadt …“ – NEUE SERIE „Advents-Stadt“, TEIL 1: Man darf nur 1 Türchen pro Tag öffnen, wer mehr öffnet trägt die Zahl über dem Kopf.
Aufruf: /usr/bin/python3 tools/advent1.py (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py; Musik = assets/bgm.mp3)"""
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
    ns = str(n); big = isinstance(n, int) and n >= 2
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
# ---------- Mimik / Haare (wie profil1) ----------
FACES["smug"] = ('<path d="M-46 -6 H-14" stroke="#111" stroke-width="8" stroke-linecap="round"/>' + E(30, -5) +
                 '<path d="M-24 34 Q4 48 30 28" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
HAIR["hut"] = lambda c: '<path d="M-100 -30 V-90 L-80 -70 H80 L100 -90 V-30 Z" fill="#ccc"/><rect x="-140" y="-120" width="280" height="30" rx="10" fill="#111"/><rect x="-80" y="-250" width="160" height="140" rx="10" fill="#111"/><rect x="-80" y="-150" width="160" height="26" fill="#e63946"/>'
KR_ACC = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
CURLERS = "".join(f'<rect x="{x - 22}" y="-132" width="44" height="34" rx="12" fill="{c}" stroke="#111" stroke-width="4"/>' for x, c in ((-60, "#ff8fab"), (0, "#4cc9f0"), (60, "#ffd166")))
TIE = '<path d="M0 -296 L-18 -270 L0 -150 L18 -270 Z" fill="#2d6a4f" stroke="#111" stroke-width="4"/>'
SASH = '<path d="M-90 -290 L90 -80" stroke="#e63946" stroke-width="34"/><rect x="-24" y="-240" width="48" height="48" rx="24" fill="#ffd166" stroke="#111" stroke-width="4"/>'
CHOC = '<rect x="-34" y="30" width="68" height="22" rx="10" fill="#6f4e37"/><rect x="-60" y="34" width="22" height="14" rx="6" fill="#6f4e37"/><rect x="38" y="34" width="22" height="14" rx="6" fill="#6f4e37"/>'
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
def tiny(uid, k, ex="happy", arm=("down", "down")):
    hair = ("mann", "lena", "oma", "ich", "mia", "mann")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#e76f51", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)

# ---------- Adventskalender ----------
CW, CH, GX, GY = 130, 104, 14, 14
def calendar(uid, x, y, s=1.0, opened=(), empty=False):
    w_ = 4 * CW + 3 * GX; h_ = 6 * CH + 5 * GY; o = ""
    for k in range(24):
        c, r = k % 4, k // 4; dx = -w_ / 2 + c * (CW + GX); dy = -h_ / 2 + r * (CH + GY)
        col = ("#e63946", "#2dc653", "#ffbe0b", "#3a86ff")[(c + r) % 4]; op = k in opened
        o += (f'<g id="{uid}-d{k}" opacity="{0 if op else 1}"><rect x="{dx}" y="{dy}" width="{CW}" height="{CH}" rx="12" fill="{col}" stroke="#111" stroke-width="6"/>'
              f'<text x="{dx + CW / 2}" y="{dy + CH / 2 + 20}" text-anchor="middle" style="font:900 56px {FONT};fill:#fff;stroke:#111;stroke-width:5px;paint-order:stroke">{k + 1}</text></g>'
              f'<g id="{uid}-o{k}" opacity="{1 if op else 0}"><rect x="{dx}" y="{dy}" width="{CW}" height="{CH}" rx="12" fill="#3b1f0e" stroke="#111" stroke-width="6"/>'
              f'<rect x="{dx}" y="{dy}" width="{CW * .3:.0f}" height="{CH}" rx="12" fill="{col}" stroke="#111" stroke-width="5"/>'
              + ("" if empty else f'<text x="{dx + CW / 2 + 16}" y="{dy + CH / 2 + 22}" text-anchor="middle" style="font:400 56px \'Noto Color Emoji\'">🍫</text>') + '</g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}"><rect x="{-w_ / 2 - 30}" y="{-h_ / 2 - 80}" width="{w_ + 60}" height="{h_ + 110}" rx="30" fill="#8d5a2b" stroke="#111" stroke-width="8"/>'
            f'{txt(0, -h_ / 2 - 20, "ADVENT", 62, "#ffd166")}{o}</g></g>')
def opendoor(uid, k, t):
    J.append(f'tl.set("#{uid}-d{k}", {{ opacity: 0 }}, {F(t)}); tl.set("#{uid}-o{k}", {{ opacity: 1 }}, {F(t)}); tl.fromTo("#{uid}-o{k}", {{ scale: .3, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: .2, ease: "back.out(2.5)", immediateRender: false }}, {F(t)});')
def ZY_(fy, s): return fy - 680 * s

# ---------- Sets ----------
def split(sfx):
    L = street_bg() + fig(ich_(f"i{sfx}", "happy", arm=("down", "front"), head_acc=CHOC), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 6, .85, "ICH")
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffd6a5') +
          fig(oma_(f"o{sfx}", "laugh", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, 1, .85, "OMA"))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
S["KAL"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<rect x="0" y="{k * 80}" width="1080" height="40" fill="#fff" opacity=".03"/>' for k in range(24)) +
            calendar("kal", 540, 1060, 1.2) + sign("stopp", 540, 420, 700, 160, ["NUR 1 PRO TAG!"], col="#ffd166", size=80) +
            '<g id="kx" opacity="0"><rect x="150" y="1560" width="780" height="170" rx="30" fill="#e63946" stroke="#111" stroke-width="8"/>' + txt(540, 1680, "ZU VIELE! ✋", 100, "#fff") + '</g>')
NUMS = (1, 3, 2, 12, 1)
S["STADT"] = street_bg() + "".join(fig(tiny(f"t1{k}", k, ("happy", "neutral", "panic", "happy", "shock")[k]), 130 + k * 205, 1880, .58) + zahl(f"z1{k}", 130 + k * 205, ZY(1880, .58), NUMS[k], .5) for k in range(5))
S["ICH6"] = (room_bg("#ffe8d6", "#c8a27c", win=True) + calendar("kc", 250, 800, .6) + fig(ich_("i2", "happy", arm=("up", "up"), head_acc=CHOC), 700, 1750, 1.45) + zahl("z2", 700, ZY(1750, 1.45) + 40, 6, 1.0, vis=False))
S["SCHOKI"] = ('<rect width="1080" height="1920" fill="#fefae0"/>' + "".join(f'<rect x="{(k * 173) % 1060}" y="{(k * 97) % 1900}" width="18" height="18" rx="9" fill="#e9c46a" opacity=".5"/>' for k in range(40)) +
               txt(540, 900, "🍫", 520) + sign("sk", 540, 1250, 900, 330, ["SCHOKI VOR", "DEM FRÜHSTÜCK 😋"], col="#fff", size=88))
S["OMA1"] = (street_bg().replace('#8ecae6', '#ffd6a5') + fig(oma_("o2", "happy", arm=("down", "front")), 540, 1750, 1.45) + zahl("z2o", 540, ZY(1750, 1.45) + 40, 1, 1.0, vis=False))
S["BEN"] = (street_bg() + fig(ben("b3", "smug", arm=("hip", "hip")), 540, 1700, 1.35) + zahl("z3", 540, ZY(1700, 1.35) + 40, 2, 1.0, vis=False))
BD = ('<g id="bd-c"><rect x="-210" y="-260" width="420" height="520" rx="26" fill="#2dc653" stroke="#111" stroke-width="10"/>' + txt(0, 60, "2", 300, "#fff") + '</g>'
      '<g id="bd-o" opacity="0"><rect x="-210" y="-260" width="420" height="520" rx="26" fill="#3b1f0e" stroke="#111" stroke-width="10"/><path d="M-210 -260 L-80 -210 V210 L-210 260 Z" fill="#2dc653" stroke="#111" stroke-width="8"/>' + txt(60, 40, "🍫", 220) + '</g>')
S["TUER"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + f'<g transform="translate(540 900)" id="bdw">{BD}</g>' + sign("bds", 540, 1400, 860, 160, ["VON ALLEIN! 🚪"], col="#fff", size=90))
S["KRAUSE"] = (room_bg("#e9f5db", "#b08968", win=False) + fig(krause_("k4", "smug", arm=("down", "front")), 500, 1750, 1.45) + zahl("z4", 500, ZY(1750, 1.45) + 40, 12, 1.0, vis=False) +
               bubble("bub4", ["ICH PRÜFE NUR,", "OB DIE TÜRCHEN", "SICHER SIND!"], 760, 560, 700, tail=(-1, 1), size=62) + f'<g id="lupe" opacity="0">{txt(820, 1300, "🔍", 260)}</g>')
S["RATHAUS"] = ('<rect width="1080" height="1920" fill="#8ecae6"/><rect x="60" y="560" width="960" height="700" fill="#f8f9fa" stroke="#111" stroke-width="8"/><path d="M40 570 L540 380 L1040 570 Z" fill="#ced4da" stroke="#111" stroke-width="8"/>' +
                "".join(f'<rect x="{120 + k * 230}" y="640" width="70" height="560" fill="#e9ecef" stroke="#111" stroke-width="5"/>' for k in range(4)) + txt(540, 530, "RATHAUS", 64) +
                '<rect y="1260" width="1080" height="660" fill="#adb5bd"/>' + fig(bgm_("bm5", "smug", arm=("up", "front")), 540, 1500, 1.15) +
                '<rect x="300" y="1390" width="480" height="530" rx="16" fill="#6b4226" stroke="#111" stroke-width="8"/>' + zahl("z5", 540, ZY(1500, 1.15) - 60, 24, 1.0, vis=False))
S["KALFULL"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + calendar("kf", 540, 1000, 1.3, empty=False) + sign("kfs", 540, 330, 760, 160, ["ALLE 24 OFFEN!"], col="#ffd166", size=80))
DOG = ('<g transform="translate(560 1850)"><ellipse cx="0" cy="10" rx="300" ry="30" fill="#000" opacity=".2"/><rect x="-240" y="-240" width="480" height="230" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/>'
       '<rect x="-210" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/><rect x="150" y="-30" width="60" height="50" rx="10" fill="#d4a373" stroke="#111" stroke-width="6"/>'
       '<rect x="-300" y="-500" width="300" height="290" rx="60" fill="#d4a373" stroke="#111" stroke-width="8"/><rect x="-340" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/><rect x="-30" y="-500" width="70" height="160" rx="30" fill="#7f5539" stroke="#111" stroke-width="6"/>'
       + E(-200, -380, 14) + E(-100, -380, 14) + '<rect x="-180" y="-330" width="60" height="40" rx="16" fill="#111"/><path d="M-170 -270 Q-150 -240 -130 -270" stroke="#111" stroke-width="6" fill="none"/><rect x="-170" y="-262" width="34" height="44" rx="14" fill="#ff5d8f" stroke="#111" stroke-width="4"/>'
       '<path d="M240 -200 Q330 -260 300 -340" stroke="#111" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M240 -200 Q330 -260 300 -340" stroke="#d4a373" stroke-width="28" fill="none" stroke-linecap="round"/></g>')
S["HUND"] = ('<rect width="1080" height="1920" fill="#fefae0"/>' + "".join(f'<rect x="{(k * 173) % 1060}" y="{(k * 97) % 1900}" width="18" height="18" rx="9" fill="#e9c46a" opacity=".5"/>' for k in range(40)) +
             '<rect y="1760" width="1080" height="160" fill="#90be6d"/>' + DOG +
             f'<g id="dcard" transform="translate(700 620) rotate(6)"><rect x="-260" y="-170" width="520" height="340" rx="34" fill="#fff" stroke="#111" stroke-width="8"/>{txt(0, -60, "🐶 KALENDER", 66)}{txt(0, 40, "🦴 🦴 🦴 🦴", 70, "#e63946")}{txt(0, 125, "MIT LECKERLIS", 48, "#555")}</g>')
S["REGEL"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<rect x="0" y="{k * 80}" width="1080" height="40" fill="#fff" opacity=".03"/>' for k in range(24)) +
              zahl("rg1", 540, 440, 1, .7) + '<g id="rgt1" opacity="0">' + txt(540, 590, "1 = ERLAUBT ✔", 60, "#fff") + '</g>' + zahl("rg2", 540, 770, 2, .7, vis=False) +
              '<g id="rgt2" opacity="0">' + txt(540, 920, "AB 2: ROT", 60, "#ff4d5a") + '</g>' + zahl("rg3", 540, 1450, 10, .7, vis=False) + '<g id="rgt3" opacity="0">' + txt(540, 1600, "AB 10: BLINKT", 60, "#ff4d5a") + '</g>')
S["MUETZE"] = (street_bg() + fig(ich_("i7", "determined", arm=("down", "down"), head_acc=BEANIE.replace("{u}", "i7")), 540, 1600, 1.5) +
               '<g transform="translate(540 560)"><rect x="-460" y="-80" width="920" height="160" rx="30" fill="#fff" stroke="#111" stroke-width="7"/>' +
               "".join(f'<g transform="translate({-360 + k * 180} 0)">{txt(0, 22, d, 60)}<g id="tk{k}" opacity="0">{txt(42, -16, "✔", 56, "#2dc653")}</g></g>' for k, d in enumerate(("MO", "DI", "MI", "DO", "FR"))) + '</g>')
crowdM = "".join(f'<g id="hc{k}">' + fig(tiny(f"h{k}", k, "shock"), x, fy, s) + '</g>' for k, (x, fy, s) in enumerate(((120, 1900, .62), (330, 1820, .5), (760, 1820, .5), (960, 1900, .62), (230, 1450, .38), (850, 1450, .38))))
MARKT = ('<rect y="1000" width="1080" height="12" fill="#000" opacity=".2"/>' + "".join(f'<g transform="translate({150 + k * 390} 900)"><rect x="-110" y="-110" width="220" height="40" fill="{("#e63946", "#ffffff")[k % 2]}" stroke="#111" stroke-width="5"/><rect x="-100" y="-70" width="200" height="120" fill="#b08968" stroke="#111" stroke-width="5"/></g>' for k in range(3)))
S["MARKT"] = (street_bg() + MARKT + sign("mp", 540, 330, 760, 140, ["MARKTPLATZ"], col="#fff", size=80) + fig(ich_("i7b", "neutral", arm=("down", "down"), head_acc=BEANIE.replace("{u}", "i7b")), 540, 1500, 1.0) + crowdM + zahl("z7", 540, ZY(1500, 1.0) + 10, 6, 1.0, vis=False))
S["STARR"] = (street_bg() + MARKT + fig(ich_("i8", "panic", arm=("down", "down")), 540, 1500, 1.0) + zahl("z8", 540, ZY(1500, 1.0) + 10, 6, 1.0) + "".join(fig(tiny(f"s{k}", k + 1, "shock"), x, fy, s) for k, (x, fy, s) in enumerate(((120, 1900, .62), (330, 1820, .5), (760, 1820, .5), (960, 1900, .62)))))
S["RIESE"] = ('<rect width="1080" height="1920" fill="#8ecae6"/>' + "".join(f'<path d="M540 700 L{540 + 1500 * __import__("math").cos(k * .5236):.0f} {700 + 1500 * __import__("math").sin(k * .5236):.0f}" stroke="#ffb3b8" stroke-width="80"/>' for k in range(12)) +
              fig(ich_("i8b", "panic", arm=("down", "down"), head_acc=CHOC), 540, 2350, 2.1) + zahl("z8b", 540, 560, 6, 1.9))
S["BENW"] = (street_bg() + fig(ben("b8", "shock", arm=("down", "mic")), 380, 2000, 1.5) + bubble("bub8", ["MANN, SECHS?", "DAS RIECHT NACH", "SCHOKI!"], 640, 640, 760, tail=(-1, 1), size=66) + zahl("z8c", 380, ZY(2000, 1.5), 2, .7))
S["OMA9"] = (street_bg() + fig(oma_("o9", "determined", arm=("mic", "mic")), 330, 1600, 1.35) + zahl("z9", 330, ZY(1600, 1.35) + 40, 1, .8) +
             "".join(f'<rect x="{k * 70}" y="1520" width="36" height="400" fill="#e9ecef" stroke="#111" stroke-width="4"/>' for k in range(16)) + '<rect y="1580" width="1080" height="30" fill="#e9ecef" stroke="#111" stroke-width="4"/>' +
             bubble("bub9", ["JUNGE, HAST DU", "WIEDER VOR DEM", "FRÜHSTÜCK", "GENASCHT?!"], 540, 440, 720, tail=(-1, 1), size=64) +
             '<g id="wv9" opacity="0">' + "".join(f'<path d="M{620 + k * 60} {1050 - k * 40} Q{680 + k * 70} {1150} {620 + k * 60} {1250 + k * 40}" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>' for k in range(3)) + '</g>')
S["SINK"] = (street_bg() + '<defs><clipPath id="clsink"><rect x="0" y="0" width="1080" height="1500"/></clipPath></defs>' +
             '<g clip-path="url(#clsink)"><g id="sk9">' + fig(ich_("i10", "panic", arm=("up", "up"), head_acc=CHOC), 540, 1650, 1.5) + zahl("z10", 540, ZY(1650, 1.5) + 40, 6, .9) + '</g></g>' +
             '<ellipse cx="540" cy="1500" rx="380" ry="60" fill="#495057" stroke="#111" stroke-width="7"/>')
S["HOME"] = (room_bg("#ffe8d6", "#c8a27c", win=True) + calendar("kh", 760, 760, .6) + fig(ich_("i10b", "hope", arm=("front", "front"), head_acc=CHOC), 330, 1750, 1.5))
S["KALLEER"] = ('<rect width="1080" height="1920" fill="#2b2d42"/>' + calendar("kl", 540, 1000, 1.35, opened=tuple(range(24)), empty=True) +
                f'<g id="leer" opacity="0"><rect x="120" y="1610" width="840" height="190" rx="36" fill="#e63946" stroke="#111" stroke-width="8" transform="rotate(-4 540 1700)"/>{txt(540, 1740, "LEER! 😱", 120, "#fff")}</g>')
S["DEZ"] = (room_bg("#ffe8d6", "#c8a27c", win=False) + fig(ich_("i12", "sad", arm=("down", "down"), head_acc=CHOC), 540, 1900, 1.5) + zahl("z12", 540, ZY(1900, 1.5) + 60, 24, .9, vis=False) +
            sign("dz", 540, 520, 900, 280, ["ERST ANFANG", "DEZEMBER ❄️"], col="#fff", size=90) + "".join(f'<rect x="{150 + k * 170}" y="1830" width="70" height="46" rx="8" fill="#adb5bd" stroke="#111" stroke-width="4" transform="rotate({(k * 37) % 40 - 20} {185 + k * 170} 1850)"/>' for k in range(6)))
S["FRAGE"] = (street_bg() + fig(ich_("i13", "panic", arm=("up", "up")), 230, 1880, .95) + fig(oma_("o13", "grin", arm=("down", "front")), 850, 1880, .95) +
              f'<g transform="translate(1000 1480) rotate(-8) scale(.45)">{calendar("kq", 0, 0, 1.0)}</g>' +
              sign("fr", 540, 780, 900, 420, ["WESSEN KALENDER", "ÖFFNE ICH", "MORGEN FRÜH?"], col="#fff", size=76))
S["CTA"] = (street_bg() + fig(ich_("i14", "grin", arm=("up", "front"), head_acc=CHOC), 540, 2150, 1.6) +
            sign("cta", 540, 760, 900, 470, ["FOLG MIR UND", "SCHREIB „TEIL 2“", "IN DIE KOMMENTARE,", "DANN KOMMT DIE", "FORTSETZUNG!"], col="#ffd166", size=66))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ICH 6 | OMA 1 ab 0,0 s, dann Kalender, dann Stadt mit Zahlen
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
tpro = w("s1", "pro") - .1; tmehr = w("s1", "mehr") - .1; tzahl = w("s1", "Zahl") - .1
cam(.5, 270, 1100, 1.25, tpro - .5, "none")
cut(tpro, 540, 1000, 1.0); FX += [("whoosh", tpro, .3, .4)]; cam(tpro + .05, 540, 950, 1.15, tmehr - tpro, "none")
opendoor("kal", 0, tpro + .2); FX += [("pop", tpro + .2, .5, .3)]
for k in (1, 2, 3, 4): opendoor("kal", k, tmehr + .25 + (k - 1) * .16); FX += [("pop", tmehr + .25 + (k - 1) * .16, .35, .3)]
J.append(f'tl.set("#kx", {{ opacity: 0 }}, 0);'); pop("#kx", tmehr + .85, .25, "50% 50%"); FX += [("klong", tmehr + .85, .45, .6)]
cut(tzahl, 540, 1750, 1.0); cam(tzahl + .05, 540, 1700, 1.25, t["s2"] - tzahl, "none"); FX += [("whoosh", tzahl, .3, .4)]
# s2 Ich 6 / Schoki / Oma 1
t2 = t["s2"]; tsk = w("s2", "Schoki") - .1; tom = w("s2", "Oma") - .1
cut(t2, 540, 1100, 1.0); FX += [("whoosh", t2, .3, .4)]
for k in range(6): opendoor("kc", k, w("s2", "sechs") + .1 + k * .13); FX += [("pop", w("s2", "sechs") + .1 + k * .13, .35, .3)]
tz2 = w("s2", "einmal") - .05; pop("#z2", tz2, .3, "50% 50%"); FX += [("hit", tz2, .6, .5)]; shake(tz2, 6, 12); expr("i2", "happy", "panic", tz2)
cut(tsk, 540, 900, 1.0); cam(tsk + .05, 540, 900, 1.2, tom - tsk, "none"); FX += [("chime", tsk + .1, .5, .8)]
cut(tom, 540, 1000, 1.0); FX += [("whoosh", tom, .3, .4)]; tei = w("s2", "eins.") - .1; pop("#z2o", tei, .3, "50% 50%"); FX += [("pop", tei, .4, .3)]; cam(tom + .05, 540, 900, 1.3, t["s3"] - tom, "none")
# s3 Ben 2 / Tür geht von allein auf
t3 = t["s3"]; cut(t3, 540, 1000, 1.0); FX += [("whoosh", t3, .3, .4)]
tzw = w("s3", "Zwei.") - .1; pop("#z3", tzw, .3, "50% 50%"); FX += [("hit", tzw, .6, .5)]; cut(tzw, 540, 800, 1.35)
tsw = w("s3", "schwört") - .1; cut(tsw, 540, 1000, 1.0); cam(tsw + .05, 540, 950, 1.2, w("s3", "allein") - tsw, "none"); wobble("#bdw", w("s3", "zweite"), 8, 6, .12, "rotation", "50% 50%")
tal = w("s3", "aufgegangen") - .05
J.append(f'tl.set("#bd-c", {{ opacity: 0 }}, {F(tal)}); tl.set("#bd-o", {{ opacity: 1 }}, {F(tal)}); tl.fromTo("#bd-o", {{ scale: .3, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: .25, ease: "back.out(2.5)", immediateRender: false }}, {F(tal)});')
FX += [("boing", tal, .5, .5)]
# s4 Krause 12
t4 = t["s4"]; cut(t4, 500, 1000, 1.0); FX += [("whoosh", t4, .3, .4)]
tz4 = w("s4", "Zwölf.") - .1; pop("#z4", tz4, .3, "50% 50%"); FX += [("hit", tz4, .6, .5)]; cut(tz4, 500, 800, 1.4)
tb4 = w("s4", "sagt,") + .05; J.append('tl.set("#bub4", { opacity: 0 }, 0);'); pop("#bub4", tb4, .25, "50% 50%"); FX += [("pop", tb4, .45, .3)]; cut(tb4 - .1, 600, 950, 1.1)
tl4 = w("s4", "prüft") - .1; pop("#lupe", tl4, .3, "50% 50%"); FX += [("blips", tl4, .3, .8)]
# s5 Bürgermeister 24 / Kalender / Hund
t5 = t["s5"]; cut(t5, 540, 1100, 1.2); cam(t5 + .05, 540, 950, 1.2, 1.5, "power2.out"); FX += [("whoosh", t5, .3, .4)]
tz5 = w("s5", "Vierundzwanzig!") - .1; pop("#z5", tz5, .3, "50% 50%"); FX += [("hit", tz5, .8, .6)]; shake(tz5, 8, 14)
tka = w("s5", "Kalender") - .3; cut(tka, 540, 1000, 1.0); FX += [("whoosh", tka, .3, .4)]
for k in range(24): opendoor("kf", k, tka + .3 + k * .05)
FX += [("blips", tka + .3, .4, 1.3)]
thd = w("s5", "Sein") - .1; cut(thd, 540, 1100, 1.0); pop("#dcard", thd + .3, .25, "50% 50%"); FX += [("pop", thd + .3, .45, .3)]
# s6 Regel
t6 = t["s6"]; cut(t6, 540, 960, 1.0); FX += [("whoosh", t6, .3, .4)]
te6 = w("s6", "Eins") ; J.append(f'tl.set("#rgt1", {{ opacity: 1 }}, {F(te6 + .1)});'); FX += [("pop", te6 + .1, .4, .3)]
tab = w("s6", "Ab") - .1; pop("#rg2", tab + .1, .25, "50% 50%"); J.append(f'tl.set("#rgt2", {{ opacity: 1 }}, {F(tab + .1)});'); FX += [("pop", tab + .1, .4, .3)]; cut(tab, 540, 900, 1.05)
tzb = w("s6", "zehn") - .1; pop("#rg3", tzb, .25, "50% 50%"); J.append(f'tl.set("#rgt3", {{ opacity: 1 }}, {F(tzb)});'); FX += [("blips", tzb, .3, .8)]; cut(tzb, 540, 1060, 1.1)
# s7 Mütze, jeden Morgen, rutscht runter
t7 = t["s7"]; cut(t7, 540, 1200, 1.1); FX += [("whoosh", t7, .3, .4)]
for k in range(5): J.append(f'tl.set("#tk{k}", {{ opacity: 1 }}, {F(w("s7", "Jeden") - .1 + k * .17)});')
FX += [("tick", w("s7", "Jeden") - .1, .4, 1.0)]
cut(w("s7", "Tief.") - .1, 540, 1000, 1.5); cut(w("s7", "Jeden") - .15, 540, 700, 1.0)
tab7 = w("s7", "Aber") - .1; cut(tab7, 540, 1150, 1.0); cam(tab7 + .05, 540, 1000, 1.5, w("s7", "runter,") - tab7, "power1.in")
trt = w("s7", "runter,") + .1
J.append(f'tl.to("#i7b-bean", {{ y: 260, rotation: 25, opacity: 0, duration: .4, ease: "power2.in" }}, {F(trt)});')
pop("#z7", trt + .3, .3, "50% 50%"); FX += [("swoosh", trt, .4, .4), ("hit", trt + .3, .7, .6)]; shake(trt + .3, 8, 14); expr("i7b", "neutral", "panic", trt + .3)
cut(w("s7", "mitten") - .1, 540, 1150, 1.05)
# s8 Alle starren / riesige 6 / Ben
t8 = t["s8"]; cut(t8, 540, 1100, 1.0); cam(t8 + .05, 540, 1050, 1.2, 1.2, "none")
tub = w("s8", "Über") - .1; cut(tub, 540, 960, 1.0); cam(tub + .05, 540, 800, 1.15, 2.0, "none"); FX += [("riser", tub, .35, 1.0)]
tbf = w("s8", "Ben") - .1; cut(tbf, 540, 960, 1.0); J.append('tl.set("#bub8", { opacity: 0 }, 0);'); pop("#bub8", tbf + .3, .25, "50% 50%"); FX += [("pop", tbf + .3, .4, .3)]
# s9 Oma ruft
t9 = t["s9"]; cut(t9, 400, 1200, 1.15); J.append('tl.set("#bub9", { opacity: 0 }, 0);')
tjg = w("s9", "Junge,") - .1; pop("#bub9", tjg, .25, "50% 50%"); J.append(f'tl.set("#wv9", {{ opacity: 1 }}, {F(tjg)}); tl.to("#wv9", {{ opacity: .2, duration: .12, yoyo: true, repeat: 15 }}, {F(tjg)});')
cut(tjg, 540, 960, 1.0); shake(w("s9", "genascht?"), 10, 18); FX += [("hit", w("s9", "genascht?"), .6, .6), ("boing", tjg, .4, .3)]
# s10 versinken / nach Hause
t10 = t["s10"]; cut(t10, 540, 1100, 1.1); J.append(f'tl.to("#sk9", {{ y: 900, duration: {F(w("s10", "renne") - t10 - .2)}, ease: "power1.in" }}, {F(t10 + .3)});'); FX += [("splat", t10 + .3, .35, .5)]
trn = w("s10", "renne") - .1; cut(trn, 540, 1200, 1.0); cam(trn + .05, 400, 1200, 1.3, t["s11"] - trn, "power1.inOut"); FX += [("whoosh", trn, .3, .4)]
# s11 Kalender leer
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); cam(t11 + .05, 540, 1000, 1.3, 1.5, "power1.in"); FX += [("whoosh", t11, .3, .4)]
tl11 = w("s11", "leer.") - .1; pop("#leer", tl11, .3, "50% 50%"); FX += [("hit", tl11, .9, .8), ("klong", tl11, .5, .8)]; shake(tl11, 8, 14)
cut(w("s11", "Alle") - .1, 540, 900, 1.1); FX += [("blips", w("s11", "Alle") - .1, .3, 1.0)]
# s12 Anfang Dezember
t12 = t["s12"]; cut(t12, 540, 1000, 1.0); cam(t12 + .05, 540, 1000, 1.2, 1.5, "none"); FX += [("boing", t12 + .1, .4, .3)]
pop("#z12", t12 + .6, .3, "50% 50%"); FX += [("hit", t12 + .6, .6, .5)]
# s13 Frage
t13 = t["s13"]; cut(t13, 540, 1100, 1.0); cam(t13 + .05, 540, 1000, 1.2, t["s14"] - t13, "none"); FX += [("riser", t13, .3, 1.0)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t13 + .3)});')
# s14 Aufruf, dann Loop aufs Split-Bild
t14 = t["s14"]; cut(t14, 540, 1100, 1.1); cam(t14 + .05, 540, 1100, 1.2, 1.5, "none"); FX += [("whoosh", t14, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t14 + .3)});')
tdn = w("s14", "Fortsetzung") - .1
cut(tdn, 270, 1100, 1.5); cam(tdn + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", tdn, .3, .4)]

# Dauer-Blinken aller Zahlen ab 10
J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);')

sets = [("SPLIT", 0, tpro), ("KAL", tpro, tzahl), ("STADT", tzahl, t2), ("ICH6", t2, tsk), ("SCHOKI", tsk, tom), ("OMA1", tom, t3), ("BEN", t3, tsw), ("TUER", tsw, t4),
        ("KRAUSE", t4, t5), ("RATHAUS", t5, tka), ("KALFULL", tka, thd), ("HUND", thd, t6), ("REGEL", t6, t7), ("MUETZE", t7, tab7), ("MARKT", tab7, t8), ("STARR", t8, tub),
        ("RIESE", tub, tbf), ("BENW", tbf, t9), ("OMA9", t9, t10), ("SINK", t10, trn), ("HOME", trn, t11), ("KALLEER", t11, t12), ("DEZ", t12, t13), ("FRAGE", t13, t14),
        ("CTA", t14, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"NUR {G_}1{X} TÜRCHEN PRO TAG"), (tpro, "1 TÜRCHEN = ERLAUBT ✔"), (tmehr, f"MEHR = {R}ZAHL ÜBERM KOPF{X}"), (t2, f"ICH {R}6{X} 🍫"), (tsk, "SCHOKI VOR DEM FRÜHSTÜCK"), (tom, f"OMA: {G_}1{X} 😇"),
        (t3, f"BEN: {R}2{X} 😎"), (t4, f"KRAUSE: {R}12{X}"), (t5, f"BÜRGERMEISTER: {R}24{X}"), (thd, "🐶 HAT AUCH EINEN"), (t6, f"AB 2 {R}ROT{X} · AB 10 BLINKT"), (t7, "MÜTZE · JEDEN MORGEN"),
        (tab7, "MÜTZE RUTSCHT 😳"), (t8, f"{R}6{X} ÜBERM KOPF"), (t9, "OMA: ERWISCHT!"), (t10, "NACH HAUSE 🏃"), (t11, "MEIN KALENDER …"), (t12, "24/24 OFFEN 😱"), (t13, "SCHREIB „TEIL 2“ 👇")]
HOT = {"SCHOKI", "TÜRCHEN", "OMA", "BEN", "KRAUSE", "BÜRGERMEISTER", "KALENDER", "LEER", "MÜTZE", "ROT", "BLINKT", "SECHS", "ZWEI", "ZWÖLF", "VIERUNDZWANZIG", "TEIL", "EINS", "FRÜHSTÜCK", "ZAHL", "DEZEMBER", "ERLAUBT"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
