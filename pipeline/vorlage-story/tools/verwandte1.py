"""STORY „In dieser Stadt …“ – „Verwandten-Fragen-Stadt“, TEIL 1: Beim Weihnachtsessen max. 3 Fragen pro Gast, ab der 4. wird man zum Lautsprecher. Cousin schiebt seine Fragen auf mich, Oma stellt Frage 12.
Aufruf: /usr/bin/python3 tools/verwandte1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

# ---------- Esszimmer (Lichterkette, Tannenbaum, Tisch), Lautsprecher, Verwandte ----------
def lichter(y0=70, col=("#e63946", "#ffd166", "#2dc653", "#4cc9f0")):
    pts = [(k * 135, y0 + (28 if k % 2 else 0)) for k in range(9)]
    wire = "M-10 " + str(y0 - 10) + " " + " ".join(f"Q{x - 67} {y0 + 70} {x} {y + 0}" for x, y in pts)
    bulbs = "".join(f'<circle cx="{x}" cy="{y + 22}" r="15" fill="{col[k % 4]}" stroke="#111" stroke-width="4"/><circle cx="{x}" cy="{y + 22}" r="30" fill="{col[k % 4]}" opacity=".25"/>' for k, (x, y) in enumerate(pts))
    return f'<path d="{wire}" stroke="#111" stroke-width="5" fill="none"/>{bulbs}'
def tree(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-40" width="60" height="70" fill="#7f5539" stroke="#111" stroke-width="6"/>'
            '<path d="M0 -420 L-120 -230 H120 Z M0 -300 L-160 -90 H160 Z M0 -170 L-200 40 H200 Z" fill="#2d6a4f" stroke="#111" stroke-width="6" stroke-linejoin="round"/>'
            '<circle cx="-50" cy="-150" r="14" fill="#e63946"/><circle cx="60" cy="-60" r="14" fill="#ffd166"/><circle cx="-90" cy="-10" r="14" fill="#4cc9f0"/><circle cx="0" cy="-260" r="14" fill="#ffd166"/>'
            '<path d="M0 -450 L12 -424 L40 -420 L18 -402 L24 -374 L0 -390 L-24 -374 L-18 -402 L-40 -420 L-12 -424 Z" fill="#ffd166" stroke="#111" stroke-width="4"/></g>')
def essen(wall="#ffd9a0", floor="#b07d4f", tisch=True):
    g = room_bg(wall, floor) + lichter() + tree(110, 1240, .7)
    if tisch:
        plates = "".join(f'<ellipse cx="{150 + k * 195}" cy="1292" rx="70" ry="16" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="{150 + k * 195}" cy="1284" r="22" fill="{("#e76f51", "#f4a261", "#8ab17d")[k % 3]}"/>' for k in range(5))
        g += ('<rect x="30" y="1270" width="1020" height="46" rx="12" fill="#e63946" stroke="#111" stroke-width="7"/><rect x="60" y="1316" width="960" height="560" fill="#f1faee" stroke="#111" stroke-width="6"/>'
              '<path d="M60 1316 V1876 M300 1316 V1876 M540 1316 V1876 M780 1316 V1876 M1020 1316 V1876" stroke="#e63946" stroke-width="5" opacity=".35"/>' + plates)
    return g
def lsp(uid, x, y, s=1.0, vis=True):
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            '<path d="M-150 -70 Q-190 0 -150 70 M-190 -110 Q-250 0 -190 110 M150 -70 Q190 0 150 70 M190 -110 Q250 0 190 110" stroke="#ffd166" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<rect x="-110" y="-96" width="220" height="192" rx="26" fill="#343a40" stroke="#111" stroke-width="7"/><circle cx="0" cy="14" r="62" fill="#adb5bd" stroke="#111" stroke-width="6"/><circle cx="0" cy="14" r="26" fill="#495057" stroke="#111" stroke-width="5"/>'
            '<circle cx="0" cy="-62" r="12" fill="#e63946"/></g></g></g>')
SPY = lambda zy, s: zy - 175 * s  # Lautsprecher-Mitte über der Zahl
def tante(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "lena", "#e76f51", "#3a86ff", exprs=("happy", "laugh", "grin", "determined", "shock", "smug"), start=start, arm=arm, extra=extra)
def onkel(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "mann", "#5c4033", "#2d6a4f", skin="#e0ac84", exprs=("happy", "laugh", "grin", "determined", "shock", "smug"), start=start, arm=arm, extra=extra)
def opa(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "glatze", "#ddd", "#8d6e63", exprs=("happy", "laugh", "grin", "determined", "shock", "smug"), start=start, arm=arm, head_acc=KR_ACC, extra=extra)
def cousin(uid, start="smug", arm=("hip", "hip"), extra=""):
    return person(uid, "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh", "sad"), start=start, arm=arm, extra=extra)
def lebkuchen(uid, x, y, s=1.0):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><path d="M0 40 L-60 -20 Q-90 -60 -50 -80 Q-15 -90 0 -55 Q15 -90 50 -80 Q90 -60 60 -20 Z" fill="#8d5524" stroke="#111" stroke-width="6"/>'
            '<path d="M-40 -30 Q0 -10 40 -30" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
EXI2 = EXI + ("shy",)
ich2 = lambda uid, start="happy", arm=("down", "down"), extra="": ich_(uid, start, arm, extra, EXI2)

S = {}; FX = []
RED = "#e63946"
# --- SPLIT: links ICH 11 (rot, Lautsprecher), rechts COUSIN 0
def split(sfx):
    L = (essen() + fig(ich2(f"i{sfx}", "panic", arm=("down", "front")), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 11, .85, "FRAGEN") + lsp(f"li{sfx}", 270, SPY(ZY(1500, 1.15) - 20, .85) - 10, .7) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (essen("#ffe8c2", "#c8a27c") + fig(cousin(f"c{sfx}", "smug", arm=("hip", "hip")), 810, 1500, 1.15) + zahl(f"zc{sfx}", 810, ZY(1500, 1.15) - 20, 0, .85, "FRAGEN") +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["COUSIN"], col="#2dc653", fg="#111", size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- REGEL (s1 Ende): 3 -> 4 Fragen, Lautsprecher poppt
S["REGEL"] = (essen() + fig(ich2("i0", "happy", arm=("up", "up")), 540, 1750, 1.5) + zahl("z0w", 540, ZY(1750, 1.5) + 40, 3, 1.0, "FRAGEN") + zahl("z0r", 540, ZY(1750, 1.5) + 40, 4, 1.0, "FRAGEN", vis=False) +
              lsp("l0", 540, SPY(ZY(1750, 1.5) + 40, 1.0) + 10, .9, vis=False) + sign("mx", 540, 520, 800, 170, ["MAX. 3 FRAGEN"], col="#fff", size=80, vis=False, rot=-3))
# --- Fragen-Szenen (s3): je ein Verwandter rechts, Ich links mit 11 und Lautsprecher
def frage_set(key, who, bub, tag):
    return (essen() + fig(ich2(f"i{key}", "panic", arm=("down", "down")), 250, 1850, 1.0) + zahl(f"z{key}", 250, ZY(1850, 1.0) - 20, 11, .75, "FRAGEN") + lsp(f"l{key}", 250, SPY(ZY(1850, 1.0) - 20, .75) - 10, .6) +
            fig(who, 730, 1900, 1.4) + bubble(f"b{key}", bub, 600, 760, 560 if len(bub[0]) > 8 else 460, tail=(1, 1), size=(64 if max(map(len, bub)) > 9 else 80)) + sign(f"t{key}", 730, 1560, 360, 120, [tag], col="#ffd166", size=60))
S["RT"] = frage_set("RT", tante("ta", "smug"), ["UND,", "SCHULE?"], "TANTE")
S["RO"] = frage_set("RO", onkel("on", "smug"), ["FREUNDIN?"], "ONKEL")
S["RP"] = frage_set("RP", opa("op", "smug"), ["WAS WIRST", "DU MAL?"], "OPA")
S["RQ"] = frage_set("RQ", opa("oq", "smug"), ["UND NACH DER", "SCHULE?"], "OPA")
# --- s4 Geheimnisse
S["SCHW"] = (essen() + fig(ich2("i4", "panic", arm=("up", "up")), 540, 1650, 1.35) + zahl("z4", 540, ZY(1650, 1.35) - 10, 11, .85, "FRAGEN") + lsp("l4", 540, SPY(ZY(1650, 1.35) - 10, .85) - 10, .7) +
             sign("g5", 240, 1000, 440, 170, ["FÜNF IN", "MATHE"], col="#e63946", fg="#fff", size=56, vis=False, rot=-6) + sign("gf", 850, 1000, 400, 170, ["FREUNDIN", "♥"], col="#ff8fab", size=56, vis=False, rot=6))
# --- s5 Tante: Und Mathe? -> FÜNF!
crowd = "".join(fig(tiny(f"q{k}", k + 2, "shock", ("down", "down")), 110 + k * 170, 1340 - (k % 2) * 30, .5) for k in range(6))
S["MATHE"] = (essen() + crowd + fig(ich2("i5", "panic", arm=("down", "down")), 250, 1900, 1.0) + zahl("z5", 250, ZY(1900, 1.0) - 20, 11, .75, "FRAGEN") + lsp("l5", 250, SPY(ZY(1900, 1.0) - 20, .75) - 10, .6) +
              fig(tante("ta5", "smug"), 800, 1900, 1.4) + bubble("b5", ["UND,", "MATHE?"], 700, 800, 460, tail=(1, 1), size=80) + sign("f5", 540, 560, 860, 300, ["FÜNF!!"], col="#e63946", fg="#fff", size=170, vis=False, rot=-4))
# --- s6 Lebkuchen in den Lautsprecher
S["LEB"] = (essen() + fig(ich2("i6", "determined", arm=("front", "up")), 300, 1900, 1.3) + zahl("z6", 300, ZY(1900, 1.3) - 10, 11, .8, "FRAGEN") + lsp("l6", 300, SPY(ZY(1900, 1.3) - 10, .8) - 10, .7) +
            lebkuchen("lk", 520, 1250, 1.0) + fig(onkel("on6", "smug"), 850, 1900, 1.3) + bubble("b6", ["FREUNDIN?"], 700, 780, 460, tail=(1, 1), size=76) + sign("mm", 300, 600, 520, 130, ["MMPF!"], col="#fff", size=80, vis=False, rot=-4))
# --- s7 Cousin kaut
S["COUSIN"] = (essen() + fig(cousin("c7", "smug", arm=("up", "front")), 540, 1850, 1.5) + zahl("z7", 540, ZY(1850, 1.5) + 30, 0, .9, "FRAGEN") +
               sign("n0", 540, 560, 760, 170, ["0 FRAGEN"], col="#2dc653", fg="#111", size=100, vis=False, rot=3))
# --- s8 Twist: Cousin flüstert, Fragen wandern zu mir
fl = "".join(f'<g id="qm{k}" opacity="0"><rect x="-34" y="-44" width="68" height="88" rx="16" fill="#fff" stroke="#111" stroke-width="5"/>{txt(0, 24, "?", 70, "#e63946")}</g>' for k in range(7))
S["TWIST"] = (essen() + fig(cousin("c8", "smug", arm=("down", "front")), 250, 1900, 1.3) + fig(tante("ta8", "happy"), 660, 1500, .62) + fig(onkel("on8", "happy"), 820, 1500, .62) + fig(opa("op8", "happy"), 980, 1500, .62) +
              fig(ich2("i8", "panic", arm=("down", "down")), 800, 1900, 1.2) + zahl("z8", 800, ZY(1900, 1.2) + 10, 11, .75, "FRAGEN") +
              bubble("b8", ["FRAGT LIEBER", "DEN DA!"], 420, 780, 620, tail=(-1, 1), size=70) + sign("s8", 540, 1060, 940, 150, ["SEINE FRAGEN = MEINE"], col="#e63946", fg="#fff", size=60, vis=False, rot=-2) + fl)
# --- s9 Oma Frage 12
S["OMA"] = (essen() + fig(ich2("i9", "panic", arm=("up", "up")), 250, 1900, 1.0) + zahl("z9", 250, ZY(1900, 1.0) - 20, 11, .75, "FRAGEN") + lsp("l9", 250, SPY(ZY(1900, 1.0) - 20, .75) - 10, .6) +
            fig(oma_("o9", "happy", arm=("down", "front")), 790, 1900, 1.5) + bubble("b9", ["UND, SCHATZ,", "WIE HEISST SIE?"], 640, 780, 640, tail=(1, 1), size=64) + sign("q12", 540, 560, 760, 170, ["FRAGE 12"], col="#e63946", fg="#fff", size=100, vis=False, rot=-3))
# --- s10 Lautsprecher holt Luft
S["LAUT"] = (essen(wall="#3a1c71", floor="#2b2d42", tisch=False) + fig(ich2("i10", "panic", arm=("up", "up")), 540, 1950, 1.5) + lsp("l10", 540, 560, 2.0) +
             sign("sh", 540, 1000, 940, 190, ["SIE HEISST …"], col="#fff", size=100, vis=False, rot=-3))
S["FRAGE"] = (essen() + fig(oma_("o11", "happy", arm=("down", "front")), 230, 1880, .95) + fig(ich2("i11", "panic", arm=("up", "up")), 850, 1880, .95) +
              sign("fr", 540, 820, 940, 330, ["WELCHE FRAGE NERVT", "DICH AM MEISTEN?"], col="#fff", size=64))
S["CTA"] = (essen() + fig(ich2("i12", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Ab") - .05, 2)
cut(c1, 540, 1500, 1.2); cam(c1 + .05, 540, 1450, 1.0, 1.4, "power1.out"); FX += [("whoosh", c1, .3, .4)]
J.append('tl.set("#mx", { opacity: 0 }, 0); tl.set("#l0", { opacity: 0 }, 0);'); pop("#mx", c1 + .05, .3, "50% 50%")
tv = w("s1", "vierten") - .1; J.append(f'tl.set("#z0w", {{ opacity: 0 }}, {F(tv)}); tl.set("#z0r", {{ opacity: 1 }}, {F(tv)});'); FX += [("klong", tv, .6, .6)]; shake(tv, 8, 14)
tl_ = w("s1", "Lautsprecher") - .15; pop("#l0", tl_, .3, "50% 50%"); cut(tl_, 540, 1050, 1.15); FX += [("hit", tl_ + .05, .8, .8)]; shake(tl_ + .05, 8, 14)
# s2 Split
t2 = t["s2"]; cut(t2, 270, 900, 1.3); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "elf") + .2, .4, .4)]
tco = w("s2", "Mein") - .15; cut(tco, 810, 900, 1.3); FX += [("swoosh", tco, .4, .4), ("chime", w("s2", "null"), .4, .5)]
cut(w("s2", "null") + .7, 540, 960, 1.0)
# s3 drei Verwandte
t3 = t["s3"]; cut(t3, 560, 1150, 1.0); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#bRT", { opacity: 0 }, 0); tl.set("#bRO", { opacity: 0 }, 0); tl.set("#bRP", { opacity: 0 }, 0);')
tsc = w("s3", "Schule") - .25; pop("#bRT", tsc, .25, "50% 50%"); cut(tsc, 560, 1000, 1.05); FX += [("pop", tsc, .45, .3)]
tok = w("s3", "Onkel") - .1; tfr = w("s3", "Freundin") - .25; pop("#bRO", tfr, .25, "50% 50%"); cut(tok, 560, 1150, 1.0); cut(tfr, 560, 1000, 1.05); FX += [("whoosh", tok, .3, .4), ("pop", tfr, .45, .3)]
top = w("s3", "Opa") - .1; twi = w("s3", "wirst") - .25; pop("#bRP", twi, .25, "50% 50%"); cut(top, 560, 1150, 1.0); cut(twi, 560, 1000, 1.05); FX += [("whoosh", top, .3, .4), ("pop", twi, .45, .3)]
tja = w("s3", "Jede") - .1; cut(tja, 400, 1300, 1.12); FX += [("blips", tja, .3, .5)]
# s4 Geheimnisse
t4 = t["s4"]; cut(t4, 540, 1250, 1.05); FX += [("whoosh", t4, .3, .4)]
J.append('tl.set("#g5", { opacity: 0 }, 0); tl.set("#gf", { opacity: 0 }, 0);')
tge = w("s4", "Geheimnisse") - .1; cam(tge, 540, 1100, 1.06, 1.6, "none"); FX += [("riser", tge, .3, 1.0)]
tf5 = w("s4", "Fünf") - .15; pop("#g5", tf5, .3, "50% 50%"); cut(tf5, 540, 1050, 1.05); FX += [("hit", tf5 + .1, .7, .6)]
tfr2 = w("s4", "Freundin") - .15; pop("#gf", tfr2, .3, "50% 50%"); cut(tfr2, 540, 1050, 1.05); FX += [("boing", tfr2, .4, .3)]
# s5 Mathe -> Fünf!
t5 = t["s5"]; cut(t5, 540, 1250, 1.0); FX += [("whoosh", t5, .3, .4)]
J.append('tl.set("#f5", { opacity: 0 }, 0);'); tma = w("s5", "Mathe") - .2; cut(tma, 540, 1050, 1.05); FX += [("pop", tma, .45, .3)]
tfu = w("s5", "Fünf") - .15; pop("#f5", tfu, .25, "50% 50%"); cut(tfu, 540, 800, 1.1); FX += [("hit", tfu + .05, 1.0, .9)]; shake(tfu + .05, 12, 18); expr("i5", "panic", "shock", tfu)
tka = w("s5", "kauen") - .6; hide("#f5", tka, .1); cut(tka, 540, 1150, 1.15); FX += [("tick", tka, .35, .5)]
# s6 Lebkuchen
t6 = t["s6"]; cut(t6, 540, 1250, 1.0); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#mm", { opacity: 0 }, 0); tl.set("#b6", { opacity: 0 }, 0); tl.set("#lk", { opacity: 0 }, 0);'); pop("#b6", w("s6", "Freundin") - .25, .25, "50% 50%")
tst = w("s6", "stopfe") - .1; J.append(f'tl.fromTo("#lk", {{ x: 0, y: 0, opacity: 1, scale: 1 }}, {{ x: -220, y: -560, scale: .5, duration: .5, ease: "power2.in", immediateRender: false }}, {F(tst)}); tl.set("#lk", {{ opacity: 0 }}, {F(tst + .52)});')
cut(tst, 440, 1100, 1.1); FX += [("boing", tst, .5, .3)]
tre = w("s6", "rein") - .3; pop("#mm", tre + .35, .3, "50% 50%"); FX += [("pop", tre + .4, .5, .3)]
# s6b Opa: nach der Schule
t6b = t["s6b"]; cut(t6b, 560, 1150, 1.0); FX += [("whoosh", t6b, .3, .4)]
J.append(f'tl.set("#bRQ", {{ opacity: 0 }}, 0);'); tsq = w("s6b", "machst") - .25; pop("#bRQ", tsq, .25, "50% 50%"); cut(tsq, 560, 1000, 1.05); FX += [("pop", tsq, .45, .3)]
tls = w("s6b", "Lautsprecher") - .1; cut(tls, 260, 1300, 1.3); FX += [("blips", tls, .4, .5)]; expr("iRQ", "panic", "sad", w("s6b", "weiß"))
# s7 Cousin
t7 = t["s7"]; cut(t7, 540, 1250, 1.05); cam(t7 + .05, 540, 1250, 1.25, 2.5, "none"); FX += [("whoosh", t7, .3, .4)]
J.append('tl.set("#n0", { opacity: 0 }, 0);'); tnu = w("s7", "Null") - .15; pop("#n0", tnu, .3, "50% 50%"); cut(tnu, 540, 1000, 1.2); FX += [("chime", tnu, .4, .5)]
tws = w("s7", "Wie") - .1; cut(tws, 540, 1150, 1.4); FX += [("tick", tws, .4, .5)]
# s8 Twist
t8 = t["s8"]; cut(t8, 540, 1300, 1.0); FX += [("whoosh", t8, .3, .4)]
J.append('tl.set("#b8", { opacity: 0 }, 0); tl.set("#s8", { opacity: 0 }, 0);')
tfs = w("s8", "flüstert") - .1; cut(tfs, 420, 1300, 1.35); FX += [("tick", tfs, .35, .5)]
tfa = w("s8", "Fragt") - .15; pop("#b8", tfa, .25, "50% 50%"); cut(tfa, 480, 1100, 1.25); FX += [("pop", tfa, .45, .3)]
tse = w("s8", "Seine") - .15; hide("#b8", tse - .05, .05); cut(tse, 540, 1350, 1.0); pop("#s8", tse, .3, "50% 50%"); FX += [("hit", tse + .1, .8, .7)]; shake(tse + .1, 8, 14)
for k in range(7): J.append(f'tl.fromTo("#qm{k}", {{ x: 0, y: 0, opacity: 1 }}, {{ x: 560, y: {-50 - (k % 3) * 40}, opacity: 1, duration: .9, ease: "power1.in", immediateRender: false }}, {F(tse + .1 + k * .17)}); tl.set("#qm{k}", {{ opacity: 0 }}, {F(tse + 1.05 + k * .17)});')
for k in range(7): J.append(f'tl.set("#qm{k}", {{ opacity: 0 }}, 0);')
tme = w("s8", "meine") - .2; expr("i8", "panic", "sad", tme)
# s9 Oma
t9 = t["s9"]; cut(t9, 540, 1250, 1.0); FX += [("whoosh", t9, .3, .4)]
J.append('tl.set("#b9", { opacity: 0 }, 0); tl.set("#q12", { opacity: 0 }, 0);')
tfz = w("s9", "zwölf") - .1; pop("#q12", tfz, .3, "50% 50%"); settext("z9-t", tfz + .1, "12", "11"); cut(tfz, 540, 800, 1.2); FX += [("hit", tfz + .1, .8, .8), ("tick", tfz + .1, .5, .5)]; shake(tfz + .1, 8, 14)
tsa = w("s9", "Schatz") - .15; hide("#q12", tsa - .05, .05); pop("#b9", tsa, .25, "50% 50%"); cut(tsa, 600, 1050, 1.05); FX += [("pop", tsa, .45, .3)]
# s10 Lautsprecher
t10 = t["s10"]; cut(t10, 540, 700, 1.0); FX += [("whoosh", t10, .3, .4)]
J.append('tl.set("#sh", { opacity: 0 }, 0);'); tlu = w("s10", "Luft") - .1; cut(tlu, 540, 700, 1.15); FX += [("riser", tlu, .4, 1.2)]
J.append(f'tl.to("#l10-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 9 }}, {F(t10)});')
tsi = w("s10", "Sie") - .1; pop("#sh", tsi, .3, "50% 50%"); cut(tsi, 540, 1000, 1.05); FX += [("wirbel", tsi - .3, .5, 1.2), ("hit", tsi + .3, .8, .8)]; shake(tsi + .3, 10, 16)
# s11 Frage
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); cam(t11 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t11, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t11 + .2)});')
# s12 CTA
t12 = t["s12"]; cut(t12, 540, 960, 1.0); FX += [("whoosh", t12, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t12 + .3)});')
tdn = w("s12", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, c1), ("REGEL", c1, t2), ("SPLIT", t2, t3), ("RT", t3, tok), ("RO", tok, top), ("RP", top, t4), ("SCHW", t4, t5), ("MATHE", t5, t6), ("LEB", t6, t6b), ("RQ", t6b, t7), ("COUSIN", t7, t8), ("TWIST", t8, t9),
        ("OMA", t9, t10), ("LAUT", t10, t11), ("FRAGE", t11, t12), ("CTA", t12, tdn), ("LOOP", tdn, END)]
J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);') if BLINK else None
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"AB 4 FRAGEN = {R}LAUTSPRECHER{X} 📢"), (t2, f"ICH: {R}11{X} | COUSIN: {G_}0{X}"), (t3, "WEIHNACHTSESSEN 🎄"), (t4, "MEINE SCHWÄCHE 😬"), (t5, "FRAGE 4 📢"), (t6, "FRAGE 5 🍪"), (t7, f"COUSIN: {G_}0{X}"),
        (t8, "DER BETRUG 🤫"), (t9, f"FRAGE {R}12{X} 😱"), (t10, "LAUTSPRECHER AN 📢"), (t11, "DEINE ANTWORT 👇"), (t12, "SCHREIB „TEIL 2“ 👇")]
HOT = {"FRAGEN", "FRAGE", "LAUTSPRECHER", "ELF", "NULL", "ZWÖLF", "VIERTEN", "COUSIN", "OMA", "FÜNF", "MATHE", "FREUNDIN", "GEHEIMNISSE", "TEIL", "HEISST", "LEBKUCHEN", "TANTE", "ONKEL", "OPA", "WEIHNACHTSESSEN"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

CAPTOP = {k: 1560 for k in ("SPLIT", "REGEL", "RT", "RO", "RP", "RQ", "SCHW", "MATHE", "LEB", "COUSIN", "TWIST", "OMA", "LAUT")}
CAPTOP.update({"FRAGE": 1180, "CTA": 1040, "LOOP": 1440})
import re as _re
_c = open("compositions/caps.html", encoding="utf-8").read()
def _top(t0):
    for k, a, b in sets:
        if a <= t0 < b: return CAPTOP.get(k)
    return None
def _rep(m):
    tp = _top(float(m.group(2)))
    return m.group(0) if tp is None else f'<div id="{m.group(1)}" style="top:{tp}px" class="wd clip" data-start="{m.group(2)}"'
_c = _re.sub(r'<div id="(w\d+)" class="wd clip" data-start="([0-9.]+)"', _rep, _c)
open("compositions/caps.html", "w", encoding="utf-8").write(_c)
