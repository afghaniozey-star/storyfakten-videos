"""STORY „In dieser Stadt …“ – „Suchverlauf-Stadt“, TEIL 1: Max. 3 peinliche Suchen am Tag, ab der 4. hängt der Suchbegriff als Schild über dem Kopf.
Ich 9 Suchen vs. Papa 0 – Twist: Papas 0 = Inkognito, sein unsichtbares Schild zeigt „Wie lösche ich den Verlauf?“, auf seinem Bildschirm läuft MEIN Verlauf.
Aufruf: /usr/bin/python3 tools/suchverlauf1.py  (liest voice.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

def papa_(uid, start="neutral", arm=("down", "front"), extra="", head_acc=""):
    return person(uid, "mann", "#3d2b1f", "#2d6a4f", exprs=("neutral", "smug", "happy", "shock", "laugh"), start=start, arm=arm, extra=extra, head_acc=head_acc)
SUN = '<rect x="-72" y="-22" width="144" height="38" rx="10" fill="#111"/><rect x="-60" y="-16" width="50" height="10" fill="#fff" opacity=".35"/>'
def ben_(uid, start="smug", arm=("down", "front")): return ben(uid, start, arm)
def crowd(prefix, n=5, ex="laugh", y=1560, s=.55):
    return "".join(fig(tiny(f"{prefix}{k}", k + 1, ex, ("down", "up") if k % 2 else ("up", "down")), 120 + k * 210, y - (k % 2) * 50, s) for k in range(n))
def ghost(uid, x, y, wd, h, lines, size=58, rot=0):
    t = "".join(txt(0, -h / 2 + 30 + (k + .85) * size * 1.15 - 10, l, size, "#111") for k, l in enumerate(lines))
    return (f'<g id="{uid}" opacity="0" transform="translate({x} {y}) rotate({rot})"><g id="{uid}-in"><rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="26" fill="#fff" fill-opacity=".55" stroke="#111" stroke-width="8" stroke-dasharray="22 14"/>{t}</g></g>')
RED = "#e63946"

S = {}
# --- SPLIT
def split(sfx):
    bgL = street_bg(); bgR = street_bg().replace("#8ecae6", "#bde0fe")
    figL = fig(ich_(f"i{sfx}", "panic", arm=("down", "front")), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 9, .85, "SUCHEN")
    figR = fig(papa_(f"p{sfx}", "smug", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zp{sfx}", 810, ZY(1500, 1.15) - 20, 0, .85, "SUCHEN")
    return split_scene(bgL, bgR, figL, figR, sfx)
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- Regel
S["REGEL"] = (street_bg() + crowd("rg", 4, "shock", 1700, .6) +
              sign("rl", 540, 1000, 920, 330, ["MAX. 3 SUCHEN / TAG", "AB 4 = SCHILD"], col="#ffd166", size=76) +
              fig(tiny("rt", 3, "panic", ("up", "up")), 820, 1600, .9) + sign("rq", 820, 1010, 600, 150, ["WIE KÜSST MAN?"], col=RED, fg="#fff", size=48, vis=True, rot=-4))
# --- Papa am Laptop
S["PAPA"] = (room_bg("#e3f2fd", "#a98467") + desk(1500) + laptop(300, 1330, .55, ["☀ 12°  WETTER", "MORGEN: SONNIG"], col="#cfe8ff", scr_w=620, scr_h=380) +
             fig(papa_("pp", "smug", arm=("front", "front")), 760, 1780, 1.4) + zahl("zpp", 760, ZY(1780, 1.4) - 20, 0, .85, "SUCHEN") +
             sign("nw", 360, 700, 600, 150, ["NUR WETTER ☀"], col="#fff", size=62, vis=False, rot=-4))
# --- Ben 4
S["BEN"] = (street_bg() + fig(ben_("b4", "shock", ("up", "front")), 540, 1800, 1.5) + zahl("zb", 540, ZY(1800, 1.5) - 20, 4, .9, "SUCHEN") +
            sign("bs", 540, 480, 960, 270, ["WIE LANGE KOCHT", "MAN NUDELN?"], col=RED, fg="#fff", size=74, vis=False, rot=-2))
# --- Oma 6
S["OMA"] = (street_bg() + fig(oma_("o5", "happy", arm=("down", "front")), 480, 1800, 1.5) + zahl("zo", 480, ZY(1800, 1.5) + 40, 6, .85, "SUCHEN") +
            sign("os", 560, 440, 980, 270, ["WIE VERSCHICKE", "ICH EIN HERZ?"], col=RED, fg="#fff", size=74, vis=False, rot=2))
# --- Schwäche: Laptop offen
S["SCHW"] = (room_bg("#ffe8d6", "#c8a27c") + desk(1500) + laptop(700, 1320, .6, ["VERLAUF", "· · · · · · · ·", "· · · · · · ·"], col="#fff3bf", scr_w=620, scr_h=380) +
             fig(ich_("i6", "panic", arm=("up", "up")), 300, 1800, 1.4) + zahl("z6", 300, ZY(1800, 1.4) - 20, 9, .85, "SUCHEN") +
             sign("lo", 700, 720, 700, 160, ["LAPTOP OFFEN 😬"], col="#fff", size=66, vis=False, rot=4))
# --- Nacht: drei Suchen
S["NACHT"] = (room_bg("#2b2d42", "#4a4e69").replace('fill="#8ecae6"', 'fill="#14213d"') + '<rect width="1080" height="1920" fill="#000814" opacity=".35"/>' + desk(1500, "#5c4033") +
              laptop(540, 1320, .7, [], col="#e0fbfc", scr_w=620, scr_h=380) + fig(ich_("i7", "determined", arm=("front", "front")), 540, 1920, 1.2) +
              sign("n1", 540, 380, 900, 140, ["WIE KÜSST MAN?"], col=RED, fg="#fff", size=64, vis=False, rot=-2) +
              sign("n2", 540, 560, 900, 140, ["BIN ICH PEINLICH?"], col=RED, fg="#fff", size=64, vis=False, rot=2) +
              sign("n3", 540, 740, 900, 140, ["HAARAUSFALL MIT 14"], col=RED, fg="#fff", size=64, vis=False, rot=-2))
# --- Zähler 4..9
S["COUNT"] = (street_bg() + crowd("cr", 5, "laugh", 1700, .6) + fig(ich_("i8", "panic", arm=("up", "up")), 540, 1750, 1.5) +
              rotzahl("z8", 540, ZY(1750, 1.5) - 20, 3, 1.0, "SUCHEN") + sign("cl", 540, 520, 900, 150, ["DIE STADT LIEST MIT 👀"], col="#fff", size=56, vis=False, rot=-3))
# --- Alle lachen, Papa ruhig
S["LACH"] = (street_bg() + crowd("lc", 3, "laugh", 1450, .5) + fig(ich_("i9", "sad", arm=("down", "down")), 250, 1800, 1.3) + zahl("z9", 250, ZY(1800, 1.3) - 20, 9, .8) +
             fig(papa_("p9", "neutral", arm=("down", "down")), 800, 1800, 1.3) + zahl("zp9", 800, ZY(1800, 1.3) - 20, 0, .8))
# --- Twist: Inkognito-Schild
S["INKO"] = (room_bg("#e3f2fd", "#a98467") + fig(papa_("p10", "smug", arm=("up", "front"), head_acc=SUN), 540, 1900, 1.6) + zahl("zp10", 540, ZY(1900, 1.6) - 20, 0, .85) +
             sign("ik", 540, 330, 760, 150, ["INKOGNITO 🕶"], col="#111", fg="#fff", size=74, vis=False, rot=-3) +
             ghost("gh", 540, 560, 960, 300, ["WIE LÖSCHE ICH", "DEN VERLAUF?"], 70, 2))
# --- Bildschirm mit meinem Verlauf
S["BILD"] = (room_bg("#e3f2fd", "#a98467") + desk(1560) +
             laptop(540, 1090, 1.2, ["VERLAUF VON: ICH", "1  WIE KÜSST MAN?", "2  BIN ICH PEINLICH?", "3  HAARAUSFALL MIT 14", "… 9 SUCHEN"], title="9 SUCHEN", col="#fff3bf", scr_w=620, scr_h=400) +
             fig(papa_("p11", "smug", arm=("down", "front")), 880, 1900, 1.0) + fig(ich_("i11", "panic", arm=("up", "up")), 190, 1900, 1.0) +
             bubble("rd", ["WIR MÜSSEN", "REDEN."], 800, 380, 560, tail=(0, 1), size=70))
# --- Frühstück-Drohung
S["FRUEH"] = (room_bg("#fff3e0", "#bc8a5f") + desk(1500, "#a47551") + '<rect x="200" y="1380" width="130" height="120" rx="20" fill="#fff" stroke="#111" stroke-width="6"/><rect x="740" y="1370" width="150" height="130" rx="20" fill="#ffd166" stroke="#111" stroke-width="6"/>' +
              fig(papa_("p12", "smug", arm=("front", "front")), 800, 1900, 1.3) + fig(ich_("i12", "panic", arm=("down", "down")), 260, 1900, 1.3) +
              sign("fb", 540, 480, 900, 280, ["MORGEN · FRÜHSTÜCK", "+ HANDY MITBRINGEN"], col=RED, fg="#fff", size=62, vis=False, rot=-2))
S["FRAGE"] = (street_bg() + fig(papa_("p13", "smug", arm=("down", "front")), 830, 1880, 1.0) + fig(ich_("i13", "panic", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 760, 960, 430, ["WAS HAST DU", "HEIMLICH GEGOOGELT?", "WIE VIELE HEUTE?"], col="#fff", size=70))
S["CTA"] = (street_bg() + fig(ich_("i14", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Ab") - .05, 2)
J.append('tl.set("#rl", { opacity: 0 }, 0);'); pop("#rl", c1 + .05, .3, "50% 50%"); FX += [("chime", c1 + .05, .5, .5)]
cut(c1, 540, 900, 1.15); cam(c1 + .05, 540, 900, 1.3, 2.4, "power1.out")
scene("s2", (270, 900, 1.3), [dict(cam=(810, 900, 1.3), word="Papa", dt=-.15, fx="swoosh")], sfx=("whoosh", .3, .4))
FX.append(("hit", w("s2", "neun") + .1, .4, .4)); FX.append(("chime", w("s2", "null"), .4, .5)); cut(w("s2", "null") + .8, 540, 960, 1.0)
scene("s3", (760, 1300, 1.1), [dict(pop="nw", word="Wetter", cam=(540, 1100, 1.2), sfx="boing")])
scene("s4", (540, 1200, 1.1), [dict(pop="bs", word="Schild", dt=-.1, cam=(540, 900, 1.2), sfx="boing")])
scene("s5", (480, 1250, 1.1), [dict(pop="os", word="steht", dt=-.1, cam=(540, 950, 1.2), sfx="boing")])
scene("s6", (540, 1250, 1.0), [dict(fx="riser", word="Geheimnis", vol=.3, d=1.0), dict(pop="lo", word="offen", cam=(620, 1150, 1.25), sfx="hit", shake=1),
                               dict(expr=("i6", "panic", "hope"), word="leer")])
scene("s7", (540, 1100, 1.0), [dict(pop="n1", word="küsst", dt=-.1, cam=(540, 800, 1.15), sfx="tick"), dict(pop="n2", word="peinlich", dt=-.1, cam=(540, 900, 1.15), sfx="tick"),
                               dict(pop="n3", word="Haarausfall", dt=-.1, cam=(540, 1000, 1.2), sfx="hit", shake=1)])
# s8 Zähler
t8 = scene("s8", (540, 1250, 1.0), [dict(pop="cl", word="Stadt", dt=-.2, cam=(540, 1000, 1.15), sfx="pop")])
for wd_, val, prev, n in (("Vier", "4", "3", 1), ("Fünf", "5", "4", 1), ("Sechs", "6", "5", 1), ("Sieben", "7", "6", 1), ("Acht", "8", "7", 1), ("Neun", "9", "8", 1)):
    tt = w("s8", wd_, n) + .05; settext("z8-t", tt, val, prev); FX.append(("tick", tt, .5, .5))
    if val == "4": J.append(f'tl.set("#z8-r", {{ opacity: 1 }}, {F(tt)});')
J.append(f'tl.to("#z8-in", {{ scale: 1.1, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(w("s8", "Neun") + .1)});'); FX.append(("chime", w("s8", "Neun") + .1, .5, .6)); shake(w("s8", "Neun") + .1, 8, 12)
cut(w("s8", "Neun") - .1, 540, 1000, 1.2)
scene("s9", (540, 1250, 1.0), [dict(cam=(800, 1150, 1.3), word="Papa", dt=-.15, n=1, fx="swoosh"), dict(cam=(800, 1100, 1.5), word="ruhig", n=2, dt=-.3, fx="riser", vol=.3, d=1.0)])
J.append(f'tl.to("#lc0", {{ y: -18, duration: .2, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {F(st("s9"))});')
scene("s10", (540, 1150, 1.0), [dict(pop="ik", word="inkognito", dt=-.15, cam=(540, 800, 1.2), sfx="hit", shake=1), dict(pop="gh", word="Darauf", dt=-.1, hide="ik", cam=(540, 900, 1.2), sfx="klong")])
scene("s11", (540, 1100, 1.0), [dict(pop="rd", word="reden", dt=-.2, cam=(700, 800, 1.2), sfx="klong", shake=1)])
scene("s12", (540, 1250, 1.0), [dict(pop="fb", word="Frühstück", dt=-.1, cam=(540, 1000, 1.15), sfx="hit", shake=1)])
t14 = scene("s13", (540, 1000, 1.0)); cam(t14 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t14 + .2)});')
t15 = scene("s14", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t15 + .3)});')
tdn = w("s14", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, c1), ("REGEL", c1, t["s2"]), ("SPLIT", t["s2"], t["s3"]), ("PAPA", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("OMA", t["s5"], t["s6"]), ("SCHW", t["s6"], t["s7"]), ("NACHT", t["s7"], t["s8"]),
        ("COUNT", t["s8"], t["s9"]), ("LACH", t["s9"], t["s10"]), ("INKO", t["s10"], t["s11"]), ("BILD", t["s11"], t["s12"]), ("FRUEH", t["s12"], t["s13"]), ("FRAGE", t["s13"], t["s14"]), ("CTA", t["s14"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"AB 4 = {R}SCHILD{X} 🪧"), (t["s2"], f"ICH: {R}9{X} | PAPA: {G_}0{X}"), (t["s3"], "PAPA AM LAPTOP 💻"), (t["s4"], f"KUMPEL BEN: {R}4{X}"), (t["s5"], f"OMA: {R}6{X}"), (t["s6"], "MEIN GEHEIMNIS 😬"),
        (t["s7"], "GESTERN NACHT 🌙"), (t["s8"], f"ICH: {R}9 SUCHEN{X}"), (t["s9"], "ALLE LACHEN 😂"), (t["s10"], "PAPAS 0 = INKOGNITO 🕶"), (t["s11"], "MEIN VERLAUF 😱"), (t["s12"], "MORGEN ⏰"),
        (t["s13"], "DEINE ANTWORT 👇"), (t["s14"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"SCHILD", "NEUN", "NULL", "VIER", "SECHS", "FÜNF", "SIEBEN", "ACHT", "GEHEIMNIS", "VERLAUF", "INKOGNITO", "LAPTOP", "REDEN", "TEIL", "ZAHL", "FRÜHSTÜCK", "SUCHEN", "DREI", "VIERTEN", "PEINLICH"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
CAPTOP = {k: 1560 for k in ("SPLIT", "REGEL", "PAPA", "BEN", "OMA", "SCHW", "NACHT", "COUNT", "LACH", "INKO", "BILD", "FRUEH")}
CAPTOP.update({"FRAGE": 1260, "CTA": 1040, "LOOP": 1440})
patch_and_caps(sets, CAPTOP)
