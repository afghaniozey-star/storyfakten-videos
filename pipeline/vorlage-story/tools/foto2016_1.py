"""STORY „In dieser Stadt …“ – „2016-Foto-Stadt“, TEIL 1: Fotos ab 10 Jahren bekommen beim Posten ein Spotlight (10 s). Ich 0 Fotos vs. Oma 1.
Twist: Omas einziges Foto zeigt MICH 2016 mit Schnuller-Frisur, die Stadt klatscht. Offenes Ende: Oma hat noch 500 Seiten Album.
Aufruf: /usr/bin/python3 tools/foto2016_1.py  (liest voice.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

RED = "#e63946"; GOLD = "#ffd166"
def crowd(prefix, n=5, ex="happy", y=1560, s=.55):
    return "".join(fig(tiny(f"{prefix}{k}", k + 1, ex, ("up", "up") if k % 2 else ("up", "down")), 120 + k * 210, y - (k % 2) * 50, s) for k in range(n))
def night_overlay(a=.5): return f'<rect width="1080" height="1920" fill="#000814" opacity="{a}"/>'
def beam(x, top=0, bot=1800, wd=330, uid=None, vis=True):
    i = f' id="{uid}"' if uid else ""
    return f'<g{i} opacity="{1 if vis else 0}"><path d="M{x - 50} {top} L{x - wd} {bot} L{x + wd} {bot} L{x + 50} {top} Z" fill="url(#cone)"/></g>'
def saeule(x, y, s=1.0, who=False, uid="sa"):
    g = (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="8" rx="200" ry="28" fill="#000" opacity=".25"/><rect x="-170" y="-720" width="340" height="720" rx="30" fill="#f1faee" stroke="#111" stroke-width="8"/>'
         '<ellipse cx="0" cy="-720" rx="170" ry="40" fill="#e63946" stroke="#111" stroke-width="8"/>'
         f'<rect x="-130" y="-640" width="260" height="330" rx="12" fill="{GOLD}" stroke="#111" stroke-width="6"/>' + txt(0, -440, "2016", 96, "#111") + txt(0, -350, "FOTO", 52, "#111") + '</g>')
    return g
SCHNULLER = ('<rect x="-34" y="-196" width="68" height="84" rx="30" fill="#6b3e26" stroke="#111" stroke-width="4"/><circle cx="0" cy="-214" r="20" fill="none" stroke="#ff5d8f" stroke-width="10"/>'
             '<rect x="-22" y="-196" width="44" height="24" rx="12" fill="#ff5d8f" stroke="#111" stroke-width="4"/>')
BUNNY = ('<path d="M-60 -96 L-80 -270 Q-60 -300 -30 -270 L-24 -96 Z" fill="#fff" stroke="#111" stroke-width="5"/><path d="M60 -96 L80 -270 Q60 -300 30 -270 L24 -96 Z" fill="#fff" stroke="#111" stroke-width="5"/>'
         '<path d="M-52 -120 L-62 -250 L-40 -250 L-38 -120 Z M52 -120 L62 -250 L40 -250 L38 -120 Z" fill="#ffb3c6"/>')
def mara_(uid, start="happy", arm=("up", "down")):
    return person(uid, "mara", "#7b2cbf", "#ffd166", skin="#f2c9a5", exprs=("happy", "laugh", "neutral"), start=start, arm=arm, head_acc=BUNNY)
def album(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-110" width="300" height="220" rx="14" fill="#7f5539" stroke="#111" stroke-width="8"/>'
            '<rect x="-120" y="-80" width="240" height="160" rx="8" fill="#e6ccb2"/>' + txt(0, 20, "ALBUM", 56, "#111") + '</g>')
def phone(x, y, s=1.0, lines=(), title="📁 2016"):
    body = "".join(txt(0, -90 + k * 70, l, 40, "#111") for k, l in enumerate(lines))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-190" y="-330" width="380" height="660" rx="48" fill="#212529" stroke="#111" stroke-width="10"/>'
            f'<rect x="-166" y="-300" width="332" height="600" rx="26" fill="#e0fbfc"/>{txt(0, -230, title, 60, "#e63946")}{body}</g>')

S = {}
# --- SPLIT
def split(sfx):
    bgL = street_bg(); bgR = street_bg().replace("#8ecae6", "#ffe5b4")
    figL = fig(ich_(f"i{sfx}", "panic", arm=("down", "front")), 270, 1500, 1.15) + zahl(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 0, .85, "FOTOS")
    figR = fig(oma_(f"o{sfx}", "happy", arm=("down", "front")), 810, 1500, 1.15) + zahl(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, 1, .85, "FOTOS")
    return split_scene(bgL, bgR, figL, figR, sfx, "ICH", "OMA", "#ffd166")
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- Regel: Litfaßsäule im Spotlight
S["REGEL"] = (street_bg() + night_overlay(.45) + beam(540, 300, 1700, 360) + saeule(540, 1700, 1.35) + crowd("rg", 4, "shock", 1750, .55) +
              sign("rl", 540, 420, 960, 330, ["AB 10 JAHRE", "= SPOTLIGHT 💡"], col=GOLD, size=84, vis=True))
# --- Oma mit Album
S["OMA"] = (room_bg("#fff3e0", "#bc8a5f") + fig(oma_("o3", "happy", arm=("front", "front"), extra=""), 540, 1800, 1.5) + zahl("zo3", 540, ZY(1800, 1.5) + 40, 1, .85, "FOTOS") +
            album(780, 1450, 1.0) + sign("ne", 540, 440, 900, 160, ["NUR 1 FOTO"], col="#fff", size=84, vis=False, rot=-3))
# --- Ben 12
S["BEN"] = (street_bg() + night_overlay(.45) + beam(540, 260, 1750, 420) + fig(ben("b4", "grin", ("up", "up")), 540, 1800, 1.5) + zahl("zb", 540, ZY(1800, 1.5) - 20, 12, .9, "FOTOS") +
            sign("bs", 540, 470, 900, 160, ["SPOTLIGHT 💡 ZU OFT"], col=GOLD, size=60, vis=False, rot=2))
# --- Mara 3
S["MARA"] = (street_bg() + night_overlay(.4) + beam(540, 260, 1750, 420) + fig(mara_("m5", "happy"), 540, 1800, 1.5) + zahl("zm", 540, ZY(1800, 1.5) - 20, 3, .85, "FOTOS") +
             sign("mh", 540, 470, 900, 160, ["HASENOHREN 🐰"], col="#fff", size=66, vis=False, rot=-3) + crowd("mc", 4, "laugh", 1750, .5))
# --- Schwäche: Ordner 2016
S["SCHW"] = (room_bg("#ffe8d6", "#c8a27c") + phone(720, 1080, 1.1, ["IMG_0001", "IMG_0002", "IMG_0003"]) + fig(ich_("i6", "panic", arm=("up", "front")), 280, 1800, 1.5) + zahl("z6", 280, ZY(1800, 1.5) - 20, 0, .85, "FOTOS") +
             sign("oz", 720, 420, 760, 160, ["ORDNER 2016 🤫"], col="#fff", size=66, vis=False, rot=3))
# --- Nacht: drei Peinlichkeiten
S["NACHT"] = (room_bg("#2b2d42", "#4a4e69") + night_overlay(.45) + phone(540, 1150, 1.15, [], title="📁 2016") +
              sign("n1", 540, 380, 900, 140, ["MITTELSCHEITEL"], col=RED, fg="#fff", size=64, vis=False, rot=-2) +
              sign("n2", 540, 560, 900, 140, ["SCHIEFE KAPPE"], col=RED, fg="#fff", size=64, vis=False, rot=2) +
              sign("n3", 540, 740, 900, 140, ["SCHNULLER-LOOK"], col=RED, fg="#fff", size=64, vis=False, rot=-2) +
              fig(ich_("i7", "squint", arm=("front", "front")), 540, 2100, 1.2))
# --- Handy vibriert
S["VIB"] = (room_bg("#ffe8d6", "#c8a27c") + phone(540, 1050, 1.2, [], title="OMA 🔔") + fig(ich_("i8", "shock", arm=("up", "up")), 190, 1900, 1.0) +
            bubble("gp", ["OMA HAT", "GEPOSTET!"], 540, 400, 700, tail=(0, 1), size=80))
# --- Marktplatz: alle Säulen leuchten
S["MARKT"] = (street_bg(night=True) + beam(180, 300, 1750, 300) + beam(540, 300, 1750, 300) + beam(900, 300, 1750, 300) +
              saeule(180, 1700, .85) + saeule(540, 1700, .85) + saeule(900, 1700, .85) + crowd("mk", 5, "shock", 1850, .6) +
              sign("ss", 540, 420, 900, 170, ["10 SEKUNDEN 💡"], col=GOLD, size=70, vis=False, rot=-2))
# --- Twist: Foto mit mir
photo = (f'<g transform="translate(540 1060)"><rect x="-330" y="-470" width="660" height="940" rx="24" fill="#fff" stroke="#111" stroke-width="10"/><rect x="-290" y="-430" width="580" height="740" fill="#a8dadc" stroke="#111" stroke-width="5"/>'
         f'<g transform="translate(0 280) scale(1.15)">{ich_("i10p", "happy", arm=("up", "up"), head_acc=SCHNULLER)}</g>{txt(0, 400, "2016", 90, "#111")}</g>')
S["TWIST"] = (street_bg() + night_overlay(.5) + beam(540, 100, 1750, 480) + photo + crowd("tc", 5, "happy", 1850, .6) +
              sign("sf", 540, 330, 900, 150, ["DAS BIN ICH 😱"], col=RED, fg="#fff", size=74, vis=False, rot=-3))
# --- Oma flüstert
S["OMAF"] = (room_bg("#fff3e0", "#bc8a5f") + fig(oma_("o11", "grin", arm=("front", "front")), 760, 1900, 1.5) + fig(ich_("i11", "panic", arm=("down", "down")), 220, 1900, 1.2) + album(760, 1250, .8) +
             bubble("bw", ["NOCH 500", "SEITEN!"], 480, 520, 600, tail=(1, 1), size=80) + sign("bd", 540, 860, 860, 150, ["BADEWANNEN-FOTO 🛁"], col=GOLD, size=56, vis=False, rot=3))
S["ALB"] = (room_bg("#fff3e0", "#bc8a5f") + album(540, 1250, 1.8) + fig(ich_("i12", "panic", arm=("up", "up")), 220, 1900, 1.1) + fig(oma_("o12", "laugh", arm=("down", "front")), 860, 1900, 1.1) +
            sign("wn", 540, 520, 920, 280, ["WAS IST NOCH", "VON MIR DRIN?"], col="#fff", size=74, vis=False, rot=-2))
S["FRAGE"] = (street_bg() + fig(oma_("o13", "happy", arm=("down", "front")), 830, 1880, 1.0) + fig(ich_("i13", "panic", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 760, 960, 430, ["POSTEN 2016-FOTO?", "1 = JA", "0 = NEIN"], col="#fff", size=76))
S["CTA"] = (street_bg() + fig(ich_("i14", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Spotlight") - .5, 2)
cut(c1, 540, 1000, 1.0); cam(c1 + .05, 540, 900, 1.2, 2.4, "power1.out"); FX += [("whoosh", c1, .3, .4), ("chime", c1 + .3, .5, .5)]
J.append('tl.set("#rl", { opacity: 0 }, 0);'); pop("#rl", c1 + .05, .3, "50% 50%")
scene("s2", (270, 900, 1.3), [dict(cam=(810, 900, 1.3), word="Oma", dt=-.15, fx="swoosh")])
FX.append(("hit", w("s2", "null") + .1, .4, .4)); FX.append(("chime", w("s2", "ein"), .4, .5)); cut(w("s2", "ein") + .9, 540, 960, 1.0)
scene("s3", (540, 1250, 1.1), [dict(pop="ne", word="einziges", dt=-.2, cam=(540, 1000, 1.2), sfx="boing")])
scene("s4", (540, 1200, 1.1), [dict(pop="bs", word="Spotlight", dt=-.1, cam=(540, 900, 1.2), sfx="boing")])
J.append(f'tl.to("#b4", {{ y: -26, duration: .22, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(st("s4"))});')
scene("s5", (540, 1200, 1.1), [dict(pop="mh", word="Hasenohren", dt=-.1, cam=(540, 900, 1.2), sfx="boing")])
scene("s6", (540, 1250, 1.0), [dict(fx="riser", word="Geheimnis", vol=.3, d=1.0), dict(pop="oz", word="Ordner", dt=-.2, cam=(620, 1000, 1.25), sfx="hit", shake=1)])
scene("s7", (540, 1150, 1.0), [dict(pop="n1", word="Mittelscheitel", dt=-.1, cam=(540, 800, 1.15), sfx="tick"), dict(pop="n2", word="Schiefe", dt=-.1, cam=(540, 900, 1.15), sfx="tick"),
                               dict(pop="n3", word="Schnuller", dt=-.1, cam=(540, 1000, 1.2), sfx="hit", shake=1)])
scene("s8", (540, 1150, 1.0), [dict(pop="gp", word="gepostet", dt=-.2, cam=(540, 800, 1.25), sfx="klong", shake=1), dict(fx="riser", word="vibriert", vol=.3, d=1.0)])
scene("s9", (540, 1250, 1.0), [dict(pop="ss", word="Zehn", dt=-.15, cam=(540, 900, 1.2), sfx="chime")])
scene("s10", (540, 1250, 1.0), [dict(pop="sf", word="bin", dt=-.1, cam=(540, 800, 1.2), sfx="hit", shake=1), dict(cam=(540, 1350, 1.1), word="klatscht", dt=-.1, fx="chime")])
scene("s11", (700, 1300, 1.1), [dict(pop="bd", word="Badewannenfoto", dt=-.15, cam=(540, 1000, 1.2), sfx="boing")])
scene("s12", (540, 1250, 1.0), [dict(pop="wn", word="Album", dt=-.1, cam=(540, 900, 1.2), sfx="hit", shake=1), dict(cam=(540, 1050, 1.5), word="von", n=1, dt=-.3, fx="riser", vol=.3, d=1.0)])
t14 = scene("s13", (540, 1000, 1.0)); cam(t14 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t14 + .2)});')
t15 = scene("s14", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t15 + .3)});')
tdn = w("s14", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, c1), ("REGEL", c1, t["s2"]), ("SPLIT", t["s2"], t["s3"]), ("OMA", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("MARA", t["s5"], t["s6"]), ("SCHW", t["s6"], t["s7"]), ("NACHT", t["s7"], t["s8"]),
        ("VIB", t["s8"], t["s9"]), ("MARKT", t["s9"], t["s10"]), ("TWIST", t["s10"], t["s11"]), ("OMAF", t["s11"], t["s12"]), ("ALB", t["s12"], t["s13"]), ("FRAGE", t["s13"], t["s14"]), ("CTA", t["s14"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#ffd166'>"; X = "</span>"
OBEN = [(0, f"AB 10 JAHRE = {G_}SPOTLIGHT{X} 💡"), (t["s2"], f"ICH: {R}0{X} | OMA: {G_}1{X}"), (t["s3"], "OMAS ALBUM 📖"), (t["s4"], f"KUMPEL BEN: {R}12{X}"), (t["s5"], f"COUSINE MARA: {R}3{X}"), (t["s6"], "MEIN GEHEIMNIS 🤫"),
        (t["s7"], "GESTERN NACHT 🌙"), (t["s8"], "OMA POSTET 🔔"), (t["s9"], "10 SEKUNDEN LICHT 💡"), (t["s10"], f"OMAS FOTO: {R}ICH 2016{X} 😱"), (t["s11"], "OMA FLÜSTERT 🤫"), (t["s12"], "NOCH 500 SEITEN 😬"),
        (t["s13"], "DEINE ANTWORT 👇"), (t["s14"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"SPOTLIGHT", "ZEHN", "NULL", "EIN", "EINS", "OMA", "ALBUM", "GEHEIMNIS", "ORDNER", "2016", "SCHNULLER", "GEPOSTET", "TEIL", "EINE", "BADEWANNENFOTO", "FÜNFHUNDERT", "SEITEN", "MITTELSCHEITEL", "JAHREN"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
CAPTOP = {k: 1560 for k in ("SPLIT", "REGEL", "OMA", "BEN", "MARA", "SCHW", "NACHT", "VIB", "MARKT", "TWIST", "OMAF", "ALB")}
CAPTOP.update({"FRAGE": 1260, "CTA": 1040, "LOOP": 1440})
patch_and_caps(sets, CAPTOP)
