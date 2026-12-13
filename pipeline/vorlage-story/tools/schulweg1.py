"""STORY „In dieser Stadt …“ – „Schulweg-Kälte-Stadt“, TEIL 1 (Idee Mo-1 Trend-Scout 13.12.2026): Ab 3 Minuten Warten an der Bushaltestelle friert man als Eisfigur fest.
Ich 11 Min vs. Mama 0 (fährt Auto). Schwäche früh: Ich WILL einfrieren (Eisfiguren = entschuldigt). Twist: Der Schulbus kommt, am Steuer sitzt Mama (seit heute Busfahrerin), föhnt mich vor der Klasse auf,
ab morgen hält der Bus vor meiner Haustür. Offenes Ende: Warum kam ihr Bus genau 11 Minuten zu spät? Frage: Wie lange wartest du morgens auf den Bus?
Aufruf: /usr/bin/python3 tools/schulweg1.py  (liest voice.json = voice-schulweg1.json + assets/vo/timing.json; Bausteine teil1kit.py/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from teil1kit import *

GOLD = "#ffd166"; RED = "#e63946"; ICE = "#bde0fe"
def mama_(uid, start="neutral", arm=("down", "down"), extra=""):
    return person(uid, "lena", "#a0522d", "#e76f51", skin="#f2c9a5", exprs=("neutral", "happy", "smug", "grin", "shock"), start=start, arm=arm, extra=extra)
def eis(x, fy, s=1.0, uid=None, vis=True):
    """Eisblock über einer Figur (Füße fy, Maßstab s)"""
    i = f' id="{uid}"' if uid else ""
    return (f'<g{i} opacity="{1 if vis else 0}"><g transform="translate({x} {fy}) scale({s})">'
            '<rect x="-160" y="-560" width="320" height="580" rx="30" fill="#a2d2ff" opacity=".55" stroke="#4895ef" stroke-width="10"/>'
            '<path d="M-120 -520 L-60 -520 L-130 -380 Z M90 -200 L130 -200 L80 -100 Z" fill="#fff" opacity=".75"/>'
            '<path d="M-160 -300 L-120 -280 L-150 -250 M160 -420 L120 -400 L150 -370" stroke="#fff" stroke-width="8" fill="none"/>'
            '<path d="M-150 20 L-130 60 L-110 20 L-90 70 L-70 20 M60 20 L80 64 L100 20 L120 56 L140 20" fill="#caf0f8" stroke="#4895ef" stroke-width="5"/></g></g>')
def haltestelle(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-560" width="24" height="560" fill="#adb5bd" stroke="#111" stroke-width="6"/>'
            '<circle cx="0" cy="-600" r="80" fill="#ffd60a" stroke="#111" stroke-width="8"/><circle cx="0" cy="-600" r="62" fill="#2dc653" stroke="#111" stroke-width="5"/>'
            f'<text x="0" y="-572" text-anchor="middle" style="font:900 84px {FONT};fill:#ffd60a">H</text><rect x="-70" y="-470" width="140" height="70" rx="8" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'<text x="0" y="-422" text-anchor="middle" style="font:900 38px {FONT};fill:#111">SCHULE</text></g>')
def auto(x, y, s=1.0, driver=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="330" ry="26" fill="#000" opacity=".22"/>'
            '<path d="M-200 -200 L-120 -330 H140 L230 -200 Z" fill="#e63946" stroke="#111" stroke-width="8" stroke-linejoin="round"/>'
            f'<defs><clipPath id="aw{abs(hash(driver)) % 9999}"><path d="M-160 -205 L-105 -305 H120 L185 -205 Z"/></clipPath></defs>'
            f'<path d="M-160 -205 L-105 -305 H120 L185 -205 Z" fill="#caf0f8" stroke="#111" stroke-width="6"/><g clip-path="url(#aw{abs(hash(driver)) % 9999})">{driver}</g>'
            '<rect x="-320" y="-210" width="640" height="170" rx="40" fill="#e63946" stroke="#111" stroke-width="8"/>'
            '<circle cx="-190" cy="-30" r="62" fill="#222" stroke="#111" stroke-width="8"/><circle cx="-190" cy="-30" r="24" fill="#adb5bd"/>'
            '<circle cx="190" cy="-30" r="62" fill="#222" stroke="#111" stroke-width="8"/><circle cx="190" cy="-30" r="24" fill="#adb5bd"/>'
            '<rect x="280" y="-170" width="40" height="40" rx="10" fill="#ffd166" stroke="#111" stroke-width="5"/></g>')
def bus(x, y, s=1.0, driver="", kids=""):
    """Schulbus, Front links; driver = Inhalt im Frontfenster, kids = Inhalt in den Seitenfenstern (beides geclippt)"""
    win = "".join(f'<rect x="{-250 + k * 150}" y="-470" width="120" height="170" rx="14"/>' for k in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="520" ry="30" fill="#000" opacity=".22"/>'
            '<rect x="-500" y="-560" width="1000" height="520" rx="50" fill="#ffbe0b" stroke="#111" stroke-width="10"/>'
            '<rect x="-500" y="-230" width="1000" height="40" fill="#111" opacity=".85"/>'
            f'<defs><clipPath id="bfw"><rect x="-480" y="-490" width="190" height="230" rx="20"/></clipPath><clipPath id="bsw">{win}</clipPath></defs>'
            '<rect x="-480" y="-490" width="190" height="230" rx="20" fill="#caf0f8" stroke="#111" stroke-width="7"/>' +
            "".join(f'<rect x="{-250 + k * 150}" y="-470" width="120" height="170" rx="14" fill="#caf0f8" stroke="#111" stroke-width="6"/>' for k in range(5)) +
            f'<g clip-path="url(#bfw)">{driver}</g><g clip-path="url(#bsw)">{kids}</g>' +
            f'<rect x="-360" y="-160" width="200" height="60" rx="10" fill="#fff" stroke="#111" stroke-width="5"/><text x="-260" y="-115" text-anchor="middle" style="font:900 40px {FONT};fill:#111">SCHULBUS</text>'
            '<circle cx="-300" cy="-40" r="72" fill="#222" stroke="#111" stroke-width="8"/><circle cx="-300" cy="-40" r="28" fill="#adb5bd"/>'
            '<circle cx="300" cy="-40" r="72" fill="#222" stroke="#111" stroke-width="8"/><circle cx="300" cy="-40" r="28" fill="#adb5bd"/>'
            '<rect x="-520" y="-200" width="40" height="50" rx="10" fill="#fff3b0" stroke="#111" stroke-width="5"/></g>')
def foehn(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-30" y="0" width="60" height="150" rx="20" fill="#ff006e" stroke="#111" stroke-width="7"/>'
            '<rect x="-70" y="-90" width="260" height="110" rx="50" fill="#ff006e" stroke="#111" stroke-width="7"/><rect x="170" y="-75" width="50" height="80" rx="14" fill="#c9184a" stroke="#111" stroke-width="6"/>'
            '<path d="M250 -80 H360 M250 -35 H400 M250 10 H360" stroke="#ff8fab" stroke-width="12" stroke-linecap="round"/></g>')
def taube(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><rect x="-60" y="-80" width="110" height="80" rx="30" fill="#adb5bd" stroke="#111" stroke-width="5"/>'
            f'<rect x="20" y="-130" width="60" height="60" rx="18" fill="#868e96" stroke="#111" stroke-width="5"/>{E(52, -104, 7)}<path d="M80 -100 L104 -92 L80 -84 Z" fill="#fb8500" stroke="#111" stroke-width="3"/>'
            '<path d="M-20 0 V14 M10 0 V14" stroke="#fb8500" stroke-width="6"/></g>')
def bkids(sfx):
    return "".join(fig(tiny(f"bk{sfx}{k}", k + 1, "laugh" if k % 2 else "grin", ("down", "down")), -190 + k * 150, -80, .42) for k in range(5))
def winter_street():
    return snowbg()

S = {}
# --- SPLIT (Bild 0 = Schlussbild): links ICH 11 Min an der Haltestelle (Eis), rechts MAMA 0 Min im Auto
def split(sfx):
    L = (winter_street() + haltestelle(110, 1540, .9) + fig(ich_(f"i{sfx}", "grin", arm=("down", "down")), 300, 1540, 1.0) + eis(300, 1540, 1.0) +
         zahl(f"zi{sfx}", 300, ZY(1540, 1.0) - 50, 11, .8, "MINUTEN") + sign(f"zr{sfx}", 270, 1640, 440, 110, ["ICH"], col="#fff", size=70))
    R = (winter_street().replace("#8ecae6", "#ffe5b4") + auto(830, 1560, .75, driver=fig(mama_(f"o{sfx}", "happy", arm=("down", "front")), 20, -150, .5)) +
         zahl(f"zo{sfx}", 810, 1110, 0, .8, "MINUTEN") + sign(f"zs{sfx}", 810, 1640, 440, 110, ["MAMA"], col=GOLD, size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{R}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 440, 1000, 270, ["AB 3 MINUTEN =", "EISFIGUR 🧊"], col=GOLD, size=88, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s3 Geheimnis: ich will einfrieren
S["GEHEIM"] = (winter_street() + haltestelle(860, 1850, 1.1) + fig(ich_("i3", "grin", arm=("up", "up")), 460, 1850, 1.4) + eis(460, 1850, 1.4, "e3", vis=False) +
               sign("ew", 540, 470, 960, 150, ["ICH WILL EINFRIEREN 🧊"], col="#fff", size=64, vis=False, rot=-3) +
               sign("en", 540, 680, 900, 150, ["= ENTSCHULDIGT ✅"], col=GOLD, size=72, vis=False, rot=3))
# --- s4 Ben 4 Min, Haare gefroren
S["BEN"] = (winter_street() + fig(person("b4", "ben", "#a2d2ff", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock"), start="grin", arm=("hip", "hip")), 540, 1820, 1.5) +
            zahl("zb", 540, ZY(1820, 1.5) - 70, 4, .85, "MINUTEN") + sign("hg", 540, 1000, 900, 150, ["HAARE GEFROREN 🥶"], col="#fff", size=72, vis=False, rot=-3) +
            sign("sd", 540, 1000, 900, 150, ["SEIT DIENSTAG 📅"], col=GOLD, size=76, vis=False, rot=3))
# --- s5 Bürgermeister 20 Min = Denkmal mit Tauben + eigenem Schild
S["BGM"] = (winter_street() + fig(bgm_("m5", "smug", arm=("up", "front")), 640, 1750, 1.25) + eis(640, 1750, 1.25) +
            f'<g id="tb5" opacity="0">{taube(560, 1060, .9)}{taube(760, 1080, .8, True)}</g>' + zahl("z5", 640, 640, 20, .8, "MINUTEN") +
            sign("dm", 540, 330, 900, 150, ["DENKMAL? 🗿"], col="#fff", size=80, vis=False, rot=-3) +
            f'<g id="ps" opacity="0">{haltestelle(190, 1820, .9)}</g>' + sign("es", 220, 1160, 380, 110, ["BÜRGERMEISTER"], col="#2dc653", fg="#fff", size=40, vis=False, rot=0))
# --- s6 Mama 0 Min im warmen Auto
S["MAMA"] = (winter_street() + haltestelle(120, 1700, .9) + auto(600, 1760, 1.2, driver=fig(mama_("m6", "happy", arm=("up", "front")), 20, -150, .5)) +
             zahl("z6", 600, 900, 0, .9, "MINUTEN") + sign("wi", 540, 380, 900, 150, ["👋 WINKT"], col="#fff", size=80, vis=False, rot=-3) +
             sign("sh", 540, 380, 900, 150, ["SITZHEIZUNG 🔥"], col=RED, fg="#fff", size=80, vis=False, rot=3))
# --- s7 Heute: 3 … 5 … 11 Minuten, Eisblock, perfekt
S["HEUTE"] = (winter_street() + haltestelle(870, 1850, 1.1) + fig(ich_("i7", "determined", arm=("down", "down"), exprs=EXI), 440, 1850, 1.35) + eis(440, 1850, 1.35, "e7", vis=False) +
              rotzahl("z7", 440, 560, 3, .9, "MINUTEN") + sign("pf", 540, 330, 900, 150, ["PERFEKT 😎"], col=GOLD, size=84, vis=False, rot=-3))
# --- s8 Hupen, Schulbus, am Steuer Mama
S["BUS"] = (winter_street() + fig(ich_("i8", "grin", arm=("down", "down")), 170, 1850, .95) + eis(170, 1850, .95) +
            f'<g id="bus8">{bus(660, 1800, 1.0, driver=fig(mama_("m8", "shock", arm=("down", "front"), exprs=("smug", "shock")), -385, -150, .55), kids=bkids("8"))}</g>' +
            sign("hp", 540, 400, 700, 150, ["HUUUP! 📢"], col="#fff", size=90, vis=False, rot=-3) + sign("st8", 540, 600, 960, 150, ["AM STEUER: MAMA 😱"], col=RED, fg="#fff", size=70, vis=False, rot=3))
# --- s9 Busfahrerin mit Föhn taut mich auf, vor der Klasse
S["FOEHN"] = (winter_street() + bus(700, 1480, .8, kids=bkids("9")) + fig(mama_("m9", "grin", arm=("down", "front"), extra=""), 760, 1880, 1.15) +
              f'<g id="fo">{foehn(820, 1440, .85, 180)}</g>' + fig(ich_("i9", "panic", arm=("down", "down")), 240, 1880, 1.15) + eis(240, 1880, 1.15, "e9") +
              sign("bf", 540, 330, 960, 150, ["BUSFAHRERIN 🚌"], col=GOLD, size=80, vis=False, rot=-3) + sign("fh", 540, 330, 900, 150, ["FÖHN AN 💨"], col="#fff", size=84, vis=False, rot=3) +
              sign("vk", 540, 520, 960, 150, ["VOR DER GANZEN KLASSE 😳"], col=RED, fg="#fff", size=56, vis=False, rot=-2))
# --- s10 Alle lachen, Bus ab morgen vor der Haustür
S["LACH"] = (room_bg("#ffe8d6", "#c8a27c", win=False) + '<rect x="160" y="560" width="300" height="640" rx="12" fill="#6b4226" stroke="#111" stroke-width="10"/><circle cx="420" cy="900" r="18" fill="#ffd166" stroke="#111" stroke-width="4"/>' +
             f'<g id="bus10" opacity="0">{bus(760, 1640, .6, kids=bkids("10"))}</g>' + fig(mama_("m10", "smug", arm=("hip", "front")), 820, 1900, 1.0) +
             fig(ich_("i10", "panic", arm=("up", "up")), 300, 1900, 1.1) +
             sign("al", 540, 330, 900, 150, ["ALLE LACHEN 😂"], col="#fff", size=80, vis=False, rot=-3) + sign("ht", 540, 330, 1000, 150, ["🚪 VOR DER HAUSTÜR"], col=GOLD, size=70, vis=False, rot=3) +
             zahl("z10", 540, 1200, 0, .8, "MINUTEN", vis=False))
# --- s11 Offenes Ende: Warum 11 Minuten zu spät?
S["OFFEN"] = (winter_street() + fig(mama_("m11", "smug", arm=("down", "front")), 780, 1880, 1.35) + fig(ich_("i11", "squint", arm=("down", "front")), 260, 1880, 1.1) +
              sign("zs11", 540, 430, 1000, 230, ["11 MINUTEN", "ZU SPÄT? 🤨"], col=RED, fg="#fff", size=84, vis=False, rot=-2))
S["FRAGE"] = (winter_street() + fig(mama_("o12", "smug", arm=("down", "front")), 830, 1880, 1.0) + fig(ich_("i12", "happy", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 780, 1000, 340, ["WIE LANGE WARTEST", "DU AUF DEN BUS?"], col="#fff", size=72))
S["CTA"] = (winter_street() + fig(ich_("i13", "grin", arm=("up", "front")), 540, 2000, 1.5) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1: Split ab 0,0 s, Hook-Schild „AB 3 MINUTEN = EISFIGUR“ + gesprochen „Ab drei Minuten: Eisfigur!“
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX.append(("hit", 0, .5, .8))
J.append('tl.to("#lma-in", { scale: 1.05, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 9 }, .3);')
FX.append(("klong", w("s1", "Eisfigur") - .1, .4, .5))
tds = w("s1", "dieser") - .2; cut(tds, 540, 800, 1.15); FX.append(("blips", tds, .3, 1.0))
tbh = w("s1", "Bushaltestelle") - .2; cut(tbh, 270, 1250, 1.25); FX.append(("chime", tbh, .4, .5))
twa = w("s1", "länger") - .15; cut(twa, 540, 900, 1.05)
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2)});'); cut(t2, 270, 1100, 1.15); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "elf") + .1, .4, .4)]
tm2 = w("s2", "Mama") - .15; cut(tm2, 810, 1150, 1.15); FX += [("swoosh", tm2, .4, .4), ("chime", w("s2", "null"), .4, .5)]
cut(w("s2", "fährt") - .1, 540, 960, 1.0)
# s3 Geheimnis
scene("s3", (460, 1300, 1.05), [dict(pop="ew", word="einfrieren", dt=-.25, cam=(540, 900, 1.15), sfx="boing"), dict(pop="e3", word="Eisfiguren", dt=-.2, cam=(460, 1400, 1.2), sfx="klong", shake=1),
                                dict(pop="en", word="entschuldigt", dt=-.25, hide="ew", cam=(540, 1000, 1.1), sfx="chime")])
# s4 Ben
scene("s4", (540, 1250, 1.05), [dict(pop="hg", word="Haare", dt=-.15, cam=(540, 1000, 1.25), sfx="boing"), dict(pop="sd", word="Dienstag", dt=-.25, hide="hg", cam=(540, 1100, 1.1), sfx="pop")])
J.append(f'tl.to("#b4", {{ y: -18, duration: .2, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(t["s4"])});')
# s5 Bürgermeister
scene("s5", (640, 1250, 1.0), [dict(pop="tb5", word="Tauben", dt=-.2, cam=(640, 1000, 1.3), sfx="pop"), dict(pop="dm", word="Denkmal", dt=-.2, cam=(540, 900, 1.05), sfx="boing"),
                               dict(pop="ps", word="Schild", dt=-.25, cam=(300, 1300, 1.2), sfx="pop"), dict(pop="es", word="Schild", dt=-.15, sfx="chime")])
# s6 Mama
scene("s6", (600, 1300, 1.05), [dict(pop="wi", word="winkt", dt=-.2, cam=(600, 1300, 1.3), sfx="boing"), dict(pop="sh", word="Sitzheizung", dt=-.2, hide="wi", cam=(540, 1100, 1.1), sfx="chime")])
# s7 Heute: Zähler 3 → 5 → 11, ab 3 rot, Eisblock
t7 = scene("s7", (440, 1300, 1.0), [dict(cam=(440, 900, 1.2), word="Drei", dt=-.1, fx="tick", vol=.5), dict(cam=(440, 1000, 1.3), word="Fünf", dt=-.1, fx="tick", vol=.5),
                                    dict(cam=(440, 1100, 1.15), word="Elf", dt=-.1, fx="hit", vol=.5), dict(pop="e7", word="Eisblock", dt=-.2, sfx="klong", shake=1),
                                    dict(pop="pf", word="Perfekt", dt=-.2, cam=(540, 900, 1.05), sfx="chime")])
J.append(f'tl.set("#z7-r", {{ opacity: 1 }}, {F(w("s7", "Drei") + .3)});')
settext("z7-t", w("s7", "Fünf") - .05, "5", "3"); settext("z7-t", w("s7", "Elf") - .05, "11", "5")
expr("i7", "determined", "grin", w("s7", "Perfekt") - .1)
# s8 Bus
t8 = scene("s8", (540, 1300, 1.0), [dict(pop="hp", word="hupt", dt=-.2, cam=(540, 1000, 1.05), sfx="boing", shake=1), dict(cam=(660, 1500, 1.1), word="Schulbus", dt=-.2, fx="whoosh", vol=.5),
                                    dict(pop="st8", word="Mama", dt=-.3, hide="hp", cam=(300, 1300, 1.5), sfx="hit", shake=1)])
fly("#bus8", t8, {"x": 900}, {"x": 0}, .7, "power3.out")
# s9 Föhn
scene("s9", (540, 1350, 1.0), [dict(pop="bf", word="Busfahrerin", dt=-.25, cam=(700, 1200, 1.1), sfx="chime"), dict(pop="fh", word="Föhn", dt=-.2, hide="bf", cam=(540, 1350, 1.2), sfx="swoosh"),
                               dict(pop="vk", word="Klasse", dt=-.25, hide="fh", cam=(600, 1100, 1.0), sfx="hit", shake=1)])
J.append(f'tl.to("#e9", {{ opacity: 0, duration: .8 }}, {F(w("s9", "taut") - .1)});'); FX.append(("swoosh", w("s9", "taut") - .1, .45, .8))
wobble("#fo", w("s9", "Föhn"), 9, 4, .15, origin="50% 50%")
# s10 Alle lachen
scene("s10", (540, 1300, 1.0), [dict(pop="al", word="lachen", dt=-.2, cam=(540, 1000, 1.05), sfx="boing"), dict(pop="ht", word="Haustür", dt=-.25, hide="al", cam=(540, 1100, 1.0), sfx="chime"),
                                dict(pop="bus10", word="hält", dt=-.15, sfx="whoosh"), dict(pop="z10", word="Null", dt=-.2, cam=(540, 1250, 1.2), sfx="hit", shake=1)])
# s11 offenes Ende
scene("s11", (540, 1300, 1.05), [dict(cam=(260, 1250, 1.3), word="verstehe", dt=-.1, fx="tick", vol=.4), dict(pop="zs11", word="elf", dt=-.2, cam=(540, 900, 1.05), sfx="klong", shake=1),
                                 dict(cam=(780, 1250, 1.35), word="spät", dt=-.1, fx="glitch", vol=.4)])
# s12 Frage
t12 = scene("s12", (540, 1000, 1.0)); cam(t12 + .05, 540, 1000, 1.05, 1.5, "none")
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t12 + .2)});')
# s13 CTA
t13 = scene("s13", (540, 960, 1.0))
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t13 + .3)});')
tdn = w("s13", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX.append(("whoosh", tdn, .3, .4))

sets = [("SPLIT", 0, t["s3"]), ("GEHEIM", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("BGM", t["s5"], t["s6"]), ("MAMA", t["s6"], t["s7"]), ("HEUTE", t["s7"], t["s8"]), ("BUS", t["s8"], t["s9"]),
        ("FOEHN", t["s9"], t["s10"]), ("LACH", t["s10"], t["s11"]), ("OFFEN", t["s11"], t["s12"]), ("FRAGE", t["s12"], t["s13"]), ("CTA", t["s13"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#ffd166'>"; X = "</span>"
OBEN = [(0, f"AB 3 MIN = {G_}EISFIGUR{X} 🧊"), (t["s2"], f"ICH: {R}11{X} | MAMA: {G_}0{X} MIN"), (t["s3"], "MEIN GEHEIMNIS 🤫"), (t["s4"], f"KUMPEL BEN: {R}4{X} MIN"),
        (t["s5"], f"BÜRGERMEISTER: {R}20{X} MIN"), (t["s6"], f"MAMA: {G_}0{X} MIN 🚗"), (t["s7"], "HEUTE MORGEN ⏱️"), (t["s8"], "DER SCHULBUS 🚌"), (t["s9"], "DER TWIST 😱"),
        (t["s10"], f"AB MORGEN: {G_}0{X} MIN"), (t["s11"], "MOMENT MAL… 🤨"), (t["s12"], "DEINE ZAHL 👇"), (t["s13"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"DREI", "3", "MINUTEN", "EISFIGUR", "EISFIGUREN", "BUSHALTESTELLE", "ELF", "11", "MAMA", "NULL", "0", "EINFRIEREN", "ENTSCHULDIGT", "VIER", "4", "HAARE", "DIENSTAG", "ZWANZIG", "20",
       "DENKMAL", "SCHILD", "SITZHEIZUNG", "FÜNF", "5", "EISBLOCK", "PERFEKT", "SCHULBUS", "STEUER", "BUSFAHRERIN", "FÖHN", "KLASSE", "HAUSTÜR", "SPÄT", "BUS", "TEIL", "KOMMENTARE", "FORTSETZUNG", "GEHEIMNIS"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1660, banner_top=1230)
CAPTOP = {k: 1660 for k, _, _ in sets}; CAPTOP.update({"SPLIT": 1720, "LOOP": 1720})
patch_and_caps(sets, CAPTOP)
shot_check([a for _, a, _ in sets], END)
