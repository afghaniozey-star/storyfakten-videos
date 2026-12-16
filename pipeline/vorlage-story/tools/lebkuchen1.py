"""STORY „Lebkuchen“ TEIL 1 (Einstieg „In dieser Stadt“, alter Look, 16.12.2026): max. 3 Lebkuchen, ab dem 4. wächst ein Zuckerguss-Bart. Ich 7 vs. Opa 2.
Brain-Rot: Aura, Rizz, Sigma. Twist trifft den Erzähler (Opas Bart ist schon immer Zuckerguss). Frage: zu viel = 4."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; RED = "#e63946"; GRN = "#2dc653"
OPA_ACC = KR_ACC + '<path d="M-30 30 Q0 18 30 30 Q0 50 -30 30 Z" fill="#fff" stroke="#111" stroke-width="4"/>'
def opa_(uid, start="smug", arm=("down", "front"), extra="", exprs=("smug", "happy", "shock", "grin")):
    return person(uid, "glatze", "#ddd", "#8d6e63", exprs=exprs, start=start, arm=arm, head_acc=OPA_ACC, extra=extra)
def bart(uid=None, lang=300, op=1):
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i} opacity="{op}"><path d="M-78 -420 Q-110 {-420 + lang} 0 {-390 + lang} Q110 {-420 + lang} 78 -420 Q0 -350 -78 -420 Z" fill="#fff" stroke="#111" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="-30" cy="{-330 + lang * .3:.0f}" r="9" fill="#ff8fab"/><circle cx="30" cy="{-300 + lang * .4:.0f}" r="9" fill="#4cc9f0"/><circle cx="0" cy="{-250 + lang * .5:.0f}" r="9" fill="#ffd166"/></g>')
def keks(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="0" cy="-130" r="44" fill="#a0522d" stroke="#111" stroke-width="7"/><rect x="-70" y="-90" width="140" height="120" rx="26" fill="#a0522d" stroke="#111" stroke-width="7"/>'
            '<rect x="-130" y="-84" width="70" height="38" rx="18" fill="#a0522d" stroke="#111" stroke-width="7"/><rect x="60" y="-84" width="70" height="38" rx="18" fill="#a0522d" stroke="#111" stroke-width="7"/>'
            '<path d="M-26 -134 q8 8 16 0 M10 -134 q8 8 16 0 M-20 -44 q20 -16 40 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="0" cy="-20" r="9" fill="#e63946"/><circle cx="0" cy="10" r="9" fill="#e63946"/></g>')
def teller(x, y, s=1.0, n=3):
    k = "".join(keks(-90 + 90 * i, -20 - 6 * i, .55) for i in range(n))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="260" ry="46" fill="#f8f9fa" stroke="#111" stroke-width="7"/>{k}</g>'
def bank(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-120" width="380" height="36" rx="10" fill="#8d5524" stroke="#111" stroke-width="6"/>'
            '<rect x="-190" y="-60" width="380" height="36" rx="10" fill="#a47148" stroke="#111" stroke-width="6"/><rect x="-170" y="-24" width="24" height="60" fill="#444"/><rect x="146" y="-24" width="24" height="60" fill="#444"/></g>')
def becher(x, y, s=1.0, col="#e63946"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-100" width="100" height="100" rx="14" fill="{col}" stroke="#111" stroke-width="7"/><path d="M50 -80 Q100 -80 100 -50 Q100 -22 50 -22" fill="none" stroke="#111" stroke-width="10"/>'
            '<path d="M-20 -120 q-14 -26 0 -50 M20 -120 q-14 -26 0 -50" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".85"/></g>')
BG = lambda: room_bg("#ffe8d6", "#c8a27c")

S = {}
def split(sfx):
    L = (BG() + fig(ich_(f"i{sfx}", "panic", arm=("up", "up"), extra=bart(None, 200)), 330, 1560, 1.05) + zahl(f"zi{sfx}", 330, ZY(1560, 1.05) - 50, 7, .8, "LEBKUCHEN") +
         sign(f"zr{sfx}", 270, 1700, 440, 110, ["ICH"], col="#fff", size=70))
    R = (BG() + fig(opa_(f"o{sfx}", "smug", arm=("front", "front")), 780, 1500, 1.05) + zahl(f"zo{sfx}", 780, ZY(1500, 1.05) - 50, 2, .8, "LEBKUCHEN") +
         sign(f"zs{sfx}", 810, 1700, 440, 110, ["OPA"], col=GRN, size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 560, 960, 270, ["NUR 3 LEBKUCHEN", "AM STÜCK 🍪"], col=GOLD, size=84, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
S["OPA"] = (BG() + bank(700, 1650, 1.2) + fig(opa_("o2", "smug", arm=("front", "front")), 700, 1600, 1.45) + becher(300, 1700, 1.0) +
            fig(ich_("i2", "hope", arm=("up", "up")), 230, 1900, 1.0) +
            sign("te", 540, 520, 700, 150, ["TEE ☕"], col="#fff", size=80, vis=False, rot=-3) + sign("an", 540, 520, 900, 150, ["„ANFÄNGER!“"], col=GRN, size=80, vis=False, rot=3) +
            sign("re", 540, 800, 900, 150, ["REKORD 🏆"], col=GOLD, size=84, vis=False, rot=-3) + sign("au", 540, 1050, 760, 150, ["AURA ✨"], col="#fff", size=84, vis=False, rot=3))
S["BART"] = (BG() + teller(540, 1700, 1.2, 4) + '<g id="fl3">' + fig(ich_("i3", "grin", arm=("up", "front"), extra=bart("bd3", 330, 0)), 540, 1640, 1.2) + '</g>' +
             rotzahl("z3", 820, 520, 0, .9, "LEBKUCHEN") + sign("v4", 540, 860, 900, 150, ["4.: ZUCKERBART! 😱"], col=RED, fg="#fff", size=66, vis=False, rot=-3))
S["BEN"] = (BG() + fig(person("b4", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh"), start="smug", arm=("front", "hip")), 540, 1860, 1.5) +
            becher(240, 1700, 1.2, "#7f4f24") + sign("n3", 540, 520, 900, 150, ["NUR 3 GEGESSEN"], col="#fff", size=70, vis=False, rot=-3) +
            sign("rz", 540, 790, 900, 150, ["RIZZ: 100 % 😎"], col=GOLD, size=80, vis=False, rot=3))
S["RUNDEN"] = (BG() + '<g id="fl5">' + fig(ich_("i5", "panic", arm=("up", "up"), extra=bart(None, 330)), 540, 1700, 1.2) + '</g>' +
               rotzahl("z5", 820, 520, 0, .9, "LEBKUCHEN") + sign("sb", 540, 800, 960, 150, ["BART = SCHNEEBALL ⚪"], col="#fff", size=60, vis=False, rot=-3))
S["HUND"] = (BG() + teller(540, 1750, 1.0, 1) + '<g id="fl6"><g transform="translate(540 1380)"><g transform="translate(0 100) scale(.6)">' + DOGSVG.replace('translate(560 1850)', 'translate(0 0)') + '</g></g></g>' +
             sign("hu", 540, 540, 900, 150, ["HUND: AURA 100 %"], col=GOLD, size=64, vis=False, rot=-3) + sign("im", 540, 800, 900, 150, ["ICH: AURA 3 %"], col="#fff", size=68, vis=False, rot=3))
S["OPA2"] = (BG() + teller(700, 1750, 1.0, 2) + '<g id="fl7">' + fig(opa_("o7", "happy", arm=("front", "up"), extra=bart(None, 120)), 400, 1700, 1.3) + '</g>' +
             sign("me", 540, 540, 900, 150, ["MEINE 2 LEBKUCHEN 🍪"], col=GRN, size=60, vis=False, rot=-3) + sign("ru", 540, 800, 900, 150, ["ECHTER ZUCKERGUSS!"], col="#fff", size=64, vis=False, rot=3))
S["BODEN"] = (BG() + fig(opa_("o8", "grin", arm=("up", "front")), 800, 1880, 1.2) + becher(520, 1850, 1.0) + fig(ich_("i8", "sad", arm=("up", "up"), extra=bart(None, 520)), 300, 1880, 1.0) +
              sign("sg", 540, 540, 700, 150, ["SIGMA 😎"], col=GRN, size=90, vis=False, rot=-3) + sign("ob", 540, 800, 900, 150, ["BART BIS ZUM BODEN"], col="#fff", size=64, vis=False, rot=3))
S["ZAEHLER"] = (BG() + '<g id="fl9">' + fig(ich_("i9", "panic", arm=("up", "up"), extra=bart(None, 520)), 540, 1560, 1.1) + '</g>' + rotzahl("z9", 540, 520, 7, 1.1, "LEBKUCHEN", red=True) +
                sign("os", 540, 880, 900, 150, ["STOLPER! 😵"], col=RED, fg="#fff", size=66, vis=False, rot=-3))
S["FRAGE"] = (BG() + fig(ich_("i10", "panic", arm=("up", "up"), extra=bart(None, 330)), 300, 1880, 1.0) + fig(opa_("o10", "grin", arm=("front", "front")), 830, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE VIELE LEBKUCHEN", "WAREN ZU VIEL?"], col="#fff", size=62))
S["CTA"] = (BG() + fig(ich_("i11", "grin", arm=("up", "front"), extra=bart(None, 330)), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "drei") - .1, .4, .5))
tv1 = w("s1", "vierten") - .2; cut(tv1, 540, 960, 1.05); FX.append(("blips", tv1, .3, 1.0))
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2 - .05)});')
ti = w("s1", "Ich") - .1; cut(ti, 270, 1100, 1.15); FX += [("whoosh", ti, .3, .4), ("hit", w("s1", "sieben") + .1, .4, .4)]
to_ = w("s1", "Opa") - .15; cut(to_, 780, 1150, 1.15); FX += [("swoosh", to_, .4, .4), ("chime", w("s1", "zwei"), .4, .5)]
scene("s2", (700, 1300, 1.0), [dict(pop="te", word="Tee", dt=-.15, cam=(520, 1100, 1.2), sfx="pop"), dict(pop="an", word="Anfänger", dt=-.2, hide="te", cam=(700, 1150, 1.2), sfx="boing"),
                               dict(pop="re", word="Rekord", dt=-.2, hide="an", cam=(540, 1000, 1.05), sfx="chime"), dict(pop="au", word="Aura", dt=-.2, cam=(540, 1100, 1.1), sfx="pop")])
t3 = scene("s3", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.15), word="eins", dt=-.1, fx="tick", vol=.5), dict(cam=(540, 1100, 1.2), word="zwei", dt=-.1, fx="tick", vol=.5), dict(cam=(540, 1100, 1.25), word="drei", dt=-.1, fx="tick", vol=.5),
                                    dict(pop="v4", word="vierten", dt=-.15, cam=(540, 1000, 1.05), sfx="boing", shake=1), dict(pop="bd3", word="Zuckerguss", dt=-.3)])
J.append(f'tl.to("#fl3", {{ y: -18, duration: .18, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {F(w("s3", "eins") - .1)});')
settext("z3-t", w("s3", "eins") - .05, "1", "0"); settext("z3-t", w("s3", "zwei") - .05, "2", "1"); settext("z3-t", w("s3", "drei") - .05, "3", "2"); settext("z3-t", w("s3", "vierten") - .05, "4", "3")
J.append(f'tl.set("#z3-r", {{ opacity: 1 }}, {F(w("s3", "vierten") - .05)});')
scene("s4", (540, 1300, 1.0), [dict(pop="n3", word="drei", dt=-.2, cam=(540, 1050, 1.1), sfx="pop"), dict(pop="rz", word="Rizz", dt=-.2, hide="n3", cam=(540, 1000, 1.15), sfx="chime")])
t5 = scene("s5", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.2), word="weiter", dt=-.1, fx="tick", vol=.5), dict(pop="z5", word="zehn", dt=-.2, cam=(700, 900, 1.2), sfx="hit"), dict(pop="sb", word="Schneeball", dt=-.3, cam=(540, 1000, 1.1), sfx="boing", shake=1)])
J.append(f'tl.fromTo("#fl5", {{ x: -60 }}, {{ x: 60, duration: .45, ease: "sine.inOut", repeat: 9, yoyo: true, immediateRender: false }}, {F(t5 + .1)});')
settext("z5-t", w("s5", "zehn") - .05, "10", "0")
t6 = scene("s6", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.2), word="dreht", dt=-.1, fx="whoosh", vol=.5), dict(pop="hu", word="Hund", dt=-.1, n=2, cam=(540, 1000, 1.1), sfx="pop"), dict(pop="im", word="Aura", dt=-.3, hide="hu", cam=(540, 1000, 1.1), sfx="boing")])
J.append(f'tl.to("#fl6", {{ rotation: 1260, transformOrigin: "50% 50%", svgOrigin: "540 1480", duration: 4.5, ease: "power1.in" }}, {F(t6 + .3)});')
scene("s7", (400, 1250, 1.0), [dict(pop="me", word="Lebkuchen", dt=-.2, cam=(400, 1150, 1.1), sfx="pop"), dict(pop="ru", word="Zuckerguss", dt=-.3, hide="me", cam=(500, 1000, 1.15), sfx="chime", shake=1)])
J.append(f'tl.to("#fl7", {{ y: -30, duration: .2, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {F(w("s7", "steht") - .1)});')
scene("s8", (540, 1300, 1.0), [dict(pop="sg", word="Sigma", dt=-.2, cam=(800, 1500, 1.25), sfx="boing"), dict(pop="ob", word="Boden", dt=-.4, hide="sg", cam=(300, 1300, 1.2), sfx="chime", shake=1)])
t9 = scene("s9", (540, 1100, 1.0), [dict(cam=(540, 600, 1.4), word="sieben", dt=-.1, fx="hit", vol=.5), dict(pop="os", word="stolpere", dt=-.2, cam=(540, 1000, 1.05), sfx="klong", shake=1)])
J.append(f'tl.to("#fl9", {{ rotation: 80, svgOrigin: "540 1560", duration: .6, ease: "power2.in" }}, {F(w("s9", "stolpere") + .2)});')
t10 = scene("s10", (540, 1000, 1.0)); cam(t10 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t10 + .2)});')
t11 = scene("s11", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t11 + .3)});')
tdn = w("s11", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s2"]), ("OPA", t["s2"], t["s3"]), ("BART", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("RUNDEN", t["s5"], t["s6"]), ("HUND", t["s6"], t["s7"]), ("OPA2", t["s7"], t["s8"]),
        ("BODEN", t["s8"], t["s9"]), ("ZAEHLER", t["s9"], t["s10"]), ("FRAGE", t["s10"], t["s11"]), ("CTA", t["s11"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, "MAX. 3 LEBKUCHEN 🍪"), (t["s2"], f"OPA: {G_}2 STÜCK{X}"), (t["s3"], "DER 4. LEBKUCHEN 😱"), (t["s4"], "BEN: 3 STÜCK"), (t["s5"], f"ICH: {R}10 STÜCK{X}"), (t["s6"], "DER HUND 🐶"),
        (t["s7"], "OPAS BART 🧔"), (t["s8"], "OPA: SIGMA"), (t["s9"], f"ZÄHLER: {R}7{X}"), (t["s10"], "DEINE ANTWORT 👇"), (t["s11"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"DREI", "VIERTEN", "SIEBEN", "ZWEI", "OPA", "AURA", "REKORD", "ANFÄNGER", "TEE", "EINS", "RIZZ", "HUNDERT", "ZEHN", "SCHNEEBALL", "HUND", "SIGMA", "BART", "ZUCKERGUSS", "BODEN", "LEBKUCHEN", "LEBKUCHEN", "ZÄHLER",
       "TEIL", "KOMMENTARE", "FORTSETZUNG", "ZUVIEL", "STOLPERE"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1720, "LOOP": 1720})
patch_and_caps(sets, CAPTOP)
shot_check([a for _, a, _ in sets], END)
