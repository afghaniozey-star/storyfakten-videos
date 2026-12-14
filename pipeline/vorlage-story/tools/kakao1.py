"""STORY „Heißer-Kakao-Stadt“ TEIL 1 (Schneefrei-Stil-Einstieg): Drei Marshmallows im Kakao = 1 Meter schweben. Ich 15, Opa 0 – Opa nimmt Zimt, ich klebe an der Decke.
Aufruf: /usr/bin/python3 tools/kakao1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

CHO = "#7f4f24"; PINK = "#ff8fab"; GRN = "#2dc653"
txt_ = lambda x, y, s, size=60, col="#111": f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
# ---------- Zähl-Schild (Marshmallows / Meter) ----------
def mz(uid, x, y, val, s=1.0, hot=False, vis=True, col=PINK):
    wd = 90 + 64 * len(val); h = 170
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{col}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect id="{uid}-g" opacity="{1 if hot else 0}" x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<text id="{uid}-t" x="0" y="{h/2 - 44:.0f}" text-anchor="middle" style="font:900 100px {FONT};fill:#111">{val}</text></g></g></g>')
def mug(x, y, s=1.0, marsh=0, steam=True):
    m = "".join(f'<rect x="{-70 + (k * 47) % 130}" y="{-212 - (k // 3) * 14}" width="38" height="38" rx="12" fill="#fff" stroke="#111" stroke-width="4" transform="rotate({k * 17 % 40 - 20} {-50 + (k * 47) % 130} -190)"/>' for k in range(marsh))
    st = '<path d="M-40 -270 q-20 -30 0 -60 M10 -270 q-20 -30 0 -60 M60 -270 q-20 -30 0 -60" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>' if steam else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-230" width="220" height="230" rx="30" fill="#e63946" stroke="#111" stroke-width="8"/>'
            f'<path d="M110 -180 Q190 -180 190 -120 Q190 -60 110 -60" fill="none" stroke="#111" stroke-width="16"/><rect x="-110" y="-230" width="220" height="40" rx="18" fill="{CHO}" stroke="#111" stroke-width="6"/>{m}{st}</g>')
def marsh(uid, x, y, s=1.0, n=5):
    return f'<g id="{uid}" opacity="0">' + "".join(f'<g transform="translate({x + k * 38 - n * 19} {y + (k % 2) * 40}) scale({s})"><rect x="-26" y="-26" width="52" height="52" rx="16" fill="#fff" stroke="#111" stroke-width="5"/></g>' for k in range(n)) + '</g>'
OPA_ACC = KR_ACC + '<path d="M-30 30 Q0 18 30 30 Q0 50 -30 30 Z" fill="#fff" stroke="#111" stroke-width="4"/>'
def opa_(uid, start="smug", arm=("down", "front"), extra="", exprs=("smug", "happy", "shock", "grin")):
    return person(uid, "glatze", "#ddd", "#8d6e63", exprs=exprs, start=start, arm=arm, head_acc=OPA_ACC, extra=extra)
PAPER = '<g transform="translate(196 -330)"><rect x="-60" y="-80" width="120" height="150" rx="6" fill="#f1f1f1" stroke="#111" stroke-width="5" transform="rotate(8)"/><path d="M-40 -50 H40 M-40 -20 H40 M-40 10 H30" stroke="#999" stroke-width="6" transform="rotate(8)"/></g>'
def kueche(): return room_bg("#fde2c4", "#b08968")
def himmelzimmer():  # Wohnzimmer, hohe Decke mit Lampe
    return room_bg("#e3f2fd", "#a98467") + '<rect width="1080" height="150" fill="#d6c6b0" stroke="#111" stroke-width="6"/><rect x="520" y="150" width="40" height="120" fill="#555"/><path d="M440 270 H640 L600 330 H480 Z" fill="#ffd166" stroke="#111" stroke-width="6"/>'

S = {}; FX = []
def split(sfx):
    L = (kueche() + mug(180, 1330, .8, 8) + fig(ich_(f"i{sfx}", "grin", arm=("up", "up")), 300, 1500, 1.15) + mz(f"zi{sfx}", 300, ZY(1500, 1.15) - 20, "15 🍬", .85, col=PINK) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (kueche().replace("#fde2c4", "#d8f3dc") + mug(900, 1330, .8, 0) + fig(opa_(f"o{sfx}", "smug", arm=("front", "front"), extra=PAPER), 770, 1500, 1.15) + mz(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, "0 🍬", .85, col=GRN) +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["OPA"], col=GRN, fg="#111", size=80))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
S["FRAGEQ"] = (himmelzimmer() + fig(ich_("i1q", "hope", arm=("up", "up")), 540, 1700, 1.5) + mz("z1q", 540, ZY(1700, 1.5) - 30, "? M", 1.0, col="#ffd166") +
               sign("rg", 540, 640, 920, 190, ["3 🍬 = 1 METER ☁"], col="#fff", size=74, rot=-3))
# s2 Opa pur
S["OPA"] = (kueche() + mug(250, 1400, 1.0, 0) + fig(opa_("o2", "smug", arm=("front", "front"), extra=PAPER), 700, 1800, 1.5) + mz("z2", 700, ZY(1800, 1.5) + 30, "0 🍬", .85, col=GRN) +
            sign("pu", 540, 620, 640, 160, ["KAKAO PUR"], col="#fff", size=80, vis=False, rot=-4) + bubble("b2", ["WEICHEIER!"], 620, 960, 620, tail=(1, 1), size=76))
S["SCHW"] = (kueche() + fig(ich_("i2b", "hope", arm=("up", "up")), 540, 1800, 1.5) + mz("z2b", 540, ZY(1800, 1.5) + 30, "15 🍬", .85) +
             sign("sw", 540, 390, 900, 190, ["ICH WILL SCHWEBEN!"], col="#ffd166", size=66, vis=False, rot=3) + sign("sj", 540, 580, 640, 140, ["SEIT JAHREN"], col="#fff", size=64, vis=False, rot=-3))
# s3 Ich kippe rein + hebe ab, Opa Zimt
S["KIPPE"] = (kueche() + mug(540, 1380, 1.5, 3) + marsh("mf", 540, 560, 1.0, 9) + '<g id="fl3">' + fig(ich_("i3", "determined", arm=("up", "front")), 250, 1800, 1.3) + '</g>' +
              sign("pl", 760, 620, 560, 170, ["+15 🍬"], col=PINK, size=90, vis=False, rot=4))
S["ZIMT"] = (kueche() + mug(300, 1450, 1.1, 0, False) + fig(opa_("o3", "smug", arm=("up", "front"), extra=PAPER), 760, 1850, 1.5) +
             '<g id="zi3"><rect x="500" y="900" width="70" height="120" rx="14" fill="#c97b3c" stroke="#111" stroke-width="6"/><rect x="500" y="880" width="70" height="30" rx="8" fill="#555" stroke="#111" stroke-width="5"/></g>' +
             sign("zs3", 540, 620, 700, 170, ["HEIMLICH ZIMT 🤫"], col="#fff", size=60, vis=False, rot=-3))
# s4 Opa schwebt 30 m
S["OPAFLY"] = (snowbg().replace("#8ecae6", "#8ecae6") if False else street_bg() + '<g id="fl4">' + fig(opa_("o4", "happy", arm=("front", "up"), extra=PAPER), 540, 1500, 1.3) + '</g>' +
               sign("zl", 540, 520, 900, 190, ["1 LÖFFEL ZIMT = 100 🍬"], col="#c97b3c", fg="#fff", size=56, vis=False, rot=-3) + sign("dm", 540, 830, 700, 160, ["OPA: 30 M ☁"], col="#fff", size=74, vis=False, rot=3))
# s5 Decke
S["DECKE"] = (himmelzimmer() + '<g id="fl5">' + fig(ich_("i5", "panic", arm=("up", "up")), 540, 900, 1.2) + '</g>' + mz("z5", 800, 560, "5 M", .85, hot=True, col="#ffd166") +
              sign("kl", 540, 1100, 800, 170, ["KLEBT FEST!"], col="#e63946", fg="#fff", size=90, vis=False, rot=-3) + sign("lp", 540, 1450, 800, 140, ["WOHNZIMMER: 3 M"], col="#fff", size=60, vis=False, rot=2))
# s6 Oma ruft
S["OMA"] = (himmelzimmer() + fig(oma_("o6", "happy", arm=("up", "front")), 380, 1850, 1.35) + fig(ich_("i6", "panic", arm=("up", "up")), 760, 1060, 1.0) +
            bubble("b6a", ["ESSEN IST", "FERTIG!"], 450, 1090, 520, tail=(-1, 1), size=70) + bubble("b6b", ["ICH KOMM", "NICHT RUNTER!"], 560, 440, 560, tail=(1, 1), size=62))
# s7 Ben
S["BEN"] = (himmelzimmer() + '<g id="fl7">' + fig(person("b7", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh"), start="laugh", arm=("front", "up"), extra=PHONE_R), 300, 1280, 1.0) + '</g>' +
            fig(ich_("i7", "sad", arm=("up", "up")), 790, 1000, 1.0) + mz("z7", 300, 650, "12 🍬", .75, col=PINK) +
            sign("v4", 300, 1520, 460, 140, ["BEN: 4 M"], col="#fff", size=64, vis=False, rot=-3) + '<rect id="fo" x="0" y="0" width="1080" height="1920" fill="#fff" opacity="0"/>')
# s8 Puste, strample
S["STRAM"] = (himmelzimmer() + '<g id="fl8">' + fig(ich_("i8", "panic", arm=("up", "up")), 540, 1020, 1.3) + '</g>' +
              sign("pt", 300, 1200, 520, 150, ["PUSTEN"], col="#fff", size=80, vis=False, rot=-4) + sign("sr", 780, 1380, 620, 150, ["STRAMPELN"], col="#fff", size=76, vis=False, rot=4) +
              sign("nt", 540, 1330, 700, 170, ["NICHTS!"], col="#e63946", fg="#fff", size=100, vis=False, rot=-3))
# s8b Hund
S["HUND"] = (himmelzimmer() + fig(oma_("o8b", "shock", arm=("up", "front")), 250, 1850, 1.3) + '<g id="fl8b"><g transform="translate(400 1060) scale(.7)">' + DOGSVG.replace('translate(560 1850)', 'translate(0 0)') + '</g></g>' +
             fig(ich_("i8b", "sad", arm=("up", "up")), 880, 1000, .8) +
             sign("hd", 400, 560, 760, 160, ["HUND: 2 🍬"], col="#fff", size=70, vis=False, rot=-3) + sign("hs", 540, 1130, 760, 150, ["AUCH ER SCHWEBT!"], col="#ffd166", size=60, vis=False, rot=3))
# s9 Opa zurück: Gurken
S["GURKE"] = (himmelzimmer() + fig(opa_("o9", "grin", arm=("up", "front"), extra=PAPER), 360, 1850, 1.45) + fig(ich_("i9", "sad", arm=("up", "up")), 800, 1000, 1.0) +
              sign("gu", 540, 520, 900, 190, ["GEGEN SCHWEBEN:", "GURKEN 🥒"], col="#2dc653", fg="#111", size=60, vis=False, rot=-3).replace('rotate(-3)', 'rotate(-3)') +
              sign("gm", 540, 1080, 760, 150, ["1 GURKE = 1 M ↓"], col="#fff", size=62, vis=False, rot=3))
# s10 Glas 2 Gurken, Opa isst
S["GLAS"] = (kueche() + '<g transform="translate(540 1500)"><rect x="-150" y="-300" width="300" height="300" rx="40" fill="#cdeccd" stroke="#111" stroke-width="8" opacity=".9"/>'
             '<rect id="g1" x="-90" y="-250" width="70" height="200" rx="30" fill="#2d6a4f" stroke="#111" stroke-width="5"/><rect id="g2" x="10" y="-250" width="70" height="200" rx="30" fill="#40916c" stroke="#111" stroke-width="5"/></g>' +
             fig(opa_("o10", "grin", arm=("up", "front")), 800, 1850, 1.3) + fig(ich_("i10", "panic", arm=("up", "up")), 230, 1000, 0.9) +
             sign("g2s", 300, 1160, 460, 140, ["NUR 2 🥒"], col="#fff", size=70, vis=False, rot=-4) + sign("ms", 760, 1020, 520, 140, ["MAMPF!"], col="#ffd166", size=80, vis=False, rot=4))
S["FRAGE"] = (himmelzimmer() + fig(ich_("i11", "panic", arm=("up", "up")), 540, 800, 0.9) + fig(opa_("o11", "grin", arm=("front", "front"), extra=PAPER), 800, 1880, 1.0) +
              sign("fr", 540, 1130, 940, 330, ["WIE VIELE GURKEN", "FEHLEN MIR?"], col="#fff", size=76))
S["CTA"] = (kueche() + fig(ich_("i12", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
def P(sel_ids): J.append("".join(f'tl.set("#{i}", {{ opacity: 0 }}, 0);' for i in sel_ids))
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
# s1
tq = round(w("s1", "Wie") - .1, 2)
c1 = round(w("s1", "Ich") - .1, 2); cut(c1, 540, 1000, 1.05); FX += [("whoosh", c1, .3, .4)]
co = round(w("s1", "Opa") - .1, 2); cut(co, 540, 1000, 1.05); FX += [("swoosh", co, .4, .4), ("chime", w("s1", "null"), .4, .5)]
cut(tq, 540, 900, 1.0); FX += [("riser", tq, .3, 1.0)]
J.append(f'tl.to("#z1q-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 5 }}, {F(tq + .2)});')
# s2
t2 = t["s2"]; cut(t2, 600, 1250, 1.1); FX += [("whoosh", t2, .3, .4)]
P(["pu", "sw", "sj", "b2"])
tpu = w("s2", "pur") - .2; pop("#pu", tpu, .3, "50% 50%"); FX += [("pop", tpu, .45, .3)]
twe = w("s2", "Weicheier") - .1; hide("#pu", twe - .05, .05); pop("#b2", twe, .3, "50% 50%"); cut(twe, 640, 1000, 1.25); FX += [("boing", twe, .4, .3)]
tid = w("s2", "dagegen") - .2; hide("#b2", tid - .05, .05); cut(tid, 540, 1250, 1.1); FX += [("whoosh", tid, .3, .4)]
tsw = w("s2", "unbedingt") - .2
# SCHW wird ab tid gezeigt
pop("#sw", tsw, .3, "50% 50%"); FX += [("pop", tsw, .45, .3), ("riser", tsw, .3, 1.0)]; cut(tsw, 540, 960, 1.0)
tsj = w("s2", "Seit") - .1; pop("#sj", tsj, .3, "50% 50%"); FX += [("boing", tsj, .4, .3)]; cut(tsj, 540, 1000, 1.05)
# s3
t3 = t["s3"]; cut(t3, 540, 1250, 1.0); FX += [("whoosh", t3, .3, .4)]
P(["mf", "pl", "zs3"])
tk = w("s3", "kippe") - .1; pop("#pl", tk + .1, .3, "50% 50%"); FX += [("pop", tk + .1, .45, .3), ("splat", tk + .2, .5, .3)]
J.append(f'tl.fromTo("#mf", {{ y: -300, opacity: 1 }}, {{ y: 520, opacity: 1, duration: .9, ease: "power2.in", immediateRender: false }}, {F(tk + .1)}); tl.set("#mf", {{ opacity: 0 }}, {F(tk + 1.05)});')
th = w("s3", "hebe") - .1; hide("#pl", th - .05, .05); cut(th, 300, 1100, 1.2)
J.append(f'tl.to("#fl3", {{ y: -520, duration: 1.4, ease: "power1.out" }}, {F(th)});'); FX += [("boing", th, .5, .4)]
tz = w("s3", "Zimt") - .2
S_ZIMT = tz
# s4
t4 = t["s4"]; cut(t4, 540, 900, 1.0); FX += [("whoosh", t4, .3, .4)]
P(["zl", "dm"])
tzl = w("s4", "Ein") - .0; pop("#zl", t4 + .15, .3, "50% 50%"); FX += [("pop", t4 + .15, .45, .3)]
tho = w("s4", "schwebt") - .1; hide("#zl", tho - .05, .05); pop("#dm", tho, .3, "50% 50%"); FX += [("chime", tho, .5, .5)]
J.append(f'tl.fromTo("#fl4", {{ y: 400 }}, {{ y: -700, duration: 2.4, ease: "power1.out", immediateRender: false }}, {F(tho - .2)});')
tze = w("s4", "Zeitung") - .1; cut(tze, 540, 700, 1.15)
# s5
t5 = t["s5"]; cut(t5, 540, 800, 1.0); FX += [("whoosh", t5, .3, .4)]
P(["kl", "lp"])
J.append(f'tl.fromTo("#fl5", {{ y: 500 }}, {{ y: 0, duration: 1.5, ease: "power1.out", immediateRender: false }}, {F(t5 + .1)});')
tkp = w("s5", "Decke") - .25; cut(tkp, 540, 520, 1.3); FX += [("klong", tkp + .1, .7, .7)]; shake(tkp + .1, 8, 14); expr("i5", "panic", "sad", tkp + .1)
tkl = w("s5", "kleben") - .3; pop("#kl", tkl, .3, "50% 50%"); cut(tkl, 540, 1000, 1.1); FX += [("hit", tkl + .1, .7, .6)]
# s6
t6 = t["s6"]; cut(t6, 380, 1300, 1.1); FX += [("whoosh", t6, .3, .4)]
P(["b6a", "b6b"])
tes = w("s6", "Essen") - .1; pop("#b6a", tes, .3, "50% 50%"); FX += [("pop", tes, .45, .3)]
tni = w("s6", "Ich", 1) - .1
try: tni = w("s6", "komme") - .3
except KeyError: pass
hide("#b6a", tni - .05, .05); pop("#b6b", tni, .3, "50% 50%"); cut(tni, 720, 800, 1.3); FX += [("boing", tni, .4, .3)]
# s7
t7 = t["s7"]; cut(t7, 300, 1000, 1.1); FX += [("whoosh", t7, .3, .4)]
P(["v4"])
J.append(f'tl.fromTo("#fl7", {{ y: 300 }}, {{ y: 0, duration: 1.2, ease: "power1.out", immediateRender: false }}, {F(t7)});')
tv = w("s7", "vier") - .15; pop("#v4", tv, .3, "50% 50%"); FX += [("chime", tv, .4, .5)]
tfo = w("s7", "Fotos") - .05; cut(tfo, 540, 900, 1.0); FX += [("tick", tfo, .5, .5)]
J.append(f'tl.fromTo("#fo", {{ opacity: .9 }}, {{ opacity: 0, duration: .25, immediateRender: false }}, {F(tfo + .1)});'); J.append(f'tl.set("#fo", {{ opacity: 0 }}, 0);')
tge = w("s7", "Gesicht") - .1; cut(tge, 790, 800, 1.5)
# s8
t8 = t["s8"]; cut(t8, 540, 900, 1.0); FX += [("whoosh", t8, .3, .4)]
P(["pt", "sr", "nt"])
tpu8 = w("s8", "puste") - .1; pop("#pt", tpu8, .25, "50% 50%"); cut(tpu8, 400, 1000, 1.2); FX += [("whoosh", tpu8 + .1, .4, .4)]
tst = w("s8", "strample") - .1; hide("#pt", tst - .05, .05); pop("#sr", tst, .25, "50% 50%"); cut(tst, 700, 1000, 1.2); FX += [("boing", tst, .4, .3)]
J.append(f'tl.to("#fl8", {{ rotation: 6, transformOrigin: "50% 50%", duration: .12, yoyo: true, repeat: 11 }}, {F(tst)});')
tn8 = w("s8", "Nichts") - .1; hide("#sr", tn8 - .05, .05); pop("#nt", tn8, .3, "50% 50%"); cut(tn8, 540, 900, 1.1); FX += [("klong", tn8, .6, .6)]; shake(tn8, 8, 12)
# s8b
t8b = t["s8b"]; cut(t8b, 540, 950, 1.05); FX += [("whoosh", t8b, .3, .4)]
P(["hd", "hs"])
thd = w("s8b", "Hund") - .1; pop("#hd", thd, .3, "50% 50%"); FX += [("pop", thd, .45, .3)]
J.append(f'tl.fromTo("#fl8b", {{ y: 500 }}, {{ y: 0, duration: 1.8, ease: "power1.out", immediateRender: false }}, {F(w("s8b", "geklaut") - .3)});')
tsh8 = w("s8b", "auch") - .15; hide("#hd", tsh8 - .05, .05); pop("#hs", tsh8, .3, "50% 50%"); cut(tsh8, 540, 950, 1.1); FX += [("boing", tsh8, .4, .3)]
# s9
t9 = t["s9"]; cut(t9, 360, 1300, 1.1); FX += [("whoosh", t9, .3, .4)]
P(["gu", "gm"])
tgu = w("s9", "helfen") - .15; pop("#gu", tgu, .3, "50% 50%"); cut(tgu, 540, 900, 1.15); FX += [("pop", tgu, .45, .3)]
tpr = w("s9", "Pro") - .1; hide("#gu", tpr - .05, .05); pop("#gm", tpr, .3, "50% 50%"); cut(tpr, 560, 1000, 1.2); FX += [("chime", tpr, .4, .5)]
# s10
t10 = t["s10"]; cut(t10, 540, 1250, 1.05); FX += [("whoosh", t10, .3, .4)]
P(["g2s", "ms"])
tg2 = w("s10", "zwei") - .15; pop("#g2s", tg2, .3, "50% 50%"); FX += [("pop", tg2, .45, .3)]; cut(tg2, 540, 1000, 1.05)
tgr = w("s10", "grinst") - .15; hide("#g2s", tgr - .05, .05); cut(tgr, 800, 1300, 1.3); FX += [("swoosh", tgr, .4, .4)]
tis = w("s10", "isst") - .05; J.append(f'tl.set("#g1", {{ opacity: 0 }}, {F(tis + .3)});'); pop("#ms", tis + .3, .25, "50% 50%"); FX += [("pop", tis + .3, .5, .3), ("splat", tis + .3, .4, .3)]
tfu = w("s10", "fünf") - .3; hide("#ms", tfu - .05, .05); cut(tfu, 330, 800, 1.1); FX += [("riser", tfu, .3, 1.0)]
# s11
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); cam(t11 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t11, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t11 + .2)});')
# s12
t12 = t["s12"]; cut(t12, 540, 960, 1.0); FX += [("whoosh", t12, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t12 + .3)});')
tdn = w("s12", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, tq), ("FRAGEQ", tq, t2), ("OPA", t2, tid), ("SCHW", tid, t3), ("KIPPE", t3, tz), ("ZIMT", tz, t4), ("OPAFLY", t4, t5), ("DECKE", t5, t6), ("OMA", t6, t7), ("BEN", t7, t8), ("STRAM", t8, t8b), ("HUND", t8b, t9),
        ("GURKE", t9, t10), ("GLAS", t10, t11), ("FRAGE", t11, t12), ("CTA", t12, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; I_ = "<span style='color:#ff8fab'>"; X = "</span>"
OBEN = [(0, f"3 🍬 = {I_}1 METER{X} SCHWEBEN ☁"), (t2, f"OPA: {G_}PUR{X} ☕"), (tid, "MEINE SCHWÄCHE 😬"), (t3, f"ICH: {I_}15 🍬{X}"), (tz, "OPAS GEHEIMNIS 🤫"), (t4, f"{G_}OPA: 30 M{X} 😱"), (t5, f"{R}ICH: 5 M{X} = DECKE"),
        (t6, "OMA RUFT 🍽"), (t7, f"BEN: {I_}12 🍬{X}"), (t8, "KEIN AUSWEG 😵"), (t8b, "DER HUND 🐶"), (t9, "OPAS TIPP 🥒"), (t10, f"{G_}NUR 2 🥒{X}"), (t11, "DEINE ANTWORT 👇"), (t12, "SCHREIB „TEIL 2“ 👇")]
HOT = {"MARSHMALLOWS", "METER", "ZIMT", "OPA", "NULL", "FÜNFZEHN", "SCHWEBEN", "SCHWEBE", "DECKE", "GURKEN", "GURKE", "HUNDERT", "DREISSIG", "DREISSIG", "DREIßIG", "DREI", "HUND", "VIER", "ZWÖLF", "FÜNF", "TEIL", "KAKAO", "UNBEDINGT"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

CAPTOP = {k: 1560 for k, _, _ in sets}; CAPTOP.update({"FRAGE": 1250, "CTA": 1040, "LOOP": 1440, "DECKE": 1560})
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
