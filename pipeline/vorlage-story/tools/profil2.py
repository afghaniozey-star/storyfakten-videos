"""STORY „In dieser Stadt …“ – Profil-Stadt TEIL 2 (Fortsetzung von profil1.py): Auflösung Mara besucht Bens Profil, neuer Twist trifft den Erzähler (Name unter meiner Zahl: MARA).
Aufruf: /usr/bin/python3 tools/profil2.py"""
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

# ---------- Teil 2: neue Bausteine ----------
def namebar(uid, word, x, y, s=1.0, vis=True):
    n = len(word); wd = n * 90 + 20
    boxes = "".join(f'<rect x="{-wd / 2 + 20 + k * 90}" y="22" width="70" height="66" rx="12" fill="#555"/>' for k in range(n))
    lets = "".join(f'<g id="{uid}-L{k}" opacity="0">{txt(-wd / 2 + 55 + k * 90, 82, ch, 66, "#ffd166")}</g>' for k, ch in enumerate(word))
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in"><rect x="{-wd / 2}" y="0" width="{wd}" height="110" rx="20" fill="#111" stroke="#fff" stroke-width="6"/>{boxes}{lets}</g></g></g>')
def letters(uid, t, n, gap=.14):
    for k in range(n): pop(f"#{uid}-L{k}", t + k * gap, .22, "50% 50%")
S["ZAHL2"] = (yard_bg() + fig(mara("mf2", "shy"), 540, 2000, 1.4) + zahl("zm", 540, 760, 14, 1.25) + namebar("nbm", "BEN", 540, 900, 1.25))
S["BENP"] = (yard_bg() + fig(mara("mf3", "happy", arm=("down", "front"), exprs=("happy", "shy")), 270, 1900, 1.05) + fig(ben("b3", "grin", arm=("hip", "hip")), 810, 1900, 1.05) +
             f'<g transform="translate(540 520)"><rect x="-400" y="-110" width="800" height="220" rx="36" fill="#fff" stroke="#111" stroke-width="8"/>{txt(0, -20, "BENS PROFIL 👀", 78)}<text id="bp-n" x="0" y="80" text-anchor="middle" style="font:900 80px {FONT};fill:#e63946">0×</text></g>')
S["BENG"] = ('<rect width="1080" height="1920" fill="#ffd166"/>' + "".join(f'<path d="M540 900 L{540 + 1500 * __import__("math").cos(k * .5236 + .26):.0f} {900 + 1500 * __import__("math").sin(k * .5236 + .26):.0f}" stroke="#ffbe0b" stroke-width="90"/>' for k in range(12)) +
             fig(ben("b12", "grin", arm=("down", "down")), 540, 2350, 2.3))
S["ICHSAD"] = (yard_bg() + fig(ich_("i3", "sad", arm=("down", "down")), 540, 2300, 2.2) + zahl("z3", 540, 560, 14, 1.4))
S["KRAUSE"] = (street_bg() + fig(krause_("k4", "shock", arm=("up", "up")), 400, 1650, 1.45) + zahl("z4k", 400, ZY(1650, 1.45) + 40, 42, 1.1, vis=False) +
               bubble("bub4", ["ICH BESUCHE NUR", "MEIN EIGENES PROFIL!"], 640, 380, 880, tail=(-1, 1), size=62))
S["RATHAUS"] = ('<rect width="1080" height="1920" fill="#8ecae6"/><rect x="60" y="560" width="960" height="700" fill="#f8f9fa" stroke="#111" stroke-width="8"/><path d="M40 570 L540 380 L1040 570 Z" fill="#ced4da" stroke="#111" stroke-width="8"/>' +
                "".join(f'<rect x="{120 + k * 230}" y="640" width="70" height="560" fill="#e9ecef" stroke="#111" stroke-width="5"/>' for k in range(4)) + txt(540, 530, "RATHAUS", 64) +
                '<rect y="1260" width="1080" height="660" fill="#adb5bd"/>' + fig(bgm_("bm5", "smug", arm=("up", "front")), 540, 1500, 1.15) +
                '<rect x="300" y="1390" width="480" height="530" rx="16" fill="#6b4226" stroke="#111" stroke-width="8"/>' + zahl("z5", 540, ZY(1500, 1.15) - 60, 112, 1.0, vis=False) +
                sign("orden", 800, 1300, 440, 140, ["🏅 ORDEN!"], col="#ffd166", size=70, vis=False, rot=-8))
S["OMA"] = (street_bg() + fig(oma_("o6", "determined", arm=("front", "mic")), 400, 1600, 1.35) + zahl("z6", 400, ZY(1600, 1.35) + 40, 3, .9, vis=False) +
            bubble("bub6a", ["JUNGE, ICH BESUCHE", "DEIN PROFIL!"], 560, 560, 780, tail=(-1, 1), size=64) +
            bubble("bub6b", ["GENAU DREIMAL.", "NIE VIERMAL!"], 520, 560, 700, tail=(-1, 1), size=70))
S["KAPUZE"] = (yard_bg() + fig(ich_("i7", "determined", arm=("down", "down"), head_acc=HOOD("hd7")), 540, 1800, 1.5))
S["MARAF"] = (yard_bg() + fig(mara("mf7", "neutral", arm=("front", "down")), 540, 2000, 1.45))
S["ZAHLN"] = (yard_bg() + fig(ich_("i8", "shock", arm=("down", "down")), 340, 2000, 1.35) + fig(mara("mf8", "smug", arm=("front", "down")), 900, 1950, .8) +
              zahl("z8", 340, 700, 14, 1.15) + namebar("nbi", "MARA", 340, 850, 1.15))
crowd9 = "".join(fig(tiny(f"h{k}", k, "shock"), x, fy, s) for k, (x, fy, s) in enumerate(((130, 1900, .62), (380, 1820, .5), (700, 1820, .5), (950, 1900, .62), (250, 1450, .38), (840, 1450, .38))))
S["STARR"] = (yard_bg() + crowd9 + fig(ich_("i9", "panic", arm=("down", "down")), 540, 1700, 1.0) + zahl("z9", 540, ZY(1700, 1.0) + 10, 14, .9) + namebar("nbs", "MARA", 540, 780, .95))
S["BENL"] = (yard_bg() + fig(ben("b9", "laugh", arm=("hip", "hip")), 540, 2100, 1.6))
S["SINK"] = (yard_bg() + '<defs><clipPath id="clsink"><rect x="0" y="0" width="1080" height="1500"/></clipPath></defs>' +
             '<g clip-path="url(#clsink)"><g id="sk9">' + fig(ich_("i9b", "panic", arm=("up", "up")), 540, 1650, 1.5) + zahl("z9b", 540, ZY(1650, 1.5) + 40, 14, .9) + '</g></g>' +
             '<ellipse cx="540" cy="1500" rx="380" ry="60" fill="#495057" stroke="#111" stroke-width="7"/>')
S["MARAS"] = (yard_bg() + fig(mara("mf10", "shy"), 540, 2000, 1.45))
S["BEN5"] = (yard_bg() + fig(ben("b10", "grin", arm=("down", "down")), 540, 2100, 1.4) + zahl("z10", 540, 640, 5, 1.2, vis=False) + namebar("nbb", "MARA", 540, 790, 1.2, vis=False))
S["FRAGE"] = (yard_bg() + fig(ben("b12b", "grin", arm=("hip", "hip")), 230, 1880, .95) + fig(ich_("i12", "panic", arm=("up", "up")), 850, 1880, .95) +
              sign("fr", 540, 820, 900, 400, ["BESUCHT BEN", "AUCH MARAS", "PROFIL?"], col="#fff", size=96))
S["CTA"] = (street_bg() + fig(ich_("i13", "grin", arm=("up", "front")), 540, 2150, 1.6) +
            sign("cta", 540, 760, 900, 470, ["FOLG MIR UND", "SCHREIB „TEIL 3“", "IN DIE KOMMENTARE,", "DANN KOMMT DIE", "FORTSETZUNG!"], col="#ffd166", size=66))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Recap + Regel: Split ICH 14 | OMA 0 ab 0,0 s
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
cam(1.0, 270, 1100, 1.3, t["s2"] - 1.0, "none")
FX += [("chime", w("s1", "leuchtet") - .05, .45, .6)]
# s2 Auflösung
t2 = t["s2"]; tbn = w("s2", "Ben") - .05; tmb = w("s2", "Mara") - .1; tv = w("s2", "Vierzehnmal") - .05
cut(t2, 540, 900, 1.0); FX += [("whoosh", t2, .3, .4)]; cam(t2 + .05, 540, 800, 1.35, tbn - t2, "power1.in")
letters("nbm", tbn, 3); FX += [("hit", tbn, .8, .8)]; shake(tbn, 8, 14)
cut(tmb, 540, 1000, 1.0); FX += [("swoosh", tmb, .4, .4)]; cam(tmb + .05, 540, 980, 1.15, tv - tmb, "none")
count("bp-n", tv, 0, 14, .9, fmt="x", suffix="×"); FX += [("tick", tv, .4, 1.0)]
# s3 Ben grinst, ich sterbe innerlich
t3 = t["s3"]; tsi = w("s3", "Ich") - .1
cut(t3, 540, 1000, 1.0); cam(t3 + .05, 540, 950, 1.2, tsi - t3, "none"); FX += [("whoosh", t3, .3, .4), ("boing", w("s3", "grinst") - .1, .4, .3)]
cut(tsi, 540, 1000, 1.0); cam(tsi + .05, 540, 900, 1.25, t["s4"] - tsi, "none"); FX += [("klong", w("s3", "sterbe"), .4, .6)]
# s4 Krause 42
t4 = t["s4"]; cut(t4, 540, 1100, 1.05); FX += [("whoosh", t4, .3, .4)]; wobble("#k4", t4 + .1, 7, 4, .2, "x", "50% 100%")
tz4 = w("s4", "Zweiundvierzig") - .1; pop("#z4k", tz4, .3, "50% 50%"); FX += [("hit", tz4, .6, .5)]; cut(tz4, 400, 800, 1.45)
J.append('tl.set("#bub4", { opacity: 0 }, 0);'); tb4 = w("s4", "ruft") + .1; pop("#bub4", tb4, .25, "50% 50%"); FX += [("pop", tb4, .45, .3)]; cut(tb4 - .1, 540, 900, 1.0)
# s5 Bürgermeister
t5 = t["s5"]; cut(t5, 540, 1100, 1.2); cam(t5 + .05, 540, 950, 1.2, 1.5, "power2.out"); FX += [("whoosh", t5, .3, .4)]
th5 = w("s5", "hundertzwölf") - .1; cut(th5, 540, 800, 1.3); pop("#z5", th5 + .05, .3, "50% 50%"); FX += [("hit", th5 + .05, .6, .5)]
to5 = w("s5", "Orden.", 2) - .1; cut(to5, 650, 1150, 1.3); pop("#orden", to5 + .05, .3, "50% 50%"); FX += [("chime", to5 + .05, .5, .8)]
# s6 Oma
t6 = t["s6"]; cut(t6, 540, 1100, 1.0); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#bub6a", { opacity: 0 }, 0); tl.set("#bub6b", { opacity: 0 }, 0);')
tj6 = w("s6", "Junge") - .05; pop("#bub6a", tj6, .25, "50% 50%"); FX += [("pop", tj6, .45, .3)]; cut(tj6 - .05, 540, 1000, 1.15)
td6 = w("s6", "dreimal") - .1; pop("#z6", td6, .3, "50% 50%"); hide("#bub6a", td6 - .05, .1)
tn6 = w("s6", "Nie") - .05; pop("#bub6b", tn6, .25, "50% 50%"); FX += [("boing", tn6, .4, .3)]; cut(tn6 - .05, 500, 950, 1.3)
# s7 Kapuze, Schulter, Mara
t7 = t["s7"]; cut(t7, 540, 1300, 1.1); cam(t7 + .05, 540, 1250, 1.35, w("s7", "Da") - t7 - .1, "none"); FX += [("whoosh", t7, .3, .4)]
tda7 = w("s7", "Da") - .1; cut(tda7, 540, 1200, 1.0); FX += [("tick", w("s7", "tippt") - .1, .5, .3)]
expr("i7", "determined", "shock", w("s7", "tippt")); shake(w("s7", "tippt"), 5, 10)
tm7 = w("s7", "Mara") - .1; cut(tm7, 540, 1100, 1.0); cam(tm7 + .05, 540, 1050, 1.25, t["s8"] - tm7, "none"); FX += [("chime", tm7, .5, .6)]
# s8 Twist: Name unter meiner Zahl
t8 = t["s8"]; cut(t8, 600, 1100, 1.0); FX += [("whoosh", t8, .3, .4)]
tu8 = w("s8", "Unter") - .1; cut(tu8, 340, 800, 1.5); FX += [("riser", tu8, .35, 1.2)]
tm8 = w("s8", "M") - .05; letters("nbi", tm8, 1); FX += [("hit", tm8, .8, .8)]; shake(tm8, 8, 14)
tv8 = w("s8", "Vier") - .1; cut(tv8, 340, 850, 1.9); cam(tv8 + .05, 340, 850, 2.2, tm8 - tv8, "power1.in")
# s9 Alle starren / Ben lacht / versinken
t9 = t["s9"]; cut(t9, 540, 1200, 1.0); cam(t9 + .05, 540, 1150, 1.15, 1.2, "none")
for k in range(6): J.append(f'tl.to("#h{k}", {{ x: {(-1) ** k * 12}, duration: .1, yoyo: true, repeat: 5 }}, {F(t9 + k * .05)});')
tbl = w("s9", "Ben") - .1; cut(tbl, 540, 1200, 1.0); FX += [("boing", tbl, .4, .3)]; wobble("#b9", tbl + .1, 9, 5, .12, "rotation", "50% 100%")
tsk = w("s9", "Ich") - .1; cut(tsk, 540, 1100, 1.1); J.append(f'tl.to("#sk9", {{ y: 900, duration: {F(t["s10"] - tsk - .2)}, ease: "power1.in" }}, {F(tsk + .5)});'); FX += [("splat", tsk + .5, .35, .5)]
# s10 Mara lächelt / Bens Zahl 5
t10 = t["s10"]; cut(t10, 540, 1150, 1.0); cam(t10 + .05, 540, 1100, 1.25, w("s10", "Und") - t10, "none")
tun = w("s10", "Und") - .1; cut(tun, 540, 1150, 1.0); FX += [("riser", tun, .3, 1.0)]
tf5 = w("s10", "fünf") - .15; J.append('tl.set("#z10", { opacity: 0 }, 0);'); pop("#z10", tf5, .3, "50% 50%"); FX += [("hit", tf5, .8, .8)]; shake(tf5, 8, 14); expr("b10", "grin", "shock", tf5)
cam(tf5 + .05, 540, 900, 1.2, t["s11"] - tf5, "none")
# s11 Name unter Bens Zahl
t11 = t["s11"]; tda = w("s11", "Darunter") - .05
J.append('tl.set("#nbb", { opacity: 0 }, 0);'); pop("#nbb", tda, .3, "50% 50%"); FX += [("whoosh", tda, .3, .4)]
cut(tda, 540, 850, 1.5); cam(tda + .05, 540, 780, 1.8, w("s11", "M") - tda - .05, "power1.in")
tm11 = w("s11", "M") - .05; letters("nbb", tm11, 1); FX += [("hit", tm11, .8, .8)]; shake(tm11, 8, 14)
# s12 Frage
t12 = t["s12"]; cut(t12, 540, 1100, 1.0); cam(t12 + .05, 540, 1000, 1.2, t["s13"] - t12, "none"); FX += [("riser", t12, .3, 1.0)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t12 + .3)});')
# s13 Aufruf, dann Loop aufs Split-Bild
t13 = t["s13"]; cut(t13, 540, 1100, 1.1); cam(t13 + .05, 540, 1100, 1.2, 1.5, "none"); FX += [("whoosh", t13, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t13 + .3)});')
tdn = w("s13", "Fortsetzung") - .1
cut(tdn, 270, 1100, 1.5); cam(tdn + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", tdn, .3, .4)]

# Dauer-Blinken aller Zahlen ab 10
J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);')

sets = [("SPLIT", 0, t2), ("ZAHL2", t2, tmb), ("BENP", tmb, t3), ("BENG", t3, tsi), ("ICHSAD", tsi, t4), ("KRAUSE", t4, t5), ("RATHAUS", t5, t6), ("OMA", t6, t7),
        ("KAPUZE", t7, tm7), ("MARAF", tm7, t8), ("ZAHLN", t8, t9), ("STARR", t9, tbl), ("BENL", tbl, tsk), ("SINK", tsk, t10), ("MARAS", t10, tun), ("BEN5", tun, t12),
        ("FRAGE", t12, t13), ("CTA", t13, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 2</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"ÜBER 3 BESUCHE = {R}LEUCHTET{X}"), (t2, f"MARA {R}14{X} → NAME: BEN"), (tmb, f"MARA BESUCHT BENS PROFIL {R}14×{X}"), (t3, "BEN = MEIN KUMPEL 😬"), (t4, f"KRAUSE: {R}42{X}"),
        (t5, f"BÜRGERMEISTER: {R}112{X} 🏅"), (t6, f"OMA: {G_}3{X} (NIE 4)"), (t7, "KAPUZE 🫣"), (tm7, "MARA!"), (t8, "NAME UNTER MEINER ZAHL …"), (t9, "ALLE STARREN 😳"),
        (t10, "MARA LÄCHELT …"), (tun, f"BENS ZAHL: {R}5{X}"), (t11, "BENS NAME: M … ?"), (t12, "BEN + MARA?! 💔"), (t13, "SCHREIB „TEIL 3“ 👇")]
HOT = {"MARA", "OMA", "BEN", "BENS", "KRAUSE", "BÜRGERMEISTER", "ORDEN", "KAPUZE", "PROFIL", "ROT", "M", "TEIL", "NAME", "ZAHL", "VIERZEHNMAL", "FÜNF", "MARAS"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 3?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
