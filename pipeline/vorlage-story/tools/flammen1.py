"""STORY „In dieser Stadt …“ – „Flammen-Stadt“, TEIL 1: Die Flamme über dem Kopf erlischt nach 24 Stunden ohne Nachricht.
Ich 3 Tage vs. Lena 812 Tage (geteiltes Bild ab 0,0 s). Schwäche: ich schicke nur Smileys. Twist: Lena antwortet mit „.“ – der zählt, mein Smiley nicht: meine Flamme geht aus.
Loop: Schlussbild = Anfangsbild. Aufruf (im Projektordner mit voice.json + assets/vo/timing.json): /usr/bin/python3 tools/flammen1.py"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
HAT = ('<rect x="-112" y="-120" width="224" height="26" rx="8" fill="#5c4033" stroke="#111" stroke-width="5"/>'
       '<rect x="-72" y="-190" width="144" height="80" rx="14" fill="#6d4c41" stroke="#111" stroke-width="5"/><rect x="-72" y="-134" width="144" height="16" fill="#e63946"/>')
GLAS = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
EXI = ("neutral", "happy", "shock", "panic", "sad", "laugh", "tired")

def txt(x, y, s, size=60, col="#111"):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col};stroke:#111;stroke-width:{3 if col != "#111" else 0}px;paint-order:stroke">{s}</text>'
def drop(uid, inner): return f'<g id="{uid}" opacity="0">{inner}</g>'
def ich(uid, start="neutral", arm=("down", "down"), extra="", arm2=None): return person(uid, "ich", "#6b3e26", "#118ab2", exprs=EXI, start=start, arm=arm, arm2=arm2, extra=extra)
def opa(uid, start="neutral", arm=("down", "down"), arm2=None): return person(uid, "mann", "#dddddd", "#8d6e63", skin="#e0b28a", exprs=("neutral", "happy", "shock", "laugh", "sad"), start=start, arm=arm, arm2=arm2, head_acc=HAT + GLAS)
def lena(uid, start="happy", arm=("down", "down")): return person(uid, "lena", "#f4d35e", "#e76f51", exprs=("happy", "shock", "laugh", "sad", "neutral"), start=start, arm=arm)
def ben(uid, start="neutral", arm=("down", "down")): return person(uid, "ben", "#2d6a4f", "#9d4edd", skin="#c68642", exprs=("neutral", "shock", "laugh", "panic", "happy"), start=start, arm=arm)
def krause(uid, start="neutral", arm=("down", "down")): return person(uid, "mann", "#9e9e9e", "#6d597a", exprs=("neutral", "shock", "sad", "happy"), start=start, arm=arm, head_acc=GLAS)
def gen(uid, start="happy"): return person(uid, "mann", "#3d2b1f", "#e76f51", skin="#c68642", exprs=("happy", "shock", "sad"), start=start)
def bdg(uid, text, col, x, fy, s, size=64, chars=7, vis=True):
    return fig(badge(uid, text, col=col, fg="#fff", y=0, size=size, chars=chars, vis=vis), x, fy - 545 * s, 1)

# ---------- Flammen ----------
FL = []
def flame_svg(uid, fs=1.0):
    FL.append(uid)
    return (f'<g id="{uid}"><g id="{uid}-f"><g transform="scale({fs})">'
            '<path d="M0 -150 C30 -105 70 -75 62 -28 C57 8 28 26 0 26 C-28 26 -57 8 -62 -28 C-72 -75 -30 -95 0 -150 Z" fill="#ff7b00" stroke="#111" stroke-width="6"/>'
            '<path d="M0 -84 C18 -54 40 -38 34 -8 C30 8 14 16 0 16 C-14 16 -30 8 -34 -8 C-40 -38 -16 -58 0 -84 Z" fill="#ffd60a"/></g></g></g>')
def fl(uid, x, fy, s, fs=1.0, size=64):
    """Flamme direkt über dem Zahlen-Schild einer Figur (Schild: bdg mit gleichem x, fy, s, size)."""
    return fig(flame_svg(uid, fs), x, fy - 545 * s - size - 8, 1)
def snuff(uid, t, d=.22):
    J.append(f'tl.to("#{uid}", {{ opacity: 0, scale: .1, transformOrigin: "50% 100%", duration: {d}, ease: "power2.in" }}, {F(t)});')
def puff(sel, t):
    J.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: 30, scale: .4, transformOrigin: "50% 100%" }}, {{ opacity: 1, y: -40, scale: 1.2, duration: .35, ease: "power2.out", immediateRender: false }}, {F(t)}); tl.to("{sel}", {{ opacity: 0, y: -130, duration: .7 }}, {F(t + .5)});')
def smoke(uid, x, y):
    return drop(uid, f'<g transform="translate({x} {y})"><circle cx="0" cy="0" r="46" fill="#bbb" stroke="#111" stroke-width="5"/><circle cx="-46" cy="-34" r="34" fill="#ccc" stroke="#111" stroke-width="5"/><circle cx="44" cy="-48" r="38" fill="#aaa" stroke="#111" stroke-width="5"/></g>')
def smiley(uid, x, y, r=60, vis=False):
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y})"><circle r="{r}" fill="#ffd60a" stroke="#111" stroke-width="6"/>'
            f'<circle cx="{-r * .35:.0f}" cy="{-r * .2:.0f}" r="{r * .12:.0f}" fill="#111"/><circle cx="{r * .35:.0f}" cy="{-r * .2:.0f}" r="{r * .12:.0f}" fill="#111"/>'
            f'<path d="M{-r * .5:.0f} {r * .2:.0f} Q0 {r * .8:.0f} {r * .5:.0f} {r * .2:.0f}" stroke="#111" stroke-width="{max(4, r * .1):.0f}" fill="none" stroke-linecap="round"/></g>')
HEART = '<path d="M0 30 C-60 -20 -40 -70 0 -40 C40 -70 60 -20 0 30 Z" fill="#ff4d6d" stroke="#111" stroke-width="5"/>'
def cross(x, y, r=90): return f'<path d="M{x - r} {y - r} L{x + r} {y + r} M{x + r} {y - r} L{x - r} {y + r}" stroke="#e63946" stroke-width="26" stroke-linecap="round"/>'
def chat(pfx, flame=True):
    """Handy gross: Rahmen + Kopfzeile LENA (mit Flamme)."""
    return ('<rect x="190" y="330" width="700" height="1240" rx="80" fill="#111"/><rect x="215" y="360" width="650" height="1180" rx="60" fill="#f8f9fa"/>'
            '<path d="M215 520 H865" stroke="#ced4da" stroke-width="5"/>' + txt(500, 470, "LENA", 76, "#111") + fig(flame_svg(f"{pfx}hf", .32), 700, 484, 1))

S = {}; FX = []
# ---------- Sets ----------
def split(sfx):
    L = (room_bg("#cdb4db", "#9a8c98", win=False) + fig(ich(f"i{sfx}", "tired"), 270, 1560, .8) + bdg(f"bi{sfx}", "3 TAGE", RED, 270, 1560, .8, 70, 6) + fl(f"fi{sfx}", 270, 1560, .8, .55, 70))
    R = (room_bg("#ffd6a5", "#a26b45", win=False) + fig(lena(f"l{sfx}", "happy"), 800, 1560, 1.1) + bdg(f"bl{sfx}", "812 TAGE", GREEN, 800, 1560, 1.1, 70, 8) + fl(f"fl{sfx}", 800, 1560, 1.1, 1.15, 70))
    names = txt(270, 1880, "ICH", 90, "#fff") + txt(800, 1880, "LENA", 90, "#fff")
    extra = (drop("sm2", fig(smiley("sm2i", 0, 0, 64, True), 270, 700, 1) + '<path d="M215 770 L270 840 L325 770" fill="none"/>')) if sfx == "a" else ""
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>{names}{extra}')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")  # LOOP = identisches Anfangsbild
# s1: Regel – Uhr, Flamme erlischt
CY = 520
clock = (f'<circle cx="540" cy="{CY}" r="150" fill="#fff" stroke="#111" stroke-width="10"/>' + "".join(f'<path d="M{540 + 120 * math.sin(k * 1.5708):.0f} {CY - 120 * math.cos(k * 1.5708):.0f} L{540 + 140 * math.sin(k * 1.5708):.0f} {CY - 140 * math.cos(k * 1.5708):.0f}" stroke="#111" stroke-width="10"/>' for k in range(4)) +
         f'<g id="hand"><path d="M540 {CY} V{CY - 110}" stroke="#e63946" stroke-width="14" stroke-linecap="round"/></g><circle cx="540" cy="{CY}" r="14" fill="#111"/>')
S["REGEL"] = (room_bg("#ffe8d6", "#c8a27c", win=False) + clock + fig(gen("r1", "happy"), 540, 1600, 1.2) + bdg("br", "24 STD", RED, 540, 1600, 1.2, 80, 6) + fl("fr", 540, 1600, 1.2, 1.0, 80) +
              smoke("sk1", 540, 1010) + drop("pf1", txt(540, 940, "PFFT!", 160, "#ffd166")))
# s3: Lena schreibt
S["LENA"] = (room_bg("#ffe5ec", "#c9a27c", win=True) + fig(lena("l3", "happy", arm=("down", "front")), 540, 1600, 1.25) + bdg("b3", "7:00 UHR", GREEN, 540, 1600, 1.25, 76, 8) + fl("f3", 540, 1600, 1.25, 1.0, 76) +
             drop("h3", "".join(fig(HEART, hx, hy, .9) for hx, hy in ((150, 1000), (260, 800), (900, 1000), (820, 800), (940, 1250)))) + bubble("bb3", ["GUTEN MORGEN!"], 540, 470, 760, tail=(0, 1), size=70))
# s4: Opa + Brieftaube, wärmt sich an meiner Flamme
taube = ('<g id="tb4" opacity="0"><g transform="translate(0 760)"><ellipse cx="0" cy="0" rx="90" ry="55" fill="#e9ecef" stroke="#111" stroke-width="6"/><circle cx="85" cy="-40" r="34" fill="#e9ecef" stroke="#111" stroke-width="6"/>'
         '<path d="M115 -40 L150 -30 L115 -22 Z" fill="#fb8500" stroke="#111" stroke-width="4"/><circle cx="92" cy="-48" r="7" fill="#111"/><path d="M-20 -10 Q-50 -90 20 -100 Q40 -50 20 -10 Z" fill="#ced4da" stroke="#111" stroke-width="5"/>'
         '<rect x="-110" y="-10" width="46" height="32" rx="4" fill="#fff" stroke="#111" stroke-width="4"/><path d="M-110 -10 L-87 8 L-64 -10" fill="none" stroke="#111" stroke-width="4"/></g></g>')
S["OPA"] = (room_bg("#ffd6a5", "#a26b45", win=False) + fig(opa("o4", "sad", arm=("down", "down"), arm2=("front", "front")), 250, 1600, 1.1) + bdg("b4", "0 TAGE", RED, 250, 1600, 1.1, 76, 6) +
            fig(ich("i4", "happy", arm=("down", "down")), 740, 1600, .9) + bdg("bi4", "3 TAGE", RED, 740, 1600, .9, 70, 6) + fl("f4", 740, 1600, .9, .6, 70) +
            smoke("sk4", 250, 1020) + taube + drop("pt4", txt(540, 640, "TAUBE: 2 TAGE", 84, "#ffd166")))
# s5: Ben 23:59
S["BEN"] = (street_bg(night=True) + fig(ben("n5", "panic", arm=("down", "front")), 480, 1600, 1.0) + bdg("b5", "23:59", RED, 480, 1600, 1.0, 84, 5) + fl("f5", 480, 1600, 1.0, .6, 84) +
            bubble("bb5", ["HI"], 780, 900, 300, tail=(-.5, 1), size=100) + txt(540, 560, "23:59", 190, "#ffd166"))
# s6: Herr Krause + Feuerwehr
truck = ('<g id="tr6"><rect x="440" y="860" width="600" height="360" rx="40" fill="#e63946" stroke="#111" stroke-width="8"/><rect x="740" y="900" width="250" height="150" rx="20" fill="#8ecae6" stroke="#111" stroke-width="6"/>'
         '<rect x="470" y="900" width="270" height="80" rx="16" fill="#111"/>' + txt(605, 955, "FEUERWEHR", 40, "#fff") + '<rect x="460" y="800" width="360" height="30" fill="#adb5bd" stroke="#111" stroke-width="5"/><path d="M500 800 V860 M620 800 V860 M740 800 V860" stroke="#111" stroke-width="6"/>'
         '<circle cx="620" cy="1230" r="70" fill="#222" stroke="#111" stroke-width="8"/><circle cx="620" cy="1230" r="28" fill="#aaa"/><circle cx="900" cy="1230" r="70" fill="#222" stroke="#111" stroke-width="8"/><circle cx="900" cy="1230" r="28" fill="#aaa"/></g>')
lighter = ('<g id="lt6" opacity="0"><g transform="translate(700 1520)"><rect x="-60" y="-200" width="120" height="200" rx="24" fill="#adb5bd" stroke="#111" stroke-width="7"/><rect x="-60" y="-200" width="120" height="50" rx="16" fill="#6c757d" stroke="#111" stroke-width="6"/></g>' +
           fig(flame_svg("fz6", .55), 700, 1300, 1) + '</g>')
S["KRAUSE"] = (street_bg() + truck + fig(krause("k6", "happy", arm=("down", "front")), 330, 1640, 1.1) + bdg("b6", "KRAUSE", "#6d597a", 330, 1640, 1.1, 70, 6) + fl("f6", 330, 1640, 1.1, .9, 70) +
               smoke("sk6", 330, 1000) + drop("pf6", txt(480, 800, "PFFT!", 150, "#ffd166")) + lighter)
# s7: Abends 23:50
S["TELE"] = (room_bg("#3d405b", "#22223b", win=False) + txt(540, 600, "23:50", 220, "#ffd166") + fig(ich("i7", "panic", arm=("down", "front")), 400, 1650, 1.2) + bdg("b7", "3 TAGE", RED, 400, 1650, 1.2, 80, 6) + fl("f7", 400, 1650, 1.2, .7, 80) +
             drop("ph7", '<rect x="720" y="940" width="240" height="420" rx="40" fill="#111" stroke="#fff" stroke-width="6"/><rect x="738" y="970" width="204" height="360" rx="24" fill="#f8f9fa"/>' + smiley("sm7", 840, 1150, 70, True)))
# s8: Lenas Antwort
S["PUNKT"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + chat("p8") +
              drop("m8", '<rect x="500" y="600" width="330" height="180" rx="54" fill="#06d6a0" stroke="#111" stroke-width="6"/>' + smiley("sm8", 665, 690, 58, True) + txt(700, 830, "gesendet", 42, "#555")) +
              drop("a8", '<rect x="250" y="900" width="230" height="180" rx="54" fill="#dee2e6" stroke="#111" stroke-width="6"/><circle cx="365" cy="990" r="18" fill="#111"/>') +
              drop("pk8", txt(540, 1330, "NUR EIN PUNKT", 66, "#ffd166")) + drop("pg8", txt(540, 1460, ".", 300, "#e63946")))
# s9: Twist
S["TWIST"] = (street_bg() + fig(ich("i9", "happy", arm=("down", "front")), 290, 1600, .95) + bdg("b9", "3 TAGE", RED, 290, 1600, .95, 70, 6) + fl("f9", 290, 1600, .95, .65, 70) +
              fig(lena("l9", "happy"), 800, 1600, .95) + bdg("b9l", "812 TAGE", GREEN, 800, 1600, .95, 70, 8) + fl("f9l", 800, 1600, .95, 1.0, 70) +
              smoke("sk9", 290, 960) +
              drop("zl9", txt(800, 700, "ZÄHLT", 110, "#2dc653")) + drop("sx9", fig(smiley("sm9", 0, 0, 62, True), 290, 720, 1) + cross(290, 720, 80)) + drop("zn9", txt(290, 880, "ZÄHLT NICHT", 62, "#ff4d5a")))
# s10: Reaktionen
S["REAKT"] = (street_bg() + fig(opa("o10", "sad", arm=("front", "front")), 150, 1600, .75) + fig(ben("n10", "laugh", arm=("down", "front")), 390, 1560, .62) +
              fig(ich("i10", "sad", arm=("down", "down")), 620, 1640, .95) + bdg("b10", "0 TAGE", RED, 620, 1640, .95, 76, 6) + smoke("sk10", 620, 1000) +
              fig(krause("k10", "happy", arm=("down", "front")), 930, 1600, .8) + drop("lt10", fig(flame_svg("fz10", .4), 840, 1180, 1)) +
              drop("br10", txt(150, 800, "BRRR", 100, "#8ecae6")) + drop("hh10", txt(390, 860, "HIHI", 90, "#ffd166")))
# s11: Lenas Satz
bars = "".join(f'<rect x="{280}" y="{660 + k * 70}" width="{[460, 400, 440, 300, 360][k]}" height="30" rx="15" fill="#868e96"/>' for k in range(5))
S["HANDY"] = ('<rect width="1080" height="1920" fill="#3d405b"/><g id="ph11">' + chat("p11") +
              drop("ty11", '<rect x="250" y="640" width="260" height="120" rx="50" fill="#dee2e6" stroke="#111" stroke-width="6"/>' + "".join(f'<circle id="dt11{k}" cx="{320 + k * 60}" cy="700" r="15" fill="#495057"/>' for k in range(3))) +
              drop("lg11", '<rect x="250" y="620" width="540" height="420" rx="50" fill="#dee2e6" stroke="#111" stroke-width="6"/>' + bars) + '</g>' +
              drop("qq11", txt(540, 1330, "???", 240, "#ffd166")) + drop("tg11", txt(540, 1470, "ERSTER SATZ!", 90, "#fff")))
# s12: Frage
S["FRAGE"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<path d="M540 900 L{540 + 1400 * math.cos(k * .5236):.0f} {900 + 1400 * math.sin(k * .5236):.0f} L{540 + 1400 * math.cos(k * .5236 + .26):.0f} {900 + 1400 * math.sin(k * .5236 + .26):.0f} Z" fill="#fff" opacity=".07"/>' for k in range(12)) +
              fig(flame_svg("f12", 2.4), 540, 1130, 1) + drop("qq12", txt(540, 640, "???", 230, "#ffd166")) +
              drop("wo12", txt(540, 1540, "WIE LANG IST", 100, "#fff") + txt(540, 1670, "DEINE FLAMME?", 100, "#ffd166")))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Regel
cut(0, 540, 1000, 1.0); cam(.02, 540, 1060, 1.12, 2.5, "none"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#bia-in", { scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }, .3);')
cut(1.5, 540, 1000, 1.0)
c1 = round(w("s1", "Stunden") - .2, 2)
cut(c1, 540, 1100, 1.0); FX += [("whoosh", c1, .3, .4)]
J.append(f'tl.to("#hand", {{ rotation: 360, svgOrigin: "540 520", duration: {F(w("s1", "Nachricht") - c1 + .1)}, ease: "none" }}, {F(c1)});')
tn = round(w("s1", "Nachricht") - .05, 2); snuff("fr", tn); puff("#sk1", tn); pop("#pf1", tn + .05, .3, "50% 50%"); expr("r1", "happy", "shock", tn); cut(tn, 540, 1000, 1.4); shake(tn + .1, 6, 12); FX += [("splat", tn, .5, .5), ("hit", tn + .05, .5, .4)]
# s2 Ich vs Lena
t2 = t["s2"]; cut(t2, 270, 1000, 1.45); FX += [("swoosh", t2, .4, .4)]
J.append(f'tl.to("#bia-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(t2 + .2)});')
tl2 = w("s2", "Lena") - .15; cut(tl2, 540, 950, 1.0); FX += [("swoosh", tl2, .4, .4), ("chime", tl2 + .4, .4, .6)]
J.append(f'tl.to("#bla-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(tl2 + .3)});')
tg = w("s2", "Geheimnis") - .15; cut(tg, 270, 1000, 1.6); expr("ia", "tired", "panic", tg + .2); FX += [("tick", tg, .4, .3)]
tsm = w("s2", "Smileys") - .25; pop("#sm2", tsm, .3, "50% 100%"); cut(tsm, 270, 900, 1.5); FX += [("pop", tsm, .5, .4)]
# s3 Lena schreibt
t3 = t["s3"]; cut(t3, 540, 1100, 1.0); cam(t3 + .05, 540, 1000, 1.06, 1.5, "none"); FX += [("whoosh", t3, .3, .4)]
pop("#bb3", w("s3", "sieben") - .3, .25, "50% 50%"); FX += [("pop", w("s3", "sieben") - .3, .5, .3)]
th = w("s3", "Herzen") - .3; pop("#h3", th, .35, "50% 100%"); cut(th, 540, 1000, 1.15); FX += [("chime", th, .4, .6)]
tlf = w("s3", "Lagerfeuer") - .45; J.append(f'tl.to("#f3", {{ scale: 1.7, transformOrigin: "50% 100%", duration: .4, ease: "back.out(2)" }}, {F(tlf)});'); cut(tlf, 540, 950, 1.1); FX += [("riser", tlf, .4, .7), ("boing", tlf + .3, .4, .3)]
# s4 Opa
t4 = t["s4"]; cut(t4, 300, 1150, 1.15); FX += [("whoosh", t4, .3, .4)]
tb = w("s4", "Brieftaube") - .15
J.append(f'tl.set("#tb4", {{ opacity: 1 }}, {F(tb)}); tl.fromTo("#tb4", {{ x: -300 }}, {{ x: 1300, duration: 2.2, ease: "none", immediateRender: false }}, {F(tb)});'); cut(tb, 540, 1000, 1.0); FX += [("swoosh", tb, .4, .5)]
tz = w("s4", "zwei") - .15; pop("#pt4", tz, .3, "50% 50%"); hide("#pt4", tz + 1.4); FX += [("tick", tz, .4, .3)]
ta = w("s4", "aus") - .2; puff("#sk4", ta); cut(ta, 300, 1200, 1.15); FX += [("klong", ta, .4, .4)]
tw_ = w("s4", "wärmt") - .15; armswap("o4", tw_); cut(tw_, 490, 1150, 1.2); FX += [("pop", tw_, .4, .3)]
J.append(f'tl.to("#f4", {{ scale: 1.25, transformOrigin: "50% 100%", duration: .3, yoyo: true, repeat: 3 }}, {F(tw_ + .3)});')
cut(w("s4", "meiner") - .1, 700, 1100, 1.35)
# s5 Ben
t5 = t["s5"]; cut(t5, 540, 1100, 1.0); cam(t5 + .05, 540, 1050, 1.12, 1.5, "none"); FX += [("whoosh", t5, .3, .4), ("tick", t5 + .6, .4, .4)]
tnn = w("s5", "neunundfünfzig") - .15; cut(tnn, 540, 900, 1.25); shake(tnn + .1, 5, 10); FX += [("hit", tnn, .5, .5)]
thi = w("s5", "Hi") - .1; pop("#bb5", thi, .25, "50% 50%"); FX += [("pop", thi, .5, .3)]
tfl = w("s5", "flackert") - .1; cut(tfl, 540, 1000, 1.25)
J.append(f'tl.to("#f5", {{ scale: .6, transformOrigin: "50% 100%", duration: .12, yoyo: true, repeat: 7 }}, {F(tfl)}); tl.set("#f5", {{ scale: 1 }}, {F(tfl + 1.05)});'); FX += [("tick", tfl, .4, .3)]
# s6 Krause + Feuerwehr
t6 = t["s6"]; J.append('tl.set("#tr6", { x: 700 }, 0);'); cut(t6, 450, 1150, 1.15); FX += [("whoosh", t6, .3, .4)]
tp = w("s6", "Pfft") - .1; snuff("f6", tp); puff("#sk6", tp); pop("#pf6", tp + .05, .3, "50% 50%"); expr("k6", "happy", "sad", tp); cut(tp, 400, 1050, 1.3); shake(tp + .1, 6, 12); FX += [("splat", tp, .5, .5), ("hit", tp + .05, .5, .4)]
tfw = w("s6", "Feuerwehr") - .4
J.append(f'tl.fromTo("#tr6", {{ x: 700 }}, {{ x: 0, duration: .6, ease: "power2.out", immediateRender: false }}, {F(tfw)});'); cut(tfw, 540, 1050, 1.0); FX += [("whoosh", tfw, .5, .7), ("klong", tfw + .5, .4, .4)]
tfz = w("s6", "Feuerzeug") - .3; pop("#lt6", tfz, .3, "50% 100%"); cut(tfz, 640, 1250, 1.4); FX += [("boing", tfz, .5, .4), ("chime", tfz + .1, .4, .5)]
# s7 abends
t7 = t["s7"]; cut(t7, 540, 1000, 1.0); cam(t7 + .05, 540, 900, 1.3, 1.5, "none"); FX += [("whoosh", t7, .3, .4), ("tick", t7 + .8, .5, .4), ("tick", t7 + 1.6, .5, .4)]
tzh = w("s7", "zehn") - .1; cut(tzh, 540, 950, 1.15); shake(tzh + .1, 4, 8); FX += [("riser", tzh, .4, .8)]
tsm7 = w("s7", "Smiley") - .2; pop("#ph7", tsm7, .3, "50% 50%"); cut(tsm7, 560, 900, 1.2); FX += [("pop", tsm7, .5, .4)]
J.append(f'tl.fromTo("#f7", {{ rotation: -10, transformOrigin: "50% 100%" }}, {{ rotation: 10, duration: .08, yoyo: true, repeat: 15, ease: "sine.inOut", immediateRender: false }}, {F(en("s7") - 1.6)});')
# s8 Punkt
t8 = t["s8"]; cut(t8, 540, 1000, 1.0); cut(t8 + .05, 540, 1000, 1.0); FX += [("whoosh", t8, .3, .4)]
tge = w("s8", "Gesendet") - .05; pop("#m8", tge, .3, "50% 50%"); FX += [("pop", tge, .6, .4), ("swoosh", tge + .1, .4, .4)]
tan = w("s8", "antwortet") - .1; cut(tan, 540, 1000, 1.1); pop("#a8", w("s8", "Punkt") - .2, .25, "50% 50%"); FX += [("chime", w("s8", "Punkt") - .2, .5, .6)]
tpk = w("s8", "einziger") - .35; pop("#pk8", tpk, .3, "50% 50%"); pop("#pg8", tpk + .2, .35, "50% 50%"); cut(tpk, 540, 1100, 1.0); FX += [("hit", tpk + .2, .7, .7)]
# s9 Twist
t9 = t["s9"]; cut(t9, 540, 1100, 1.0); FX += [("whoosh", t9, .3, .4)]
tpu = w("s9", "Punkt") - .1; pop("#zl9", tpu + .05, .3, "50% 50%"); cut(tpu, 540, 1100, 1.0); FX += [("chime", tpu, .5, .6)]
tsi = w("s9", "Smiley") - .1; pop("#sx9", tsi, .3, "50% 50%"); pop("#zn9", tsi + .15, .3, "50% 50%"); cut(tsi, 540, 1000, 1.0); FX += [("klong", tsi + .1, .6, .5)]
tle = w("s9", "achthundertdreizehn") - .2; settext("b9l-t", tle, "813 TAGE", "812 TAGE"); pop("#b9l-in", tle, .3, "50% 50%"); cut(tle, 540, 1050, 1.0); FX += [("chime", tle, .5, .6)]
tau = w("s9", "puff") - .1; snuff("f9", tau); puff("#sk9", tau); settext("b9-t", tau + .1, "0 TAGE", "3 TAGE"); expr("i9", "happy", "shock", tau); cut(tau, 540, 1100, 1.0); shake(tau + .1, 8, 14); FX += [("splat", tau, .6, .6), ("hit", tau + .05, .7, .6)]
# s10 Reaktionen
t10 = t["s10"]; cut(t10, 540, 1150, 1.0); FX += [("whoosh", t10, .3, .4)]
J.append(f'tl.fromTo("#o10", {{ rotation: -4, transformOrigin: "50% 100%" }}, {{ rotation: 4, duration: .08, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }}, {F(t10 + .1)});')
pop("#br10", t10 + .3, .25, "50% 50%")
tbe = w("s10", "Ben") - .1; cut(tbe, 540, 1200, 1.08); pop("#hh10", w("s10", "kichert") - .05, .25, "50% 50%"); FX += [("boing", tbe + .3, .4, .3)]
tkr = w("s10", "Krause") - .1; cut(tkr, 540, 1150, 1.0); pop("#lt10", w("s10", "Feuerzeug") - .3, .3, "50% 100%"); FX += [("chime", w("s10", "Feuerzeug") - .3, .4, .5)]
tko = w("s10", "Kopf") - .3; cut(tko, 540, 1100, 1.0); puff("#sk10", tko); FX += [("tick", tko, .4, .3)]
# s11 Handy
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); cut(t11 + .05, 540, 950, 1.0); FX += [("whoosh", t11, .3, .4), ("blips", t11 + .1, .4, .6)]
J.append(f'tl.fromTo("#ph11", {{ rotation: -2, svgOrigin: "540 950" }}, {{ rotation: 2, duration: .06, yoyo: true, repeat: 11, ease: "sine.inOut", immediateRender: false }}, {F(t11 + .05)}); tl.set("#ph11", {{ rotation: 0 }}, {F(t11 + .85)});')
tt = w("s11", "Lena") - .1; show("#ty11", tt, w("s11", "ganzen") - .1)
for k in range(3): J.append(f'tl.to("#dt11{k}", {{ opacity: .2, duration: .25, yoyo: true, repeat: 3 }}, {F(tt + k * .12)});')
tga = w("s11", "ganzen") - .1; pop("#lg11", tga, .3, "50% 50%"); cut(tga, 540, 950, 1.0); FX += [("pop", tga, .5, .4)]
tss = w("s11", "Satz") - .1; cut(tss, 540, 1000, 1.0)
tac = w("s11", "achthundertzwölf") - .3; pop("#qq11", tac, .35, "50% 50%"); pop("#tg11", tac + .3, .3, "50% 50%"); FX += [("riser", tac, .4, .9)]
# s12 Frage
t12 = t["s12"]; cut(t12, 540, 1000, 1.0); pop("#qq12", t12 + .05, .35, "50% 50%"); FX += [("riser", t12, .3, .9)]
J.append('tl.to("#f12", { scale: 1.06, transformOrigin: "50% 100%", duration: .3, yoyo: true, repeat: 8 }, 0);') if False else None
tw12 = w("s12", "Wie") - .15; pop("#wo12", tw12, .3, "50% 50%"); cut(tw12, 540, 1050, 1.0); FX += [("pop", tw12, .5, .4)]
# s13 Ende = Loop
t13 = t["s13"]; cut(t13, 540, 960, 1.12); cam(t13 + .3, 540, 960, 1.0, 1.0, "power2.inOut"); FX += [("whoosh", t13 - .2, .25, .3)]
J.append(f'tl.to("#biz-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t13 + .2)});')
FX += [("glitch", en("s13") - 1.6, .25, .4)]
tk13 = w("s13", "Kommentare") - .1; cut(tk13, 540, 1000, 1.1); cut(w("s13", "Fortsetzung") - .1, 540, 960, 1.0)

# Flammen flackern lassen (alle, dauerhaft)
for k, fid in enumerate(FL):
    J.append(f'tl.to("#{fid}-f", {{ scaleY: 1.12, scaleX: .92, transformOrigin: "50% 100%", duration: .17, yoyo: true, repeat: {int(END / .34) + 2}, ease: "sine.inOut" }}, {F(.05 * (k % 5))});')

sets = [("SPLIT", 0, c1), ("REGEL", c1, t2), ("SPLIT", t2, t3), ("LENA", t3, t4), ("OPA", t4, t5), ("BEN", t5, t6), ("KRAUSE", t6, t7), ("TELE", t7, t8), ("PUNKT", t8, t9),
        ("TWIST", t9, t10), ("REAKT", t10, t11), ("HANDY", t11, t12), ("FRAGE", t12, t13), ("LOOP", t13, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"24 STD OHNE NACHRICHT = {R}AUS{X}"), (c1, f"{R}24 STD{X} = FLAMME AUS"), (t2, f"ICH {R}3 TAGE{X} | LENA {G_}812{X}"), (t3, f"LENA: {G_}JEDEN MORGEN{X}"),
        (t4, f"OPA: {R}FLAMME AUS{X}"), (t5, f"BEN: {R}23:59{X} UHR"), (t6, f"KRAUSE: {R}1 TAG{X} VERGESSEN"), (t7, f"NOCH {R}10 MIN{X} BIS 24 STD"),
        (t8, f"LENAS ANTWORT: {R}.{X}"), (t9, f"PUNKT {G_}ZÄHLT{X} | SMILEY {R}NICHT{X}"), (t10, f"ICH: {R}0 TAGE{X}"), (t11, f"LENA: {G_}GANZER SATZ{X}"),
        (t12, f"{R}???{X}"),
        (t13, "<span style='font-size:44px;line-height:1.2'>Folg mir und schreib „Teil 2“ in die<br>Kommentare, dann kommt die Fortsetzung!</span>")]
HOT = {"FLAMME", "TAGE", "TAG", "STUNDEN", "SMILEY", "SMILEYS", "PUNKT", "AUS", "PUFF", "PFFT", "FOLG", "TEIL", "GEHEIMNIS", "KOMMENTARE", "FORTSETZUNG", "LAGERFEUER", "FEUERZEUG", "FEUERWEHR", "SATZ", "NULL"}
try:
    from clampcam import clamp_cam; clamp_cam(J)
except Exception as e:
    print("clampcam übersprungen:", e)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1250, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
