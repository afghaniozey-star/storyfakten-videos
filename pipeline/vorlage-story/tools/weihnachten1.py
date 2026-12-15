"""STORY „In dieser Stadt …“ – „Weihnachts-Countdown-Stadt“, TEIL 1 (Trend 'Time for the Holiday', 14.12.2026): höchstens 10 Fragen „Wann ist endlich Weihnachten?“ am Tag, ab der 11. rückt Heiligabend einen Tag nach hinten.
Ich 47 vs. Oma 0. Schwäche früh: Ich kann nicht aufhören zu fragen. Twist (vor s20): Stadt-Kalender zeigt wegen mir den 3. Februar. Offenes Ende: Omas Kalender hing schon im Oktober auf dem 3. Februar. Frage: Wie oft hast du heute gefragt?
Aufruf: /usr/bin/python3 tools/weihnachten1.py  (liest voice.json = voice-weihnachten1.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; RED = "#e63946"; GREEN = "#2d6a4f"
def baum(x, y, s=1.0, uid=None):
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i} transform="translate({x} {y}) scale({s})"><rect x="-30" y="-60" width="60" height="70" fill="#7f5539" stroke="#111" stroke-width="6"/>'
            '<path d="M0 -520 L-150 -270 H-80 L-190 -110 H-90 L-220 -50 H220 L90 -110 H190 L80 -270 H150 Z" fill="#2d6a4f" stroke="#111" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-60 -200 L0 -170 L70 -210 M-100 -90 L0 -60 L110 -100" stroke="#ffd166" stroke-width="8" fill="none"/>'
            '<circle cx="-60" cy="-150" r="14" fill="#e63946" stroke="#111" stroke-width="4"/><circle cx="70" cy="-120" r="14" fill="#4cc9f0" stroke="#111" stroke-width="4"/><circle cx="10" cy="-260" r="14" fill="#ffd166" stroke="#111" stroke-width="4"/>'
            '<path d="M0 -520 L18 -480 L-18 -480 Z" fill="#ffd166" stroke="#111" stroke-width="4"/></g>')
def kal(uid, x, y, s=1.0, monat="DEZEMBER", tag="24", sub="HEILIGABEND", col=RED):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><g id="{uid}-in"><rect x="-212" y="-292" width="440" height="520" rx="30" fill="#000" opacity=".28"/>'
            f'<rect x="-220" y="-300" width="440" height="520" rx="30" fill="#fff" stroke="#111" stroke-width="10"/><rect x="-220" y="-300" width="440" height="130" rx="30" fill="{col}" stroke="#111" stroke-width="10"/>'
            f'<text id="{uid}-m" x="0" y="-205" text-anchor="middle" style="font:900 64px {FONT};fill:#fff">{monat}</text>'
            f'<text id="{uid}-t" x="0" y="0" text-anchor="middle" style="font:900 190px {FONT};fill:#111">{tag}</text>'
            f'<text id="{uid}-s" x="0" y="100" text-anchor="middle" style="font:900 52px {FONT};fill:{col}">{sub}</text>'
            '<circle cx="-120" cy="-300" r="14" fill="#adb5bd" stroke="#111" stroke-width="5"/><circle cx="120" cy="-300" r="14" fill="#adb5bd" stroke="#111" stroke-width="5"/></g></g>')
def plaetzchen(x, y, s=1.0):
    st = "".join(f'<path d="M{dx} {dy} l14 -34 l14 34 l-34 -22 h40 Z" fill="#e9a23b" stroke="#111" stroke-width="4"/>' for dx, dy in ((-90, 0), (-20, 10), (60, -4), (-50, 60), (30, 62)))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="40" rx="170" ry="40" fill="#e0e0e0" stroke="#111" stroke-width="6"/>{st}</g>'
def mikro(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-10" width="28" height="120" rx="12" fill="#495057" stroke="#111" stroke-width="5"/><circle cx="0" cy="-30" r="38" fill="#adb5bd" stroke="#111" stroke-width="6"/></g>'
def xmas_street():
    return snowbg().replace('<rect x="800" y="230" width="160" height="160" rx="30" fill="#ffd166" stroke="#111" stroke-width="5"/>', "") + "".join(f'<circle cx="{40 + k * 90}" cy="{600 + (k % 2) * 14}" r="9" fill="{c}" stroke="#111" stroke-width="2"/>' for k, c in enumerate([RED, GOLD, "#4cc9f0"] * 5))
def oma2(uid, start="happy", arm=("down", "front")):
    return oma_(uid, start, arm=arm)

S = {}
# --- SPLIT (Bild 0 = Schlussbild): links ICH 47 Fragen, rechts OMA 0
def split(sfx):
    L = (xmas_street() + baum(150, 1500, .7) + fig(ich_(f"i{sfx}", "panic", arm=("up", "up")), 330, 1540, 1.0) +
         zahl(f"zi{sfx}", 330, ZY(1540, 1.0) - 50, 47, .8, "FRAGEN") + sign(f"zr{sfx}", 270, 1640, 440, 110, ["ICH"], col="#fff", size=70))
    R = (xmas_street().replace("#8ecae6", "#ffe5b4") + baum(950, 1500, .7) + fig(oma_(f"o{sfx}", "happy", arm=("down", "front")), 780, 1540, 1.0) +
         zahl(f"zo{sfx}", 780, ZY(1540, 1.0) - 50, 0, .8, "FRAGEN") + sign(f"zs{sfx}", 810, 1640, 440, 110, ["OMA"], col=GOLD, size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 580, 900, 270, ["MAX. 10 FRAGEN", "AM TAG 🎄"], col=GOLD, size=88, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s3 Geheimnis: ich frage sogar im Schlaf
S["GEHEIM"] = (room_bg("#ffe8d6", "#c8a27c", win=False) + baum(880, 1850, 1.1) + fig(ich_("i3", "grin", arm=("down", "down")), 400, 1850, 1.4) +
               sign("ga", 540, 640, 960, 150, ["ICH KANN NICHT AUFHÖREN"], col="#fff", size=56, vis=False, rot=-3) +
               sign("gs", 540, 860, 960, 150, ["SOGAR IM SCHLAF 😴"], col=GOLD, size=70, vis=False, rot=3))
# --- s4 Heute: Zähler 10 -> 11 -> 47, dann Stadt-Kalender piept: 3. FEBRUAR
S["HEUTE"] = (room_bg("#ffe8d6", "#c8a27c", win=False) + fig(ich_("i4", "determined", arm=("down", "down"), exprs=EXI), 330, 1850, 1.3) +
              rotzahl("z4", 330, 470, 10, .9, "FRAGEN") +
              f'<g id="k4" opacity="0">{kal("k4i", 760, 1000, 1.05, "FEBRUAR", "3", "HEILIGABEND")}</g>' +
              sign("wm", 540, 560, 900, 150, ["WEGEN MIR 😬"], col=RED, fg="#fff", size=84, vis=False, rot=-3))
# --- s5 Stadt starrt, Ben heult
S["BEN"] = (xmas_street() + fig(person("b5", "ben", "#a2d2ff", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "sad"), start="shock", arm=("hip", "hip")), 540, 1820, 1.5) +
            "".join(fig(tiny(f"st5{k}", k + 1, "shock"), x, fy, s) for k, (x, fy, s) in enumerate(((110, 1700, .55), (980, 1700, .55)))) +
            sign("be", 540, 520, 900, 150, ["ALLE STARREN 👀"], col="#fff", size=80, vis=False, rot=-3) +
            sign("bg", 540, 820, 960, 150, ["GESCHENKE GEGESSEN 🍫"], col=GOLD, size=62, vis=False, rot=3))
# --- s6 Bürgermeister mit Baum
S["BGM"] = (xmas_street() + baum(780, 1700, 1.5) + fig(bgm_("m6", "smug", arm=("up", "front")), 330, 1750, 1.25) +
            sign("bt", 540, 760, 900, 150, ["BAUM SEIT NOVEMBER 🎄"], col="#fff", size=54, vis=False, rot=-3) +
            sign("bw", 540, 980, 900, 150, ["BIS FEBRUAR GIESSEN 💧"], col=GOLD, size=54, vis=False, rot=3))
# --- s7 Strafe: singen
S["SINGEN"] = (xmas_street() + mikro(540, 1550, 1.3) + fig(ich_("i7", "panic", arm=("up", "front")), 440, 1880, 1.35) +
               "".join(fig(tiny(f"sg{k}", k + 2, "laugh"), x, fy, s) for k, (x, fy, s) in enumerate(((90, 1760, .5), (230, 1700, .42), (880, 1760, .5), (990, 1700, .42)))) +
               sign("sa", 540, 540, 960, 150, ["STRAFE 🎤"], col=RED, fg="#fff", size=92, vis=False, rot=-3) +
               sign("sb", 540, 800, 960, 150, ["JEDEN TAG SINGEN 🎶"], col=GOLD, size=66, vis=False, rot=3))
# --- s8 Oma backt
S["OMA"] = (room_bg("#fff0db", "#c8a27c", win=False) + baum(160, 1850, .9) + fig(oma_("o8", "happy", arm=("down", "front")), 640, 1850, 1.45) + plaetzchen(640, 1700, 1.2) +
            zahl("z8", 640, ZY(1850, 1.45) + 30, 0, .85, "FRAGEN", vis=False) +
            sign("zs8", 540, 520, 960, 150, ["ZIMTSTERNE ⭐"], col="#fff", size=78, vis=False, rot=-3) +
            sign("fe", 540, 780, 900, 150, ["FÜR FEBRUAR 📅"], col=GOLD, size=78, vis=False, rot=3))
# --- s9 Offenes Ende: Omas Kalender seit Oktober auf 3. Februar
S["OFFEN"] = (room_bg("#fff0db", "#c8a27c", win=False) + kal("k9", 540, 1000, 1.7, "FEBRUAR", "3", "OKTOBER?!", GREEN) + fig(oma_("o9", "grin", arm=("down", "front")), 880, 1880, 1.0) +
              fig(ich_("i9", "squint", arm=("down", "front")), 200, 1880, 1.0) + sign("ok", 540, 440, 960, 150, ["SCHON IM OKTOBER 🤨"], col=RED, fg="#fff", size=64, vis=False, rot=-2))
S["FRAGE"] = (xmas_street() + fig(oma_("o10", "happy", arm=("down", "front")), 830, 1880, 1.0) + fig(ich_("i10", "happy", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE OFT HAST DU", "HEUTE GEFRAGT?"], col="#fff", size=76))
S["CTA"] = (xmas_street() + baum(150, 1850, 1.0) + fig(ich_("i11", "grin", arm=("up", "front")), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "zehnmal") - .1, .4, .5))
tds = w("s1", "Weihnachten") - .6; cut(tds, 540, 960, 1.04); FX.append(("blips", tds, .3, 1.0))
tbh = w("s1", "elften") - .2; cut(tbh, 400, 960, 1.04); FX.append(("chime", tbh, .4, .5))
twa = w("s1", "Heiligabend") - .15; cut(twa, 540, 960, 1.0)
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2)});'); cut(t2, 270, 1100, 1.15); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "siebenundvierzig") + .1, .4, .4)]
tm2 = w("s2", "Oma") - .15; cut(tm2, 780, 1150, 1.15); FX += [("swoosh", tm2, .4, .4), ("chime", w("s2", "null"), .4, .5)]
scene("s3", (400, 1300, 1.05), [dict(pop="ga", word="aufhören", dt=-.3, cam=(540, 900, 1.15), sfx="boing"), dict(pop="gs", word="Schlaf", dt=-.25, hide="ga", cam=(540, 1000, 1.1), sfx="chime")])
t4 = scene("s4", (330, 1300, 1.0), [dict(cam=(330, 900, 1.2), word="zehn", dt=-.1, fx="tick", vol=.5), dict(cam=(330, 1000, 1.3), word="Elf", dt=-.1, fx="tick", vol=.5),
                                    dict(cam=(330, 1100, 1.15), word="Siebenundvierzig", dt=-.1, fx="hit", vol=.5),
                                    dict(pop="k4", word="piept", dt=-.1, cam=(700, 1000, 1.25), sfx="klong", shake=1), dict(pop="wm", word="mir", dt=-.15, cam=(540, 900, 1.05), sfx="boing", shake=1)])
J.append(f'tl.set("#z4-r", {{ opacity: 1 }}, {F(w("s4", "Elf") - .1)});')
settext("z4-t", w("s4", "Elf") - .05, "11", "10"); settext("z4-t", w("s4", "Siebenundvierzig") - .05, "47", "11")
wobble("#k4", w("s4", "piept"), 8, 5, .12, origin="50% 50%")
expr("i4", "determined", "panic", w("s4", "piept"))
scene("s5", (540, 1250, 1.05), [dict(pop="be", word="starrt", dt=-.2, cam=(540, 1100, 1.1), sfx="boing"), dict(pop="bg", word="Geschenke", dt=-.3, hide="be", cam=(540, 1100, 1.25), sfx="pop")])
J.append(f'tl.to("#b5", {{ y: -18, duration: .2, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(t["s5"])});')
scene("s6", (540, 1250, 1.0), [dict(pop="bt", word="Weihnachtsbaum", dt=-.3, cam=(600, 1250, 1.1), sfx="boing"), dict(pop="bw", word="gießen", dt=-.4, hide="bt", cam=(540, 1250, 1.05), sfx="chime")])
scene("s7", (440, 1300, 1.05), [dict(pop="sa", word="Strafe", dt=-.1, cam=(540, 1000, 1.05), sfx="boing", shake=1), dict(pop="sb", word="singen", dt=-.3, hide="sa", cam=(480, 1400, 1.2), sfx="chime"), dict(cam=(540, 1300, 1.3), word="Mikrofon", dt=-.2, fx="blips", vol=.5)])
scene("s8", (640, 1300, 1.0), [dict(pop="z8", word="Null", dt=-.1, cam=(640, 1100, 1.25), sfx="hit"), dict(pop="zs8", word="Zimtsterne", dt=-.3, cam=(540, 1000, 1.05), sfx="pop"), dict(pop="fe", word="Februar", dt=-.3, hide="zs8", cam=(640, 1400, 1.2), sfx="chime")])
scene("s9", (540, 1100, 1.05), [dict(cam=(540, 1000, 1.3), word="Kalender", dt=-.2, fx="tick", vol=.5), dict(pop="ok", word="Oktober", dt=-.3, cam=(540, 900, 1.05), sfx="klong", shake=1),
                                dict(cam=(880, 1500, 1.4), word="dritten", dt=-.1, fx="glitch", vol=.4)])
t10 = scene("s10", (540, 1000, 1.0)); cam(t10 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t10 + .2)});')
t11 = scene("s11", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t11 + .3)});')
tdn = w("s11", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s3"]), ("GEHEIM", t["s3"], t["s4"]), ("HEUTE", t["s4"], t["s5"]), ("BEN", t["s5"], t["s6"]), ("BGM", t["s6"], t["s7"]), ("SINGEN", t["s7"], t["s8"]),
        ("OMA", t["s8"], t["s9"]), ("OFFEN", t["s9"], t["s10"]), ("FRAGE", t["s10"], t["s11"]), ("CTA", t["s11"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#ffd166'>"; X = "</span>"
OBEN = [(0, "WEIHNACHTS-STADT 🎄"), (t["s2"], f"ICH: {R}47{X} | OMA: {G_}0{X}"), (t["s3"], "MEIN GEHEIMNIS 🤫"), (t["s4"], "HEUTE ⏱️"),
        (t["s5"], "DER TWIST 😱"), (t["s6"], f"BÜRGERMEISTER 🎄"), (t["s7"], "MEINE STRAFE 🎤"), (t["s8"], f"OMA: {G_}0{X} FRAGEN"), (t["s9"], "MOMENT MAL… 🤨"),
        (t["s10"], "DEINE ZAHL 👇"), (t["s11"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"SKIBIDI", "AURA", "RIZZ", "SIGMA", "ZEHNMAL", "10", "ELFTEN", "WEIHNACHTEN", "HEILIGABEND", "47", "SIEBENUNDVIERZIG", "NULL", "0", "OMA", "AUFHÖREN", "SCHLAF", "ZEHN", "ELF", "11", "PIEPT", "FEBRUAR", "MIR", "KALENDER",
       "GESCHENKE", "WEIHNACHTSBAUM", "LAMETTA", "GIESSEN", "GIEßEN", "STRAFE", "SINGEN", "MIKROFON", "ZIMTSTERNE", "OKTOBER", "DRITTEN", "GEFRAGT", "TEIL", "KOMMENTARE", "FORTSETZUNG", "GEHEIMNIS"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1720, "LOOP": 1720})
patch_and_caps(sets, CAPTOP)
shot_check([a for _, a, _ in sets], END)
