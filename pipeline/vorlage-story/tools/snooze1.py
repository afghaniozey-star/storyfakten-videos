"""STORY „In dieser Stadt …“ – „Snooze-Stadt“, TEIL 1: Wecker klingelt nur 3-mal, beim 4. Mal ist der Tag weg.
Ich 9 Snoozes, Papa 0. Twist: die Stadt zählt meine Snoozes über meinem Kopf. Aufruf: /usr/bin/python3 tools/snooze1.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

FACES["smug"] = ('<path d="M-46 -6 H-14" stroke="#111" stroke-width="8" stroke-linecap="round"/>' + E(30, -5) +
                 '<path d="M-24 34 Q4 48 30 28" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
KR_ACC = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
TIE = '<path d="M0 -296 L-18 -270 L0 -150 L18 -270 Z" fill="#2d6a4f" stroke="#111" stroke-width="4"/>'
PJ = '<path d="M-98 -250 H98 M-98 -200 H98 M-98 -150 H98 M-98 -100 H98" stroke="#fff" stroke-width="12" opacity=".55"/>'
def txt(x, y, s, size=60, col="#111"):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col};stroke:#111;stroke-width:{3 if col != "#111" else 0}px;paint-order:stroke">{s}</text>'
def clock(x, y, s=1.0, rot=0, uid=None):
    ring = "".join(f'<path d="M{sx * 150} {-150 + k * 36} l{sx * 40} {-14 + k * 14}" stroke="#ffd166" stroke-width="12" stroke-linecap="round"/>' for sx in (-1, 1) for k in range(3))
    rg = f'<g id="{uid}-ring" opacity="0">{ring}</g>' if uid else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
         '<rect x="-90" y="-210" width="64" height="40" rx="18" fill="#ffd166" stroke="#111" stroke-width="6" transform="rotate(-20 -58 -190)"/>'
         '<rect x="26" y="-210" width="64" height="40" rx="18" fill="#ffd166" stroke="#111" stroke-width="6" transform="rotate(20 58 -190)"/>'
         '<rect x="-110" y="-190" width="220" height="200" rx="70" fill="#e63946" stroke="#111" stroke-width="7"/>'
         '<rect x="-80" y="-160" width="160" height="140" rx="50" fill="#fff" stroke="#111" stroke-width="5"/>'
         '<path d="M0 -90 V-140 M0 -90 L36 -70" stroke="#111" stroke-width="9" stroke-linecap="round"/>'
         '<rect x="-96" y="6" width="34" height="30" rx="8" fill="#111"/><rect x="62" y="6" width="34" height="30" rx="8" fill="#111"/>'
         + rg + '</g>')
def clk(x, y, s=1.0, rot=0, uid="ck"):
    return clock(x, y, s, rot, uid)
def snz(uid, n, col=RED, y=-640, size=64, vis=True):
    return badge(uid, f"{n}× SNOOZE", col=col, fg="#fff", y=y, size=size, chars=9, vis=vis)
def ichf(uid, start="tired", arm=("down", "down"), extra="", exprs=("tired", "happy", "shock", "panic", "smug", "sad", "neutral", "laugh")):
    return person(uid, "ich", "#6b3e26", "#118ab2", exprs=exprs, start=start, arm=arm, extra=PJ + extra)
def papa(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "mann", "#3d2b1f", "#2a9d8f", skin="#d9a066", exprs=("happy", "laugh", "neutral", "shock"), start=start, arm=arm, extra=extra)
def oma(uid, start="happy", arm=("down", "front"), extra=""):
    return person(uid, "oma", "#e0e0e0", "#9d4edd", exprs=("happy", "laugh", "shock", "wink", "neutral"), start=start, arm=arm, head_acc=OMA_ACC, extra=extra)
def ben(uid, start="tired", arm=("down", "front"), extra=""):
    return person(uid, "ben", "#111", "#f77f00", skin="#8d5524", exprs=("tired", "laugh", "happy", "shock"), start=start, arm=arm, extra=extra)
def krause(uid, start="tired", arm=("down", "front"), extra=""):
    return person(uid, "glatze", "#555", "#adb5bd", exprs=("tired", "neutral", "shock", "happy"), start=start, arm=arm, head_acc=KR_ACC, extra=TIE + extra)
def tiny(uid, k, ex="happy", arm=("up", "up")):
    hair = ("mann", "lena", "oma", "ich", "mann", "ben")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#7b2cbf", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)
def bub(uid, lines, x, y, wd, tail=(0, 1), size=58): return bubble(uid, lines, x, y, wd, tail=tail, size=size)
def drop(uid, inner): return f'<g id="{uid}" opacity="0">{inner}</g>'
def cal(x, y, day, s=1.0, uid=None):
    g = (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-230" width="300" height="260" rx="20" fill="#000" opacity=".25" transform="translate(10 10)"/>'
         f'<rect x="-150" y="-230" width="300" height="260" rx="20" fill="#fff" stroke="#111" stroke-width="7"/><rect x="-150" y="-230" width="300" height="80" rx="20" fill="#e63946" stroke="#111" stroke-width="7"/>'
         f'<text x="0" y="-168" text-anchor="middle" style="font:900 54px {FONT};fill:#fff">{day}</text><text x="0" y="-30" text-anchor="middle" style="font:900 110px {FONT};fill:#111">☀</text></g>')
    return f'<g id="{uid}">{g}</g>' if uid else g
def bed(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-330" y="-300" width="40" height="300" rx="10" fill="#6b4226" stroke="#111" stroke-width="6"/>'
            '<rect x="-310" y="-120" width="620" height="120" rx="20" fill="#adb5bd" stroke="#111" stroke-width="6"/>'
            '<rect x="-300" y="-170" width="150" height="60" rx="26" fill="#fff" stroke="#111" stroke-width="5"/>'
            '<rect x="-150" y="-190" width="450" height="110" rx="26" fill="#3a86ff" stroke="#111" stroke-width="6"/><path d="M-80 -190 V-80 M20 -190 V-80 M120 -190 V-80" stroke="#265fd1" stroke-width="10"/></g>')
def kitchen():
    return (room_bg("#fff3b0", "#bc6c25", win=True) + '<rect x="60" y="760" width="600" height="440" fill="#dee2e6" stroke="#111" stroke-width="7"/><rect x="60" y="760" width="600" height="40" fill="#adb5bd" stroke="#111" stroke-width="5"/>')

S = {}; FX = []
def split(sfx, ni):
    L = (room_bg("#cdb4db", "#9a8c98", win=False) + bed(280, 1300, .8) + fig(ichf(f"i{sfx}", "tired" if ni == 9 else "panic", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{clock(0, 60, .5)}</g>'), 270, 1560, 1.1) + fig(snz(f"si{sfx}", ni), 270, 1560, 1.1))
    Rr = (room_bg("#ffd6a5", "#a26b45", win=False) + fig(papa(f"p{sfx}", "happy" if ni == 9 else "neutral", arm=("down", "front")), 800, 1560, 1.1) + fig(snz(f"sp{sfx}", 0, col=GREEN), 800, 1560, 1.1))
    names = txt(270, 1880, "ICH", 90, "#fff") + txt(800, 1880, "PAPA", 90, "#fff")
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>{names}')
S["SPLIT"] = split("a", 9); S["LOOP"] = split("z", 10)
# s1 zweiter Teil: Wecker + Kalender
S["WECK"] = (room_bg("#cdb4db", "#9a8c98", win=False) + clk(540, 1000, 2.2, 0, "w1") +
             "".join(drop(f"n1{k}", txt(300 + k * 240, 560, f"{k + 1}.", 130, "#ffd166")) for k in range(3)) +
             drop("n14", txt(540, 440, "4.", 220, "#ff4d5a")) + cal(540, 1560, "MONTAG", 1.5, "cal1"))
# s2 Split = SPLIT
S["GEHEIM"] = (room_bg("#cdb4db", "#9a8c98", win=False) + bed(540, 1500, 1.0) + fig(ichf("i3", "smug", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{clock(0, 60, .6)}</g>'), 540, 1500, 1.35) +
               bub("bb3", ["NICHT SEHEN!"], 540, 560, 700, tail=(0, 1), size=80) + '<rect x="130" y="470" width="820" height="110" rx="30" fill="#111" opacity="0" id="cover3"/>')
S["OMA"] = (kitchen() + fig(oma("o4", "happy", arm=("down", "front"), extra=f'<g transform="translate(196 -300)">{clock(0, 50, .4)}</g>'), 700, 1560, 1.25) + fig(snz("so4", 0, col=GREEN), 700, 1560, 1.25) +
            drop("br4", '<g transform="translate(360 760)"><ellipse cx="0" cy="0" rx="130" ry="30" fill="#fff" stroke="#111" stroke-width="6"/><rect x="-70" y="-60" width="64" height="56" rx="10" fill="#f4a261" stroke="#111" stroke-width="5"/><rect x="6" y="-60" width="64" height="56" rx="10" fill="#e9c46a" stroke="#111" stroke-width="5"/></g>') +
            drop("sc4", '<g transform="translate(200 1120)"><rect x="-150" y="-50" width="300" height="70" rx="30" fill="#e63946" stroke="#111" stroke-width="6"/><path d="M-120 -50 V20 M-60 -50 V20 M0 -50 V20 M60 -50 V20 M120 -50 V20" stroke="#fff" stroke-width="10"/></g>') +
            bub("bb4", ["SCHON WACH!"], 640, 560, 560, tail=(.3, 1), size=74))
S["BEN"] = (street_bg() + fig(ben("b5", "tired", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{clock(0, 60, .55)}</g>'), 400, 1600, 1.3) + fig(snz("sb5", 3), 400, 1600, 1.3) +
            cal(800, 1100, "DIENSTAG", 1.0, "cal5") + drop("zz5", txt(560, 560, "ZZZ", 120, "#ffd166")))
S["KLASSE"] = (room_bg("#e9f5db", "#b08968", win=False) + '<rect x="90" y="220" width="900" height="360" rx="16" fill="#2d6a4f" stroke="#6b4226" stroke-width="18"/>' + txt(540, 555, "MATHE-ARBEIT", 70, "#fff") +
               '<g id="x6" opacity="0"><path d="M130 260 L950 560 M950 260 L130 560" stroke="#e63946" stroke-width="26" stroke-linecap="round"/></g>' +
               fig(krause("k6", "tired", arm=("down", "front")), 330, 1500, 1.15) + fig(snz("sk6", 4), 330, 1500, 1.15) +
               "".join(fig(tiny(f"c6{k}", k + 1, "happy"), 700 + (k % 2) * 220, 1300 + (k // 2) * 220, .6) for k in range(4)) +
               drop("fr6", txt(540, 900, "FREI!", 190, "#ffd166")))
pie = ('<g transform="translate(540 560)"><circle r="190" fill="#fff" stroke="#111" stroke-width="8"/><path d="M0 0 V-190 A190 190 0 0 1 190 0 Z" fill="#e63946" stroke="#111" stroke-width="6"/>'
       '<path d="M0 0 H190" stroke="#111" stroke-width="6"/><text x="0" y="300" text-anchor="middle" style="font:900 110px ' + FONT + ';fill:#fff;stroke:#111;stroke-width:6px;paint-order:stroke">24 %</text></g>')
crowd = "".join(fig(tiny(f"c7{k}", k, ("shock", "happy", "panic", "happy", "shock")[k], arm=("up", "up")), 110 + k * 215, 1760, .66) +
                 fig(badge(f"sc7{k}", f"{(2, 1, 5, 3, 2)[k]}×", col=RED, fg="#fff", y=-640, size=90, chars=2, vis=True), 110 + k * 215, 1760, .66) for k in range(5))
S["YOUGOV"] = street_bg() + '<g id="pie7" opacity="0">' + pie + '</g>' + txt(540, 330, "laut YouGov", 70, "#fff") + crowd
S["BETT"] = (room_bg("#cdb4db", "#9a8c98", win=True) + bed(540, 1500, 1.0) + fig(ichf("i8", "tired", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{clk(0, 60, .6, 0, "ck8")}</g>'), 540, 1500, 1.35) +
             fig(snz("sb8", 0, vis=True), 540, 1500, 1.35) + bub("bb8", ["BRRRING!"], 760, 800, 460, tail=(-.5, 1), size=76))
S["STILLE"] = ('<rect width="1080" height="1920" fill="#0b132b"/>' + bed(540, 1500, 1.0) + fig(ichf("i9", "shock", arm=("up", "up")), 540, 1500, 1.35) + fig(snz("s9", 4), 540, 1500, 1.35) +
               drop("tw9", txt(540, 560, "TAG WEG!", 180, "#ff4d5a")))
S["DRAUSSEN"] = (street_bg() + "".join(fig(tiny(f"d9{k}", k, "happy", arm=("down", "front")), 90 + k * 200, 1500 + (k % 2) * 90, .62) for k in range(6)) + txt(540, 420, "TAG LÄUFT SCHON", 90, "#fff") + '<g id="q9" opacity="0">' + txt(540, 1000, "ICH?", 220, "#ffd166") + '</g>')
PX = (90, 230, 850, 990, 160, 920); PY = (880, 880, 880, 880, 1020, 1020)
sx = lambda k: fig(tiny(f"e10{k}", k, ("shock", "panic", "shock", "happy", "shock", "panic")[k], arm=("down", "down")), PX[k], PY[k], .6) + fig(badge(f"se10{k}", f"{(0, 1, 0, 2, 0, 1)[k]}×", col=GREEN if k % 2 == 0 else RED, fg="#fff", y=-640, size=90, chars=2, vis=True), PX[k], PY[k], .6)
S["STADT"] = (street_bg() + "".join(sx(k) for k in range(6)) + fig(ichf("i10", "panic", arm=("down", "down")), 540, 1700, 1.2) + fig(snz("s10", 9, size=76, vis=False), 540, 1700, 1.2))
S["REAKT"] = (street_bg() + fig(oma("o11", "shock", arm=("down", "front")), 190, 1600, .85) + fig(ben("b11", "laugh", arm=("up", "up")), 540, 1600, .85) +
              fig(papa("p11", "happy", arm=("up", "up")), 890, 1600, .85) + drop("nl11", txt(890, 780, "0", 300, "#2dc653")) + drop("hh11", txt(540, 760, "HAHA", 85, "#ffd166")) + drop("ts11", txt(190, 820, "TSTS", 90, "#fff")))
S["TASCHE"] = (street_bg() + "".join(sx(k) for k in range(6)) + fig(ichf("i12", "panic", arm=("down", "front"), extra=f'<g transform="translate(196 -330)">{clk(0, 60, .55, 0, "ck12")}</g>'), 540, 1700, 1.2) + fig(snz("s12", 9, size=76), 540, 1700, 1.2) +
             drop("z12", txt(540, 560, "ZEHN!", 230, "#ffd166")))
S["FRAGE"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + "".join(f'<path d="M540 900 L{540 + 1400 * __import__("math").cos(k * .5236):.0f} {900 + 1400 * __import__("math").sin(k * .5236):.0f} L{540 + 1400 * __import__("math").cos(k * .5236 + .26):.0f} {900 + 1400 * __import__("math").sin(k * .5236 + .26):.0f} Z" fill="#fff" opacity=".07"/>' for k in range(12)) +
              clk(540, 1250, 2.4, 0, "ck13") + '<g id="qq13" opacity="0">' + txt(540, 700, "10 = ???", 170, "#ffd166") + '</g>')

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#sia-in", { scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }, .3);')
c1 = round(w("s1", "Beim") - .15, 2)
cut(c1, 540, 1000, 1.0); cam(c1 + .05, 540, 1000, 1.12, 1.0, "none"); FX += [("whoosh", c1, .3, .4)]
for k in range(3):
    J.append(f'tl.to("#w1-ring", {{ opacity: 1, duration: .05, yoyo: true, repeat: 5, ease: "steps(1)" }}, {F(c1 + .1 + k * .35)});')
    pop(f"#n1{k}", c1 + .1 + k * .35, .2, "50% 50%"); FX += [("tick", c1 + .1 + k * .35, .4, .3)]
tv = w("s1", "vierten") - .1; pop("#n14", tv, .3, "50% 50%"); cut(tv, 540, 700, 1.3); FX += [("hit", tv, .5, .5)]
twg = w("s1", "weg.") - .1; J.append(f'tl.to("#cal1", {{ y: -1700, rotation: 25, duration: .5, ease: "power2.in" }}, {F(twg)});'); cut(twg, 540, 1100, 1.0); FX += [("whoosh", twg, .4, .5)]
t2 = t["s2"]; cut(t2, 270, 1000, 1.4); FX += [("swoosh", t2, .4, .4)]
J.append(f'tl.to("#sia-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(t2 + .2)});')
tp = w("s2", "Papa:") - .15; cut(tp, 800, 1000, 1.4); FX += [("swoosh", tp, .4, .4), ("chime", tp + .4, .4, .6)]
t3 = t["s3"]; cut(t3, 540, 1100, 1.0); cam(t3 + .05, 540, 1050, 1.2, 1.5, "none")
tps = w("s3", "Snooze.") - .3; pop("#bb3", tps - .5, .25, "50% 50%"); cut(tps, 500, 900, 1.2); FX += [("splat", tps, .4, .4)]
tzh = w("s3", "Zahl") - .1; cut(tzh, 540, 1000, 1.7); expr("i3", "smug", "sad", tzh); FX += [("boing", tzh, .35, .3)]
t4 = t["s4"]; cut(t4, 640, 1150, 1.0); cam(t4 + .05, 640, 1100, 1.15, 1.5, "none"); FX += [("whoosh", t4, .3, .4)]
tb = w("s4", "gefrühstückt") - .3; pop("#br4", tb, .25, "50% 100%"); cut(tb, 400, 900, 1.4); FX += [("pop", tb, .5, .3)]
tg = w("s4", "gestrickt.") - .3; pop("#sc4", tg, .25, "50% 100%"); cut(tg, 300, 1000, 1.4); FX += [("boing", tg, .4, .3)]
pop("#bb4", t4 + .4, .25, "50% 50%")
t5 = t["s5"]; cut(t5, 540, 1150, 1.0); FX += [("whoosh", t5, .3, .4)]
td = w("s5", "dreimal") - .1; cut(td, 400, 1000, 1.35); FX += [("tick", td, .4, .4)]
tv5 = w("s5", "vierten") - .1; settext("sb5-t", tv5, "4× SNOOZE", "3× SNOOZE"); pop("#sb5-in", tv5, .25, "50% 50%"); cut(tv5, 560, 1050, 1.15); FX += [("hit", tv5, .5, .5)]
tz5 = w("s5", "Zack,") - .1; J.append(f'tl.to("#cal5", {{ y: -1700, rotation: 25, duration: .5, ease: "power2.in" }}, {F(tz5)});'); pop("#zz5", tz5 + .1, .25, "50% 50%"); FX += [("whoosh", tz5, .4, .5)]
t6 = t["s6"]; cut(t6, 330, 1050, 1.1); cam(t6 + .05, 360, 1000, 1.25, 1.6, "none"); FX += [("chime", t6 + .3, .3, .6)]
tv6 = w("s6", "vierten") - .1; pop("#sk6-in", tv6, .25, "50% 50%"); FX += [("tick", tv6, .4, .4)]
ts6 = w("s6", "Schultag") - .2; pop("#x6", ts6, .25, "50% 50%"); cut(ts6, 540, 700, 1.15); FX += [("klong", ts6, .35, .5)]
tf6 = w("s6", "feiert.") - .5; cut(tf6, 700, 1150, 1.0); pop("#fr6", tf6 + .1, .3, "50% 50%"); shake(tf6 + .2, 6, 12); FX += [("hit", tf6 + .2, .5, .5)]
t7 = t["s7"]; cut(t7, 540, 1300, 1.1); cam(t7 + .05, 540, 1100, 1.0, 1.2, "power1.inOut"); FX += [("whoosh", t7, .3, .4)]
tyg = w("s7", "YouGov") if False else w("s7", "Ju") ; pop("#pie7", tyg - .1, .3, "50% 50%"); cut(tyg - .1, 540, 700, 1.3); FX += [("pop", tyg, .5, .3)]
tz7 = w("s7", "Hier") - .1; cut(tz7, 540, 1300, 1.2)
for k in range(5):
    J.append(f'tl.to("#sc7{k}-in", {{ scale: 1.2, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 5 }}, {F(tz7 + .3 + k * .15)});')
t8 = t["s8"]; cut(t8, 540, 1100, 1.0); cam(t8 + .05, 540, 1050, 1.15, 1.6, "none"); FX += [("chime", t8 + .1, .45, .8)]
pop("#bb8", t8 + .1, .25, "50% 50%")
for k, wd in enumerate(("Einmal.", "Zweimal.", "Dreimal.")):
    tt = w("s8", wd) - .15
    settext("sb8-t", tt, f"{k + 1}× SNOOZE", f"{k}× SNOOZE"); pop("#sb8-in", tt, .25, "50% 50%"); cut(tt, 540, 1050, 1.2 + k * .15); FX += [("tick", tt, .5, .4)]
    J.append(f'tl.to("#ck8-ring", {{ opacity: 1, duration: .05, yoyo: true, repeat: 5, ease: "steps(1)" }}, {F(tt - .3)});')
J.append(f'tl.to("#ck8-ring", {{ opacity: 1, duration: .05, yoyo: true, repeat: 7, ease: "steps(1)" }}, {F(t8 + .3)});')
t9 = t["s9"]; cut(t9, 540, 1100, 1.0); expr("i9", "shock", "shock", t9); FX += [("klong", t9 + .1, .5, .6)]
tsti = w("s9", "Stille.") - .1; cut(tsti, 540, 1000, 1.3)
tw9 = w("s9", "weg!") - .25; pop("#tw9", tw9, .3, "50% 50%"); shake(tw9 + .1, 8, 14); cut(tw9, 540, 900, 1.0); FX += [("hit", tw9, .6, .6)]
td9 = w("s9", "Draußen") - .15
tm9 = w("s9", "mich") - .1; pop("#q9", tm9, .3, "50% 50%"); cut(tm9, 540, 1000, 1.5); FX += [("boing", tm9, .4, .3)]
t10 = t["s10"]; cut(t10, 540, 1150, 1.0); cam(t10 + .05, 540, 1100, 1.25, 1.5, "none"); FX += [("whoosh", t10, .3, .4)]
tk = w("s10", "Kopf.") - .3; cut(tk, 540, 900, 1.5)
tn = w("s10", "neun") - .1; J.append(f'tl.set("#s10", {{ opacity: 1 }}, {F(tn)});'); pop("#s10-in", tn, .3, "50% 50%"); cut(tn, 540, 800, 1.8); FX += [("hit", tn, .7, .7)]
J.append(f'tl.to("#s10-in", {{ scale: 1.15, transformOrigin: "50% 50%", duration: .15, yoyo: true, repeat: 5 }}, {F(tn + .35)});')
t11 = t["s11"]; cut(t11, 190, 1150, 1.5); FX += [("whoosh", t11, .3, .4)]
pop("#ts11", t11 + .5, .25, "50% 50%")
tbn = w("s11", "Ben") - .1; cut(tbn, 540, 1150, 1.5); pop("#hh11", tbn + .4, .25, "50% 50%"); FX += [("boing", tbn + .4, .4, .3)]
tpp = w("s11", "Papa") - .1; cut(tpp, 890, 1100, 1.5); pop("#nl11", w("s11", "Null") - .3, .3, "50% 100%"); FX += [("chime", w("s11", "Null") - .2, .4, .6)]
t12 = t["s12"]; cut(t12, 540, 1250, 1.0); FX += [("whoosh", t12, .3, .4)]
J.append(f'tl.to("#ck12-ring", {{ opacity: 1, duration: .05, yoyo: true, repeat: 9, ease: "steps(1)" }}, {F(t12 + .6)});')
tvs = w("s12", "Versehen") - .1; cut(tvs, 540, 1500, 1.4); FX += [("tick", tvs + .2, .5, .4)]
tzl = w("s12", "zehn!") - .1; settext("s12-t", tzl, "10× SNOOZE", "9× SNOOZE"); pop("#s12-in", tzl, .25, "50% 50%"); pop("#z12", tzl, .3, "50% 50%"); cut(tzl, 540, 900, 1.0); shake(tzl + .1, 8, 14); FX += [("hit", tzl, .6, .6)]
t13 = t["s13"]; cut(t13, 540, 1000, 1.1); pop("#qq13", t13 + .1, .3, "50% 50%"); FX += [("riser", t13, .3, .9)]
J.append(f'tl.to("#ck13-ring", {{ opacity: 1, duration: .05, yoyo: true, repeat: 15, ease: "steps(1)" }}, {F(t13 + .2)});')
tw13 = w("s13", "Wie") - .15; cut(tw13, 540, 1000, 1.35); cam(tw13 + .05, 540, 1000, 1.0, 1.5, "none")
t14 = t["s14"]; cut(t14, 540, 960, 1.12); cam(t14 + .3, 540, 960, 1.0, 1.0, "power2.inOut"); FX += [("whoosh", t14 - .2, .25, .3)]
J.append(f'tl.to("#siz-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t14 + .2)});')
FX += [("glitch", en("s14") - 1.6, .25, .4)]
tk14 = w("s14", "Kommentare,") - .1; cut(tk14, 800, 1000, 1.3); cut(w("s14", "Fortsetzung!") - .1, 540, 960, 1.0)

sets = [("SPLIT", 0, c1), ("WECK", c1, t2), ("SPLIT", t2, t3), ("GEHEIM", t3, t4), ("OMA", t4, t5), ("BEN", t5, t6), ("KLASSE", t6, t7), ("YOUGOV", t7, t8),
        ("BETT", t8, t9), ("STILLE", t9, td9), ("DRAUSSEN", td9, t10), ("STADT", t10, t11), ("REAKT", t11, t12), ("TASCHE", t12, t13), ("FRAGE", t13, t14), ("LOOP", t14, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"⏰ WECKER NUR {R}3×{X} · 4. = TAG WEG"), (c1, f"4. KLINGELN = {R}TAG WEG{X}"), (t2, f"ICH {R}9× SNOOZE{X} | PAPA {G_}0{X}"), (t3, "🤫 MEIN GEHEIMNIS"),
        (t4, f"OMA: {G_}0× SNOOZE{X}"), (t5, f"BEN: {R}4. KLINGELN{X}"), (t6, "🏫 HERR KRAUSE PENNT"), (t7, f"📊 {R}24 %{X} MEHRFACH SNOOZE"), (t8, "⏰ HEUTE MORGEN"),
        (t9, f"{R}4. KLINGELN{X} = TAG WEG"), (td9, "🏙️ DER TAG STARTET OHNE MICH"), (t10, f"DIE STADT ZÄHLT: {R}9×{X}"), (t11, "😂 REAKTIONEN"), (t12, f"NOCH EIN SNOOZE: {R}10×{X}"),
        (t13, "WIE OFT DRÜCKST DU SNOOZE? 💬"), (t14, "FOLG MIR + SCHREIB<br>„TEIL 2“ IN DIE KOMMENTARE!")]
HOT = {"SNOOZE", "SNOOZES", "DREIMAL", "3-MAL", "NEUN", "NULL", "WECKER", "KLINGELN", "VIERTEN", "WEG", "WEG!", "ZACK", "STILLE", "ZEHN", "ZEHN!", "KOPF", "TEIL", "FOLG", "GEHEIMNIS", "FEIERT", "YOUGOV", "PROZENT"}
try:
    from clampcam import clamp_cam; clamp_cam(J)
except Exception as e:
    print("clampcam übersprungen:", e)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1250, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
