"""STORY „In dieser Stadt …“ – „Ausreden-Stadt“, TEIL 1: Jede Ausrede („Akku war leer“, „kein Netz“) kostet 1 Minute Ausrede-Schlange. Ich 8 Ausreden/Woche vs. Papa 0.
Twist: der einzige ehrliche Satz („Ich hab's vergessen“) wird nie bestraft – und trifft den Erzähler.
Aufruf: /usr/bin/python3 tools/ausreden1.py  (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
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
FACES["grin"] = E(-30, -14) + E(30, -14) + FACES["grin"]

# ---------- Ausreden-Stadt: Papa, Schlange, Bühnenbilder ----------
MOUSTACHE = '<rect x="-36" y="9" width="72" height="15" rx="7" fill="#3d2b1f" stroke="#111" stroke-width="3"/>'
def papa(uid, start="neutral", arm=("down", "down"), exprs=("neutral", "happy", "shock", "smug", "grin"), extra="", head_acc=""):
    return person(uid, "mann", "#3d2b1f", "#2d6a4f", skin="#d9a066", exprs=exprs, start=start, arm=arm, extra=extra, head_acc=MOUSTACHE + head_acc)
def kab(x, y, s=1.0):  # Telefon mit Kabel (Oma)
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="0" width="260" height="90" rx="22" fill="#e63946" stroke="#111" stroke-width="7"/>'
            '<rect x="-150" y="-50" width="300" height="50" rx="24" fill="#c1121f" stroke="#111" stroke-width="7"/><circle cx="0" cy="48" r="26" fill="#fff" stroke="#111" stroke-width="5"/>'
            '<path d="M-140 -10 Q-230 70 -190 150 Q-150 230 -230 280" stroke="#111" stroke-width="10" fill="none" stroke-dasharray="4 14" stroke-linecap="round"/></g>')
STUHL = ('<g transform="translate(790 1560)"><rect x="-70" y="-120" width="150" height="30" rx="8" fill="#b08968" stroke="#111" stroke-width="6"/><rect x="-70" y="-300" width="30" height="190" rx="8" fill="#b08968" stroke="#111" stroke-width="6"/>'
         '<rect x="-64" y="-90" width="22" height="100" fill="#7f5539" stroke="#111" stroke-width="5"/><rect x="50" y="-90" width="22" height="100" fill="#7f5539" stroke="#111" stroke-width="5"/></g>')
S = {}; FX = []
def right_bg():
    return '<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffd6a5')
def split(sfx):
    L = (street_bg() + fig(ich_(f"i{sfx}", "panic", arm=("down", "front"), extra=PHONE_R), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 8, .85, "ICH"))
    Rr = (right_bg() + fig(papa(f"p{sfx}", "smug", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zp{sfx}", 810, ZY(1500, 1.15) - 20, 0, .85, "PAPA"))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- SCHLANGE (s1): Ausrede-Schlange mit Schildern
EXC = ("AKKU LEER", "KEIN NETZ", "STAU!", "HUND WEG", "WECKER AUS")
S["SCHLANGE"] = (street_bg() + "".join(
    fig(tiny(f"q{k}", k, ("neutral", "sad", "annoyed", "neutral", "sad")[k], ("down", "down")) if False else
        person(f"q{k}", ("mann", "lena", "oma", "ich", "mia")[k], ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#e76f51")[k], ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b")[k],
               exprs=(("neutral", "sad", "annoyed", "neutral", "sad")[k],), start=("neutral", "sad", "annoyed", "neutral", "sad")[k]),
        130 + k * 205, 1880 - (k % 2) * 40, .56) + sign(f"qs{k}", 130 + k * 205, 1880 - 430 * .56 - 70 - (k % 2) * 40, 190, 80, [EXC[k]], col="#fff", size=30) for k in range(5)) +
    sign("sch", 540, 600, 900, 150, ["AUSREDE-SCHLANGE"], col="#ffd166", size=84) +
    '<g id="clk" opacity="0"><g transform="translate(540 1050)"><circle r="150" fill="#fff" stroke="#111" stroke-width="10"/><path d="M0 0 V-100 M0 0 L70 40" stroke="#111" stroke-width="12" stroke-linecap="round"/>' + txt(0, 250, "1 MIN", 100, "#e63946") + '</g></g>')
# --- AKKU (s3)
S["AKKU"] = (room_bg("#e0fbfc", "#b08968") + fig(ich_("i3", "sad", arm=("front", "front"), extra=PHONE_R), 400, 1650, 1.35) +
             sign("ph", 800, 1150, 360, 480, ["100 %"], col="#b7e4c7", fg="#1b4332", size=120, rot=8) + bubble("bub3", ["AKKU WAR LEER!"], 540, 640, 900, tail=(-1, 1), size=72))
# --- BEN (s4)
S["BEN"] = (street_bg() + fig(ben("b4", "smug", arm=("hip", "hip")), 300, 1650, 1.25) + sign("cafe", 800, 960, 420, 250, ["CAFÉ", "WLAN ✔"], col="#fff", size=80, rot=3) +
            bubble("bub4", ["KEIN NETZ!"], 540, 640, 760, tail=(-1, 1), size=84) + sign("m4", 760, 1500, 330, 140, ["+1 MIN"], col="#ffd166", size=76, vis=False, rot=-6))
# --- OMA (s5)
S["OMA"] = (room_bg("#ffe8d6", "#c8a27c") + fig(oma_("o5", "happy", arm=("down", "front")), 330, 1650, 1.3) + kab(790, 1180, 1.1) + bubble("bub5", ["AKKU WAR LEER!"], 540, 600, 900, tail=(-1, 1), size=72) +
            sign("m5", 790, 1560, 330, 140, ["+1 MIN"], col="#ffd166", size=76, vis=False, rot=6))
# --- BÜRGERMEISTER mit Stuhl (s6)
S["BM"] = (street_bg() + fig(bgm_("bm", "smug", arm=("up", "front")), 330, 1600, 1.15) + zahl("zbm", 330, ZY(1600, 1.15) - 40, 50, .8, "BÜRGERM.") + STUHL)
# --- PAPA (s7)
S["PAPA"] = (room_bg("#d8f3dc", "#b08968") + fig(papa("p7", "neutral", arm=("down", "front")), 600, 1650, 1.35) + zahl("zp7", 600, ZY(1650, 1.35) - 20, 0, .85, "PAPA") +
             fig(ich_("i7", "annoyed", arm=("down", "down"), exprs=("annoyed", "sad")), 160, 1900, .8) + sign("wh", 780, 1000, 440, 130, ["WAHRHEIT"], col="#b7e4c7", fg="#1b4332", size=70, vis=False, rot=5))
# --- KUCHEN (s8)
S["KUCHEN"] = (room_bg("#fff0f3", "#c8a27c") + fig(papa("p8", "neutral", arm=("down", "front")), 290, 1650, 1.2) + fig(ich_("i8", "shock", arm=("down", "down")), 800, 1650, 1.2) +
               bubble("bub8", ["HAST DU DEN KUCHEN", "FÜR OMA ABGEHOLT?"], 540, 600, 960, tail=(-1, 1), size=62) +
               sign("gb", 540, 1000, 900, 150, ["OMAS GEBURTSTAG: HEUTE"], col="#ffd166", size=60, vis=False, rot=-2))
# --- AUSREDEN-Zähler (s9)
S["EXC"] = (street_bg() + fig(ich_("i9", "panic", arm=("front", "front"), extra=PHONE_R), 540, 1650, 1.3) + zahl("zx", 540, ZY(1650, 1.3) - 20, 8, .9, "ICH") +
            bubble("bub9a", ["AKKU WAR LEER!"], 540, 520, 900, tail=(0, 1), size=70) + bubble("bub9b", ["KEIN NETZ!"], 540, 520, 760, tail=(0, 1), size=80) +
            sign("m9a", 300, 1000, 330, 140, ["+1 MIN"], col="#ffd166", size=76, vis=False, rot=-8) + sign("m9b", 780, 1000, 330, 140, ["+1 MIN"], col="#ffd166", size=76, vis=False, rot=8))
# --- ROT (s10)
S["ROT"] = (street_bg() + "".join(fig(tiny(f"r{k}", k + 1, "shock"), x, fy, s) for k, (x, fy, s) in enumerate(((110, 1900, .6), (970, 1900, .6), (230, 1480, .4), (850, 1480, .4)))) +
            fig(ich_("i10", "panic", arm=("up", "up")), 540, 1720, 1.35) + zahl("zr", 540, ZY(1720, 1.35) - 10, 10, .95, "ICH") +
            '<rect width="1080" height="1920" fill="url(#vig)"/>')
# --- Trommelwirbel (s11)
S["DRUM"] = (street_bg(night=True) + fig(ich_("i11", "determined", arm=("down", "down")), 540, 2050, 1.6) +
             sign("one", 540, 700, 900, 360, ["NUR 1 SATZ", "WIRD NIE", "BESTRAFT"], col="#fff", size=96, vis=False, rot=-2))
# --- ehrlich (s12)
S["EHR"] = (street_bg() + fig(ich_("i12", "sad", arm=("down", "down")), 540, 2050, 1.6) +
            sign("ehr", 540, 700, 940, 340, ["ICH HAB'S", "VERGESSEN"], col="#b7e4c7", fg="#1b4332", size=110, vis=False, rot=-2))
# --- Schlange löst sich auf (s13)
S["AUF"] = (right_bg() + fig(ich_("i13", "relief", arm=("down", "down"), exprs=("relief", "happy")), 270, 1700, 1.15) + fig(papa("p13", "happy", arm=("down", "front")), 810, 1700, 1.15) +
            sign("s0", 540, 760, 900, 160, ["SCHLANGE: 0 MIN ✔"], col="#b7e4c7", fg="#1b4332", size=76, vis=False))
# --- Ende der Schlange mit Oma (s14)
Q14 = "".join(fig(person(f"e{k}", ("mann", "lena", "mia", "ich", "oma", "mann")[k % 6], ("#3d2b1f", "#f4d35e", "#e76f51", "#111", "#ddd", "#555")[k % 6], ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6],
                                  exprs=("annoyed",), start="annoyed"), 90 + k * 135, 1370 + (k % 2) * 25, .33) for k in range(8))
S["ENDE"] = (street_bg() + Q14 + fig(papa("p14", "smug", arm=("out", "down")), 190, 1900, .95) +
             fig(oma_("o14", "happy", arm=("down", "front")), 900, 1500, .75) + zahl("zo", 900, ZY(1500, .75) - 20, 12, .6, "OMA · JAHRE") +
             sign("jr", 540, 1000, 900, 140, ["SEIT 12 JAHREN"], col="#ffd166", size=76, vis=False, rot=-2))
S["FRAGE"] = (street_bg() + fig(papa("p15", "happy", arm=("down", "front")), 230, 1880, .95) + fig(ich_("i15", "grin", arm=("up", "front")), 850, 1880, .95) +
              sign("fr", 540, 820, 940, 330, ["WIE VIELE AUSREDEN", "DIESE WOCHE?"], col="#fff", size=84))
S["CTA"] = (street_bg() + fig(ich_("i16", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 900, 360, ["FOLG MIR +", "SCHREIB", "„TEIL 2“ 👇"], col="#ffd166", size=86))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ICH 8 | PAPA 0 ab 0,0 s, dann Schlange
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Schlange") - .1, 2)
cut(c1, 540, 1500, 1.25); cam(c1 + .05, 540, 1450, 1.0, 1.6, "power1.out"); FX += [("whoosh", c1, .3, .4)]
J.append('tl.set("#clk", { opacity: 0 }, 0);'); pop("#clk", c1 + .2, .3, "50% 50%"); FX += [("chime", c1 + .25, .4, .5)]
# s2 Split
t2 = t["s2"]; cut(t2, 270, 1000, 1.45); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "acht") + .2, .5, .4)]
tpa = w("s2", "Papa") - .15; cut(tpa, 810, 1000, 1.45); FX += [("swoosh", tpa, .4, .4), ("boing", w("s2", "null"), .4, .3)]
cut(w("s2", "null") + .6, 540, 960, 1.0)
# s3 Schwäche
t3 = t["s3"]; cut(t3, 480, 1250, 1.1); cam(t3 + .05, 480, 1200, 1.3, 2.4, "none"); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#bub3", { opacity: 0 }, 0);'); tb3 = w("s3", "Akku") - .1; pop("#bub3", tb3, .25, "50% 50%"); FX += [("boing", tb3, .4, .3)]
tpz = w("s3", "hundert") - .1; cut(tpz, 760, 1150, 1.5); J.append('tl.set("#ph", { opacity: 0 }, 0);'); pop("#ph", tpz + .1, .3, "50% 50%"); FX += [("chime", tpz + .15, .4, .6), ("hit", tpz + .3, .6, .4)]
# s4 Ben
t4 = t["s4"]; cut(t4, 330, 1250, 1.2); FX += [("whoosh", t4, .3, .4)]
J.append('tl.set("#bub4", { opacity: 0 }, 0);'); tb4 = w("s4", "kein") - .15; pop("#bub4", tb4, .25, "50% 50%"); FX += [("boing", tb4, .4, .3)]
tcf = w("s4", "Café") - .1; cut(tcf, 700, 1000, 1.25); FX += [("pop", tcf, .4, .3)]
tm4 = w("s4", "Eine") - .1; cut(tm4, 560, 1250, 1.1); J.append('tl.set("#m4", { opacity: 0 }, 0);'); pop("#m4", tm4 + .2, .3, "50% 50%"); FX += [("hit", tm4 + .25, .6, .5)]
# s5 Oma
t5 = t["s5"]; cut(t5, 400, 1250, 1.2); FX += [("whoosh", t5, .3, .4)]
J.append('tl.set("#bub5", { opacity: 0 }, 0);'); tb5 = w("s5", "Akku") - .15; pop("#bub5", tb5, .25, "50% 50%"); FX += [("boing", tb5, .4, .3)]
tk5 = w("s5", "Telefon") - .1; cut(tk5, 780, 1250, 1.6); FX += [("pop", tk5, .4, .3)]
tm5 = w("s5", "Schlange") - .15; cut(tm5, 560, 1300, 1.1); J.append('tl.set("#m5", { opacity: 0 }, 0);'); pop("#m5", tm5 + .1, .3, "50% 50%"); FX += [("hit", tm5 + .15, .6, .5)]
# s6 Bürgermeister
t6 = t["s6"]; cut(t6, 330, 1100, 1.1); FX += [("whoosh", t6, .3, .4)]
tf = w("s6", "fünfzig") - .1; cut(tf, 330, 800, 1.7); FX += [("chime", tf, .4, .5)]
ts6 = w("s6", "Stuhl") - .35; cut(ts6, 700, 1400, 1.5); FX += [("boing", w("s6", "Stuhl"), .4, .3)]
# s7 Papa
t7 = t["s7"]; cut(t7, 600, 1000, 1.2); FX += [("whoosh", t7, .3, .4)]
J.append('tl.set("#wh", { opacity: 0 }, 0);'); tw = w("s7", "Wahrheit") - .3; cut(tw, 700, 1100, 1.3); pop("#wh", tw + .1, .3, "50% 50%"); FX += [("chime", tw + .15, .4, .5)]
tn = w("s7", "nervt") - .1; cut(tn, 200, 1500, 1.8); expr("i7", "annoyed", "sad", tn); FX += [("boing", tn, .4, .3)]
# s8 Kuchen
t8 = t["s8"]; cut(t8, 290, 1250, 1.2); FX += [("whoosh", t8, .3, .4)]
J.append('tl.set("#bub8", { opacity: 0 }, 0);'); tb8 = w("s8", "Hast") - .15; pop("#bub8", tb8, .25, "50% 50%"); cut(tb8, 540, 960, 1.0); FX += [("pop", tb8, .4, .3)]
tg = w("s8", "Geburtstag") - .15; cut(tg, 540, 1100, 1.2); J.append('tl.set("#gb", { opacity: 0 }, 0);'); pop("#gb", tg + .1, .3, "50% 50%"); FX += [("hit", tg + .15, .7, .6)]; shake(tg + .15, 8, 14)
# s9 Ausreden-Zähler
t9 = t["s9"]; cut(t9, 540, 1150, 1.15); FX += [("whoosh", t9, .3, .4)]
J.append('tl.set("#bub9a", { opacity: 0 }, 0); tl.set("#bub9b", { opacity: 0 }, 0); tl.set("#m9a", { opacity: 0 }, 0); tl.set("#m9b", { opacity: 0 }, 0);')
tba = w("s9", "Akku") - .15; pop("#bub9a", tba, .25, "50% 50%"); FX += [("boing", tba, .4, .3)]
tz1 = w("s9", "Zack") - .05; hide("#bub9a", tz1 - .05, .1); pop("#m9a", tz1, .25, "50% 50%"); shake(tz1, 6, 14); FX += [("hit", tz1, .7, .6), ("splat", tz1 + .05, .3, .4)]
settext("zx-t", tz1 + .05, "9", "8"); cut(tz1, 540, 1000, 1.3)
tbb = w("s9", "Kein") - .15; cut(tbb, 540, 1150, 1.15); pop("#bub9b", tbb, .25, "50% 50%"); FX += [("boing", tbb, .4, .3)]
tz2 = w("s9", "Zack", 2) - .05; hide("#bub9b", tz2 - .05, .1); pop("#m9b", tz2, .25, "50% 50%"); shake(tz2, 6, 14); FX += [("hit", tz2, .7, .6), ("splat", tz2 + .05, .3, .4)]
settext("zx-t", tz2 + .05, "10", "9"); cut(tz2, 540, 1000, 1.3)
# s10 Rot
t10 = t["s10"]; cut(t10, 540, 1100, 1.1); cam(t10 + .05, 540, 1050, 1.35, 2.4, "none"); FX += [("riser", t10, .35, 1.4), ("hit", t10 + .1, .8, .6)]; shake(t10 + .1, 8, 16)
tst = w("s10", "starrt") - .5; cut(tst, 540, 1250, 1.0); FX += [("whoosh", tst, .3, .4)]
for k in range(4): J.append(f'tl.to("#r{k}", {{ x: {(-1) ** k * 12}, duration: .1, yoyo: true, repeat: 7 }}, {F(tst + k * .05)});')
# s11 Trommelwirbel
t11 = t["s11"]; cut(t11, 540, 1150, 1.0); FX += [("whoosh", t11, .3, .4)]
J.append('tl.set("#one", { opacity: 0 }, 0);'); to11 = w("s11", "nur") - .1; cut(to11, 540, 900, 1.15); pop("#one", to11 + .1, .3, "50% 50%"); FX += [("chime", to11 + .15, .4, .5)]
te = w("s11", "einzigen") - .1; cut(te, 540, 960, 1.35); FX += [("hit", te, .6, .5)]
ta = w("s11", "atme") - .5; cut(ta, 540, 1400, 1.0); cam(ta + .05, 540, 1350, 1.5, t["s12"] - ta, "power1.in"); FX += [("wirbel", ta, .55, min(3.2, t["s12"] - ta + .4)), ("riser", ta + .6, .3, 1.2)]
# s12 Der ehrliche Satz
t12 = t["s12"]; cut(t12, 540, 1250, 1.0); FX += [("hit", t12, .8, .8)]; shake(t12 + .05, 8, 16)
J.append('tl.set("#ehr", { opacity: 0 }, 0);'); th = w("s12", "hab's") - .1; pop("#ehr", th, .3, "50% 50%"); cut(th, 540, 960, 1.15); FX += [("boing", th, .4, .4)]
tv = w("s12", "vergessen") - .05; shake(tv, 7, 12); FX += [("klong", tv, .5, .6)]
# s13 Schlange löst sich auf
t13 = t["s13"]; cut(t13, 540, 1200, 1.05); FX += [("whoosh", t13, .3, .4)]
J.append('tl.set("#s0", { opacity: 0 }, 0);'); tl13 = w("s13", "löst") - .15; pop("#s0", tl13, .3, "50% 50%"); FX += [("chime", tl13, .4, .7)]
tpn = w("s13", "nickt") - .1; cut(tpn, 810, 1350, 1.6); J.append(f'tl.to("#p13", {{ y: 18, duration: .15, yoyo: true, repeat: 3 }}, {F(tpn)});'); FX += [("pop", tpn, .4, .3)]
tlc = w("s13", "lächelt") - .1; expr("i13", "relief", "happy", tlc); cut(tlc, 540, 1250, 1.2)
# s14 Ende der Schlange, Oma
t14 = t["s14"]; cut(t14, 190, 1450, 1.3); FX += [("whoosh", t14, .3, .4)]
tz = w("s14", "Ende") - .1; cut(tz, 190, 1400, 1.3); cam(tz + .05, 700, 1450, 1.2, w("s14", "Dort") - tz - .1, "power2.inOut"); FX += [("swoosh", tz, .4, .4)]
td = w("s14", "Dort") - .1; cut(td, 880, 1250, 1.8); FX += [("riser", td, .35, 1.0)]
J.append('tl.set("#jr", { opacity: 0 }, 0);'); tj = w("s14", "zwölf") - .15; pop("#jr", tj, .3, "50% 50%"); cut(tj, 560, 1050, 1.1); FX += [("hit", tj + .1, .8, .7)]; shake(tj + .1, 8, 14)
# s15 Frage
t15 = t["s15"]; cut(t15, 540, 1100, 1.1); cam(t15 + .05, 540, 1100, 1.12, 2.2, "none"); FX += [("whoosh", t15, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t15 + .3)});')
# s16 CTA
t16 = t["s16"]; cut(t16, 540, 1100, 1.1); cam(t16 + .05, 540, 1100, 1.1, 1.5, "none"); FX += [("whoosh", t16, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t16 + .3)});')
tdn = w("s16", "dann") - .1
cut(tdn, 270, 1100, 1.5); cam(tdn + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", tdn, .3, .4)]

J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);') if BLINK else None

sets = [("SPLIT", 0, c1), ("SCHLANGE", c1, t2), ("SPLIT", t2, t3), ("AKKU", t3, t4), ("BEN", t4, t5), ("OMA", t5, t6), ("BM", t6, t7), ("PAPA", t7, t8), ("KUCHEN", t8, t9),
        ("EXC", t9, t10), ("ROT", t10, t11), ("DRUM", t11, t12), ("EHR", t12, t13), ("AUF", t13, t14), ("ENDE", t14, t15), ("FRAGE", t15, t16), ("CTA", t16, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"1 AUSREDE = {R}1 MIN{X} SCHLANGE"), (t2, f"ICH {R}8×{X} | PAPA {G_}0×{X}"), (t3, "MEIN GEHEIMNIS 🤫"), (t4, "BEN · KEIN NETZ 📶"), (t5, "OMA · AKKU LEER 🔌"),
        (t6, f"BÜRGERMEISTER: {R}50×{X}"), (t7, f"PAPA: {G_}0×{X} AUSREDE"), (t8, "OMAS GEBURTSTAG 🎂"), (t9, "AUSREDEN-ZÄHLER ⏱"), (t10, f"AB {R}10{X} = ROT 🚨"),
        (t11, "NUR EIN SATZ …"), (t12, "DIE WAHRHEIT"), (t13, f"SCHLANGE: {G_}0 MIN{X} ✔"), (t14, "OMA?! 😳"), (t15, "DEINE ANTWORT 👇"), (t16, "SCHREIB „TEIL 2“ 👇")]
HOT = {"AUSREDE", "AUSREDEN", "SCHLANGE", "AKKU", "NETZ", "OMA", "PAPA", "BEN", "BÜRGERMEISTER", "STUHL", "WAHRHEIT", "KUCHEN", "ZACK", "ROT", "EHRLICHEN", "VERGESSEN", "HAB'S", "TEIL", "MINUTE", "GEBURTSTAG", "SCHWÄCHE"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
