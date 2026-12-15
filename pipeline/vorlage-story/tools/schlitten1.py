"""STORY „Schlitten-Hang“ TEIL 1 (Schneefrei-Stil-Einstieg, 15.12.2026): Pro Hügel nur 3 Schlittenfahrten, ab der 4. zieht der Hang zurück nach oben. Ich 17 vs. Opa 1.
Brain-Rot: Aura, Rizz, Sigma. Twist trifft den Erzähler: Opa fährt 1x ins Tal, ich sitze oben fest. Frage: Wie oft hat mich der Hang zurückgezogen? (Antwort 14)
Aufruf: /usr/bin/python3 tools/schlitten1.py  (liest voice.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; RED = "#e63946"; GRN = "#2dc653"; BLU = "#4cc9f0"
OPA_ACC = KR_ACC + '<path d="M-30 30 Q0 18 30 30 Q0 50 -30 30 Z" fill="#fff" stroke="#111" stroke-width="4"/>'
def opa_(uid, start="smug", arm=("down", "front"), extra="", exprs=("smug", "happy", "shock", "grin")):
    return person(uid, "glatze", "#ddd", "#8d6e63", exprs=exprs, start=start, arm=arm, head_acc=OPA_ACC, extra=extra)
def schlitten(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-230 0 Q-290 0 -290 -60" stroke="#111" stroke-width="12" fill="none"/><path d="M-250 -14 H240" stroke="#adb5bd" stroke-width="16" stroke-linecap="round"/>'
            '<rect x="-210" y="-100" width="420" height="70" rx="16" fill="#c1121f" stroke="#111" stroke-width="8"/><rect x="-170" y="-34" width="14" height="30" fill="#111"/><rect x="156" y="-34" width="14" height="30" fill="#111"/></g>')
def hang():  # Hügel mit Schräge
    return ('<path d="M-40 1020 L1120 1560 V1960 H-40 Z" fill="#fff" stroke="#111" stroke-width="10"/>'
            '<path d="M120 1180 L1000 1580" stroke="#cfe3f5" stroke-width="40" stroke-linecap="round" opacity=".7"/>')
def bank(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-120" width="380" height="36" rx="10" fill="#8d5524" stroke="#111" stroke-width="6"/>'
            '<rect x="-190" y="-60" width="380" height="36" rx="10" fill="#a47148" stroke="#111" stroke-width="6"/><rect x="-170" y="-24" width="24" height="60" fill="#444"/><rect x="146" y="-24" width="24" height="60" fill="#444"/></g>')
def becher(x, y, s=1.0, col="#e63946"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-100" width="100" height="100" rx="14" fill="{col}" stroke="#111" stroke-width="7"/><path d="M50 -80 Q100 -80 100 -50 Q100 -22 50 -22" fill="none" stroke="#111" stroke-width="10"/>'
            '<path d="M-20 -120 q-14 -26 0 -50 M20 -120 q-14 -26 0 -50" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".85"/></g>')
def pfeil(x, y, s=1.0, uid=None):
    i = f' id="{uid}"' if uid else ""
    return f'<g{i} transform="translate({x} {y}) scale({s})"><path d="M0 -90 L70 0 H30 V80 H-30 V0 H-70 Z" fill="#ff006e" stroke="#111" stroke-width="7" stroke-linejoin="round"/></g>'

S = {}
# --- SPLIT (Bild 0 = Schlussbild): ICH 17 vs OPA 1
def split(sfx):
    L = (snowbg() + fig(ich_(f"i{sfx}", "panic", arm=("up", "up")), 330, 1560, 1.05) + zahl(f"zi{sfx}", 330, ZY(1560, 1.05) - 50, 17, .8, "FAHRTEN") +
         sign(f"zr{sfx}", 270, 1700, 440, 110, ["ICH"], col="#fff", size=70))
    R = (snowbg().replace("#8ecae6", "#d8f3dc") + bank(800, 1560, 1.0) + fig(opa_(f"o{sfx}", "smug", arm=("front", "front")), 780, 1500, 1.05) +
         zahl(f"zo{sfx}", 780, ZY(1500, 1.05) - 50, 1, .8, "FAHRT") + sign(f"zs{sfx}", 810, 1700, 440, 110, ["OPA"], col=GRN, size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 560, 960, 270, ["PRO HÜGEL MAX.", "3 FAHRTEN 🛷"], col=GOLD, size=88, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s2 Opa auf der Bank
S["OPA"] = (snowbg() + bank(700, 1650, 1.2) + fig(opa_("o2", "smug", arm=("front", "front")), 700, 1600, 1.45) + becher(300, 1700, 1.0) +
            fig(ich_("i2", "hope", arm=("up", "up")), 230, 1900, 1.0) +
            sign("te", 540, 520, 700, 150, ["TEE ☕"], col="#fff", size=80, vis=False, rot=-3) + sign("an", 540, 520, 900, 150, ["„ANFÄNGER!“"], col=GRN, size=80, vis=False, rot=3) +
            sign("re", 540, 800, 900, 150, ["REKORD 🏆"], col=GOLD, size=84, vis=False, rot=-3) + sign("au", 540, 1050, 760, 150, ["AURA ✨"], col="#fff", size=84, vis=False, rot=3))
# --- s3 rutschen, 4. Fahrt zieht hoch
S["HANG"] = (snowbg() + hang() + '<g id="fl3">' + schlitten(500, 1500, 1.0, 12) + fig(ich_("i3", "grin", arm=("up", "front")), 500, 1440, 1.0) + '</g>' +
             rotzahl("z3", 820, 520, 0, .9, "FAHRT") + sign("v4", 540, 860, 900, 150, ["4. FAHRT: HOCH! 😱"], col=RED, fg="#fff", size=70, vis=False, rot=-3))
# --- s4 Ben mit Kakao
S["BEN"] = (snowbg() + fig(person("b4", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh"), start="smug", arm=("front", "hip")), 540, 1860, 1.5) +
            becher(240, 1700, 1.2, "#7f4f24") + sign("n3", 540, 520, 900, 150, ["NUR 3 FAHRTEN"], col="#fff", size=76, vis=False, rot=-3) +
            sign("rz", 540, 790, 900, 150, ["RIZZ: 100 % 😎"], col=GOLD, size=80, vis=False, rot=3))
# --- s5 Runden
S["RUNDEN"] = (snowbg() + hang() + '<g id="fl5">' + schlitten(540, 1500, 1.0, 10) + fig(ich_("i5", "panic", arm=("up", "up")), 540, 1440, 1.0) + '</g>' +
               pfeil(120, 1250, .8, "pf5") + rotzahl("z5", 820, 520, 0, .9, "RUNDEN") + sign("sb", 540, 800, 960, 150, ["MAGEN = SCHNEEBALL ⚪"], col="#fff", size=60, vis=False, rot=-3))
# --- s6 Hund dreht sich
S["HUND"] = (snowbg() + hang() + '<g id="fl6"><g transform="translate(540 1380)">' + schlitten(0, 140, 1.0, 0) + '<g transform="translate(0 100) scale(.6)">' + DOGSVG.replace('translate(560 1850)', 'translate(0 0)') + '</g></g></g>' +
             sign("hu", 540, 540, 900, 150, ["HUND: AURA 100 %"], col=GOLD, size=64, vis=False, rot=-3) + sign("im", 540, 800, 900, 150, ["ICH: AURA 3 %"], col="#fff", size=68, vis=False, rot=3))
# --- s7 Opa fährt ins Tal
S["OPAFAHRT"] = (snowbg() + hang() + '<g id="fl7">' + schlitten(300, 1250, .9, 14) + fig(opa_("o7", "happy", arm=("front", "up")), 300, 1200, .9) + '</g>' +
                 sign("me", 540, 540, 900, 150, ["MEINE 1 FAHRT 🛷"], col=GRN, size=68, vis=False, rot=-3) + sign("ru", 540, 800, 900, 150, ["HANG: RUHE 😌"], col="#fff", size=74, vis=False, rot=3))
# --- s8 Opa unten, ich oben
S["UNTEN"] = (snowbg() + hang() + fig(opa_("o8", "grin", arm=("up", "front")), 800, 1880, 1.2) + becher(520, 1850, 1.0) + fig(ich_("i8", "sad", arm=("up", "up")), 300, 1000, .8) +
              sign("sg", 540, 540, 700, 150, ["SIGMA 😎"], col=GRN, size=90, vis=False, rot=-3) + sign("ob", 540, 800, 900, 150, ["OBEN FEST 🥶"], col="#fff", size=80, vis=False, rot=3))
# --- s9 Zähler 17, Hang zieht ohne Schlitten
S["ZAEHLER"] = (snowbg() + hang() + '<g id="fl9">' + fig(ich_("i9", "panic", arm=("up", "up")), 540, 1650, 1.4) + '</g>' + rotzahl("z9", 540, 520, 17, 1.1, "FAHRTEN", red=True) +
                pfeil(150, 1300, .9, "pf9") + pfeil(930, 1300, .9, "pf9b") + sign("os", 540, 880, 900, 150, ["OHNE SCHLITTEN! 😵"], col=RED, fg="#fff", size=66, vis=False, rot=-3))
S["FRAGE"] = (snowbg() + hang() + fig(ich_("i10", "panic", arm=("up", "up")), 300, 1880, 1.0) + fig(opa_("o10", "grin", arm=("front", "front")), 830, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE OFT HAT MICH", "DER HANG ZURÜCKGEZOGEN?"], col="#fff", size=62))
S["CTA"] = (snowbg() + fig(ich_("i11", "grin", arm=("up", "front")), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "drei") - .1, .4, .5))
tv1 = w("s1", "vierten") - .2; cut(tv1, 540, 960, 1.05); FX.append(("blips", tv1, .3, 1.0))
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2 - .05)});')
ti = w("s1", "Ich") - .1; cut(ti, 270, 1100, 1.15); FX += [("whoosh", ti, .3, .4), ("hit", w("s1", "siebzehn") + .1, .4, .4)]
to_ = w("s1", "Opa") - .15; cut(to_, 780, 1150, 1.15); FX += [("swoosh", to_, .4, .4), ("chime", w("s1", "eine"), .4, .5)]
scene("s2", (700, 1300, 1.0), [dict(pop="te", word="Tee", dt=-.15, cam=(520, 1100, 1.2), sfx="pop"), dict(pop="an", word="Anfänger", dt=-.2, hide="te", cam=(700, 1150, 1.2), sfx="boing"),
                               dict(pop="re", word="Rekord", dt=-.2, hide="an", cam=(540, 1000, 1.05), sfx="chime"), dict(pop="au", word="Aura", dt=-.2, cam=(540, 1100, 1.1), sfx="pop")])
t3 = scene("s3", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.15), word="eins", dt=-.1, fx="tick", vol=.5), dict(cam=(540, 1100, 1.2), word="zwei", dt=-.1, fx="tick", vol=.5), dict(cam=(540, 1100, 1.25), word="drei", dt=-.1, fx="tick", vol=.5),
                                    dict(pop="v4", word="vierten", dt=-.15, cam=(540, 1000, 1.05), sfx="boing", shake=1)])
J.append(f'tl.to("#fl3", {{ x: 180, y: -430, duration: .9, ease: "power1.in" }}, {F(w("s3", "rutsche") + .0)}); tl.to("#fl3", {{ x: -220, y: 140, duration: .8, ease: "power1.out" }}, {F(w("s3", "rutsche") + .9)});')
J.append(f'tl.to("#fl3", {{ x: 0, y: -760, duration: 1.1, ease: "power2.in" }}, {F(w("s3", "fliegt") - .1)});')
settext("z3-t", w("s3", "eins") - .05, "1", "0"); settext("z3-t", w("s3", "zwei") - .05, "2", "1"); settext("z3-t", w("s3", "drei") - .05, "3", "2"); settext("z3-t", w("s3", "vierten") - .05, "4", "3")
J.append(f'tl.set("#z3-r", {{ opacity: 1 }}, {F(w("s3", "vierten") - .05)});')
scene("s4", (540, 1300, 1.0), [dict(pop="n3", word="drei", dt=-.2, cam=(540, 1050, 1.1), sfx="pop"), dict(pop="rz", word="Rizz", dt=-.2, hide="n3", cam=(540, 1000, 1.15), sfx="chime")])
t5 = scene("s5", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.2), word="zieht", dt=-.1, fx="tick", vol=.5), dict(pop="z5", word="zehn", dt=-.2, cam=(700, 900, 1.2), sfx="hit"), dict(pop="sb", word="Schneeball", dt=-.3, cam=(540, 1000, 1.1), sfx="boing", shake=1)])
J.append(f'tl.fromTo("#fl5", {{ x: -300, y: 300 }}, {{ x: 300, y: -200, duration: .9, ease: "power1.inOut", repeat: 5, yoyo: true, immediateRender: false }}, {F(t5 + .1)});')
J.append(f'tl.to("#pf5", {{ y: -40, duration: .25, yoyo: true, repeat: 15, ease: "sine.inOut" }}, {F(t5)});')
settext("z5-t", w("s5", "zehn") - .05, "10", "0")
t6 = scene("s6", (540, 1300, 1.0), [dict(cam=(540, 1100, 1.2), word="dreht", dt=-.1, fx="whoosh", vol=.5), dict(pop="hu", word="Hund", dt=-.1, n=2, cam=(540, 1000, 1.1), sfx="pop"), dict(pop="im", word="Aura", dt=-.3, hide="hu", cam=(540, 1000, 1.1), sfx="boing")])
J.append(f'tl.to("#fl6", {{ rotation: 1260, transformOrigin: "50% 50%", svgOrigin: "540 1480", duration: 4.5, ease: "power1.in" }}, {F(t6 + .3)});')
scene("s7", (300, 1250, 1.0), [dict(pop="me", word="Fahrt", dt=-.2, cam=(400, 1150, 1.1), sfx="pop"), dict(pop="ru", word="Ruhe", dt=-.3, hide="me", cam=(700, 1500, 1.15), sfx="chime")])
t7 = t["s7"]; J.append(f'tl.to("#fl7", {{ x: 560, y: 480, duration: 2.6, ease: "power1.in" }}, {F(w("s7", "rutscht") - .1)});')
scene("s8", (540, 1300, 1.0), [dict(pop="sg", word="Sigma", dt=-.2, cam=(800, 1500, 1.25), sfx="boing"), dict(pop="ob", word="oben", dt=-.2, hide="sg", cam=(300, 1000, 1.2), sfx="chime", shake=1)])
t9 = scene("s9", (540, 1100, 1.0), [dict(cam=(540, 600, 1.4), word="siebzehn", dt=-.1, fx="hit", vol=.5), dict(pop="os", word="ohne", dt=-.2, cam=(540, 1000, 1.05), sfx="klong", shake=1)])
J.append(f'tl.to("#fl9", {{ y: -300, duration: 1.2, ease: "power2.in" }}, {F(w("s9", "ohne") - .1)});')
J.append(f'tl.to("#pf9", {{ y: -40, duration: .25, yoyo: true, repeat: 11, ease: "sine.inOut" }}, {F(t9)}); tl.to("#pf9b", {{ y: -40, duration: .25, yoyo: true, repeat: 11, ease: "sine.inOut" }}, {F(t9)});')
t10 = scene("s10", (540, 1000, 1.0)); cam(t10 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t10 + .2)});')
t11 = scene("s11", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t11 + .3)});')
tdn = w("s11", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s2"]), ("OPA", t["s2"], t["s3"]), ("HANG", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("RUNDEN", t["s5"], t["s6"]), ("HUND", t["s6"], t["s7"]), ("OPAFAHRT", t["s7"], t["s8"]),
        ("UNTEN", t["s8"], t["s9"]), ("ZAEHLER", t["s9"], t["s10"]), ("FRAGE", t["s10"], t["s11"]), ("CTA", t["s11"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, "MAX. 3 FAHRTEN 🛷"), (t["s2"], f"OPA: {G_}1 FAHRT{X}"), (t["s3"], "DIE 4. FAHRT 😱"), (t["s4"], "BEN: 3 FAHRTEN"), (t["s5"], f"ICH: {R}10 RUNDEN{X}"), (t["s6"], "DER HUND 🐶"),
        (t["s7"], "OPAS FAHRT 🛷"), (t["s8"], "OPA UNTEN, ICH OBEN"), (t["s9"], f"ZÄHLER: {R}17{X}"), (t["s10"], "DEINE ANTWORT 👇"), (t["s11"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"DREI", "VIERTEN", "SIEBZEHN", "EINE", "OPA", "AURA", "REKORD", "ANFÄNGER", "TEE", "EINS", "ZWEI", "RIZZ", "HUNDERT", "ZEHN", "SCHNEEBALL", "HUND", "SIGMA", "FAHRT", "TAL", "RUHE", "OBEN", "FEST", "SCHLITTEN",
       "ZÄHLER", "SIEBZEHN", "ZURÜCKGEZOGEN", "HANG", "TEIL", "KOMMENTARE", "FORTSETZUNG", "SCHLITTENFAHRTEN", "HÜGEL"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1720, "LOOP": 1720})
patch_and_caps(sets, CAPTOP)
shot_check([a for _, a, _ in sets], END)
