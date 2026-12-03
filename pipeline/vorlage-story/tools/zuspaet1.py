"""STORY „In dieser Stadt …“ – „Zu-spät-Stadt“, TEIL 1: Für jede Minute Verspätung wird man 1 cm kleiner.
Ich Ø 12 Min vs. Opa 0 Min (geteiltes Bild ab 0,0 s). Twist: ich bin schon Kind-Größe (110 cm). Loop: Schlussbild = Anfangsbild.
Aufruf (im Projektordner mit voice.json + assets/vo/timing.json): /usr/bin/python3 tools/zuspaet1.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
HAT = ('<rect x="-112" y="-120" width="224" height="26" rx="8" fill="#5c4033" stroke="#111" stroke-width="5"/>'
       '<rect x="-72" y="-190" width="144" height="80" rx="14" fill="#6d4c41" stroke="#111" stroke-width="5"/><rect x="-72" y="-134" width="144" height="16" fill="#e63946"/>')
CAP = ('<path d="M-100 -90 Q0 -170 100 -90 Z" fill="#1d3557" stroke="#111" stroke-width="5"/><rect x="-10" y="-100" width="130" height="18" rx="8" fill="#14233b" stroke="#111" stroke-width="4"/>')
GLAS = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
EXI = ("neutral", "happy", "shock", "panic", "sad", "laugh", "tired")

def txt(x, y, s, size=60, col="#111"):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col};stroke:#111;stroke-width:{3 if col != "#111" else 0}px;paint-order:stroke">{s}</text>'
def drop(uid, inner): return f'<g id="{uid}" opacity="0">{inner}</g>'
def ich(uid, start="neutral", arm=("down", "down"), extra=""): return person(uid, "ich", "#6b3e26", "#118ab2", exprs=EXI, start=start, arm=arm, extra=extra)
def opa(uid, start="neutral", arm=("down", "down")): return person(uid, "mann", "#dddddd", "#8d6e63", skin="#e0b28a", exprs=("neutral", "happy", "shock", "laugh"), start=start, arm=arm, head_acc=HAT + GLAS)
def lena(uid, start="happy", arm=("down", "down")): return person(uid, "lena", "#f4d35e", "#e76f51", exprs=("happy", "shock", "laugh", "sad", "neutral"), start=start, arm=arm)
def fahrer(uid, start="neutral", arm=("down", "down")): return person(uid, "mann", "#555", "#2a9d8f", skin="#d9a066", exprs=("neutral", "shock", "happy", "laugh"), start=start, arm=arm, head_acc=CAP)
def date(uid, start="hope", arm=("down", "front")): return person(uid, "mia", "#7b2cbf", "#ffbe0b", skin="#f2c9a5", exprs=("hope", "laugh", "happy", "shock"), start=start, arm=arm)
def tiny(uid, k, ex="happy", arm=("down", "down")):
    hair = ("mann", "lena", "oma", "ich", "mann", "ben")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#7b2cbf", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)
def bdg(uid, text, col, x, fy, s, size=64, chars=7, vis=True):
    """Zahlen-Schild über dem Kopf (feste Größe, unabhängig von der Figurengröße)."""
    return fig(badge(uid, text, col=col, fg="#fff", y=0, size=size, chars=chars, vis=vis), x, fy - 545 * s, 1)
def shrink(fig_id, badge_id, t, s0, s1, d=.35):
    J.append(f'tl.to("#{fig_id}", {{ scale: {s1 / s0:.3f}, transformOrigin: "50% 100%", duration: {d}, ease: "back.out(2)" }}, {F(t)});')
    if badge_id: J.append(f'tl.to("#{badge_id}", {{ y: {496 * (s0 - s1):.0f}, duration: {d}, ease: "back.out(2)" }}, {F(t)});')
def ruler(x, fy, cm_px, upto):
    s = f'<rect x="{x - 10}" y="{fy - upto * cm_px:.0f}" width="20" height="{upto * cm_px:.0f}" fill="#fff" stroke="#111" stroke-width="4"/>'
    for c in range(0, upto + 1, 10):
        s += f'<path d="M{x - 10} {fy - c * cm_px:.0f} h-30" stroke="#111" stroke-width="4"/>'
    return s
def kitchen_door():
    return '<rect x="300" y="900" width="480" height="660" fill="#6b4226" stroke="#111" stroke-width="8"/><rect x="330" y="930" width="420" height="600" fill="#8d5a36"/>'

S = {}; FX = []
# ---------- Sets ----------
def split(sfx):
    L = (room_bg("#cdb4db", "#9a8c98", win=False) + fig(ich(f"i{sfx}", "tired"), 270, 1560, .8) + bdg(f"bi{sfx}", "12 MIN", RED, 270, 1560, .8, 70))
    R = (room_bg("#ffd6a5", "#a26b45", win=False) + fig(opa(f"o{sfx}", "happy"), 800, 1560, 1.2) + bdg(f"bo{sfx}", "0 MIN", GREEN, 800, 1560, 1.2, 70, 5))
    names = txt(270, 1880, "ICH", 90, "#fff") + txt(800, 1880, "OPA", 90, "#fff")
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>{names}')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")  # LOOP = identisches Anfangsbild
# s1 Teil 2: Schrumpfen
S["SCHRUMPF"] = (room_bg("#cdb4db", "#9a8c98", win=False) + ruler(900, 1560, 4.4, 150) + txt(880, 880, "cm", 50, "#fff") +
                 fig(ich("i1", "happy", arm=("down", "front")), 480, 1560, 1.2) + bdg("b1", "5 MIN", RED, 480, 1560, 1.2, 80, 5) + drop("m1", txt(540, 560, "-5 CM", 200, "#ff4d5a")) +
                 "".join(drop(f"k1{k}", txt(150 + k * 0, 700, "", 10)) for k in range(0)))
S["GEHEIM"] = (room_bg("#cdb4db", "#9a8c98", win=False) + fig(ich("i3", "tired", arm=("down", "front")), 540, 1500, 1.3) + bdg("b3", "12 MIN", RED, 540, 1500, 1.3, 80) +
               '<rect x="350" y="520" width="380" height="150" rx="26" fill="#111" opacity="0" id="cover3"/>' + bubble("bb3", ["PSSST!"], 800, 560, 460, tail=(-.4, 1), size=80))
S["OPA"] = (room_bg("#ffd6a5", "#a26b45", win=False) + kitchen_door() + '<rect x="300" y="900" width="480" height="40" fill="#4a2c15"/>' +
            fig(opa("o4", "happy", arm=("down", "front")), 540, 1560, 1.12) + bdg("b4", "0 MIN", GREEN, 540, 1560, 1.12, 80, 5) +
            drop("c4", txt(540, 560, "2,20 M", 190, "#ffd166")) + bubble("bb4", ["AU!"], 820, 760, 300, tail=(-.4, 1), size=90) + ruler(110, 1560, 3.2, 220))
S["LENA"] = (street_bg() + '<rect x="560" y="500" width="440" height="130" rx="20" fill="#111" stroke="#fff" stroke-width="6"/>' + txt(780, 600, "KINO", 90, "#ffd166") +
             fig(lena("l5", "happy"), 440, 1580, 1.2) + bdg("b5", "5 MIN", RED, 440, 1580, 1.2, 80, 5) + drop("m5", txt(540, 480, "-5 CM", 200, "#ff4d5a")) + ruler(940, 1580, 4.4, 150))
bus = ('<g id="bus"><rect x="60" y="740" width="960" height="520" rx="50" fill="#ffd60a" stroke="#111" stroke-width="8"/>'
       '<rect x="100" y="780" width="880" height="320" rx="24" fill="#8ecae6" stroke="#111" stroke-width="6"/>'
       '<path d="M300 780 V1100 M500 780 V1100" stroke="#111" stroke-width="6"/>' + '<g id="drv">' + fig(fahrer("f6", "neutral", arm=("down", "front")), 820, 1230, .55) + '</g>' +
       '<rect x="100" y="1100" width="880" height="160" fill="#ffd60a" stroke="#111" stroke-width="6"/><rect x="100" y="1250" width="880" height="14" fill="#111" opacity=".2"/>'
       '<rect x="160" y="1140" width="420" height="80" rx="16" fill="#111"/><text x="370" y="1200" text-anchor="middle" style="font:900 56px Inter,sans-serif;fill:#ffd166" id="busT">LINIE 7: +10 MIN</text>'
       '<circle cx="260" cy="1270" r="76" fill="#222" stroke="#111" stroke-width="8"/><circle cx="260" cy="1270" r="30" fill="#aaa"/><circle cx="800" cy="1270" r="76" fill="#222" stroke="#111" stroke-width="8"/><circle cx="800" cy="1270" r="30" fill="#aaa"/></g>')
S["BUS"] = street_bg() + bus + drop("z6", txt(540, 560, "WEG!", 220, "#ffd166"))
S["DATE"] = (street_bg(night=True) + fig(ich("i7", "panic", arm=("down", "front")), 540, 1650, 1.1) + bdg("b7", "20:00", RED, 540, 1650, 1.1, 90, 5) +
             drop("hs7", txt(540, 700, "RENN!", 220, "#ffd166")) + txt(540, 520, "RESTAURANT", 80, "#ffd166"))
SX = lambda k: fig(tiny(f"d8{k}", k, ("shock", "panic", "shock", "happy", "shock", "panic")[k]), (90, 270, 810, 990, 180, 900)[k], (1500, 1500, 1500, 1500, 1260, 1260)[k], .75)
S["HINDER"] = (street_bg() +
               '<g id="amp8"><rect x="130" y="760" width="40" height="540" fill="#333" stroke="#111" stroke-width="5"/><rect x="60" y="560" width="180" height="300" rx="30" fill="#222" stroke="#111" stroke-width="6"/>'
               '<circle cx="150" cy="625" r="40" fill="#e63946"/><circle cx="150" cy="710" r="40" fill="#555"/><circle cx="150" cy="795" r="40" fill="#555"/></g>'
               '<g id="zug8"><rect x="560" y="640" width="440" height="200" rx="40" fill="#3a86ff" stroke="#111" stroke-width="7"/><rect x="600" y="680" width="100" height="70" fill="#fff"/><rect x="730" y="680" width="100" height="70" fill="#fff"/><rect x="860" y="680" width="100" height="70" fill="#fff"/></g>'
               '<g id="hund8" opacity="0"><g transform="translate(780 1300)"><rect x="-90" y="-80" width="180" height="90" rx="30" fill="#c68642" stroke="#111" stroke-width="6"/><rect x="60" y="-130" width="90" height="80" rx="24" fill="#c68642" stroke="#111" stroke-width="6"/><rect x="100" y="-100" width="12" height="12" fill="#111"/>'
               '<rect x="120" y="-70" width="60" height="26" rx="10" fill="#e63946" stroke="#111" stroke-width="5"/><path d="M-90 -50 L-140 -100" stroke="#111" stroke-width="12" stroke-linecap="round"/></g></g>' +
               fig(ich("i8", "panic", arm=("down", "front")), 440, 1700, 1.15) + bdg("b8", "0 CM", RED, 440, 1700, 1.15, 84, 6) + ruler(950, 1700, 3.2, 120))
S["ANKUNFT"] = (street_bg() + "".join(SX(k) for k in range(6)) + fig(ich("i9", "sad", arm=("down", "down")), 540, 1740, .75) + bdg("b9", "-12 CM", RED, 540, 1740, .75, 100, 6, vis=False))
S["REAKT"] = (street_bg() + fig(opa("o10", "neutral", arm=("down", "front")), 190, 1600, .85) + fig(lena("l10", "laugh", arm=("up", "up")), 540, 1600, .85) +
              fig(fahrer("f10", "happy", arm=("up", "up")), 890, 1600, .85) + drop("nl10", txt(890, 780, "0", 300, "#2dc653")) + drop("hh10", txt(540, 760, "HAHA", 100, "#ffd166")) + drop("ts10", txt(190, 820, "TSTS", 90, "#fff")))
S["TWIST"] = (room_bg("#ffd6a5", "#a26b45", win=True) +
              '<g id="gh11" opacity="0"><path d="M60 1000 H1020" stroke="#fff" stroke-width="8" stroke-dasharray="26 18"/></g>' + drop("gt11", txt(700, 960, "FRÜHER: 180 CM", 70, "#ffd166")) +
              '<path d="M60 1213 H1020" stroke="#ff4d5a" stroke-width="8" stroke-dasharray="26 18"/>' + txt(300, 1180, "JETZT: 110 CM", 70, "#ff4d5a") +
              fig(date("dt11", "hope"), 260, 1560, 1.35) + fig(ich("i11", "sad", arm=("down", "front")), 800, 1560, .7) + drop("bl11", '<g transform="translate(937 1020)"><path d="M0 130 Q-20 200 0 300" stroke="#111" stroke-width="5" fill="none"/><ellipse cx="0" cy="40" rx="70" ry="90" fill="#e63946" stroke="#111" stroke-width="6"/><path d="M-12 128 L12 128 L0 142 Z" fill="#e63946" stroke="#111" stroke-width="4"/></g>') +
              bdg("b11", "110 CM", RED, 800, 1560, .7, 90, 7, vis=False))
S["MAMA"] = (room_bg("#cdb4db", "#9a8c98", win=True) + fig(ich("i12", "panic", arm=("down", "front"), extra='<g transform="translate(196 -330)"><rect x="-26" y="-60" width="52" height="90" rx="10" fill="#222" stroke="#111" stroke-width="5"/><rect x="-18" y="-50" width="36" height="64" rx="4" fill="#8ecae6"/></g>'), 540, 1650, 1.25) +
             bdg("b12", "-12 CM", RED, 540, 1650, 1.25, 84, 6) + bubble("bb12", ["MAMA:", "WO BLEIBST DU?"], 540, 740, 860, tail=(.6, 1), size=76) + drop("p12", txt(540, 1010, "-1 CM", 230, "#ff4d5a")))
S["FRAGE"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<path d="M540 900 L{540 + 1400 * __import__("math").cos(k * .5236):.0f} {900 + 1400 * __import__("math").sin(k * .5236):.0f} L{540 + 1400 * __import__("math").cos(k * .5236 + .26):.0f} {900 + 1400 * __import__("math").sin(k * .5236 + .26):.0f} Z" fill="#fff" opacity=".07"/>' for k in range(12)) +
              ruler(900, 1500, 7, 150) + '<g id="qq13" opacity="0">' + txt(540, 700, "0 CM = ???", 125, "#ffd166") + '</g>' +
              '<g id="wo13" opacity="0">' + txt(540, 1100, "WIE OFT ZU SPÄT?", 80, "#fff") + '</g>' + fig(ich("i13", "sad", arm=("down", "down")), 400, 1500, .5))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Regel (geteiltes Bild ab 0,0)
cut(0, 540, 1000, 1.0); cam(.02, 540, 1060, 1.12, 3.0, "none"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#bia-in", { scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }, .3);')
cut(1.95, 540, 1050, 1.2)
c1 = round(w("s1", "Fünf") - .15, 2)
cut(c1, 540, 1000, 1.0); FX += [("whoosh", c1, .3, .4)]
tw = w("s1", "weg") - .35; shrink("i1", "b1", tw, 1.2, .95, .35); pop("#m1", tw, .3, "50% 50%"); settext("b1-t", tw, "0 MIN", "5 MIN"); cut(tw, 540, 1000, 1.25); shake(tw + .1, 6, 12); FX += [("boing", tw, .5, .4), ("hit", tw + .1, .5, .4)]
# s2 Ich vs Opa
t2 = t["s2"]; cut(t2, 270, 1000, 1.45); FX += [("swoosh", t2, .4, .4)]
J.append(f'tl.to("#bia-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(t2 + .2)});')
tp = w("s2", "Opa") - .15; cut(tp, 800, 900, 1.35); FX += [("swoosh", tp, .4, .4), ("chime", tp + .4, .4, .6)]
tg = w("s2", "Die") - .15; cut(tg, 540, 760, 1.5); pop("#bb3", tg + .1, .25, "50% 50%")  # Geheimnis-Set
tz = w("s2", "Zahl") - .1; J.append(f'tl.set("#cover3", {{ opacity: 1 }}, {F(tz + .1)});'); FX += [("splat", tz + .1, .4, .4)]
cut(w("s2", "keiner") - .1, 540, 1100, 1.1)
# s3 Opa
t3 = t["s3"]; cut(t3, 540, 1150, 1.0); cam(t3 + .05, 540, 1100, 1.2, 1.5, "none"); FX += [("whoosh", t3, .3, .4)]
th = w("s3", "Hut") - .1; cut(th, 540, 700, 1.5); FX += [("boing", th, .4, .3)]
tc = w("s3", "zwei") - .1; pop("#c4", tc, .3, "50% 50%"); pop("#bb4", tc + .5, .25, "50% 50%"); cut(tc, 540, 800, 1.2); shake(tc + .5, 5, 10); FX += [("hit", tc, .5, .5), ("klong", tc + .5, .4, .4)]
# s4 Lena
t4 = t["s4"]; cut(t4, 440, 1150, 1.05); cam(t4 + .05, 440, 1100, 1.2, 1.5, "none"); FX += [("whoosh", t4, .3, .4)]
tz4 = w("s4", "Zack") - .15; shrink("l5", "b5", tz4, 1.2, .95, .35); settext("b5-t", tz4, "0 MIN", "5 MIN"); pop("#m5", tz4, .3, "50% 50%"); cut(tz4, 480, 1000, 1.35); shake(tz4 + .1, 6, 12); FX += [("boing", tz4, .5, .4), ("hit", tz4 + .05, .5, .4)]
th4 = w("s4", "Hose") - .1; cut(th4, 440, 1500, 1.5); FX += [("tick", th4, .4, .3)]
# s5 Bus
t5 = t["s5"]; cut(t5, 540, 1000, 1.0); cam(t5 + .05, 540, 1000, 1.15, 1.5, "none"); FX += [("whoosh", t5, .3, .4)]
tb = w("s5", "Busfahrer") - .1; cut(tb, 800, 1000, 1.7); FX += [("tick", tb, .4, .3)]
tv = w("s5", "verschwindet") - .1; J.append(f'tl.to("#drv", {{ y: 130, duration: .35, ease: "power2.in" }}, {F(tv)}); tl.set("#drv", {{ opacity: 0 }}, {F(tv + .4)});'); pop("#z6", tv + .1, .3, "50% 50%"); cut(tv, 540, 800, 1.2); FX += [("pop", tv + .1, .5, .3)]
tl_ = w("s5", "allein") - .3; J.append(f'tl.to("#bus", {{ x: 1300, duration: 1.0, ease: "power2.in" }}, {F(tl_)});'); cut(tl_, 540, 1000, 1.0); FX += [("whoosh", tl_, .5, .6)]
# s6 Date
t6 = t["s6"]; cut(t6, 540, 1250, 1.1); cam(t6 + .05, 540, 1200, 1.3, 1.5, "none"); FX += [("chime", t6 + .1, .45, .8)]
tac = w("s6", "acht") - .1; cut(tac, 540, 1000, 1.8); FX += [("tick", tac, .4, .4)]
thb = w("s6", "halb") - .1; settext("b7-t", thb, "20:30", "20:00"); cut(thb, 540, 1200, 1.4); shake(thb + .1, 6, 12); FX += [("hit", thb, .6, .6)]
tl6 = w("s6", "los") - .35; pop("#hs7", tl6, .3, "50% 50%"); cut(tl6, 540, 1000, 1.0); FX += [("whoosh", tl6, .4, .5)]
J.append(f'tl.fromTo("#i7", {{ rotation: -4, transformOrigin: "50% 100%" }}, {{ rotation: 4, duration: .12, yoyo: true, repeat: 15, ease: "sine.inOut", immediateRender: false }}, {F(tl6)});')
# s7 Hindernisse: Zähler im Schild
t7 = t["s7"]; cut(t7, 150, 800, 1.7); FX += [("whoosh", t7, .3, .4)]
J.append(f'tl.fromTo("#amp8", {{ scale: .6, transformOrigin: "50% 100%" }}, {{ scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false }}, {F(t7 + .1)});')
for nm, wd, cx, cy, z, n in (("Ampel", "Ampel", 150, 800, 1.7, 3), ("Zug", "Zug", 780, 740, 1.5, 6), ("Hund", "Hund", 700, 1300, 1.5, 9)):
    tt = w("s7", wd) - .1; cut(tt, cx, cy, z)
    settext("b8-t", tt + .15, f"-{n} CM", f"-{n - 3} CM"); pop("#b8-in", tt + .15, .25, "50% 100%"); shrink("i8", "b8", tt + .15, 1.15, 1.15 - n * .03, .3); FX += [("tick", tt, .5, .4)]
J.append(f'tl.to("#zug8", {{ x: -900, duration: .7, ease: "power2.in" }}, {F(w("s7", "Zug") + .25)});'); FX += [("whoosh", w("s7", "Zug") + .25, .5, .6)]
J.append(f'tl.set("#hund8", {{ opacity: 1 }}, {F(w("s7", "Hund") - .1)});')
tsh = w("s7", "Schuh") - .1; cut(tsh, 600, 1500, 1.6); FX += [("boing", tsh, .4, .3)]
tzz = w("s7", "Zentimeter") - .3; settext("b8-t", tzz, "-12 CM", "-9 CM"); cut(tzz, 440, 1300, 1.3); shake(tzz + .1, 6, 12); FX += [("hit", tzz, .6, .6)]
# s8 Ankunft
t8 = t["s8"]; cut(t8, 540, 1250, 1.0); cam(t8 + .05, 540, 1250, 1.2, 1.5, "none"); FX += [("whoosh", t8, .3, .4)]
tal = w("s8", "Alle") - .1; cut(tal, 540, 1100, 1.4); FX += [("tick", tal, .4, .3)]
tko = w("s8", "Kopf") - .1; cut(tko, 540, 1250, 1.8)
tmi = w("s8", "Minus") - .15; J.append(f'tl.set("#b9", {{ opacity: 1 }}, {F(tmi)});'); pop("#b9-in", tmi, .3, "50% 50%"); cut(tmi, 540, 1200, 1.9); FX += [("hit", tmi, .7, .7)]
J.append(f'tl.to("#b9-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .15, yoyo: true, repeat: 5 }}, {F(tmi + .4)});')
# s9 Reaktionen
t9 = t["s9"]; cut(t9, 190, 1150, 1.5); FX += [("whoosh", t9, .3, .4)]
J.append(f'tl.fromTo("#o10", {{ rotation: -6, transformOrigin: "50% 100%" }}, {{ rotation: 6, duration: .2, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }}, {F(t9 + .3)});')
pop("#ts10", t9 + .5, .25, "50% 50%")
tle = w("s9", "Lena") - .1; cut(tle, 540, 1150, 1.5); pop("#hh10", tle + .4, .25, "50% 50%"); FX += [("boing", tle + .4, .4, .3)]
tbu = w("s9", "Busfahrer") - .1; cut(tbu, 890, 1100, 1.5); pop("#nl10", w("s9", "Null") - .3, .3, "50% 100%"); FX += [("chime", w("s9", "Null") - .2, .4, .6)]
# s10 Twist
t10 = t["s10"]; cut(t10, 260, 1100, 1.4); FX += [("whoosh", t10, .3, .4)]
tsu = w("s10", "Süß") - .1; cut(tsu, 260, 900, 1.8); expr("dt11", "hope", "laugh", tsu); FX += [("pop", tsu, .5, .3)]
tlb = w("s10", "Luftballon") - .3; pop("#bl11", tlb, .3, "50% 100%"); cut(tlb, 800, 1100, 1.5); FX += [("boing", tlb, .4, .3)]
tcm = w("s10", "hundertzehn") - .1; J.append(f'tl.set("#b11", {{ opacity: 1 }}, {F(tcm)});'); pop("#b11-in", tcm, .3, "50% 50%"); cut(tcm, 800, 1250, 1.6); FX += [("hit", tcm, .7, .7)]
tki = w("s10", "Kindergröße") - .15; shake(tki, 8, 14); cut(tki, 540, 1250, 1.1); FX += [("klong", tki, .5, .5)]
tfr = w("s10", "Früher") - .1; J.append(f'tl.set("#gh11", {{ opacity: 1 }}, {F(tfr)});'); pop("#gt11", tfr, .3, "50% 50%"); cut(tfr, 540, 1000, 1.0); FX += [("riser", tfr, .4, .8)]
# s11 Mama
t11 = t["s11"]; cut(t11, 540, 1150, 1.1); cam(t11 + .05, 540, 1150, 1.35, 1.5, "none"); FX += [("whoosh", t11, .3, .4)]
tha = w("s11", "Handy") - .1; pop("#bb12", tha + .2, .25, "50% 50%"); J.append(f'tl.fromTo("#i12", {{ rotation: -3, transformOrigin: "50% 100%" }}, {{ rotation: 3, duration: .1, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }}, {F(tha)});'); FX += [("chime", tha, .5, .8)]
tsc = w("s11", "Schon") - .1; cut(tsc, 540, 1250, 1.3)
tz11 = w("s11", "Zentimeter") - .25; pop("#p12", tz11, .3, "50% 50%"); settext("b12-t", tz11, "-13 CM", "-12 CM"); shrink("i12", "b12", tz11, 1.25, 1.1, .3); cut(tz11, 540, 1000, 1.0); shake(tz11 + .1, 6, 12); FX += [("hit", tz11, .6, .6)]
# s12 Frage
t12 = t["s12"]; cut(t12, 540, 1000, 1.0); pop("#qq13", t12 + .1, .3, "50% 50%"); FX += [("riser", t12, .3, .9)]
tw12 = w("s12", "Wie") - .15; pop("#wo13", tw12, .3, "50% 50%"); cut(tw12, 540, 1000, 1.0)
# s13 Ende = Loop
t13 = t["s13"]; cut(t13, 540, 960, 1.12); cam(t13 + .3, 540, 960, 1.0, 1.0, "power2.inOut"); FX += [("whoosh", t13 - .2, .25, .3)]
J.append(f'tl.to("#biz-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t13 + .2)});')
FX += [("glitch", en("s13") - 1.6, .25, .4)]
tk13 = w("s13", "Kommentare") - .1; cut(tk13, 800, 1000, 1.3); cut(w("s13", "Fortsetzung") - .1, 540, 960, 1.0)

sets = [("SPLIT", 0, c1), ("SCHRUMPF", c1, t2), ("SPLIT", t2, tg), ("GEHEIM", tg, t3), ("OPA", t3, t4), ("LENA", t4, t5), ("BUS", t5, t6), ("DATE", t6, t7), ("HINDER", t7, t8),
        ("ANKUNFT", t8, t9), ("REAKT", t9, t10), ("TWIST", t10, t11), ("MAMA", t11, t12), ("FRAGE", t12, t13), ("LOOP", t13, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"1 MIN ZU SPÄT = {R}1 CM{X} KLEINER"), (c1, f"5 MIN ZU SPÄT = {R}-5 CM{X}"), (t2, f"ICH {R}Ø 12 MIN{X} | OPA {G_}0 MIN{X}"), (tg, "MEIN GEHEIMNIS!"),
        (t3, f"OPA: {G_}0 MIN{X} | 2,20 M"), (t4, f"LENA: {R}5 MIN{X} ZU SPÄT"), (t5, f"BUS: {R}10 MIN{X} ZU SPÄT"), (t6, f"DATE UM {G_}20:00{X}"),
        (t7, f"JEDE MINUTE = {R}1 CM{X}"), (t8, f"ICH: {R}12 MIN{X} ZU SPÄT"), (t9, "ALLE REAGIEREN"), (t10, f"NUR NOCH {R}110 CM{X}"), (t11, f"NOCH {R}1 CM{X} WENIGER"),
        (t12, f"{R}0 CM{X} = ???"),
        (t13, "<span style='font-size:44px;line-height:1.2'>Folg mir und schreib „Teil 2“ in die<br>Kommentare, dann kommt die Fortsetzung!</span>")]
HOT = {"MIN", "MINUTEN", "MINUTE", "ZENTIMETER", "KLEINER", "VERSPÄTUNG", "NULL", "ZACK", "WEG", "SPÄT", "KINDERGRÖSSE", "KINDERGRÖẞE", "LUFTBALLON", "TEIL", "FOLG", "GEHEIMNIS", "MINUS", "CM", "RIESENGROSS", "RIESENGROẞ", "RIESENGROẞ!", "KOMMENTARE", "FORTSETZUNG"}
try:
    from clampcam import clamp_cam; clamp_cam(J)
except Exception as e:
    print("clampcam übersprungen:", e)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1250, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
