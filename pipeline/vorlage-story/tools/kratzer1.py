"""STORY „Eiskratzer“ TEIL 1 (SCHNEEFREI-STIL-Einstieg, alter Look, 17.12.2026): Nach 30 Sek. Kratzen taut die Scheibe von selbst. Ich 240 Sek. vs. Papa 0 (Garage).
Brain-Rot: Aura, Rizz, Sigma. Twist trifft den Erzähler: Papa fährt aus der Garage mit warmer Heizung. Frage: 240 - 30 = 210 Sekunden zu lang."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; RED = "#e63946"; GRN = "#2dc653"; BLU = "#4cc9f0"
def pf(x, y, s=1.0, rx=300):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="{rx}" ry="64" fill="#dff3ff" stroke="#111" stroke-width="8"/>'
            '<path d="M-120 -10 l40 -20 M-60 20 l50 -24 M40 10 l60 -26" stroke="#7bc8f0" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/></g>')
def auto(x, y, s=1.0, uid=None):
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i} transform="translate({x} {y}) scale({s})"><rect x="-260" y="-170" width="520" height="130" rx="40" fill="#e63946" stroke="#111" stroke-width="9"/>'
            '<path d="M-150 -170 L-90 -270 H100 L170 -170 Z" fill="#e63946" stroke="#111" stroke-width="9" stroke-linejoin="round"/><path d="M-110 -180 L-70 -250 H-5 V-180 Z M15 -180 V-250 H90 L140 -180 Z" fill="#cfe8ff" stroke="#111" stroke-width="6"/>'
            '<circle cx="-150" cy="-30" r="52" fill="#222" stroke="#111" stroke-width="8"/><circle cx="150" cy="-30" r="52" fill="#222" stroke="#111" stroke-width="8"/><circle cx="-150" cy="-30" r="20" fill="#adb5bd"/><circle cx="150" cy="-30" r="20" fill="#adb5bd"/></g>')
def garage(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-300" y="-330" width="600" height="330" fill="#d9c5a3" stroke="#111" stroke-width="9"/><path d="M-330 -330 L0 -470 L330 -330 Z" fill="#9c4a2f" stroke="#111" stroke-width="9" stroke-linejoin="round"/>'
            '<rect x="-230" y="-260" width="460" height="260" fill="#adb5bd" stroke="#111" stroke-width="8"/><path d="M-230 -200 H230 M-230 -140 H230 M-230 -80 H230" stroke="#111" stroke-width="5" opacity=".5"/></g>')
def tropfen(n=8):
    import random; rnd = random.Random(5)
    return "".join(f'<path d="M{rnd.randint(-200,200)} {rnd.randint(-420,-100)} q-14 24 0 36 q14 -12 0 -36" fill="#4cc9f0" stroke="#111" stroke-width="4"/>' for _ in range(n))
BG = lambda: street_bg()
def papa(uid, start="smug", arm=("front", "front")):
    return person(uid, "mann", "#3d2b1f", "#e76f51", exprs=("smug", "happy", "shock", "grin"), start=start, arm=arm)

S = {}
def split(sfx):
    L = (BG() + pf(330, 1660, 1.0, 230) + fig(ich_(f"i{sfx}", "panic", arm=("up", "up")), 330, 1620, 1.05) + zahl(f"zi{sfx}", 330, ZY(1620, 1.05) - 50, 240, .8, "SEKUNDEN") +
         sign(f"zr{sfx}", 270, 1740, 440, 110, ["ICH"], col="#fff", size=70))
    R = (BG() + garage(800, 1700, .8) + fig(papa(f"o{sfx}"), 660, 1560, 1.0) + zahl(f"zo{sfx}", 660, ZY(1560, 1.0) - 50, 0, .8, "SEKUNDEN") +
         sign(f"zs{sfx}", 810, 1740, 440, 110, ["PAPA"], col=GRN, size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 560, 960, 270, ["NACH 30 SEK.:", "SCHEIBE TAUT 🧊"], col=GOLD, size=84, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
S["MAMA"] = (BG() + garage(720, 1650, 1.2) + fig(papa("o2"), 560, 1640, 1.3) + fig(ich_("i2", "hope", arm=("up", "up")), 200, 1900, 1.0) +
             sign("te", 540, 520, 700, 150, ["GARAGE 🏠"], col="#fff", size=80, vis=False, rot=-3) + sign("an", 540, 520, 900, 150, ["„ANFÄNGER!“"], col=GRN, size=80, vis=False, rot=3) +
             sign("re", 540, 800, 900, 150, ["REKORD 🏆"], col=GOLD, size=84, vis=False, rot=-3) + sign("au", 540, 1050, 760, 150, ["AURA ✨"], col="#fff", size=84, vis=False, rot=3))
S["SPRUNG"] = (BG() + '<g id="fl3">' + fig(ich_("i3", "grin", arm=("up", "front")), 540, 1640, 1.2) + '</g>' + pf(540, 1600, 1.0, 330) +
               rotzahl("z3", 820, 520, 0, .9, "SEKUNDEN") + sign("v4", 540, 860, 900, 150, ["SEK. 31: NUR NACHBAR 😱"], col=RED, fg="#fff", size=58, vis=False, rot=-3))
S["BEN"] = (BG() + fig(person("b4", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh"), start="smug", arm=("front", "hip")), 540, 1860, 1.5) +
            sign("n3", 540, 520, 900, 150, ["NUR 30 SEKUNDEN"], col="#fff", size=70, vis=False, rot=-3) + sign("rz", 540, 790, 900, 150, ["RIZZ: 100 % 😎"], col=GOLD, size=80, vis=False, rot=3))
S["RUNDEN"] = (BG() + '<g id="fl5">' + fig(ich_("i5", "panic", arm=("up", "up")), 540, 1700, 1.2) + f'<g transform="translate(540 1500)">{tropfen(10)}</g></g>' +
               rotzahl("z5", 820, 520, 0, .9, "MINUTEN") + sign("sb", 540, 800, 960, 150, ["SCHNEEMANN ⛄"], col="#fff", size=68, vis=False, rot=-3))
S["HUND"] = (BG() + '<g id="fl6"><g transform="translate(540 1380)"><g transform="translate(0 100) scale(.6)">' + DOGSVG.replace('translate(560 1850)', 'translate(0 0)') + '</g></g></g>' + pf(540, 1750, 1.0, 360) +
             sign("hu", 540, 540, 900, 150, ["HUND: AURA 100 %"], col=GOLD, size=64, vis=False, rot=-3) + sign("im", 540, 800, 900, 150, ["ICH: AURA 3 %"], col="#fff", size=68, vis=False, rot=3))
S["MAMA2"] = (BG() + pf(700, 1700, 1.0, 360) + auto(300, 1650, 1.2, "fl7") + fig(ich_("i7", "shock", arm=("up", "up")), 880, 1820, 1.1) +
              sign("me", 540, 540, 900, 150, ["WARME HEIZUNG 🔥"], col=GRN, size=68, vis=False, rot=-3) + sign("ru", 540, 800, 900, 150, ["HUPT: TÜÜÜT! 📯"], col="#fff", size=68, vis=False, rot=3))
S["TROPF"] = (BG() + fig(papa("o8", "smug", ("up", "front")), 800, 1880, 1.2) + fig(ich_("i8", "sad", arm=("up", "up")), 300, 1880, 1.0) + f'<g transform="translate(300 1860)">{tropfen(12)}</g>' +
              sign("sg", 540, 540, 700, 150, ["SIGMA 😎"], col=GRN, size=90, vis=False, rot=-3) + sign("ob", 540, 800, 900, 150, ["ICH: EISFINGER 🥶"], col="#fff", size=74, vis=False, rot=3))
S["ZAEHLER"] = (BG() + '<g id="fl9">' + fig(ich_("i9", "sad", arm=("up", "up")), 540, 1800, 1.3) + f'<g transform="translate(540 1700)">{tropfen(10)}</g></g>' + rotzahl("z9", 540, 520, 4, 1.1, "MINUTEN", red=True) +
                sign("os", 540, 880, 900, 150, ["QUIETSCH! 🦆"], col=RED, fg="#fff", size=66, vis=False, rot=-3))
S["FRAGE"] = (BG() + fig(ich_("i10", "sad", arm=("up", "up")), 300, 1880, 1.0) + fig(person("b10", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin"), start="grin", arm=("front", "hip")), 830, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE VIELE SEKUNDEN", "ZU LANG GEKRATZT?"], col="#fff", size=66))
S["CTA"] = (BG() + fig(ich_("i11", "grin", arm=("up", "front")), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "dreißig") - .1, .4, .5))
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2 - .05)});')
ti = w("s1", "Ich") - .1; cut(ti, 270, 1100, 1.15); FX += [("whoosh", ti, .3, .4), ("hit", w("s1", "vierzig") if False else w("s1", "vier") + .1, .4, .4)]
to_ = w("s1", "Papa") - .15; cut(to_, 780, 1150, 1.15); FX += [("swoosh", to_, .4, .4), ("chime", w("s1", "null"), .4, .5)]
tq = w("s1", "Wie") - .1; cut(tq, 540, 960, 1.05)
scene("s2", (640, 1300, 1.0), [dict(pop="te", word="Garage", dt=-.15, cam=(620, 1100, 1.2), sfx="pop"), dict(pop="an", word="Anfänger", dt=-.2, hide="te", cam=(600, 1150, 1.2), sfx="boing"),
                               dict(pop="re", word="Rekord", dt=-.2, hide="an", cam=(540, 1000, 1.05), sfx="chime"), dict(pop="au", word="Aura", dt=-.2, cam=(540, 1100, 1.1), sfx="pop")])
t3 = scene("s3", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.15), word="eins", dt=-.1, fx="tick", vol=.5), dict(cam=(540, 1100, 1.2), word="zwei", dt=-.1, fx="tick", vol=.5), dict(cam=(540, 1100, 1.25), word="drei", dt=-.1, fx="tick", vol=.5),
                                    dict(pop="v4", word="Nachbarn", dt=-.15, cam=(540, 1000, 1.05), sfx="boing", shake=1)])
J.append(f'tl.to("#fl3", {{ y: -60, duration: .2, yoyo: true, repeat: 5, ease: "sine.out" }}, {F(w("s3", "eins") - .15)});')
J.append(f'tl.to("#fl3", {{ y: 90, duration: .7, ease: "power2.in" }}, {F(w("s3", "Nachbarn") - .1)});')
settext("z3-t", w("s3", "eins") - .05, "1", "0"); settext("z3-t", w("s3", "zwei") - .05, "2", "1"); settext("z3-t", w("s3", "drei") - .05, "3", "2"); settext("z3-t", w("s3", "dreißig") - .05, "30", "3")
J.append(f'tl.set("#z3-r", {{ opacity: 1 }}, {F(w("s3", "dreißig") - .05)});')
scene("s4", (540, 1300, 1.0), [dict(pop="n3", word="dreißig", dt=-.2, cam=(540, 1050, 1.1), sfx="pop"), dict(pop="rz", word="Rizz", dt=-.2, hide="n3", cam=(540, 1000, 1.15), sfx="chime")])
t5 = scene("s5", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.2), word="weiter", dt=-.1, fx="tick", vol=.5), dict(pop="z5", word="vier", dt=-.2, cam=(700, 900, 1.2), sfx="hit"), dict(pop="sb", word="Schneemann", dt=-.3, cam=(540, 1000, 1.1), sfx="boing", shake=1)])
J.append(f'tl.fromTo("#fl5", {{ y: 0 }}, {{ y: -50, duration: .22, ease: "sine.inOut", repeat: 19, yoyo: true, immediateRender: false }}, {F(t5 + .1)});')
settext("z5-t", w("s5", "vier") - .05, "4", "0")
t6 = scene("s6", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.2), word="dreht", dt=-.1, fx="whoosh", vol=.5), dict(pop="hu", word="Hund", dt=-.1, n=2, cam=(540, 1000, 1.1), sfx="pop"), dict(pop="im", word="Aura", dt=-.3, hide="hu", cam=(540, 1000, 1.1), sfx="boing")])
J.append(f'tl.to("#fl6", {{ rotation: 1260, transformOrigin: "50% 50%", svgOrigin: "540 1480", duration: 4.5, ease: "power1.in" }}, {F(t6 + .3)});')
scene("s7", (500, 1450, 1.0), [dict(pop="me", word="Heizung", dt=-.2, cam=(400, 1450, 1.1), sfx="pop"), dict(pop="ru", word="hupt", dt=-.3, hide="me", cam=(800, 1500, 1.15), sfx="chime", shake=1)])
J.append(f'tl.to("#fl7", {{ x: 640, duration: 1.6, ease: "power1.in" }}, {F(w("s7", "fährt") - .1)});')
scene("s8", (540, 1300, 1.0), [dict(pop="sg", word="Sigma", dt=-.2, cam=(800, 1500, 1.25), sfx="boing"), dict(pop="ob", word="Eisfingern", dt=-.3, hide="sg", cam=(300, 1300, 1.2), sfx="chime", shake=1)])
t9 = scene("s9", (540, 1100, 1.0), [dict(cam=(540, 600, 1.4), word="vier", dt=-.1, fx="hit", vol=.5), dict(pop="os", word="quietsche", dt=-.2, cam=(540, 1000, 1.05), sfx="klong", shake=1)])
J.append(f'tl.to("#fl9", {{ rotation: 4, transformOrigin: "50% 100%", svgOrigin: "540 1800", duration: .3, yoyo: true, repeat: 9 }}, {F(w("s9", "quietsche"))});')
t10 = scene("s10", (540, 1000, 1.0)); cam(t10 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t10 + .2)});')
t11 = scene("s11", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t11 + .3)});')
tdn = w("s11", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s2"]), ("MAMA", t["s2"], t["s3"]), ("SPRUNG", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("RUNDEN", t["s5"], t["s6"]), ("HUND", t["s6"], t["s7"]), ("MAMA2", t["s7"], t["s8"]),
        ("TROPF", t["s8"], t["s9"]), ("ZAEHLER", t["s9"], t["s10"]), ("FRAGE", t["s10"], t["s11"]), ("CTA", t["s11"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, "NACH 30 SEK.: TAUT 🧊"), (t["s2"], f"PAPA: {G_}0 SEK.{X}"), (t["s3"], "SEKUNDE 31 😱"), (t["s4"], "BEN: 30 SEKUNDEN"), (t["s5"], f"ICH: {R}4 MINUTEN{X}"), (t["s6"], "DER HUND 🐶"),
        (t["s7"], "PAPAS AUTO 🚗"), (t["s8"], "PAPA: SIGMA"), (t["s9"], f"ZÄHLER: {R}4 MIN.{X}"), (t["s10"], "DEINE ANTWORT 👇"), (t["s11"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"DREI", "VIERTEN", "ZWÖLF", "NULL", "PAPA", "GARAGE", "HEIZUNG", "HUPT", "SCHNEEMANN", "NACHBARN", "DREIßIG", "VIER", "EISFINGERN", "AURA", "REKORD", "ANFÄNGER", "AUTO", "EINS", "ZWEI", "RIZZ", "HUNDERT", "ZEHN", "HUND", "SIGMA", "QUIETSCHE",
       "TEIL", "KOMMENTARE", "FORTSETZUNG", "SEKUNDEN"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1720, "LOOP": 1720})
patch_and_caps(sets, CAPTOP)
shot_check([a for _, a, _ in sets], END)
