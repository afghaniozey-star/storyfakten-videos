"""STORY „In dieser Stadt …“ – „Schneefrei-Stadt“, TEIL 1: Ab 10 cm Schnee schulfrei, Zähler überm Rathaus. Ich (9 cm) schaufle heimlich Schnee auf den Schulhof, Krause zählt 9,99.
Aufruf: /usr/bin/python3 tools/schneefrei1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

ICE = "#4cc9f0"; GRN = "#2dc653"
# ---------- Schnee-Schild (cm über dem Kopf), Schaufel, Rathaus, Schulhof ----------
def cmz(uid, x, y, val, s=1.0, hot=False, vis=True):
    wd = 90 + 64 * len(val); h = 170
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{ICE}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect id="{uid}-g" opacity="{1 if hot else 0}" x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{ICE}" stroke="#111" stroke-width="8"/>'
            f'<text id="{uid}-t" x="0" y="{h/2 - 44:.0f}" text-anchor="middle" style="font:900 110px {FONT};fill:#111">{val}</text></g></g></g>')
SHOVEL = ('<g transform="translate(196 -330)"><path d="M-40 330 L40 -230" stroke="#7f5539" stroke-width="20" stroke-linecap="round"/>'
          '<path d="M-110 300 H10 L-10 380 H-100 Z" fill="#adb5bd" stroke="#111" stroke-width="6"/><rect x="24" y="-250" width="60" height="22" rx="8" fill="#7f5539" stroke="#111" stroke-width="5"/></g>')
def shovel_name(txt="ICH"):
    return ('<g transform="translate(196 -330)"><path d="M-40 330 L40 -230" stroke="#7f5539" stroke-width="20" stroke-linecap="round"/>'
            '<path d="M-110 300 H10 L-10 380 H-100 Z" fill="#adb5bd" stroke="#111" stroke-width="6"/><rect x="24" y="-250" width="60" height="22" rx="8" fill="#7f5539" stroke="#111" stroke-width="5"/>'
            f'<g transform="translate(-30 40) rotate(-8)"><rect x="-70" y="-34" width="140" height="68" rx="10" fill="#fff" stroke="#111" stroke-width="5"/>{txt_(0, 20, txt, 46)}</g></g>')
txt_ = lambda x, y, s, size=60, col="#111": f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
def mound(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 Q-120 -150 0 -160 Q120 -150 170 0 Z" fill="#fff" stroke="#111" stroke-width="6"/><path d="M-90 -50 Q-40 -110 20 -100" stroke="#bde0fe" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
def rathaus(uid, val, hot=False, night=False):
    g = snowbg(night=night)
    g += ('<rect x="170" y="700" width="740" height="400" fill="#e9c46a" stroke="#111" stroke-width="8"/>' +
          "".join(f'<rect x="{230 + k * 120}" y="740" width="64" height="300" fill="#f4e3a1" stroke="#111" stroke-width="5"/>' for k in range(6)) +
          '<path d="M140 706 L540 520 L940 706 Z" fill="#9c4f1f" stroke="#111" stroke-width="8" stroke-linejoin="round"/><path d="M240 690 L540 556 L840 690 Z" fill="#fff" opacity=".9"/>'
          '<rect x="450" y="880" width="180" height="220" rx="10" fill="#6b4226" stroke="#111" stroke-width="6"/>' +
          '<rect x="340" y="480" width="26" height="60" fill="#555"/><rect x="714" y="480" width="26" height="60" fill="#555"/>')
    g += cmz(uid, 540, 360, val, 1.55, hot) + txt_(540, 190, "SCHNEE-ZÄHLER", 44, "#fff")
    if night: g += '<rect width="1080" height="1920" fill="#000814" opacity=".4"/>'
    return g
def yard(night=False):
    g = yard_bg() + '<rect y="1090" width="1080" height="830" fill="#f1f5f9"/><rect y="1084" width="1080" height="14" fill="#fff"/>' + \
        "".join(f'<circle cx="{(k * 197) % 1080}" cy="{(k * 313) % 1900}" r="{5 + k % 4 * 2}" fill="#fff" opacity=".85"/>' for k in range(40))
    if night: g += '<rect width="1080" height="1920" fill="#000814" opacity=".55"/>'
    return g

S = {}; FX = []
# --- SPLIT: links ICH 9 cm, rechts KRAUSE 0 cm (schippt)
def split(sfx):
    L = (snowbg() + fig(ich_(f"i{sfx}", "panic", arm=("down", "front")), 270, 1500, 1.15) + cmz(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, "9 cm", .85) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (snowbg(tint="#bde0fe") + fig(krause_(f"k{sfx}", "smug", arm=("front", "front"), extra=SHOVEL), 810, 1500, 1.15) + cmz(f"zk{sfx}", 810, ZY(1500, 1.15) - 20, "0 cm", .85) +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["KRAUSE"], col=GRN, fg="#111", size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
S["RATH1"] = rathaus("r1", "9,0 cm")
# --- s3 KRAUSE schippt
S["KRAUSE"] = (snowbg() + '<g id="k3w">' + fig(krause_("k3", "smug", arm=("front", "front"), extra=SHOVEL), 330, 1800, 1.45) + '</g>' + cmz("z3", 330, ZY(1800, 1.45) + 30, "0 cm", .85) +
               "".join(f'<circle id="sf{k}" cx="{620 + k * 70}" cy="1500" r="{12 + k % 3 * 4}" fill="#fff" stroke="#111" stroke-width="3" opacity="0"/>' for k in range(6)) +
               sign("hm", 770, 720, 560, 160, ["HAUSMEISTER"], col="#fff", size=64, vis=False, rot=4) + sign("nf", 700, 1000, 700, 150, ["SCHULE FÄLLT NIE AUS"], col="#e63946", fg="#fff", size=46, vis=False, rot=-3))
# --- s4 BEN 7 cm
BEAN = BEANIE.replace("{u}", "ben")
S["BEN"] = (snowbg(night=True) + fig(person("b4", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh", "sad"), start="smug", arm=("up", "up"), head_acc=BEAN), 540, 1800, 1.5) +
            cmz("z4", 540, ZY(1800, 1.5) - 20, "7 cm", .9) + sign("bt", 540, 560, 800, 170, ["+3 CM BITTE 🙏"], col="#fff", size=80, vis=False, rot=-3))
# --- s5 OMA 4 cm, bergauf
S["OMA"] = (snowbg() + '<path d="M0 1500 L1080 900 V1100 H0 Z" fill="#fff" stroke="#111" stroke-width="6"/>' + fig(oma_("o5", "happy", arm=("down", "front")), 480, 1800, 1.5) + cmz("z5", 480, ZY(1800, 1.5) + 40, "4 cm", .85) +
            sign("bg", 760, 640, 560, 160, ["BERGAUF ⛰"], col="#fff", size=84, vis=False, rot=4) + sign("zw", 540, 1230, 800, 150, ["20 CM · ZU FUSS"], col="#ffd166", size=62, vis=False, rot=-3))
# --- s6 Schwäche: Mathe
S["SCHW"] = (room_bg("#ffe8d6", "#c8a27c") + '<rect x="120" y="1450" width="840" height="470" fill="#8d6e63" stroke="#111" stroke-width="10"/><rect x="330" y="1360" width="420" height="120" fill="#fff" stroke="#111" stroke-width="6"/>' +
             fig(ich_("i6", "panic", arm=("up", "up")), 540, 1500, 1.25) + cmz("z6", 540, ZY(1500, 1.25) - 10, "9 cm", .85) +
             sign("ma", 800, 560, 540, 190, ["MATHE", "8:00"], col="#e63946", fg="#fff", size=62, vis=False, rot=5, ) + sign("nl", 250, 1020, 420, 150, ["NICHTS", "GELERNT"], col="#fff", size=44, vis=False, rot=-4))
# --- s7 Schleichen zum Schulhof (Nacht)
S["SCHL"] = (yard(night=True) + mound(800, 1560, 1.0) + fig(ich_("i7", "determined", arm=("front", "down"), extra=SHOVEL), 380, 1850, 1.35) + cmz("z7", 380, ZY(1850, 1.35) + 20, "9 cm", .8) +
             sign("hl", 700, 760, 700, 170, ["HEIMLICH 🤫"], col="#fff", size=84, vis=False, rot=-3))
# --- s8 Zähler zählt hoch
S["ZAEHL"] = rathaus("r8", "9,0 cm", night=True)
# --- s9 Jubel
S["JUBEL"] = (yard() + fig(ich_("i9", "happy", arm=("up", "up")), 540, 1800, 1.5) + cmz("z9", 540, ZY(1800, 1.5) - 20, "10,0 cm", .85, hot=True) +
              sign("sf9", 540, 560, 880, 190, ["SCHULFREI!"], col=ICE, size=120, vis=False, rot=-3) + bubble("bm9", ["KEIN", "MATHE!"], 860, 1050, 380, tail=(-1, 1), size=80))
# --- s10 Krause hinter mir (Nacht)
S["HINTER"] = (yard(night=True) + fig(ich_("i10", "panic", arm=("up", "up")), 250, 1800, 1.1) + fig(krause_("k10", "smug", arm=("front", "front"), extra=SHOVEL), 780, 1900, 1.6) +
               sign("kr", 540, 640, 700, 170, ["KRATZ KRATZ"], col="#fff", size=80, vis=False, rot=-4))
# --- s11 Twist: 10,0 vs 9,99
S["TWIST"] = (rathaus("r11", "10,0 cm", hot=True, night=True) + fig(krause_("k11", "smug", arm=("up", "front"), extra=SHOVEL), 250, 1900, 1.4) +
              bubble("b11", ["9,99 CM!"], 770, 1250, 540, tail=(-1, 1), size=92) + sign("zn", 800, 1560, 480, 140, ["ZÄHLT NICHT"], col="#e63946", fg="#fff", size=50, vis=False, rot=4))
# --- s12 Schule offen, Schaufel mit Namen
kids = "".join(fig(tiny(f"c{k}", k + 1, "shock", ("down", "down")), 130 + k * 190, 1600 - (k % 2) * 40, .6) for k in range(5))
S["OFFEN"] = (yard() + kids + fig(krause_("k12", "smug", arm=("up", "front"), extra=shovel_name("ICH")), 780, 1900, 1.5) + fig(ich_("i12", "panic", arm=("down", "down")), 230, 1900, 1.2) +
              sign("so", 540, 560, 900, 190, ["SCHULE OFFEN"], col="#e63946", fg="#fff", size=110, vis=False, rot=-3) + sign("nm", 540, 900, 560, 150, ["MEIN NAME!"], col="#fff", size=70, vis=False, rot=3))
# --- s13 Flüstern
S["FLUE"] = (snowbg(night=True) + fig(krause_("k13", "smug", arm=("down", "front"), extra=SHOVEL), 700, 1900, 1.6) + fig(ich_("i13", "panic", arm=("down", "down")), 200, 1900, 1.0) +
             bubble("b13", ["MORGEN", "6 UHR!"], 330, 800, 470, tail=(1, 1), size=90))
S["FRAGE"] = (snowbg() + fig(krause_("k14", "smug", arm=("down", "front"), extra=SHOVEL), 830, 1880, 1.0) + fig(ich_("i14", "panic", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 820, 940, 330, ["WIE VIELE CM", "BRÄUCHTEST DU?"], col="#fff", size=76))
S["CTA"] = (snowbg() + fig(ich_("i15", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Der") - .05, 2)
cut(c1, 540, 700, 1.0); cam(c1 + .05, 540, 600, 1.2, 2.2, "power1.out"); FX += [("whoosh", c1, .3, .4)]
tn1 = w("s1", "neun") - .1; J.append(f'tl.to("#r1-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(tn1)});'); FX += [("chime", tn1, .4, .5)]
# s2 Split
t2 = t["s2"]; cut(t2, 270, 900, 1.3); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "neun") + .1, .4, .4)]
tkr = w("s2", "Herr") - .15; cut(tkr, 810, 900, 1.3); FX += [("swoosh", tkr, .4, .4), ("chime", w("s2", "null"), .4, .5)]
cut(w("s2", "null") + .7, 540, 960, 1.0)
# s3 Krause schippt
t3 = t["s3"]; cut(t3, 330, 1250, 1.1); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#hm", { opacity: 0 }, 0); tl.set("#nf", { opacity: 0 }, 0);')
thm = w("s3", "Hausmeister") - .15; pop("#hm", thm, .3, "50% 50%"); cut(thm, 500, 1150, 1.2); FX += [("pop", thm, .45, .3)]
J.append(f'tl.to("#k3w", {{ y: -22, duration: .22, yoyo: true, repeat: 17, ease: "sine.inOut" }}, {F(t3)});')
for k in range(6): J.append(f'tl.fromTo("#sf{k}", {{ x: 0, y: 0, opacity: 1 }}, {{ x: 140, y: -260, opacity: 0, duration: .8, ease: "power1.out", repeat: 3, immediateRender: false }}, {F(t3 + .4 + k * .15)});')
tfl = w("s3", "Flocke") - .3; hide("#hm", tfl - .05, .05); cut(tfl, 330, 1050, 1.3); FX += [("tick", tfl, .35, .5)]
tnf = w("s3", "nie") - .15; pop("#nf", tnf, .3, "50% 50%"); cut(tnf, 650, 1100, 1.15); FX += [("hit", tnf + .1, .7, .6)]; shake(tnf + .1, 8, 12)
# s4 Ben
t4 = t["s4"]; cut(t4, 540, 1200, 1.1); FX += [("whoosh", t4, .3, .4)]
J.append('tl.set("#bt", { opacity: 0 }, 0);'); tbt = w("s4", "drei") - .2; pop("#bt", tbt, .3, "50% 50%"); cut(tbt, 540, 950, 1.3); FX += [("boing", tbt, .4, .3)]
# s5 Oma
t5 = t["s5"]; cut(t5, 480, 1250, 1.1); FX += [("whoosh", t5, .3, .4)]
J.append('tl.set("#zw", { opacity: 0 }, 0); tl.set("#bg", { opacity: 0 }, 0);')
tzw = w("s5", "zwanzig") - .15; pop("#zw", tzw, .3, "50% 50%"); cut(tzw, 540, 1150, 1.15); FX += [("chime", tzw, .4, .5)]
tbg = w("s5", "Bergauf") - .15; hide("#zw", tbg - .05, .05); pop("#bg", tbg, .3, "50% 50%"); cut(tbg, 620, 1000, 1.2); FX += [("boing", tbg, .4, .3)]
# s6 Schwäche
t6 = t["s6"]; cut(t6, 540, 1250, 1.0); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#ma", { opacity: 0 }, 0); tl.set("#nl", { opacity: 0 }, 0);')
tge = w("s6", "Geheimnis") - .1; cam(tge, 540, 1150, 1.2, 1.4, "none"); FX += [("riser", tge, .3, 1.0)]
tma = w("s6", "Mathe") - .15; pop("#ma", tma, .3, "50% 50%"); cut(tma, 700, 1000, 1.2); FX += [("hit", tma + .1, .7, .6)]; shake(tma + .1, 8, 12)
tni = w("s6", "nichts") - .15; hide("#ma", tni - .05, .05); pop("#nl", tni, .3, "50% 50%"); cut(tni, 400, 1100, 1.3); FX += [("boing", tni, .4, .3)]
tfe = w("s6", "fehlt") - .1; hide("#nl", tfe - .05, .05); cut(tfe, 540, 1050, 1.5); FX += [("tick", tfe, .4, .5)]; expr("i6", "panic", "hope", tfe)
# s7 Schleichen
t7 = t["s7"]; cut(t7, 400, 1300, 1.0); FX += [("whoosh", t7, .3, .4)]
J.append(f'tl.fromTo("#i7", {{ x: -200 }}, {{ x: 0, duration: 2.0, ease: "none", immediateRender: false }}, {F(t7)});')
J.append('tl.set("#hl", { opacity: 0 }, 0);'); thl = w("s7", "heimlich") - .15; pop("#hl", thl, .3, "50% 50%"); cut(thl, 600, 1250, 1.25); FX += [("tick", thl, .35, .5)]
# s8 Zähler
t8 = t["s8"]; cut(t8, 540, 600, 1.1); FX += [("whoosh", t8, .3, .4)]
for wd_, val, prev in (("zwei", "9,2 cm", "9,0 cm"), ("sechs", "9,6 cm", "9,2 cm"), ("acht", "9,8 cm", "9,6 cm")):
    tt = w("s8", wd_) + .05; settext("r8-t", tt, val, prev); FX += [("tick", tt, .5, .5)]
tz = w("s8", "Zehn") - .05; settext("r8-t", tz + .5, "10,0 cm", "9,8 cm"); J.append(f'tl.set("#r8-g", {{ opacity: 1 }}, {F(tz + .5)});')
cut(tz - .1, 540, 520, 1.5); FX += [("hit", tz + .5, .8, .8), ("chime", tz + .5, .5, .6)]; shake(tz + .5, 8, 12)
J.append(f'tl.to("#r8-in", {{ scale: 1.1, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 5 }}, {F(tz + .6)});')
# s9 Jubel
t9 = t["s9"]; cut(t9, 540, 1250, 1.0); FX += [("whoosh", t9, .3, .4)]
J.append('tl.set("#sf9", { opacity: 0 }, 0); tl.set("#bm9", { opacity: 0 }, 0);'); pop("#sf9", t9 + .1, .3, "50% 50%"); FX += [("chime", t9 + .15, .5, .6), ("pop", t9 + .15, .45, .3)]
tkm = w("s9", "kein") - .15; hide("#sf9", tkm - .05, .05); pop("#bm9", tkm, .25, "50% 50%"); cut(tkm, 700, 1150, 1.25); FX += [("boing", tkm, .4, .3)]
J.append(f'tl.to("#i9", {{ y: -40, duration: .25, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(w("s9", "tanze") - .1)});')
cut(w("s9", "tanze") - .2, 540, 1200, 1.1)
# s10 Krause hinter mir
t10 = t["s10"]; cut(t10, 300, 1350, 1.0); FX += [("whoosh", t10, .3, .4)]
J.append('tl.set("#kr", { opacity: 0 }, 0);'); tkz = w("s10", "kratzt") - .1; pop("#kr", tkz, .3, "50% 50%"); cut(tkz, 400, 1250, 1.15); FX += [("hit", tkz + .1, .7, .6)]; shake(tkz + .1, 8, 10)
tkh = w("s10", "Krause") - .15; hide("#kr", tkh - .05, .05); cut(tkh, 780, 1150, 1.3); FX += [("riser", tkh, .3, 1.0)]
tsh = w("s10", "Schaufel") - .1; cut(tsh, 900, 1400, 1.5); FX += [("tick", tsh, .4, .5)]
# s11 Twist
t11 = t["s11"]; cut(t11, 540, 1300, 1.0); FX += [("whoosh", t11, .3, .4)]
J.append('tl.set("#b11", { opacity: 0 }, 0); tl.set("#zn", { opacity: 0 }, 0);')
tzz = w("s11", "zehn") - .1; cut(tzz, 540, 560, 1.4); FX += [("chime", tzz, .4, .5)]
tkz2 = w("s11", "Krause") - .1; pop("#b11", tkz2 + .2, .3, "50% 50%"); cut(tkz2, 560, 1200, 1.1); FX += [("pop", tkz2 + .2, .45, .3)]
tn9 = w("s11", "neun", 2) - .15; cut(tn9, 560, 1100, 1.3); FX += [("klong", tn9, .6, .6)]; shake(tn9, 8, 12); pop("#zn", tn9 + .1, .3, "50% 50%")
# s12 Schule offen
t12 = t["s12"]; cut(t12, 540, 1000, 1.0); FX += [("whoosh", t12, .3, .4)]
J.append('tl.set("#so", { opacity: 0 }, 0); tl.set("#nm", { opacity: 0 }, 0);'); pop("#so", t12 + .1, .3, "50% 50%"); FX += [("hit", t12 + .2, .8, .7)]; shake(t12 + .2, 8, 14)
tks = w("s12", "Krause") - .1; hide("#so", tks - .05, .05); cut(tks, 780, 1250, 1.2); FX += [("swoosh", tks, .4, .4)]
tnm = w("s12", "Name") - .2; pop("#nm", tnm, .3, "50% 50%"); cut(tnm, 700, 1150, 1.5); FX += [("klong", tnm + .1, .7, .7)]; expr("i12", "panic", "sad", tnm)
# s13 Flüstern
t13 = t["s13"]; cut(t13, 700, 1250, 1.1); FX += [("whoosh", t13, .3, .4)]
J.append('tl.set("#b13", { opacity: 0 }, 0);'); tm = w("s13", "Morgen") - .1; pop("#b13", tm, .25, "50% 50%"); cut(tm, 560, 1050, 1.25); FX += [("pop", tm, .45, .3)]
tsc = w("s13", "Schulhof") - .1; hide("#b13", tsc - .05, .05); cut(tsc, 700, 1200, 1.3); FX += [("tick", tsc, .4, .5)]
tvo = w("s13", "vor") - .5; cut(tvo, 260, 1350, 1.4); FX += [("riser", tvo, .3, 1.0)]
# s14 Frage
t14 = t["s14"]; cut(t14, 540, 1000, 1.0); cam(t14 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t14, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t14 + .2)});')
# s15 CTA
t15 = t["s15"]; cut(t15, 540, 960, 1.0); FX += [("whoosh", t15, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t15 + .3)});')
tdn = w("s15", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, c1), ("RATH1", c1, t2), ("SPLIT", t2, t3), ("KRAUSE", t3, t4), ("BEN", t4, t5), ("OMA", t5, t6), ("SCHW", t6, t7), ("SCHL", t7, t8), ("ZAEHL", t8, t9), ("JUBEL", t9, t10),
        ("HINTER", t10, t11), ("TWIST", t11, t12), ("OFFEN", t12, t13), ("FLUE", t13, t14), ("FRAGE", t14, t15), ("CTA", t15, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; I_ = "<span style='color:#4cc9f0'>"; X = "</span>"
OBEN = [(0, f"AB 10 CM = {I_}SCHULFREI{X} ❄"), (t2, f"ICH: {R}9 CM{X} | KRAUSE: {G_}0{X}"), (t3, "HAUSMEISTER KRAUSE 🧹"), (t4, f"KUMPEL BEN: {R}7 CM{X}"), (t5, f"OMA: {R}4 CM{X}"), (t6, "MEINE SCHWÄCHE 😬"),
        (t7, "MITTERNACHT 🌙"), (t8, "DER ZÄHLER ❄"), (t9, f"{I_}10,0 CM{X} 🎉"), (t10, "HINTER MIR 😱"), (t11, f"{I_}10,0{X} ODER {R}9,99{X}? 🤔"), (t12, "SCHULE OFFEN 🏫"), (t13, "MORGEN, 6 UHR ⏰"),
        (t14, "DEINE ANTWORT 👇"), (t15, "SCHREIB „TEIL 2“ 👇")]
HOT = {"SCHNEE", "ZENTIMETERN", "ZENTIMETER", "KRAUSE", "NULL", "ZEHN", "NEUN", "SIEBEN", "VIER", "MATHE", "GEHEIMNIS", "SCHULFREI", "SCHAUFEL", "NAME", "OFFEN", "SECHS", "TEIL", "KOMMA", "HAUSMEISTER", "RATHAUS", "ZÄHLER", "MITTERNACHT", "SCHULHOF"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

CAPTOP = {"SPLIT": 1560, "RATH1": 1560, "KRAUSE": 1560, "BEN": 1560, "OMA": 1560, "SCHW": 1560, "SCHL": 1560, "ZAEHL": 1560, "JUBEL": 1560, "HINTER": 1560, "TWIST": 1560, "OFFEN": 1560, "FLUE": 1560,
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
