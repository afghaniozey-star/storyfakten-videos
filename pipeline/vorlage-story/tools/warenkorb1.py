"""STORY „In dieser Stadt …“ – „Warenkorb-Stadt“, TEIL 1: Warenkorb wird nach 10 Min doppelt so teuer.
Ich 4 Min Geduld, Mama 3 Tage. Twist: mein Warenkorb verdoppelt sich dauernd. Aufruf: /usr/bin/python3 tools/warenkorb1.py"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

GOLD = "#ffd166"
HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
SCARF = '<rect x="-98" y="-300" width="196" height="46" rx="14" fill="#2d6a4f" stroke="#111" stroke-width="5"/><path d="M-98 -276 H98" stroke="#fff" stroke-width="8" opacity=".6"/><rect x="40" y="-264" width="40" height="110" rx="10" fill="#2d6a4f" stroke="#111" stroke-width="5"/>'
PHONE = '<g transform="translate(196 -330)"><rect x="-34" y="-70" width="68" height="120" rx="12" fill="#111" stroke="#111" stroke-width="4"/><rect x="-27" y="-62" width="54" height="102" rx="8" fill="#8ecae6"/></g>'
def txt(x, y, s, size=60, col="#111"):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col};stroke:#111;stroke-width:{3 if col != "#111" else 0}px;paint-order:stroke">{s}</text>'
def ichf(uid, start="tired", arm=("down", "down"), extra="", exprs=("tired", "happy", "shock", "panic", "sad", "neutral", "laugh", "determined", "hope")):
    return person(uid, "ich", "#6b3e26", "#ef476f", exprs=exprs, start=start, arm=arm, extra=SCARF + extra)
def mama(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "lena", "#a0522d", "#2d6a4f", skin="#f2c9a5", exprs=("happy", "neutral", "laugh", "wink", "shock"), start=start, arm=arm, extra=extra)
def oma(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "oma", "#e0e0e0", "#9d4edd", exprs=("happy", "laugh", "shock", "wink", "neutral", "determined"), start=start, arm=arm, head_acc=OMA_ACC, extra=extra)
def ben(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "ben", "#111", "#f77f00", skin="#8d5524", exprs=("happy", "laugh", "shock", "panic", "neutral"), start=start, arm=arm, extra=extra)
def meier(uid, start="neutral", arm=("down", "front"), extra=""):
    return person(uid, "lena", "#9a8c98", "#e63946", skin="#e0b090", exprs=("neutral", "shock", "happy", "determined"), start=start, arm=arm, extra=extra)
def tiny(uid, k, ex="happy", arm=("up", "up")):
    hair = ("mann", "lena", "oma", "ich", "mann", "ben")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#7b2cbf", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)
def bub(uid, lines, x, y, wd, tail=(0, 1), size=58): return bubble(uid, lines, x, y, wd, tail=tail, size=size)
def drop(uid, inner): return f'<g id="{uid}" opacity="0">{inner}</g>'
def tag(uid, text, col=RED, y=-640, size=64, vis=True, chars=None): return badge(uid, text, col=col, fg="#fff", y=y, size=size, chars=chars or len(text), vis=vis)

# ---------- Szenenbild: Weihnachts-Einkaufsstraße bei Nacht ----------
def shop_bg(seed=0):
    g = '<rect width="1080" height="1920" fill="#0b1d3a"/><rect y="700" width="1080" height="700" fill="#142a52" opacity=".5"/>'
    g += "".join(f'<rect x="{(k * 137 + seed * 40) % 1060}" y="{40 + (k * 71) % 380}" width="6" height="6" fill="#fff" opacity=".8"/>' for k in range(26))
    g += '<circle cx="880" cy="230" r="80" fill="#f1faee"/><circle cx="910" cy="210" r="70" fill="#0b1d3a"/>'
    shops = [(-20, "#8c3b2e", "#e63946", "-50 %"), (350, "#2d6a4f", "#2dc653", "SALE"), (720, "#3a5a8c", GOLD, "9,99 €")]
    for k, (x, wc, ac, lab) in enumerate(shops):
        g += f'<rect x="{x}" y="560" width="380" height="760" fill="{wc}" stroke="#111" stroke-width="6"/>'
        g += "".join(f'<rect x="{x + 10 + j * 60}" y="640" width="60" height="70" fill="{ac if j % 2 == 0 else "#fff"}" stroke="#111" stroke-width="3"/>' for j in range(6))
        g += f'<rect x="{x + 40}" y="740" width="300" height="300" fill="#ffe8a3" stroke="#111" stroke-width="7"/><rect x="{x + 40}" y="740" width="300" height="300" fill="url(#cone)"/>'
        g += f'<rect x="{x + 70 + (k % 2) * 90}" y="900" width="70" height="140" fill="{ac}" stroke="#111" stroke-width="4"/><rect x="{x + 190 - (k % 2) * 40}" y="950" width="110" height="90" fill="#adb5bd" stroke="#111" stroke-width="4"/>'
        g += f'<g transform="translate({x + 190} 1130) rotate({-6 + k * 6})"><rect x="-90" y="-44" width="180" height="76" rx="14" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="-72" cy="-26" r="8" fill="#111"/>{txt(8, 12, lab, 50)}</g>'
        g += f'<rect x="{x + 150}" y="1180" width="80" height="140" fill="#6b4226" stroke="#111" stroke-width="5"/>'
    g += "".join(f'<circle cx="{k * 54 + 10}" cy="{520 + 26 * math.sin(k * .6)}" r="9" fill="{("#e63946", GOLD, "#2dc653", "#4cc9f0")[k % 4]}" stroke="#111" stroke-width="2"/>' for k in range(21))
    g += '<g transform="translate(70 1330)"><path d="M0 -330 L-90 -150 H-40 L-110 0 H110 L40 -150 H90 Z" fill="#2d6a4f" stroke="#111" stroke-width="6"/><path d="M0 -380 l12 28 h30 l-24 20 l10 30 l-28 -18 l-28 18 l10 -30 l-24 -20 h30 Z" fill="#ffd166" stroke="#111" stroke-width="4"/><circle cx="-30" cy="-120" r="10" fill="#e63946"/><circle cx="26" cy="-210" r="10" fill="#ffd166"/><circle cx="-6" cy="-60" r="10" fill="#4cc9f0"/></g>'
    g += '<rect y="1320" width="1080" height="70" fill="#c7d3e0" stroke="#111" stroke-width="4"/><rect y="1390" width="1080" height="530" fill="#4a5a78"/>'
    g += "".join(f'<rect x="{k * 220 + 40}" y="1600" width="120" height="16" fill="#fff" opacity=".7"/>' for k in range(5))
    g += "".join(f'<circle cx="{(k * 97 + seed * 31) % 1080}" cy="{(k * 211) % 1900}" r="{4 + k % 3 * 2}" fill="#fff" opacity=".75"/>' for k in range(40))
    return g
def night_room():
    return (room_bg("#22223b", "#4a4e69", win=False) + '<rect x="700" y="330" width="280" height="300" fill="#0b1d3a" stroke="#111" stroke-width="8"/><path d="M840 330 V630 M700 480 H980" stroke="#111" stroke-width="8"/>'
            '<circle cx="770" cy="400" r="26" fill="#f1faee"/>')
# ---------- Zubehör: Einkaufswagen + Gegenstände ----------
def cart(uid, x, y, s=1.0):
    items = (f'<g id="{uid}-hp" opacity="0" transform="translate(-60 -190)"><path d="M-46 0 A46 46 0 0 1 46 0" stroke="#111" stroke-width="14" fill="none"/><rect x="-62" y="-8" width="30" height="46" rx="10" fill="#e63946" stroke="#111" stroke-width="4"/><rect x="32" y="-8" width="30" height="46" rx="10" fill="#e63946" stroke="#111" stroke-width="4"/></g>'
             f'<g id="{uid}-lamp" opacity="0" transform="translate(-70 -190)"><rect x="-6" y="-20" width="12" height="90" fill="#555" stroke="#111" stroke-width="3"/><path d="M-50 -20 L-26 -80 H26 L50 -20 Z" fill="{GOLD}" stroke="#111" stroke-width="5"/></g>'
             f'<g id="{uid}-pan" opacity="0" transform="translate(-4 -170)"><circle r="46" fill="#333" stroke="#111" stroke-width="5"/><circle r="30" fill="#555"/><rect x="40" y="-10" width="80" height="20" rx="8" fill="#6b4226" stroke="#111" stroke-width="4"/></g>'
             f'<g id="{uid}-fr" opacity="0" transform="translate(66 -200)"><rect x="-44" y="-80" width="88" height="130" rx="10" fill="#a8dadc" stroke="#111" stroke-width="5"/><path d="M-44 -20 H44" stroke="#111" stroke-width="4"/><rect x="26" y="-60" width="8" height="30" fill="#111"/></g>'
             f'<g id="{uid}-sock" opacity="0" transform="translate(-40 -160)"><path d="M-30 -60 H10 V10 Q10 40 50 40 V70 H-30 Z" fill="#e63946" stroke="#111" stroke-width="5"/><rect x="-30" y="-60" width="40" height="22" fill="#fff" stroke="#111" stroke-width="4"/></g>')
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="170" ry="20" fill="#000" opacity=".25"/>{items}'
            '<path d="M-130 -150 H150 L118 -26 H-100 Z" fill="#adb5bd" stroke="#111" stroke-width="7" stroke-linejoin="round" opacity=".92"/>'
            '<path d="M-90 -150 L-78 -26 M-30 -150 L-26 -26 M30 -150 L28 -26 M90 -150 L80 -26 M-118 -88 H134" stroke="#111" stroke-width="4"/>'
            '<path d="M-130 -150 L-168 -230 H-206" stroke="#111" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<circle cx="-70" cy="10" r="24" fill="#333" stroke="#111" stroke-width="5"/><circle cx="90" cy="10" r="24" fill="#333" stroke="#111" stroke-width="5"/></g>')
def sneaker(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="10" cy="70" rx="170" ry="20" fill="#000" opacity=".25"/>'
            '<path d="M-130 40 V-70 Q-130 -100 -100 -100 H-40 L0 -50 H100 Q150 -50 150 0 V40 Z" fill="#e63946" stroke="#111" stroke-width="7"/>'
            '<rect x="-140" y="30" width="300" height="42" rx="18" fill="#fff" stroke="#111" stroke-width="7"/><path d="M-30 -60 H20 M-14 -42 H34" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g>')
def moon_clock(x, y, text, size=130, col="#ff4d5a", uid="c"):
    return f'<g id="{uid}">{txt(x, y, text, size, col)}</g>'

S = {}; FX = []
# ---- Split (Start + Loop-Ende, identisches Bild) ----
def split(sfx, ich_face="tired"):
    L = shop_bg(1) + fig(ichf(f"i{sfx}", ich_face, arm=("down", "front")), 270, 1560, 1.1) + fig(tag(f"bi{sfx}", "4 MIN", RED, size=70, chars=5), 270, 1560, 1.1)
    Rr = shop_bg(2) + fig(mama(f"m{sfx}", "happy", arm=("down", "front")), 800, 1560, 1.1) + fig(tag(f"bm{sfx}", "3 TAGE", GREEN, size=70, chars=6), 800, 1560, 1.1)
    names = txt(270, 1880, "ICH", 90, "#fff") + txt(800, 1880, "MAMA", 90, "#fff")
    lim = (f'<g id="lim{sfx}"><g id="lim{sfx}-in"><circle cx="540" cy="760" r="104" fill="{GOLD}" stroke="#111" stroke-width="8"/>'
           f'<text id="lim{sfx}-t" x="540" y="790" text-anchor="middle" style="font:900 44px {FONT};fill:#111">10 MIN</text></g></g>')
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>{names}{lim}')
S["SPLIT"] = split("a", "tired"); S["LOOP"] = split("z", "tired")
S["NACHT"] = (night_room() + fig(ichf("i3", "determined", arm=("down", "front"), extra=PHONE), 540, 1560, 1.35) + fig(tag("pr3", "??? €", GOLD, size=80, chars=5).replace('fill:#fff', 'fill:#111'), 540, 1560, 1.35) +
              moon_clock(540, 440, "03:00", 170, "#ff4d5a", "cl3") + '<circle cx="740" cy="1080" r="150" fill="#8ecae6" opacity=".18"/>' +
              bub("bb3", ["NUR NOCH", "1 KLICK!"], 400, 800, 380, tail=(.6, 1), size=56))
S["OMA"] = (shop_bg(3) + cart("c4", 300, 1520, 1.2) + '<g id="omaW">' + fig(oma("o4", "determined", arm=("front", "front")), 760, 1560, 1.25) + '</g>' +
            fig(tag("to4", "10 MIN", RED, size=64, chars=6), 760, 1560, 1.25) +
            drop("ro4", '<g transform="translate(560 1560)"><path d="M-110 -250 H110 M-100 -250 V0 M100 -250 V0" stroke="#111" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-100 -250 V0 M100 -250 V0 M-100 -250 H100" stroke="#ced4da" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-100" cy="10" r="30" fill="#333" stroke="#111" stroke-width="6"/><circle cx="100" cy="10" r="30" fill="#333" stroke="#111" stroke-width="6"/></g>') +
            bub("bb4", ["SCHNELL!"], 760, 720, 480, tail=(0, 1), size=76))
S["BEN"] = (shop_bg(4) + fig(ben("b5", "happy", arm=("down", "front")), 340, 1600, 1.3) + sneaker(780, 1250, 1.3) +
            '<g transform="translate(780 1250)">' + tag("sh5", "200 €", GREEN, y=-330, size=90, chars=5) + '</g>' +
            drop("hm5", txt(340, 700, "HMM…", 130, "#fff")))
S["KASSE"] = (shop_bg(5) + fig(meier("m6", "neutral", arm=("down", "front")), 540, 1500, 1.2) +
              '<rect x="0" y="1260" width="1080" height="320" fill="#6b4226" stroke="#111" stroke-width="7"/><rect x="0" y="1260" width="1080" height="30" fill="#8d5524" stroke="#111" stroke-width="5"/>'
              '<rect x="120" y="1130" width="220" height="130" rx="14" fill="#adb5bd" stroke="#111" stroke-width="6"/><rect x="150" y="1150" width="120" height="50" fill="#2dc653" stroke="#111" stroke-width="4"/>' +
              "".join(fig(tiny(f"q6{k}", k + 2, ("panic", "shock", "panic", "shock")[k], arm=("up", "up")), 170 + k * 250, 1840 - (k % 2) * 60, .58) for k in range(4)) +
              txt(540, 1450, "KASSE 1", 60, "#fff") + bub("bb6", ["NOCH", "3 MIN!"], 540, 730, 460, tail=(0, 1), size=84) +
              drop("fz6", fig(tag("t6", "3:00", RED, size=90, chars=4), 540, 1500, 1.2)))
pie = ('<g transform="translate(540 600)"><circle r="190" fill="#fff" stroke="#111" stroke-width="8"/><path d="M0 0 V-190 A190 190 0 1 1 -181 59 Z" fill="#e63946" stroke="#111" stroke-width="6"/>'
       '<path d="M0 0 L-181 59" stroke="#111" stroke-width="6"/><text x="0" y="300" text-anchor="middle" style="font:900 120px ' + FONT + ';fill:#fff;stroke:#111;stroke-width:6px;paint-order:stroke">70 %</text></g>')
crowd = "".join(fig(tiny(f"c7{k}", k, ("shock", "happy", "panic", "happy", "shock")[k], arm=("up", "up")), 110 + k * 215, 1760, .66) +
                fig(tag(f"sc7{k}", "×2", RED, size=90, chars=2), 110 + k * 215, 1760, .66) for k in range(5))
S["STUDIE"] = shop_bg(6) + '<g id="pie7" opacity="0">' + pie + '</g>' + txt(540, 330, "laut Baymard", 70, "#fff") + crowd
S["ABEND"] = (night_room() + fig(ichf("i8", "happy", arm=("down", "front"), extra=PHONE), 400, 1560, 1.3) + cart("c8", 790, 1480, 1.3) +
              '<g transform="translate(790 1480)">' + tag("p8", "100 €", GOLD, y=-480, size=90, chars=5).replace('fill:#fff', 'fill:#111') + '</g>' + drop("tm8", txt(540, 520, "NOCH 5 MIN", 120, "#ff4d5a")))
S["WAGEN"] = (shop_bg(7) + fig(ichf("i9", "determined", arm=("down", "front")), 250, 1600, 1.0) + cart("c9", 740, 1560, 1.9) +
              '<g transform="translate(740 1560) scale(1.9)">' + tag("p9", "100 €", GOLD, y=-300, size=56, chars=5).replace('fill:#fff', 'fill:#111') + '</g>' +
              '<rect id="vg9" width="1080" height="1920" fill="url(#vig)" opacity="0"/>' + drop("pg9", txt(540, 760, "PING!", 150, "#ff4d5a")) + drop("dp9", txt(600, 820, "2×", 170, GOLD)))
PX = (90, 230, 850, 990, 160, 920); PY = (880, 880, 880, 880, 1020, 1020)
sx = lambda p, k: fig(tiny(f"e{p}{k}", k, ("shock", "panic", "shock", "happy", "shock", "panic")[k], arm=("down", "down")), PX[k], PY[k], .6) + fig(tag(f"se{p}{k}", ("5 €", "12 €", "7 €", "3 €", "9 €", "4 €")[k], GREEN, size=90, chars=4), PX[k], PY[k], .6)
S["STADT"] = shop_bg(8) + "".join(sx("a", k) for k in range(6)) + fig(ichf("i11", "panic", arm=("down", "down")), 540, 1700, 1.2) + fig(tag("s11", "600 €", RED, size=100, chars=5, vis=False), 540, 1700, 1.2)
S["REAKT"] = (shop_bg(9) + fig(oma("o12", "shock", arm=("down", "front")), 190, 1600, .85) + fig(ben("b12", "laugh", arm=("up", "up")), 540, 1600, .85) +
              fig(mama("m12", "happy", arm=("down", "front")), 890, 1600, .85) + fig(tag("sm12", "5 €", GREEN, size=100, chars=3), 890, 1600, .85) +
              drop("rb12", txt(890, 760, "-10 %", 130, GOLD)) + drop("hh12", txt(540, 760, "HAHA", 100, GOLD)) + drop("ts12", txt(190, 820, "TSTS", 100, "#fff")))
S["PIEP"] = (shop_bg(10) + "".join(sx("b", k) for k in range(6)) + fig(ichf("i13", "panic", arm=("down", "front"), extra=PHONE), 540, 1700, 1.2) + fig(tag("s13", "600 €", RED, size=100, chars=7), 540, 1700, 1.2) +
             drop("pi13", txt(540, 600, "PIEP!", 150, GOLD)) + fig(drop("sk13", '<g transform="translate(0 -250) scale(1.3)"><path d="M-30 -60 H10 V10 Q10 40 50 40 V70 H-30 Z" fill="#e63946" stroke="#111" stroke-width="5"/></g>'), 330, 1700, 1.0))
S["FRAGE"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<path d="M540 900 L{540 + 1400 * math.cos(k * .5236):.0f} {900 + 1400 * math.sin(k * .5236):.0f} L{540 + 1400 * math.cos(k * .5236 + .26):.0f} {900 + 1400 * math.sin(k * .5236 + .26):.0f} Z" fill="#fff" opacity=".07"/>' for k in range(12)) +
              cart("c14", 540, 1280, 2.4) + '<g id="qq14" opacity="0">' + txt(540, 640, "WAS LIEGT DRIN?", 92, GOLD) + '</g>')

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#bia-in", { scale: 1.1, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 3 }, .3); tl.to("#bma-in", { scale: 1.1, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 3 }, .35);')
c1 = round(w("s1", "nach") - .15, 2)
cut(c1, 540, 800, 1.3); cam(c1 + .05, 540, 780, 1.45, 1.4, "none"); FX += [("whoosh", c1, .3, .4)]
tz = w("s1", "zehn") - .1; J.append(f'tl.to("#lima-in", {{ scale: 1.3, transformOrigin: "540px 760px", duration: .2, yoyo: true, repeat: 3 }}, {F(tz)});'); FX += [("tick", tz, .5, .4)]
td = w("s1", "doppelt") - .1; settext("lima-t", td, "×2", "10 MIN"); cut(td, 540, 1000, 1.0); shake(td + .05, 6, 12); FX += [("hit", td, .6, .5)]
t2 = t["s2"]; cut(t2, 270, 900, 1.5); FX += [("swoosh", t2, .4, .4)]
J.append(f'tl.to("#bia-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(t2 + .2)});')
tm = w("s2", "Mama:") - .15; cut(tm, 800, 900, 1.5); FX += [("swoosh", tm, .4, .4), ("chime", tm + .4, .4, .6)]
J.append(f'tl.to("#bma-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(tm + .3)});')
t3 = t["s3"]; cut(t3, 540, 1000, 1.0); cam(t3 + .05, 540, 1000, 1.2, 1.8, "none"); FX += [("whoosh", t3, .3, .4)]
tb3 = w("s3", "blinkt") - .1; blink("#cl3", tb3 - .6, 6, .12); pop("#bb3", tb3 - 1.0, .25, "50% 50%"); cut(tb3, 540, 1100, 1.4); FX += [("glitch", tb3, .3, .4)]
tpr = w("s3", "Preise") - .1; cut(tpr, 540, 700, 1.6); expr("i3", "determined", "sad", tpr); FX += [("boing", tpr, .35, .3)]
t4 = t["s4"]; cut(t4, 700, 1150, 1.0); cam(t4 + .05, 640, 1100, 1.15, 1.5, "none"); FX += [("whoosh", t4, .3, .4)]
tw4 = w("s4", "Wollsocken") - .1; J.append(f'tl.set("#c4-sock", {{ opacity: 1 }}, {F(tw4 + .2)});'); cut(tw4, 400, 1300, 1.4); FX += [("pop", tw4 + .2, .5, .3)]
tsp = w("s4", "sprintet") - .1; fly("#omaW", tsp, {"x": 700}, {"x": 0}, .6, "power2.out"); cut(tsp, 600, 1100, 1.2); FX += [("whoosh", tsp, .5, .5)]
tr4 = w("s4", "Rollator.") - .3; pop("#ro4", tr4, .25, "50% 100%"); pop("#bb4", tr4, .25, "50% 50%"); cut(tr4, 650, 1250, 1.3); FX += [("boing", tr4, .4, .3)]
tk4 = w("s4", "knapp.") - .3; blink("#to4-in", tk4, 5, .12); cut(tk4, 760, 800, 1.5); FX += [("tick", tk4, .5, .4)]
t5 = t["s5"]; cut(t5, 540, 1150, 1.0); FX += [("whoosh", t5, .3, .4)]
tg5 = w("s5", "grübelt") - .1; pop("#hm5", tg5 + .2, .25, "50% 50%"); cut(tg5, 340, 1000, 1.35)
tz5 = w("s5", "Zack,") - .1; hide("#hm5", tz5 - .05); cut(tz5, 780, 1000, 1.4); FX += [("hit", tz5, .5, .5)]
tv5 = w("s5", "vierhundert.") - .55; settext("sh5-t", tv5, "400 €", "200 €"); pop("#sh5-in", tv5, .25, "50% 50%"); shake(tv5 + .05, 6, 12); expr("b5", "happy", "panic", tv5); FX += [("boing", tv5, .5, .3)]
t6 = t["s6"]; cut(t6, 540, 1100, 1.1); cam(t6 + .05, 540, 1050, 1.25, 1.6, "none"); FX += [("chime", t6 + .3, .3, .6)]
tn6 = w("s6", "Noch") - .1; pop("#bb6", tn6, .25, "50% 50%"); FX += [("tick", tn6, .4, .4)]
tdr = w("s6", "drei") - .1; cut(tdr, 540, 650, 1.3); expr("m6", "neutral", "shock", tdr); FX += [("klong", tdr, .35, .5)]
ts6 = w("s6", "Schlange") - .2; cut(ts6, 540, 1650, 1.2); FX += [("whoosh", ts6, .4, .5)]; shake(ts6 + .3, 8, 12)
t7 = t["s7"]; cut(t7, 540, 1300, 1.1); cam(t7 + .05, 540, 1100, 1.0, 1.2, "power1.inOut"); FX += [("whoosh", t7, .3, .4)]
tby = w("s7", "Beimart") - .1; pop("#pie7", tby, .3, "50% 50%"); cut(tby, 540, 700, 1.3); FX += [("pop", tby, .5, .3)]
tz7 = w("s7", "Hier") - .1; cut(tz7, 540, 1300, 1.2)
for k in range(5):
    J.append(f'tl.to("#sc7{k}-in", {{ scale: 1.2, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 5 }}, {F(tz7 + .3 + k * .15)});')
t8 = t["s8"]; cut(t8, 540, 1100, 1.0); cam(t8 + .05, 540, 1050, 1.15, 1.6, "none"); FX += [("chime", t8 + .1, .45, .8)]
tk8 = w("s8", "Kopfhörer") - .1; J.append(f'tl.set("#c8-hp", {{ opacity: 1 }}, {F(tk8 + .3)});'); pop("#c8-hp", tk8 + .3, .25, "50% 100%"); cut(tk8, 790, 1100, 1.4); FX += [("pop", tk8 + .3, .5, .3)]
th8 = w("s8", "Hundert") - .1; pop("#p8-in", th8, .25, "50% 50%"); FX += [("tick", th8, .5, .4)]
tu8 = w("s8", "Uhr:") - .1; cut(tu8, 540, 700, 1.3); pop("#tm8", tu8 + .1, .3, "50% 50%"); FX += [("tick", tu8 + .2, .5, .4)]
t9 = t["s9"]; cut(t9, 540, 1250, 1.0); FX += [("whoosh", t9, .3, .4)]
for nm, word, price, dx in (("lamp", "Lampe.", "170 €", 0), ("pan", "Pfanne.", "240 €", 0), ("fr", "Kühlschrank.", "300 €", 0)):
    tt = w("s9", word) - .45
    J.append(f'tl.set("#c9-{nm}", {{ opacity: 1 }}, {F(tt)});'); pop(f"#c9-{nm}", tt, .25, "50% 100%"); settext("p9-t", tt, price, {"lamp": "100 €", "pan": "170 €", "fr": "240 €"}[nm])
    cut(tt, 740, 1250, 1.3); FX += [("pop", tt, .5, .3), ("tick", tt + .15, .4, .3)]
tw9 = w("s9", "wächst,") - .1; cut(tw9, 540, 1250, 1.0); cam(tw9 + .05, 700, 1200, 1.3, 1.6, "none")
t10 = t["s10"]; cut(t10, 740, 1100, 1.0); FX += [("riser", t10 - .3, .3, .9)]
tpg = w("s10", "Ping!") - .1; pop("#pg9", tpg, .3, "50% 50%"); cut(tpg, 540, 800, 1.2); shake(tpg + .1, 8, 14); FX += [("hit", tpg, .6, .6)]
J.append(f'tl.to("#vg9", {{ opacity: 1, duration: .2 }}, {F(tpg)});')
tdo = w("s10", "doppelt.") - .1; hide("#pg9", tdo - .05); pop("#dp9", tdo, .3, "50% 50%"); cut(tdo, 740, 1000, 1.5); FX += [("boing", tdo, .4, .3)]
tse = w("s10", "sechshundert.") - .55; settext("p9-t", tse, "600 €", "300 €"); pop("#p9-in", tse, .25, "50% 50%"); shake(tse + .05, 6, 12); FX += [("hit", tse, .6, .6)]
t11 = t["s11"]; cut(t11, 540, 1150, 1.0); cam(t11 + .05, 540, 1100, 1.25, 1.5, "none"); FX += [("whoosh", t11, .3, .4)]
tst = w("s11", "starrt") - .1; cut(tst, 540, 900, 1.5)
tpt = w("s11", "Preisschild.") - .3; J.append(f'tl.set("#s11", {{ opacity: 1 }}, {F(tpt)});'); pop("#s11-in", tpt, .3, "50% 50%"); cut(tpt, 540, 800, 1.8); FX += [("hit", tpt, .7, .7)]
J.append(f'tl.to("#s11-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .15, yoyo: true, repeat: 5 }}, {F(tpt + .5)});')
t12 = t["s12"]; cut(t12, 190, 1150, 1.5); FX += [("whoosh", t12, .3, .4)]
pop("#ts12", t12 + .5, .25, "50% 50%")
tbn = w("s12", "Ben") - .1; cut(tbn, 540, 1150, 1.5); pop("#hh12", tbn + .4, .25, "50% 50%"); FX += [("boing", tbn + .4, .4, .3)]
tmm = w("s12", "Mama") - .1; cut(tmm, 890, 1100, 1.5); FX += [("whoosh", tmm, .3, .4)]
tra = w("s12", "Rabatt.") - .4; pop("#rb12", tra, .3, "50% 100%"); FX += [("chime", tra, .4, .6)]
t13 = t["s13"]; cut(t13, 540, 1250, 1.0); FX += [("whoosh", t13, .3, .4)]
tp13 = w("s13", "piept.") - .3; pop("#pi13", tp13, .25, "50% 50%"); shake(tp13, 6, 12); FX += [("blips", tp13, .5, .5)]
tso = w("s13", "Socken") - .1; cut(tso, 450, 1500, 1.25); J.append(f'tl.set("#sk13", {{ opacity: 1 }}, {F(tso)});'); FX += [("pop", tso, .5, .3)]
tzw = w("s13", "Zwölfhundert") - .15; settext("s13-t", tzw, "1.200 €", "600 €"); pop("#s13-in", tzw, .25, "50% 50%"); cut(tzw, 540, 900, 1.0); shake(tzw + .1, 8, 14); FX += [("hit", tzw, .6, .6)]
t14 = t["s14"]; cut(t14, 540, 1000, 1.1); pop("#qq14", t14 + .1, .3, "50% 50%"); FX += [("riser", t14, .3, .9)]
tw14 = w("s14", "Was") - .15; cut(tw14, 540, 1000, 1.35); cam(tw14 + .05, 540, 1000, 1.0, 1.5, "none")
t15 = t["s15"]; cut(t15, 540, 960, 1.12); cam(t15 + .3, 540, 960, 1.0, 1.0, "power2.inOut"); FX += [("whoosh", t15 - .2, .25, .3)]
J.append(f'tl.to("#biz-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t15 + .2)});')
FX += [("glitch", en("s15") - 1.6, .25, .4)]
tk15 = w("s15", "Kommentare,") - .1; cut(tk15, 800, 1000, 1.3); cut(w("s15", "Fortsetzung!") - .1, 540, 960, 1.0)

sets = [("SPLIT", 0, t3), ("NACHT", t3, t4), ("OMA", t4, t5), ("BEN", t5, t6), ("KASSE", t6, t7), ("STUDIE", t7, t8), ("ABEND", t8, t9), ("WAGEN", t9, t11),
        ("STADT", t11, t12), ("REAKT", t12, t13), ("PIEP", t13, t14), ("FRAGE", t14, t15), ("LOOP", t15, END)]
tagh = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"🛒 NACH {R}10 MIN{X} = DOPPELT"), (t2, f"ICH {R}4 MIN{X} | MAMA {G_}3 TAGE{X}"), (t3, "🤫 MEIN GEHEIMNIS"),
        (t4, f"OMA: {R}10 MIN{X} SPRINT"), (t5, f"BEN: {G_}200 €{X} → {R}400 €{X}"), (t6, "🛒 KASSE: NOCH 3 MIN"), (t7, f"📊 {R}70 %{X} BRECHEN AB"),
        (t8, "🌙 HEUTE ABEND"), (t9, f"🛒 WARENKORB WÄCHST"), (t10, f"{R}10 MIN{X} = ALLES ×2"), (t11, "DIE STADT SIEHT MEINEN PREIS"),
        (t12, f"MAMA: {G_}5 €{X} + RABATT"), (t13, f"NOCH MAL ×2: {R}1.200 €{X}"), (t14, "WAS LIEGT IN DEINEM WARENKORB? 💬"), (t15, "FOLG MIR + SCHREIB<br>„TEIL 2“ IN DIE KOMMENTARE!")]
HOT = {"WARENKORB", "ZEHN", "DOPPELT", "VIER", "DREI", "TAGE", "MINUTEN", "GEDULD", "RABATT", "RABATT.", "TEIL", "FOLG", "GEHEIMNIS", "PING!", "VERMÖGEN.", "SIEBZIG", "PROZENT", "ZWÖLFHUNDERT", "EURO!", "BAYMART", "BEIMART", "KASSE.", "ZACK,"}
try:
    from clampcam import clamp_cam; clamp_cam(J)
except Exception as e:
    print("clampcam übersprungen:", e)
finish(S, sets, OBEN, FX, HOT, tagh, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1250, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
