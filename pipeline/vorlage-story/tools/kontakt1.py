"""STORY „In dieser Stadt …“ – „Kontaktnamen-Stadt“, TEIL 1: Jeder Kontakt darf höchstens 2 Spitznamen haben, ab dem 3. liest der Stadtlautsprecher ihn laut vor.
Ich 5 Namen für Papa („Nicht annehmen“ …) vs. Mama 1. Twist: Mama speichert MICH als „WLAN-Kind“ (3. Name, der Lautsprecher liest es vor). Offenes Ende: Wie heißt Mama bei dir im Handy?
Aufruf: /usr/bin/python3 tools/kontakt1.py  (liest voice.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)
Lehren Schwestervideo Stalk: Untertitel tief (ab y=1660, nie auf Gesichtern), Hook-Schild über den Split-Zahlen, Schlussbild ohne Untertitel auf Gesichtern."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; PINK = "#ff006e"; RED = "#e63946"
def papa_(uid, start="neutral", arm=("down", "down")):
    return person(uid, "mann", "#555", "#2a9d8f", skin="#e0ac84", exprs=("neutral", "happy", "shock", "smug"), start=start, arm=arm)
def mama_(uid, start="neutral", arm=("down", "down"), extra=""):
    return person(uid, "lena", "#a0522d", "#e76f51", skin="#f2c9a5", exprs=("neutral", "happy", "smug", "grin", "shock"), start=start, arm=arm, extra=extra)
def lsp(x, y, s=1.0, uid=None, vis=True):
    """Stadtlautsprecher: Mast + Trichter + Schallwellen"""
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i} opacity="{1 if vis else 0}" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="8" rx="70" ry="14" fill="#000" opacity=".25"/>'
            '<rect x="-16" y="-470" width="32" height="470" fill="#6c757d" stroke="#111" stroke-width="6"/>'
            '<path d="M-30 -520 L100 -610 L100 -330 L-30 -420 Z" fill="#adb5bd" stroke="#111" stroke-width="7" stroke-linejoin="round"/><rect x="-60" y="-530" width="50" height="120" rx="10" fill="#495057" stroke="#111" stroke-width="6"/>'
            f'<path d="M135 -560 Q200 -470 135 -380" stroke="{GOLD}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M175 -620 Q280 -470 175 -320" stroke="{GOLD}" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
def handy(x, y, s=1.0, rot=0, inner="", col="#8ecae6"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-190" y="-340" width="380" height="680" rx="44" fill="#222" stroke="#111" stroke-width="8"/>'
            f'<rect x="-166" y="-300" width="332" height="600" rx="20" fill="{col}"/>{inner}</g>')
def crowd(prefix, n=5, ex="happy", y=1500, s=.55, arm=("up", "up")):
    return "".join(fig(tiny(f"{prefix}{k}", k + 1, ex, arm), 100 + k * 220, y - (k % 2) * 50, s) for k in range(n))

S = {}
# --- SPLIT (Bild 0 = Schlussbild): links ICH 5 Namen für Papa, rechts MAMA 1 Name
def split(sfx):
    L = (street_bg() + fig(ich_(f"i{sfx}", "determined", arm=("down", "front"), extra=PHONE_R), 270, 1540, 1.1) + zahl(f"zi{sfx}", 270, ZY(1540, 1.1) - 20, 5, .85, "NAMEN") +
         sign(f"zr{sfx}", 270, 1610, 440, 110, ["ICH"], col="#fff", size=70))
    R = (street_bg().replace("#8ecae6", "#ffe5b4") + fig(mama_(f"o{sfx}", "neutral", arm=("down", "front")), 810, 1540, 1.1) + zahl(f"zo{sfx}", 810, ZY(1540, 1.1) - 20, 1, .85, "NAMEN") +
         sign(f"zs{sfx}", 810, 1610, 440, 110, ["MAMA"], col="#ffd166", size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 440, 980, 270, ["AB 3 =", "LAUTSPRECHER 📢"], col=GOLD, size=88, rot=-2) +
            sign(f"wo{sfx}", 540, 1500, 700, 80, ["NAMEN FÜR PAPA"], col="#fff", size=44))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s3 Papas Kontakt mit 5 Namen
NAMEN = ["NICHT ANNEHMEN", "CHEF", "TANKSTELLE", "BITTE GELD", "KEIN NETZ"]
S["PAPA"] = (room_bg("#ffe8d6", "#c8a27c") + handy(560, 1000, 1.5, 0, inner=txt(0, -255, "PAPA", 52, "#111")) +
             "".join(sign(f"n{k + 1}", 560, 620 + k * 150, 460, 120, [nm], col=(RED if k == 0 else "#fff"), fg=("#fff" if k == 0 else "#111"), size=(46 if k == 0 else 54), vis=False, rot=(-3 if k % 2 else 3)) for k, nm in enumerate(NAMEN)) +
             fig(ich_("i3", "panic", arm=("up", "front")), 130, 1880, .95) + lsp(960, 1560, .6, "lp3", vis=False))
# --- s4 Ben 3 Namen für den Bruder
S["BEN"] = (street_bg() + lsp(930, 1250, .9, "lp4") + fig(ben("b4", "grin", ("up", "up")), 400, 1800, 1.5) + zahl("zb", 400, ZY(1800, 1.5) - 20, 3, .9, "NAMEN") +
            sign("pd", 540, 600, 960, 150, ["POMMES-DIEB 🍟"], col=GOLD, size=84, vis=False, rot=-3))
# --- s5 Bürgermeister 6 Namen
S["BGM"] = (street_bg() + fig(mama_("fr5", "happy", arm=("down", "front")), 230, 1850, 1.1) + fig(bgm_("m5", "smug", arm=("up", "front")), 700, 1850, 1.4) + zahl("z5", 700, ZY(1850, 1.4) - 20, 6, .9, "NAMEN") +
            sign("sn", 540, 560, 1000, 150, ["SCHNUFFEL · MAUSI · HASE"], col="#fff", size=56, vis=False, rot=-2) + sign("kl", 540, 860, 800, 150, ["👏 KLATSCH 👏"], col=GOLD, size=76, vis=False, rot=3))
# --- s6 Oma 1 Name für alle
S["OMA"] = (room_bg("#fff3e0", "#bc8a5f") + fig(oma_("o6", "happy", arm=("down", "front")), 540, 1800, 1.5) + zahl("z6", 540, ZY(1800, 1.5) - 20, 1, .9, "NAMEN") +
            sign("dd", 540, 560, 900, 160, ["DU DA! 👉"], col="#fff", size=90, vis=False, rot=-3) + sign("sti", 540, 560, 900, 160, ["🔇 STILL"], col=GOLD, size=90, vis=False, rot=3))
# --- s7 Mama lächelt und tippt
S["MAMA"] = (room_bg("#e0f7fa", "#c8a27c") + fig(mama_("m7", "smug", arm=("down", "front"), extra=PHONE_R), 540, 1850, 1.5) +
             sign("fz", 540, 560, 960, 150, ["ZU FREUNDLICH 😊"], col="#fff", size=76, vis=False, rot=-3) + sign("tp", 540, 560, 960, 150, ["SIE TIPPT… ⌨️"], col=GOLD, size=80, vis=False, rot=3))
# --- s8 Twist: Lautsprecher liest WLAN-Kind
S["TWIST"] = (street_bg() + lsp(540, 1500, 1.5, "lp8") + fig(ich_("i8", "shock", arm=("up", "up")), 230, 1850, 1.05) + fig(mama_("m8", "smug", arm=("down", "front"), extra=PHONE_R), 850, 1850, 1.05) +
              sign("nn", 540, 330, 1000, 140, ["NEUER 3. NAME! 📢"], col=GOLD, size=72, vis=False, rot=-2) + sign("wk", 540, 590, 1040, 220, ["WLAN-KIND 📶"], col=RED, fg="#fff", size=118, vis=False, rot=2))
# --- s9 alle starren
S["STARR"] = (street_bg() + crowd("sc", 5, "shock", 1480, .6, ("down", "down")) + fig(ich_("i9", "panic", arm=("up", "up")), 270, 1850, 1.3) + fig(ben("b9", "laugh", ("hip", "hip"), exprs=("laugh", "grin")), 850, 1850, 1.3) +
              sign("as", 540, 560, 900, 160, ["ALLE STARREN 👀"], col="#fff", size=80, vis=False, rot=-3) + sign("dm", 540, 800, 900, 150, ["📢 3x: WLAN-KIND"], col=RED, fg="#fff", size=66, vis=False, rot=3))
# --- s10 Mama zuckt, Handy klingelt "Nicht annehmen"
S["SHRUG"] = (room_bg("#ffe8d6", "#c8a27c") + fig(mama_("m10", "smug", arm=("out", "out")), 810, 1900, 1.35) + fig(ich_("i10", "panic", arm=("down", "front")), 240, 1900, 1.25) +
              sign("sl", 540, 380, 900, 150, ["STIMMT LEIDER 😬"], col="#fff", size=76, vis=False, rot=-3) +
              f'<g id="hr" opacity="0">' + handy(540, 900, .8, -6, inner=txt(0, -190, "📞 ANRUF", 44, "#111") + txt(0, -20, "NICHT", 78, RED) + txt(0, 70, "ANNEHMEN", 54, RED), col="#fff") + '</g>')
S["FRAGE"] = (street_bg() + fig(mama_("o11", "smug", arm=("down", "front")), 830, 1880, 1.0) + fig(ich_("i11", "happy", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE HEISST MAMA", "BEI DIR IM HANDY?"], col="#fff", size=72))
S["CTA"] = (street_bg() + fig(ich_("i12", "grin", arm=("up", "front")), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1: Split ab 0,0 s, Hook-Schild "AB 3 = LAUTSPRECHER" + gesprochen "Ab drei Namen: Lautsprecher!"
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "Lautsprecher") - .1, .4, .5))
tsp = w("s1", "Spitznamen") - .2; cut(tsp, 540, 800, 1.15); FX.append(("blips", tsp, .3, 1.0))
tsl = w("s1", "Stadtlautsprecher") - .2; cut(tsl, 540, 1000, 1.12); FX.append(("chime", tsl, .4, .5))
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2)});'); cut(t2, 270, 1100, 1.15); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "fünf") + .1, .4, .4)]
tm2 = w("s2", "Mama") - .15; cut(tm2, 810, 1100, 1.15); FX += [("swoosh", tm2, .4, .4), ("chime", w("s2", "einen"), .4, .5)]
cut(w("s2", "Schatz") + .6, 540, 960, 1.0)
# s3 Papa: 5 Namen, Lautsprecher liest vor, Schwäche
scene("s3", (560, 1000, 1.0), [dict(pop="n1", word="Nicht", dt=-.1, cam=(560, 880, 1.2), sfx="pop"), dict(pop="n2", word="Chef", dt=-.1, cam=(560, 1000, 1.2), sfx="pop"),
                                dict(pop="n3", word="Tankstelle", dt=-.1, cam=(560, 1100, 1.2), sfx="pop"), dict(pop="n4", word="Bitte", dt=-.1, cam=(560, 1200, 1.2), sfx="pop"),
                                dict(pop="n5", word="Kein", dt=-.1, cam=(560, 1300, 1.2), sfx="pop"), dict(pop="lp3", word="Lautsprecher", dt=-.2, cam=(800, 1300, 1.15), sfx="klong"),
                                dict(cam=(300, 1500, 1.3), word="Problem", dt=-.35, fx="boing", vol=.4)])
# s4 Ben
t4 = scene("s4", (540, 1250, 1.1), [dict(fx="klong", word="dröhnt", dt=-.1, vol=.5, cam=(800, 1100, 1.2)), dict(pop="pd", word="Pommes-Dieb", dt=-.15, cam=(540, 900, 1.2), sfx="boing", shake=1)])
J.append(f'tl.to("#b4", {{ y: -26, duration: .22, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(t4)});')
# s5 Bürgermeister
scene("s5", (540, 1250, 1.05), [dict(pop="sn", word="Schnuffel", dt=-.15, cam=(540, 900, 1.2), sfx="boing"), dict(pop="kl", word="klatscht", dt=-.1, hide="sn", cam=(540, 1100, 1.2), sfx="chime", shake=1)])
# s6 Oma
scene("s6", (540, 1250, 1.05), [dict(pop="dd", word="Du", dt=-.15, cam=(540, 900, 1.25), sfx="boing"), dict(pop="sti", word="still", dt=-.2, hide="dd", cam=(540, 1100, 1.1), sfx="klong"),
                                dict(expr=("o6", "happy", "grin"), word="stolz", dt=-.1)])
# s7 Mama
scene("s7", (540, 1250, 1.05), [dict(pop="fz", word="freundlich", dt=-.15, cam=(540, 900, 1.2), sfx="boing"), dict(pop="tp", word="tippt", dt=-.15, hide="fz", cam=(600, 1000, 1.35), sfx="tick")])
# s8 Twist
t8 = scene("s8", (540, 1300, 1.0), [dict(fx="chime", word="Ding", dt=-.1, vol=.6), dict(pop="nn", word="Neuer", dt=-.1, cam=(540, 800, 1.15), sfx="hit", shake=1),
                                   dict(pop="wk", word="WLAN-Kind", dt=-.2, hide="nn", cam=(540, 800, 1.04), sfx="hit", shake=1), dict(expr=("i8", "shock", "panic"), word="bin", dt=-.05)])
J.append(f'tl.to("#lp8", {{ scale: 1.08, transformOrigin: "50% 100%", duration: .2, yoyo: true, repeat: 7 }}, {F(w("s8", "dröhnt") - .1)});')
# s9 alle starren
scene("s9", (540, 1250, 1.0), [dict(pop="as", word="starrt", dt=-.15, cam=(540, 1000, 1.2), sfx="hit", shake=1), dict(pop="dm", word="dreimal", dt=-.2, hide="as", cam=(540, 900, 1.25), sfx="klong"),
                               dict(cam=(850, 1300, 1.4), word="Ben", dt=-.15, fx="swoosh")])
# s10 Mama zuckt, Handy klingelt
scene("s10", (700, 1300, 1.1), [dict(pop="sl", word="Stimmt", dt=-.15, cam=(540, 900, 1.15), sfx="boing"), dict(pop="hr", word="klingelt", dt=-.15, hide="sl", cam=(540, 900, 1.3), sfx="tick", shake=1),
                                dict(cam=(240, 1300, 1.3), word="Also", dt=-.1, fx="boing", vol=.4)])
# s11 Frage
t11 = scene("s11", (540, 1000, 1.0)); cam(t11 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t11 + .2)});')
# s12 CTA
t12 = scene("s12", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t12 + .3)});')
tdn = w("s12", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s3"]), ("PAPA", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("BGM", t["s5"], t["s6"]), ("OMA", t["s6"], t["s7"]), ("MAMA", t["s7"], t["s8"]), ("TWIST", t["s8"], t["s9"]),
        ("STARR", t["s9"], t["s10"]), ("SHRUG", t["s10"], t["s11"]), ("FRAGE", t["s11"], t["s12"]), ("CTA", t["s12"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#ffd166'>"; X = "</span>"
OBEN = [(0, f"AB 3 NAMEN = {G_}LAUTSPRECHER{X} 📢"), (t["s2"], f"ICH: {R}5{X} | MAMA: {G_}1{X} NAME"), (t["s3"], "PAPA IN MEINEM HANDY 📱"), (t["s4"], f"KUMPEL BEN: {R}3{X} NAMEN"), (t["s5"], f"BÜRGERMEISTER: {R}6{X} NAMEN"),
        (t["s6"], f"OMA: {G_}1{X} NAME 🔇"), (t["s7"], "MAMA TIPPT… 🤨"), (t["s8"], "DER 3. NAME 😱"), (t["s9"], "ALLE STARREN 👀"), (t["s10"], "MAMA ZUCKT DIE SCHULTERN 🤷"),
        (t["s11"], "DEINE ANTWORT 👇"), (t["s12"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"DREI", "3", "NAMEN", "LAUTSPRECHER", "STADTLAUTSPRECHER", "SPITZNAMEN", "DRITTEN", "DRITTER", "WLAN-KIND", "WLAN", "PAPA", "MAMA", "TEIL", "ZWEI", "FÜNF", "SECHS", "NICHT", "ANNEHMEN", "POMMES-DIEB",
       "SCHNUFFEL", "DU", "DING", "STARRT", "DREIMAL", "STIMMT", "KOMMENTARE", "FORTSETZUNG", "NAME", "KONTAKT", "SOHN", "SCHATZ"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1700, "LOOP": 1700})
patch_and_caps(sets, CAPTOP)
