"""STORY „In dieser Stadt …“ – „Adventskalender-Stadt (Schokospur)“, TEIL 1 (13.12.2026, 3. Advent): Nur 1 Türchen pro Tag, ab 2 Türchen zieht man eine Schokospur hinter sich her.
Ich 11 vs. Oma 1. Schwäche früh: Ich schlafwandle. Oma-Gag: Ihr Kalender hat 24 Türchen, auf jedem steht „1“. Twist: Die Riesen-Spur beginnt an Omas leerem Kalender und endet an MEINEM Bett (35 über dem Kopf).
Offenes Ende: Oma stellt eine Kamera auf. Frage: Wie viele Türchen sind bei dir schon offen?  (Nicht verwechseln mit advent1.py vom 4.12. – andere Geschichte.)
Aufruf: /usr/bin/python3 tools/advent2.py  (liest voice.json = voice-advent2.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; RED = "#e63946"; CHOC = "#5c3317"; CHOC2 = "#8b5a2b"
def spur(d, wd=46, uid=None, vis=True):
    """Schokospur: dunkler Pfad + hellere Mitte + Tropfen"""
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i} opacity="{1 if vis else 0}"><path d="{d}" stroke="#111" stroke-width="{wd + 10}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{CHOC}" stroke-width="{wd}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{CHOC2}" stroke-width="{wd * .35:.0f}" fill="none" stroke-linecap="round" stroke-dasharray="30 50" opacity=".8"/></g>')
def kalender(x, y, s=1.0, opened=(), ones=False, uid=None, empty=False):
    """Adventskalender 6x4; opened = Türchen-Nummern, die offen (dunkel) sind; ones = auf jedem Türchen steht 1"""
    i = f' id="{uid}"' if uid else ""
    g = (f'<g{i} transform="translate({x} {y}) scale({s})"><rect x="-330" y="-250" width="660" height="500" rx="24" fill="#000" opacity=".25" transform="translate(10 10)"/>'
         f'<rect x="-330" y="-250" width="660" height="500" rx="24" fill="#c1121f" stroke="#111" stroke-width="10"/>')
    for k in range(24):
        cx = -275 + (k % 6) * 110; cy = -195 + (k // 6) * 115; n = k + 1
        op = empty or n in opened
        g += (f'<rect x="{cx - 45}" y="{cy - 45}" width="90" height="95" rx="10" fill="{"#3b1f0e" if op else "#fff3d6"}" stroke="#111" stroke-width="5"/>' +
              (f'<rect x="{cx - 45}" y="{cy - 45}" width="22" height="95" rx="6" fill="#fff3d6" stroke="#111" stroke-width="4"/>' if op else
               f'<text x="{cx}" y="{cy + 22}" text-anchor="middle" style="font:900 48px {FONT};fill:#111">{1 if ones else n}</text>'))
    return g + '</g>'
def taube(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><ellipse cx="0" cy="10" rx="60" ry="12" fill="#000" opacity=".2"/><rect x="-60" y="-80" width="110" height="80" rx="30" fill="#adb5bd" stroke="#111" stroke-width="5"/>'
            f'<rect x="20" y="-130" width="60" height="60" rx="18" fill="#868e96" stroke="#111" stroke-width="5"/>{E(52, -104, 7)}<path d="M80 -100 L104 -92 L80 -84 Z" fill="#fb8500" stroke="#111" stroke-width="3"/>'
            '<path d="M-20 0 V14 M10 0 V14" stroke="#fb8500" stroke-width="6"/></g>')
def dackel(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><ellipse cx="0" cy="8" rx="170" ry="18" fill="#000" opacity=".2"/><rect x="-150" y="-110" width="280" height="90" rx="40" fill="#8d5524" stroke="#111" stroke-width="6"/>'
            '<rect x="-130" y="-30" width="34" height="36" rx="8" fill="#8d5524" stroke="#111" stroke-width="5"/><rect x="80" y="-30" width="34" height="36" rx="8" fill="#8d5524" stroke="#111" stroke-width="5"/>'
            f'<rect x="90" y="-190" width="120" height="100" rx="30" fill="#8d5524" stroke="#111" stroke-width="6"/><rect x="90" y="-180" width="40" height="110" rx="16" fill="#5e3a16" stroke="#111" stroke-width="5"/>{E(165, -150, 9)}'
            '<rect x="196" y="-140" width="26" height="22" rx="8" fill="#111"/><path d="M-150 -90 Q-200 -130 -190 -160" stroke="#111" stroke-width="16" fill="none" stroke-linecap="round"/>'
            '<path d="M-150 -90 Q-200 -130 -190 -160" stroke="#8d5524" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
def bett(x, y, s=1.0, choc=False):
    st_ = (f'<path d="M-330 -200 Q-200 -120 -60 -210 Q60 -280 200 -190" stroke="{CHOC}" stroke-width="40" fill="none" stroke-linecap="round" opacity=".9"/>' if choc else "")
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-420" y="-260" width="40" height="300" rx="10" fill="#6b4226" stroke="#111" stroke-width="6"/>'
            '<rect x="380" y="-160" width="40" height="200" rx="10" fill="#6b4226" stroke="#111" stroke-width="6"/><rect x="-400" y="-160" width="800" height="140" rx="20" fill="#6b4226" stroke="#111" stroke-width="6"/>'
            '<rect x="-380" y="-250" width="200" height="100" rx="34" fill="#fff" stroke="#111" stroke-width="6"/><rect x="-200" y="-240" width="580" height="110" rx="30" fill="#4361ee" stroke="#111" stroke-width="6"/>'
            f'{st_}</g>')
def kamera(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -200 L-90 0 M0 -200 L90 0 M0 -200 V0" stroke="#111" stroke-width="12"/>'
            '<rect x="-110" y="-330" width="220" height="140" rx="20" fill="#343a40" stroke="#111" stroke-width="8"/><rect x="110" y="-300" width="70" height="80" rx="10" fill="#495057" stroke="#111" stroke-width="6"/>'
            '<circle cx="-20" cy="-260" r="44" fill="#1d3557" stroke="#111" stroke-width="7"/><circle cx="-34" cy="-274" r="12" fill="#fff" opacity=".7"/><circle cx="80" cy="-310" r="12" fill="#e63946"/></g>')
def crowd(prefix, n=5, ex="happy", y=1500, s=.55, arm=("up", "up")):
    return "".join(fig(tiny(f"{prefix}{k}", k + 1, ex, arm), 100 + k * 220, y - (k % 2) * 50, s) for k in range(n))

S = {}
# --- SPLIT (Bild 0 = Schlussbild): links ICH 11 Türchen + Schokospur, rechts OMA 1 Türchen
def split(sfx):
    L = (street_bg() + spur("M40 1820 Q140 1700 120 1600 Q110 1500 230 1460", 40) + fig(ich_(f"i{sfx}", "grin", arm=("down", "front")), 300, 1540, 1.1) +
         zahl(f"zi{sfx}", 300, ZY(1540, 1.1) - 20, 11, .85, "TÜRCHEN") + sign(f"zr{sfx}", 270, 1610, 440, 110, ["ICH"], col="#fff", size=70))
    R = (street_bg().replace("#8ecae6", "#ffe5b4") + fig(oma_(f"o{sfx}", "happy", arm=("down", "front")), 810, 1540, 1.1) + zahl(f"zo{sfx}", 810, ZY(1540, 1.1) - 20, 1, .85, "TÜRCHEN") +
         sign(f"zs{sfx}", 810, 1610, 440, 110, ["OMA"], col=GOLD, size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 440, 1000, 270, ["AB 2 TÜRCHEN =", "SCHOKOSPUR 🍫"], col=GOLD, size=88, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s3 Trick: rückwärts laufen + Spur aufessen, Schlafwandler
S["TRICK"] = (street_bg() + spur("M1080 1700 Q900 1620 760 1700 Q640 1760 560 1700", 54) + fig(ich_("i3", "grin", arm=("down", "front")), 430, 1850, 1.3) +
              sign("rw", 540, 700, 900, 150, ["⬅ RÜCKWÄRTS"], col="#fff", size=84, vis=False, rot=-3) + sign("ea", 540, 700, 940, 150, ["ICH ESS SIE AUF 😋"], col=GOLD, size=70, vis=False, rot=3) +
              sign("sw", 540, 920, 900, 160, ["😴 SCHLAFWANDLER"], col="#3a0ca3", fg="#fff", size=76, vis=False, rot=-2))
# --- s4 Ben 3 Türchen, 2 Tauben + Dackel folgen
S["BEN"] = (street_bg() + spur("M1080 1760 Q800 1700 560 1780 Q380 1830 250 1760", 44) + fig(ben("b4", "grin", ("up", "up")), 300, 1800, 1.3) + zahl("zb", 300, ZY(1800, 1.3) - 20, 3, .9, "TÜRCHEN") +
            f'<g id="tb" opacity="0">{taube(620, 1760, 1.2, True)}{taube(780, 1720, 1.0, True)}</g><g id="dk" opacity="0">{dackel(900, 1860, 1.0, True)}</g>' +
            sign("tbs", 600, 820, 900, 150, ["+ 2 TAUBEN 🐦"], col="#fff", size=80, vis=False, rot=-3) + sign("dks", 600, 1000, 900, 150, ["+ 1 DACKEL 🐶"], col=GOLD, size=80, vis=False, rot=3))
# --- s5 Bürgermeister 24, Spur bis ins Nachbardorf
S["BGM"] = (street_bg() + spur("M640 1820 Q400 1640 200 1460 Q80 1340 -40 1310", 60) + fig(bgm_("m5", "smug", arm=("up", "front")), 700, 1850, 1.4) + zahl("z5", 700, ZY(1850, 1.4) - 20, 24, .9, "TÜRCHEN") +
            sign("nd", 300, 1180, 520, 130, ["➡ NACHBARDORF"], col="#fff", size=52, vis=False, rot=-4) + sign("wm", 540, 700, 980, 160, ["🎄 WEIHNACHTSMARKT"], col=GOLD, size=72, vis=False, rot=3))
# --- s6 Oma: keine Spur, Kalender mit 24 Einsen
S["OMA"] = (room_bg("#fff3e0", "#bc8a5f") + fig(oma_("o6", "happy", arm=("down", "front")), 260, 1850, 1.3) + zahl("z6", 260, ZY(1850, 1.3) - 20, 1, .8, "TÜRCHEN") +
            kalender(700, 1050, .55, opened=(1,), ones=True, uid="ka6") + sign("ks", 540, 480, 900, 150, ["KEINE SPUR ✨"], col="#fff", size=80, vis=False, rot=-3) +
            sign("ee", 700, 1380, 560, 130, ["24 × „1“ 🤔"], col=GOLD, size=72, vis=False, rot=3))
# --- s7 Aufwachen: braune Füße, Nougat-Kissen
S["BETT"] = (room_bg("#cdb4db", "#c8a27c") + bett(540, 1500, 1.15, choc=True) +
             fig(ich_("i7", "shock", arm=("up", "up")), 540, 1500, .9) +
             '<g id="fu" opacity="0"><rect x="240" y="1590" width="120" height="70" rx="24" fill="#5c3317" stroke="#111" stroke-width="6"/><rect x="380" y="1590" width="120" height="70" rx="24" fill="#5c3317" stroke="#111" stroke-width="6"/></g>' +
             sign("bf", 540, 500, 900, 150, ["BRAUNE FÜSSE 😳"], col="#fff", size=76, vis=False, rot=-3) + sign("nk", 540, 700, 900, 150, ["KISSEN = NOUGAT 🍫"], col=GOLD, size=66, vis=False, rot=3))
# --- s8 Riesen-Spur quer durch die Stadt, alle folgen, Dackel vorne
S["SPUR"] = (street_bg() + spur("M-60 1400 Q300 1250 540 1420 Q800 1600 1140 1450", 90) + crowd("sc", 5, "shock", 1820, .55, ("front", "front")) +
             dackel(860, 1640, .8) + sign("rs", 540, 800, 940, 160, ["RIESEN-SPUR 🍫"], col="#fff", size=86, vis=False, rot=-3) +
             sign("af", 540, 1000, 900, 150, ["ALLE FOLGEN 👀"], col=GOLD, size=80, vis=False, rot=3))
# --- s9 Omas Kalender: alle 24 leer
S["KAL"] = (room_bg("#fff3e0", "#bc8a5f") + kalender(540, 1000, 1.25, empty=True, uid="ka9") + spur("M540 1330 Q600 1500 500 1650 Q420 1780 560 1920", 60) +
            sign("ol", 540, 1450, 900, 150, ["HIER BEGINNT SIE 🍫"], col="#fff", size=76, vis=False, rot=-3) + sign("le", 540, 1450, 900, 170, ["ALLE 24 LEER 😱"], col=RED, fg="#fff", size=84, vis=False, rot=3))
# --- s10 Twist: Spur endet an meinem Bett, 35 über dem Kopf
S["TWIST"] = (room_bg("#cdb4db", "#c8a27c") + spur("M1100 1800 Q900 1700 760 1600", 60) + bett(540, 1600, 1.1, choc=True) +
              fig(ich_("i10", "panic", arm=("up", "up")), 400, 1560, 1.0) + zahl("z10", 400, ZY(1560, 1.0) - 30, 35, .95, "TÜRCHEN", vis=False) +
              sign("mb", 540, 620, 900, 150, ["MEIN BETT 🛏️"], col="#fff", size=84, vis=False, rot=-3))
# --- s11 Oma grinst, Kamera
S["CAM"] = (room_bg("#fff3e0", "#bc8a5f") + fig(oma_("o11", "grin", arm=("down", "front")), 330, 1850, 1.35) + f'<g id="kam" opacity="0">{kamera(800, 1800, 1.3)}</g>' +
            sign("hn", 540, 420, 960, 160, ["📹 HEUTE NACHT"], col=RED, fg="#fff", size=80, vis=False, rot=-3))
S["FRAGE"] = (street_bg() + fig(oma_("o12", "grin", arm=("down", "front")), 830, 1880, 1.0) + fig(ich_("i12", "happy", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE VIELE TÜRCHEN", "SIND BEI DIR OFFEN?"], col="#fff", size=72))
S["CTA"] = (street_bg() + fig(ich_("i13", "grin", arm=("up", "front")), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1: Split ab 0,0 s, Hook-Schild „AB 2 TÜRCHEN = SCHOKOSPUR“ + gesprochen „Ab zwei Türchen: Schokospur!“
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "Schokospur") - .1, .4, .5))
tds = w("s1", "dieser") - .2; cut(tds, 540, 800, 1.15); FX.append(("blips", tds, .3, 1.0))
tsc = w("s1", "Schokolade") - .2; cut(tsc, 270, 1250, 1.25); FX.append(("chime", tsc, .4, .5))
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2)});'); cut(t2, 270, 1100, 1.15); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "elf") + .1, .4, .4)]
to2 = w("s2", "Oma") - .15; cut(to2, 810, 1100, 1.15); FX += [("swoosh", to2, .4, .4), ("chime", w("s2", "eins"), .4, .5)]
cut(w("s2", "jeden") - .1, 540, 960, 1.0)
# s3 Trick
scene("s3", (540, 1300, 1.05), [dict(pop="rw", word="rückwärts", dt=-.15, cam=(540, 900, 1.2), sfx="boing"), dict(pop="ea", word="esse", dt=-.15, hide="rw", cam=(620, 1300, 1.15), sfx="pop"),
                                dict(pop="sw", word="schlafwandle", dt=-.2, hide="ea", cam=(540, 1000, 1.15), sfx="klong", shake=1)])
expr("i3", "grin", "panic", w("s3", "Problem") - .1)
# s4 Ben
scene("s4", (400, 1300, 1.1), [dict(pop="tb", word="Tauben", dt=-.2, cam=(700, 1400, 1.2), sfx="pop"), dict(pop="tbs", word="Tauben", dt=-.1, sfx="boing"),
                               dict(pop="dk", word="Dackel", dt=-.25, hide="tbs", cam=(760, 1450, 1.15), sfx="boing"), dict(pop="dks", word="Dackel", dt=-.1, sfx="pop", shake=1)])
# s5 Bürgermeister
scene("s5", (600, 1250, 1.05), [dict(pop="nd", word="Nachbardorf", dt=-.2, cam=(300, 1300, 1.25), sfx="swoosh"), dict(pop="wm", word="Weihnachtsmarkt", dt=-.2, cam=(540, 1000, 1.1), sfx="chime", shake=1)])
# s6 Oma
scene("s6", (400, 1250, 1.05), [dict(pop="ks", word="Spur", dt=-.15, cam=(400, 900, 1.15), sfx="chime"), dict(cam=(700, 1050, 1.5), word="Kalender", dt=-.1, fx="swoosh", vol=.4),
                                dict(pop="ee", word="jedem", dt=-.1, hide="ks", sfx="boing"), dict(cam=(260, 1150, 1.35), word="Sie", dt=-.1, fx="boing", vol=.3),
                                dict(expr=("o6", "happy", "grin"), word="Eins", n=2, dt=-.1)])
# s7 Aufwachen
scene("s7", (540, 1300, 1.1), [dict(pop="fu", word="Füße", dt=-.15, cam=(400, 1500, 1.4), sfx="boing"), dict(pop="bf", word="braun", dt=-.1, sfx="hit", shake=1),
                               dict(pop="nk", word="Nougat", dt=-.2, hide="bf", cam=(540, 1100, 1.1), sfx="pop")])
# s8 Riesen-Spur
scene("s8", (540, 1400, 1.0), [dict(pop="rs", word="riesige", dt=-.15, cam=(540, 1200, 1.1), sfx="hit", shake=1), dict(cam=(300, 1450, 1.25), word="Quer", dt=-.1, fx="whoosh", vol=.4),
                               dict(pop="af", word="folgen", dt=-.15, hide="rs", cam=(540, 1350, 1.05), sfx="pop"), dict(cam=(860, 1550, 1.4), word="Dackel", dt=-.15, fx="boing", vol=.4)])
# s9 Omas Kalender leer
scene("s9", (540, 1100, 1.0), [dict(pop="ol", word="Omas", dt=-.15, cam=(540, 900, 1.05), sfx="pop"), dict(pop="le", word="leer", dt=-.25, hide="ol", cam=(540, 1150, 1.0), sfx="hit", shake=1)])
# s10 Twist
scene("s10", (800, 1500, 1.2), [dict(fx="glitch", word="endet", dt=-.1, vol=.4), dict(pop="mb", word="Bett", dt=-.15, cam=(540, 1300, 1.05), sfx="hit", shake=1),
                                dict(pop="z10", word="fünfunddreißig", dt=-.25, hide="mb", cam=(400, 1100, 1.2), sfx="klong", shake=1)])
# s11 Oma grinst, Kamera
scene("s11", (330, 1250, 1.2), [dict(pop="kam", word="Kamera", dt=-.2, cam=(700, 1350, 1.15), sfx="tick"), dict(pop="hn", word="Nacht", dt=-.2, cam=(540, 1100, 1.05), sfx="klong", shake=1)])
# s12 Frage
t12 = scene("s12", (540, 1000, 1.0)); cam(t12 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t12 + .2)});')
# s13 CTA
t13 = scene("s13", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t13 + .3)});')
tdn = w("s13", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s3"]), ("TRICK", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("BGM", t["s5"], t["s6"]), ("OMA", t["s6"], t["s7"]), ("BETT", t["s7"], t["s8"]), ("SPUR", t["s8"], t["s9"]),
        ("KAL", t["s9"], t["s10"]), ("TWIST", t["s10"], t["s11"]), ("CAM", t["s11"], t["s12"]), ("FRAGE", t["s12"], t["s13"]), ("CTA", t["s13"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#ffd166'>"; X = "</span>"
OBEN = [(0, f"AB 2 TÜRCHEN = {G_}SCHOKOSPUR{X} 🍫"), (t["s2"], f"ICH: {R}11{X} | OMA: {G_}1{X} TÜRCHEN"), (t["s3"], "MEIN TRICK 😋"), (t["s4"], f"KUMPEL BEN: {R}3{X} TÜRCHEN"),
        (t["s5"], f"BÜRGERMEISTER: {R}24{X} 🎄"), (t["s6"], f"OMA: {G_}1{X} TÜRCHEN ✨"), (t["s7"], "HEUTE MORGEN… 😳"), (t["s8"], "DIE RIESEN-SPUR 🍫"), (t["s9"], "OMAS KALENDER 😱"),
        (t["s10"], f"DER TWIST: {R}35{X} 😱"), (t["s11"], "OMA GRINST 📹"), (t["s12"], "DEINE ZAHL 👇"), (t["s13"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"ZWEI", "2", "TÜRCHEN", "SCHOKOSPUR", "SCHOKOLADE", "SPUR", "ELF", "11", "OMA", "EINS", "1", "RÜCKWÄRTS", "SCHLAFWANDLE", "TAUBEN", "DACKEL", "24", "VIERUNDZWANZIG", "NACHBARDORF",
       "WEIHNACHTSMARKT", "KALENDER", "BRAUN", "NOUGAT", "RIESIGE", "LEER", "BETT", "35", "KAMERA", "NACHT", "GEFILMT", "TEIL", "KOMMENTARE", "FORTSETZUNG", "OFFEN", "OMAS"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1700, "LOOP": 1700, "BETT": 1720, "TWIST": 1720})
patch_and_caps(sets, CAPTOP)
shot_check([a for _, a, _ in sets], END)
