"""STORY „In dieser Stadt …“ – „Plätzchen-Stadt“, TEIL 1: Vor Heiligabend nur 3 Plätzchen, ab dem 4. rieselt eine Krümelspur über den Kopf.
Aufruf: /usr/bin/python3 tools/plaetzchen1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

BR = "#c68642"
EXI2 = EXI + ("shy",)
# ---------- Küche (Saison: Lichterkette, Schnee am Fenster, Tannenbaum), Plätzchen, Blech ----------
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
def kueche(wall="#ffd9a0", floor="#b07d4f", night=False):
    if night:
        g = room_bg("#1d2040", "#2b2d42", win=False) + '<rect x="700" y="330" width="280" height="300" fill="#0b132b" stroke="#111" stroke-width="8"/><circle cx="800" cy="420" r="40" fill="#f1faee"/><path d="M840 330 V630 M700 480 H980" stroke="#111" stroke-width="8"/>'
        return g + lichter(70, ("#e63946", "#ffd166", "#ffd166", "#e63946")) + '<rect y="1500" width="1080" height="420" fill="#000" opacity=".25"/>'
    g = room_bg(wall, floor)
    snow = "".join(f'<circle cx="{720 + (k * 83) % 250}" cy="{350 + (k * 61) % 270}" r="6" fill="#fff"/>' for k in range(9))
    return g + snow + lichter() + tree(130, 1240, .75)
def cookie(x, y, r=40, uid=None):
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i}><circle cx="{x}" cy="{y}" r="{r}" fill="{BR}" stroke="#111" stroke-width="5"/>'
            f'<circle cx="{x - r * .3:.0f}" cy="{y - r * .25:.0f}" r="{r * .12:.0f}" fill="#4a2c17"/><circle cx="{x + r * .3:.0f}" cy="{y + r * .1:.0f}" r="{r * .12:.0f}" fill="#4a2c17"/><circle cx="{x - r * .05:.0f}" cy="{y + r * .4:.0f}" r="{r * .12:.0f}" fill="#4a2c17"/></g>')
def blech(x, y, s=1.0, n=6, uid=None):
    i = f' id="{uid}"' if uid else ""
    cs = "".join(cookie(-170 + (k % 3) * 170, -20 + (k // 3) * 90 if False else (-18 if k < 3 else 40), 38) for k in range(min(n, 6)))
    return (f'<g{i} transform="translate({x} {y}) scale({s})"><rect x="-250" y="-70" width="500" height="150" rx="14" fill="#adb5bd" stroke="#111" stroke-width="8"/>'
            f'<rect x="-230" y="-52" width="460" height="112" rx="8" fill="#ced4da"/>{cs}</g>')
def kruemel(uid, x, y, n=9, spread=190):
    d = "".join(f'<rect x="{x - spread + (k * 97) % (2 * spread)}" y="{y + (k * 53) % 70}" width="{10 + k % 3 * 4}" height="{10 + k % 3 * 4}" rx="3" fill="{BR}" stroke="#4a2c17" stroke-width="2" transform="rotate({k * 37 % 90} {x} {y})"/>' for k in range(n))
    return f'<g id="{uid}">{d}</g>'
def spurkr(y, x0, x1, n=14):
    return "".join(f'<rect x="{x0 + (x1 - x0) * k // n}" y="{y + (k * 37) % 40 - 20}" width="{14 + k % 3 * 4}" height="{14 + k % 3 * 4}" rx="4" fill="{BR}" stroke="#4a2c17" stroke-width="3" transform="rotate({k * 41 % 90} {x0 + (x1 - x0) * k // n} {y})"/>' for k in range(n))
CROWN = '<path d="M-70 -96 L-70 -170 L-35 -130 L0 -190 L35 -130 L70 -170 L70 -96 Z" fill="#ffd166" stroke="#111" stroke-width="6" stroke-linejoin="round"/><circle cx="0" cy="-190" r="10" fill="#e63946"/>'
BEAN = BEANIE.replace("{u}", "ben")
def ich2(uid, start="happy", arm=("down", "down"), extra="", head_acc=""): return ich_(uid, start, arm, extra, EXI2, head_acc)

S = {}; FX = []
RED = "#e63946"
# --- SPLIT: links ICH 17 (rot, blinkt, Krümel), rechts OMA 3 (weiß, Blech)
def split(sfx):
    L = (kueche() + fig(ich2(f"i{sfx}", "happy", arm=("down", "front")), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 17, .85, "PLÄTZCHEN") + kruemel(f"ki{sfx}", 270, 1190, 10, 200) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (kueche("#ffe8c2", "#c8a27c") + fig(oma_(f"o{sfx}", "happy", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, 3, .85, "PLÄTZCHEN") +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["OMA"], col="#2dc653", fg="#111", size=80))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- RIESEL (s1 Ende): 3 -> 4, Krümel rieseln
S["RIESEL"] = (kueche() + fig(ich2("i0", "happy", arm=("up", "up")), 540, 1750, 1.5) + zahl("z0w", 540, ZY(1750, 1.5) + 40, 3, 1.0, "PLÄTZCHEN") +
               zahl("z0r", 540, ZY(1750, 1.5) + 40, 4, 1.0, "PLÄTZCHEN", vis=False) +
               "".join(f'<g id="rk{k}" opacity="0"><rect x="{300 + k * 70}" y="560" width="{16 + k % 3 * 4}" height="{16 + k % 3 * 4}" rx="4" fill="{BR}" stroke="#4a2c17" stroke-width="3"/></g>' for k in range(10)))
# --- OMA zählt Bleche (s3)
S["ZAEHL"] = (kueche() + '<rect x="40" y="1380" width="1000" height="540" fill="#7f5539" stroke="#111" stroke-width="10"/>' + blech(760, 1470, .8, 6) + blech(760, 1580, .8, 6) + blech(760, 1690, .8, 6) +
              fig(oma_("o3", "happy", arm=("down", "front"), exprs=("happy", "laugh", "grin", "determined", "shock")), 270, 1900, 1.4) + zahl("z3", 270, ZY(1900, 1.4) + 40, 3, .85, "PLÄTZCHEN") +
              sign("zb", 540, 600, 900, 170, ["ZÄHLT JEDES BLECH"], col="#fff", size=84, vis=False, rot=-3))
# --- NACHT (s4, s9, s10)
S["NACHT"] = (kueche(night=True) + '<rect x="40" y="1330" width="1000" height="590" fill="#5e3a22" stroke="#111" stroke-width="10"/>' + blech(700, 1400, 1.0, 6) +
              fig(ich2("i4", "smug", arm=("front", "down")), 240, 1900, 1.4) + zahl("z4", 240, ZY(1900, 1.4) + 40, 17, .85, "PLÄTZCHEN") + kruemel("k4", 240, 1000, 8, 150) +
              sign("vb", 640, 800, 800, 170, ["VOM BLECH"], col="#fff", size=96, vis=False, rot=-3) + sign("nm1", 640, 800, 800, 170, ["NUR EINS"], col="#fff", size=96, vis=False, rot=3))
# --- BEN (s5): Mütze
S["BEN"] = (snowbg() + fig(person("b5", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh"), start="smug", arm=("hip", "hip"), head_acc=BEAN), 540, 1800, 1.5) + zahl("z5", 540, ZY(1800, 1.5) - 20, 6, .9, "PLÄTZCHEN") + kruemel("k5", 540, 1330, 7, 170) +
            sign("mz", 540, 560, 800, 170, ["MÜTZE = KRÜMEL WEG"], col="#fff", size=62, vis=False, rot=-3))
# --- KRAUSE (s6): Laubbläser
BLOWER = '<g transform="translate(200 -330)"><rect x="-20" y="-30" width="220" height="60" rx="24" fill="#f4a261" stroke="#111" stroke-width="6"/><rect x="180" y="-20" width="70" height="40" fill="#555" stroke="#111" stroke-width="5"/><path d="M270 -20 H400 M270 0 H430 M270 20 H380" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/></g>'
S["KRAUSE"] = (snowbg() + "".join(f'<rect x="{560 + k * 60}" y="{1280 + (k * 41) % 120}" width="{14 + k % 3 * 5}" height="{14 + k % 3 * 5}" rx="4" fill="{BR}" stroke="#4a2c17" stroke-width="3" transform="rotate({k * 30} {560 + k * 60} 1300)"/>' for k in range(8)) +
               fig(krause_("k6", "smug", arm=("front", "front"), extra=BLOWER), 300, 1850, 1.4) + zahl("z6", 300, ZY(1850, 1.4) + 40, 23, .85, "PLÄTZCHEN") +
               sign("lb", 760, 700, 560, 160, ["LAUBBLÄSER"], col="#fff", size=80, vis=False, rot=4))
# --- BÜRGERMEISTER (s7): "Das ist Schnee"
S["BM"] = (snowbg() + "".join(f'<rect x="{80 + k * 90}" y="{420 + (k * 47) % 300}" width="{16 + k % 3 * 5}" height="{16 + k % 3 * 5}" rx="4" fill="{BR}" stroke="#4a2c17" stroke-width="3"/>' for k in range(11)) +
           fig(bgm_("bm7", "smug", arm=("up", "front")), 540, 1850, 1.5) + zahl("z7", 540, ZY(1850, 1.5) - 60, 40, .85, "PLÄTZCHEN") + bubble("bs", ["DAS IST", "SCHNEE!"], 800, 1250, 440, tail=(-1, 1), size=90))
# --- OMA 3 (s8)
S["OMA3"] = (kueche() + fig(oma_("o8", "happy", arm=("down", "front")), 540, 1850, 1.6) + zahl("z8", 540, ZY(1850, 1.6) + 100, 3, .9, "PLÄTZCHEN") +
             sign("j30", 540, 1450, 880, 170, ["SEIT 30 JAHREN"], col="#ffd166", size=96, vis=False, rot=-3))
# --- SPUR (s11)
S["SPUR"] = (room_bg("#fff0db", "#c8a27c", win=False) + lichter(90) + blech(160, 1500, .55, 6) + spurkr(1620, 220, 760, 16) +
             '<rect x="640" y="880" width="300" height="700" rx="10" fill="#6b4226" stroke="#111" stroke-width="10"/><rect x="660" y="1000" width="260" height="90" rx="8" fill="#fff" stroke="#111" stroke-width="5"/>' + txt(790, 1060, "MEIN ZIMMER", 30) +
             fig(ich2("i11", "panic", arm=("down", "down")), 520, 1800, 1.0) + sign("sp", 540, 800, 600, 170, ["KRÜMEL-SPUR"], col="#fff", size=80, vis=False, rot=-4))
# --- TÜR (s12)
S["TUER"] = (room_bg("#fff0db", "#c8a27c", win=False) + '<rect x="240" y="500" width="600" height="1100" rx="16" fill="#6b4226" stroke="#111" stroke-width="12"/>'
             '<rect x="480" y="520" width="90" height="1060" fill="#ffe8a3" stroke="#111" stroke-width="6" id="spalt"/>'
             '<g id="augen" opacity="0"><rect x="488" y="900" width="36" height="36" rx="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="500" cy="920" r="8" fill="#111"/><rect x="530" y="900" width="36" height="36" rx="10" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="542" cy="920" r="8" fill="#111"/></g>'
             + sign("an", 540, 330, 800, 170, ["NUR ANGELEHNT"], col="#fff", size=84, vis=False, rot=-3))
# --- ZETTEL (s13)
S["ZETTEL"] = (kueche(night=True) + fig(ich2("i13", "panic", arm=("up", "up")), 230, 1850, 1.2) + zahl("z13", 230, ZY(1850, 1.2) + 30, 19, .8, "PLÄTZCHEN") +
               fig(oma_("o13", "determined", arm=("front", "front"), extra='<g transform="translate(196 -380) rotate(8)"><rect x="-70" y="-100" width="140" height="190" fill="#fff" stroke="#111" stroke-width="5"/>' + "".join(f'<path d="M-50 {-70 + k * 36} H50" stroke="#555" stroke-width="5"/>' for k in range(4)) + '</g>'), 800, 1850, 1.4) +
               sign("n19", 800, 800, 400, 190, ["19"], col="#fff", size=150, vis=False, rot=5))
# --- STADT vor der Tür (s14)
S["STADT"] = (snowbg() + '<rect x="60" y="640" width="280" height="800" rx="12" fill="#6b4226" stroke="#111" stroke-width="10"/>' + txt(200, 720, "MEIN ZIMMER", 38, "#fff") +
              fig(ich2("i14", "shy", arm=("down", "down")), 200, 1500, 0.9) + zahl("z14", 200, ZY(1500, .9) + 20, 19, .7, "") +
              "".join(fig(tiny(f"c{k}", k + 1, "happy", ("out", "up")), 500 + (k % 3) * 190, 1820 - (k // 3) * 60 - (k % 2) * 30, .72 - (k // 3) * .1) for k in range(6)))
# --- KRÜMEL-KÖNIG (s15)
S["KOENIG"] = (kueche() + fig(ich2("i15", "grin", arm=("up", "up"), head_acc=CROWN), 300, 1850, 1.4) + zahl("z15", 300, ZY(1850, 1.4) + 40, 19, .85, "PLÄTZCHEN") +
               fig(oma_("o15", "laugh", arm=("down", "front")), 830, 1850, 1.2) + blech(840, 1180, .6, 6) +
               sign("kk", 540, 560, 960, 170, ["KRÜMEL-KÖNIG"], col="#ffd166", size=100, vis=False, rot=-3))
S["FRAGE"] = (kueche() + fig(oma_("o16", "happy", arm=("down", "front")), 230, 1880, .95) + fig(ich2("i16", "panic", arm=("up", "up")), 850, 1880, .95) + blech(540, 1300, .6, 6) +
              sign("fr", 540, 820, 940, 330, ["WIE VIELE PLÄTZCHEN", "HEUTE GEGESSEN?"], col="#fff", size=70))
S["CTA"] = (kueche() + fig(ich2("i17", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Ab") - .05, 2)
cut(c1, 540, 1500, 1.2); cam(c1 + .05, 540, 1450, 1.0, 1.4, "power1.out"); FX += [("whoosh", c1, .3, .4)]
tv = w("s1", "vierten") - .1; J.append(f'tl.set("#z0w", {{ opacity: 0 }}, {F(tv)}); tl.set("#z0r", {{ opacity: 1 }}, {F(tv)});'); FX += [("klong", tv, .6, .6)]; shake(tv, 8, 14)
for k in range(10): J.append(f'tl.fromTo("#rk{k}", {{ y: 0, opacity: 1 }}, {{ y: 900, opacity: 1, duration: 1.1, ease: "power1.in", repeat: 2, immediateRender: false }}, {F(tv + .1 + k * .13)});')
# s2
t2 = t["s2"]; cut(t2, 270, 900, 1.3); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "siebzehn") + .2, .4, .4)]
tom = w("s2", "Meine") - .15; cut(tom, 810, 900, 1.3); FX += [("swoosh", tom, .4, .4), ("chime", w("s2", "drei"), .4, .5)]
cut(w("s2", "drei") + .7, 540, 960, 1.0)
# s3 Oma zählt
t3 = t["s3"]; cut(t3, 540, 1350, 1.0); cam(t3 + .05, 540, 1300, 1.12, 2.5, "none"); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#zb", { opacity: 0 }, 0);'); tzb = w("s3", "zählt") - .1; pop("#zb", tzb, .3, "50% 50%"); FX += [("pop", tzb, .45, .3)]
tbr = w("s3", "Brille") - .3; hide("#zb", tbr - .05, .05); cut(tbr, 300, 1050, 1.5); FX += [("tick", tbr, .35, .5)]
# s4 nachts
t4 = t["s4"]; cut(t4, 450, 1400, 1.1); FX += [("whoosh", t4, .3, .4)]
J.append('tl.set("#vb", { opacity: 0 }, 0); tl.set("#nm1", { opacity: 0 }, 0);'); tvb = w("s4", "Direkt") - .1; pop("#vb", tvb, .3, "50% 50%"); cut(tvb, 540, 1300, 1.15); FX += [("boing", tvb, .4, .3)]
tdk = w("s4", "Dunkeln") - .3; hide("#vb", tdk, .1); cut(tdk, 300, 1250, 1.3); FX += [("tick", tdk, .3, .5)]
# s5 Ben
t5 = t["s5"]; cut(t5, 540, 1150, 1.1); FX += [("whoosh", t5, .3, .4)]
J.append('tl.set("#mz", { opacity: 0 }, 0);'); tmz = w("s5", "Mütze") - .15; pop("#mz", tmz, .3, "50% 50%"); cut(tmz, 540, 950, 1.35); FX += [("pop", tmz, .45, .3)]
# s6 Krause
t6 = t["s6"]; cut(t6, 450, 1250, 1.1); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#lb", { opacity: 0 }, 0);'); tlb = w("s6", "Laubbläser") - .15; pop("#lb", tlb, .3, "50% 50%"); cut(tlb, 600, 1250, 1.3); FX += [("hit", tlb + .05, .7, .6)]; shake(tlb + .1, 8, 14)
# s7 Bürgermeister
t7 = t["s7"]; cut(t7, 540, 1250, 1.05); cam(t7 + .05, 540, 1250, 1.25, 2.0, "none"); FX += [("whoosh", t7, .3, .4)]
J.append('tl.set("#bs", { opacity: 0 }, 0);'); tsn = w("s7", "Das") - .1; pop("#bs", tsn, .25, "50% 50%"); cut(tsn, 700, 1200, 1.3); FX += [("pop", tsn, .45, .3)]
# s8 Oma drei
t8 = t["s8"]; cut(t8, 540, 1150, 1.1); FX += [("whoosh", t8, .3, .4)]
J.append('tl.set("#j30", { opacity: 0 }, 0);'); tj3 = w("s8", "dreißig") - .15; pop("#j30", tj3, .3, "50% 50%"); cut(tj3, 540, 1300, 1.2); FX += [("hit", tj3 + .1, .7, .6), ("chime", tj3 + .1, .4, .5)]
# s9 schleiche
t9 = t["s9"]; cut(t9, 400, 1300, 1.0); FX += [("whoosh", t9, .3, .4)]
tsl = w("s9", "schleiche") - .1; cut(tsl, 400, 1350, 1.1); FX += [("tick", tsl, .35, .5)]
tne = w("s9", "Nur") - .35; pop("#nm1", tne, .3, "50% 50%"); cut(tne, 540, 1300, 1.1); FX += [("boing", tne, .4, .3)]
# s10 Zähler 17 -> 19
t10 = t["s10"]; hide("#nm1", t10 - .1, .05); cut(t10, 240, 1100, 1.3); FX += [("whoosh", t10, .3, .4)]
for n_, wd_, prev in ((17, "Siebzehn", "17"), (18, "Achtzehn", "17"), (19, "Neunzehn", "18")):
    tt = w("s10", wd_) - .05; settext("z4-t", tt, str(n_), prev); FX += [("tick", tt, .5, .5)]
tbk = w("s10", "leuchtet") - .1; cut(tbk, 240, 1000, 1.5); FX += [("hit", tbk, .6, .5)]; shake(tbk, 8, 12)
# s11 Spur
t11 = t["s11"]; cut(t11, 540, 1350, 1.0); FX += [("whoosh", t11, .3, .4)]
J.append('tl.set("#sp", { opacity: 0 }, 0);'); tsp = w("s11", "Spur") - .1; pop("#sp", tsp, .3, "50% 50%"); cut(tsp, 540, 1250, 1.2); FX += [("hit", tsp + .1, .7, .6)]
tkr = w("s11", "Krümel") - .05; cam(tkr, 540, 1250, 1.2, w("s11", "Zimmer") - tkr, "power1.inOut")
tzi = w("s11", "Zimmer") - .1; cut(tzi, 720, 1250, 1.3); hide("#sp", tzi - .05, .05); FX += [("riser", tzi, .3, 1.0)]
# s12 Tür
t12 = t["s12"]; cut(t12, 540, 1000, 1.0); FX += [("wirbel", t12 - .1, .5, 1.5)]
J.append('tl.set("#an", { opacity: 0 }, 0);'); tan = w("s12", "angelehnt") - .25; pop("#an", tan, .3, "50% 50%"); cut(tan, 540, 1000, 1.7); FX += [("hit", tan + .1, .9, .8)]; shake(tan + .1, 8, 14)
J.append(f'tl.to("#augen", {{ opacity: 1, duration: .1 }}, {F(tan + .5)});'); FX += [("blips", tan + .5, .3, .4)]
# s13 Zettel
t13 = t["s13"]; cut(t13, 540, 1250, 1.0); FX += [("whoosh", t13, .3, .4)]
J.append('tl.set("#n19", { opacity: 0 }, 0);'); tn19 = w("s13", "Neunzehn") - .15; pop("#n19", tn19, .3, "50% 50%"); cut(tn19, 540, 1200, 1.0); FX += [("hit", tn19 + .1, .8, .7)]; shake(tn19 + .1, 8, 14)
# s14 Stadt vor der Tür
t14 = t["s14"]; cut(t14, 540, 1300, 1.0); cam(t14 + .05, 460, 1250, 1.2, 2.5, "none"); FX += [("whoosh", t14, .3, .4)]
tzg = w("s14", "zeigen") - .1; cut(tzg, 220, 1150, 1.6); FX += [("pop", tzg, .45, .3)]
# s15 König
t15 = t["s15"]; cut(t15, 400, 1250, 1.1); FX += [("whoosh", t15, .3, .4)]
J.append('tl.set("#kk", { opacity: 0 }, 0);'); tkk = w("s15", "Krümel", 1) - .1; pop("#kk", tkk, .3, "50% 50%"); cut(tkk, 540, 1000, 1.15); FX += [("chime", tkk, .5, .6), ("hit", tkk + .1, .6, .5)]
tnb = w("s15", "neue") - .3; cut(tnb, 830, 1300, 1.4); FX += [("boing", tnb, .4, .3)]
# s16 Frage
t16 = t["s16"]; cut(t16, 540, 1000, 1.0); cam(t16 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t16, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t16 + .2)});')
# s17 CTA
t17 = t["s17"]; cut(t17, 540, 960, 1.0); FX += [("whoosh", t17, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t17 + .3)});')
tdn = w("s17", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, c1), ("RIESEL", c1, t2), ("SPLIT", t2, t3), ("ZAEHL", t3, t4), ("NACHT", t4, t5), ("BEN", t5, t6), ("KRAUSE", t6, t7), ("BM", t7, t8), ("OMA3", t8, t9), ("NACHT", t9, t11),
        ("SPUR", t11, t12), ("TUER", t12, t13), ("ZETTEL", t13, t14), ("STADT", t14, t15), ("KOENIG", t15, t16), ("FRAGE", t16, t17), ("CTA", t17, tdn), ("LOOP", tdn, END)]
J.append(f'tl.to("{", ".join(BLINK)}", {{ opacity: .7, duration: .2, yoyo: true, repeat: {int(END / .2)}, ease: "steps(1)" }}, 0);') if BLINK else None
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"AB 4 PLÄTZCHEN = {R}KRÜMEL{X} 🍪"), (t2, f"ICH: {R}17{X} | OMA: {G_}3{X}"), (t3, "OMA ZÄHLT 🔍"), (t4, "MEINE SCHWÄCHE 😬"), (t5, f"KUMPEL BEN: {R}6{X}"), (t6, f"HERR KRAUSE: {R}23{X}"),
        (t7, f"BÜRGERMEISTER: {R}40{X}"), (t8, f"OMA: {G_}3{X} · 30 JAHRE"), (t9, "MITTERNACHT 🌙"), (t11, "DIE SPUR 👣"), (t12, "OMAS TÜR 🚪"), (t13, "OMA IM FLUR 🔦"), (t14, "AM MORGEN 😳"), (t15, "KRÜMEL-KÖNIG 👑"),
        (t16, "DEINE ANTWORT 👇"), (t17, "SCHREIB „TEIL 2“ 👇")]
HOT = {"PLÄTZCHEN", "KRÜMEL", "KRÜMELSPUR", "SPUR", "BLECH", "OMA", "BEN", "KRAUSE", "BÜRGERMEISTER", "SCHNEE", "TÜR", "ANGELEHNT", "NEUNZEHN", "TEIL", "GEHEIMNIS", "ZETTEL", "KÖNIG", "VIERTEN"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

CAPTOP = {"SPLIT": 1560, "RIESEL": 1560, "ZAEHL": 1560, "NACHT": 1560, "BEN": 1560, "KRAUSE": 1560, "BM": 1560, "OMA3": 1560, "SPUR": 1560, "TUER": 1650, "ZETTEL": 1560, "STADT": 1560, "KOENIG": 1560,
          "FRAGE": 1180, "CTA": 1040, "LOOP": 1440}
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
