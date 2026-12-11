"""STORY „In dieser Stadt …“ – „Jahresrückblick-Stadt“, TEIL 1: Ab 500 Mal Lieblingssong gehört spielt der Stadtlautsprecher ihn für alle. Ich 1.247 (Kopfhörer, peinlich) vs Oma 3.
Twist: Omas 3 = Hochzeitslied (Stadt singt mit); Omas Klingelton = MEIN Song, über den Lautsprecher, Oma zählt mit. Keine Marken/Songtitel.
Aufruf: /usr/bin/python3 tools/jahresrueckblick1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

PINK = "#ff006e"; GOLD = "#ffd166"
txt_ = lambda x, y, s, size=60, col="#111": f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
def mz(uid, x, y, val, s=1.0, hot=None, vis=True):
    """Anzahl-Schild über dem Kopf: ab 500 pink + Note, sonst weiß"""
    n = int(val.replace(".", "")) if val.replace(".", "").isdigit() else 0
    hot = n >= 500 if hot is None else hot
    col, fg = (PINK, "#fff") if hot else ("#f8f9fa", "#111")
    wd = 90 + 64 * len(val); h = 170
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{col}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<text id="{uid}-t" x="0" y="{h/2 - 44:.0f}" text-anchor="middle" style="font:900 110px {FONT};fill:{fg}">{val}</text></g></g></g>')
def hp(uid):  # Kopfhörer (Kopf-Zubehör)
    return (f'<g id="{uid}-hp"><path d="M-104 -10 Q-104 -150 0 -150 Q104 -150 104 -10" stroke="#111" stroke-width="18" fill="none"/>'
            '<rect x="-132" y="-34" width="48" height="96" rx="16" fill="#e63946" stroke="#111" stroke-width="6"/><rect x="84" y="-34" width="48" height="96" rx="16" fill="#e63946" stroke="#111" stroke-width="6"/></g>')
def ichk(uid, start="happy", arm=("down", "down"), extra=""):
    return ich_(uid, start, arm=arm, extra=extra, head_acc=hp(uid))
def papa(uid, start="smug", arm=("down", "front")):
    return person(uid, "mann", "#3d2b1f", "#3a86ff", skin="#f2c9a5", exprs=("smug", "happy", "shock"), start=start, arm=arm)
def note(uid, x, y, s=1.0, col=PINK, ch="♪", vis=False):
    return f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) scale({s})">{txt_(0, 0, ch, 150, col)}</g>'
SPK = lambda x, y, s=1.0: (f'<g transform="translate({x} {y}) scale({s})"><rect x="-18" y="0" width="36" height="560" fill="#555" stroke="#111" stroke-width="5"/>'
                           '<rect x="-80" y="-170" width="160" height="190" rx="22" fill="#333" stroke="#111" stroke-width="6"/><circle r="52" cy="-70" fill="#adb5bd" stroke="#111" stroke-width="6"/><circle r="20" cy="-70" fill="#555"/>'
                           '<path d="M100 -110 Q160 -70 100 -30 M130 -150 Q230 -70 130 10" stroke="#ffd166" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
def crowd(n=5, y=1650, s=.6, ex="happy", arm=("up", "up"), k0=0):
    return "".join(fig(tiny(f"c{k0}{k}", k + 1, ex, arm), 90 + k * 225, y - (k % 2) * 60, s) for k in range(n))

S = {}; FX = []
# --- SPLIT (Bild 0 = Schlussbild): links ICH 1.247 (Kopfhörer), rechts OMA 3
def split(sfx):
    L = (street_bg() + fig(ichk(f"i{sfx}", "panic", arm=("down", "front")), 270, 1500, 1.15) + mz(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, "1.247", .78) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (street_bg() + fig(oma_(f"o{sfx}", "happy", arm=("front", "front")), 810, 1500, 1.15) + mz(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, "3", .85) +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["OMA"], col="#c77dff", fg="#111", size=80))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 700, 940, 180, ["AB 500 = LAUT 🔊"], col=GOLD, size=84, rot=-2))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s3 Geheimnis: Kopfhörer im Bett
S["BETT"] = (room_bg("#e0aaff", "#a98467") + '<rect x="100" y="1450" width="880" height="470" rx="30" fill="#4361ee" stroke="#111" stroke-width="10"/><rect x="100" y="1400" width="300" height="140" rx="40" fill="#fff" stroke="#111" stroke-width="8"/>' +
             fig(ichk("i3", "squint", arm=("down", "down")), 540, 1560, 1.25) + mz("z3", 540, ZY(1560, 1.25) - 10, "1.247", .8) +
             sign("pe", 800, 800, 520, 150, ["PEINLICH 😬"], col="#e63946", fg="#fff", size=70, vis=False, rot=4) + sign("bt", 800, 900, 440, 140, ["AUCH IM BETT 🛏"], col="#fff", size=50, vis=False, rot=-4))
# --- s4 Ben 499
S["BEN"] = (street_bg() + fig(person("b4", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh", "sad"), start="shock", arm=("up", "up")), 540, 1800, 1.5) +
            mz("z4", 540, ZY(1800, 1.5) - 20, "499", .9) + sign("pl", 540, 600, 800, 170, ["▶ NIE WIEDER"], col="#fff", size=80, vis=False, rot=-3))
# --- s5 Bürgermeister 512, Lautsprecher spielt
S["BGM"] = (street_bg() + SPK(160, 780) + crowd(5, 1500, .55) + fig(bgm_("m5", "happy", arm=("up", "front")), 640, 1900, 1.5) + mz("z5", 640, ZY(1900, 1.5) - 20, "512", .85) +
            note("n5a", 250, 640, 1.0) + note("n5b", 330, 520, .8, GOLD, "♫") + note("n5c", 120, 540, .9, "#4cc9f0", "♪") +
            sign("od", 270, 1250, 420, 140, ["ORDEN 🏅"], col=GOLD, size=70, vis=False, rot=4))
# --- s5b Lehrerin 603, Polonaise
S["LEHR"] = (street_bg() + SPK(160, 780) + crowd(5, 1560, .55, "laugh", ("up", "up"), 5) + fig(mara("m5b", "smug", arm=("up", "front")), 640, 1900, 1.5) + mz("z5b", 640, ZY(1900, 1.5) - 20, "603", .85) +
             note("n5d", 250, 640, 1.0) + note("n5e", 330, 520, .8, GOLD, "♫") + sign("po", 270, 1250, 460, 140, ["POLONAISE 🕺"], col=GOLD, size=64, vis=False, rot=4))
# --- s6 Oma 3: Hochzeitslied, Stadt singt
S["OMA"] = (street_bg() + crowd(5, 1560, .6, "laugh", ("up", "up"), 1) + fig(oma_("o6", "happy", arm=("front", "front")), 540, 1850, 1.5) + mz("z6", 540, ZY(1850, 1.5) - 20, "3", .9) +
            heart(200, 700, 1.0) + heart(880, 760, 1.2) + heart(300, 960, .8) + sign("hz", 540, 560, 900, 160, ["HOCHZEITSLIED 💍"], col="#fff", size=72, vis=False, rot=-3) +
            note("n6a", 120, 1000, 1.0, GOLD, "♫") + note("n6b", 960, 1050, .9))
# --- s7 Klingelton = mein Song
S["KLING"] = (street_bg() + SPK(150, 760, 1.2) + fig(oma_("o7", "grin", arm=("up", "front"), extra=PHONE_R), 770, 1900, 1.5) + fig(ichk("i7", "shock", arm=("up", "up")), 240, 1900, 1.15) +
              bubble("b7", ["📱 RING", "RING!"], 740, 760, 440, tail=(1, 1), size=70) + sign("ms", 540, 480, 900, 170, ["MEIN SONG!"], col=PINK, fg="#fff", size=100, vis=False, rot=-3) +
              note("n7a", 330, 560, 1.0) + note("n7b", 400, 420, .8, GOLD, "♫"))
# --- s8 Oma zählt mit
S["ZAEHLT"] = (street_bg() + fig(oma_("o8", "grin", arm=("down", "front")), 760, 1900, 1.5) + fig(ichk("i8", "panic", arm=("down", "down")), 240, 1900, 1.15) +
               bubble("b8", ["ICH ZÄHLE", "MIT! 😊"], 700, 760, 520, tail=(1, 1), size=64) + mz("z8", 760, ZY(1900, 1.5) - 20, "1.247", .8, vis=False) +
               sign("wd", 300, 1000, 540, 150, ["DÜNNE WÄNDE 🧱"], col="#fff", size=50, vis=False, rot=-4))
# --- s9 alle starren, Kopfhörer ab
S["STARR"] = (street_bg() + crowd(5, 1450, .6, "shock", ("down", "down"), 2) + fig(person("b9", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("laugh", "smug"), start="laugh", arm=("hip", "hip")), 900, 1900, 1.0) +
              fig(ichk("i9", "panic", arm=("up", "up")), 400, 1900, 1.5) + sign("st", 540, 560, 840, 170, ["ALLE STARREN 👀"], col="#fff", size=76, vis=False, rot=-3))
# --- s9b Stadt singt mit
S["SING"] = (street_bg() + crowd(5, 1450, .6, "laugh", ("up", "up"), 7) + fig(oma_("o9b", "happy", arm=("up", "front")), 800, 1900, 1.4) + fig(ich_("i9b", "panic", arm=("down", "down")), 330, 1900, 1.4) +
             mz("z9b", 330, ZY(1900, 1.4) - 20, "1.247", .8) + note("n9a", 120, 900, 1.0) + note("n9b", 960, 860, .9, GOLD, "♫") + note("n9c", 540, 800, 1.0, "#4cc9f0") +
             sign("zm", 540, 640, 860, 160, ["ZUM 2. MAL 🔁"], col="#fff", size=72, vis=False, rot=-3))
# --- s10 Papa: nächster Song
S["PAPA"] = (street_bg() + SPK(150, 760, 1.2) + fig(papa("p10"), 700, 1900, 1.5) + mz("z10", 700, ZY(1900, 1.5) - 20, "4.200", .85) + fig(ichk("i10", "shock", arm=("up", "up")), 220, 1900, 1.0) +
             sign("pp", 700, 1990, 400, 110, ["PAPA"], col="#3a86ff", fg="#fff", size=70) + sign("ns", 540, 650, 900, 170, ["NÄCHSTER SONG 🔊"], col=GOLD, size=76, vis=False, rot=3) +
             note("n10a", 330, 560, 1.0) + note("n10b", 400, 420, .8, GOLD, "♫"))
S["FRAGE"] = (street_bg() + fig(oma_("o11", "grin", arm=("down", "front")), 830, 1880, 1.0) + fig(ichk("i11", "happy", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 820, 980, 330, ["WIE OFT HAST DU", "DEINEN SONG GEHÖRT?"], col="#fff", size=70))
S["CTA"] = (street_bg() + fig(ichk("i12", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1+s2: Split ab 0,0 s
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#lma-in", { scale: 1.06, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }, .3);')
ts1 = w("s1", "Stadtlautsprecher") - .15; cut(ts1, 540, 760, 1.25); FX += [("blips", ts1, .3, 1.0)]
tf1 = w("s1", "Für") - .15; cut(tf1, 540, 960, 1.0); FX += [("chime", tf1, .4, .5)]
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2)});'); cut(t2, 270, 1000, 1.3); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "tausendzweihundertsiebenundvierzig") + .1, .4, .4)]
tko = w("s2", "Kopfhörern") - .1; cut(tko, 270, 800, 1.45); FX += [("tick", tko, .4, .5)]
tom2 = w("s2", "Oma") - .15; cut(tom2, 810, 1000, 1.3); FX += [("swoosh", tom2, .4, .4), ("chime", w("s2", "dreimal"), .4, .5)]
cut(w("s2", "dreimal") + .7, 540, 960, 1.0)
# s3 Geheimnis
t3 = t["s3"]; cut(t3, 540, 1250, 1.0); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#pe", { opacity: 0 }, 0); tl.set("#bt", { opacity: 0 }, 0);')
tpe = w("s3", "peinlich") - .15; pop("#pe", tpe, .3, "50% 50%"); cut(tpe, 700, 1000, 1.25); FX += [("hit", tpe + .1, .7, .6)]; shake(tpe + .1, 8, 12)
tbt = w("s3", "Bett") - .2; hide("#pe", tbt - .05, .05); pop("#bt", tbt, .3, "50% 50%"); cut(tbt, 400, 1150, 1.2); FX += [("boing", tbt, .4, .3)]
# s4 Ben
t4 = t["s4"]; cut(t4, 540, 1250, 1.1); FX += [("whoosh", t4, .3, .4)]
J.append('tl.set("#pl", { opacity: 0 }, 0);'); tpl = w("s4", "Play") - .3; pop("#pl", tpl, .3, "50% 50%"); cut(tpl, 540, 900, 1.3); FX += [("boing", tpl, .4, .3)]
J.append(f'tl.to("#z4-in", {{ scale: 1.1, transformOrigin: "50% 50%", duration: .15, yoyo: true, repeat: 5 }}, {F(w("s4", "vierhundertneunundneunzig"))});')
# s5 Bürgermeister
t5 = t["s5"]; cut(t5, 640, 1250, 1.1); FX += [("whoosh", t5, .3, .4)]
tdr = w("s5", "dröhnt") - .1; cut(tdr, 250, 900, 1.25); FX += [("blips", tdr, .35, 1.2)]
for k, nid in enumerate(("n5a", "n5b", "n5c")): J.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: -160, duration: .8, repeat: 5, ease: "power1.out", immediateRender: false }}, {F(tdr + k * .25)});')
J.append('tl.set("#od", { opacity: 0 }, 0);'); tor = w("s5", "Orden") - .15; pop("#od", tor, .3, "50% 50%"); cut(tor, 640, 1100, 1.25); FX += [("chime", tor, .5, .6)]
tta = w("s5", "tanzen") - .1; J.append(f'tl.to("#m5", {{ y: -30, duration: .2, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(tta)});')
# s5b Lehrerin
t5b = t["s5b"]; cut(t5b, 640, 1250, 1.1); FX += [("whoosh", t5b, .3, .4)]
for k, nid in enumerate(("n5d", "n5e")): J.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: -160, duration: .8, repeat: 5, ease: "power1.out", immediateRender: false }}, {F(t5b + .3 + k * .25)});')
J.append('tl.set("#po", { opacity: 0 }, 0);'); tpo = w("s5b", "Polonaise") - .15; pop("#po", tpo, .3, "50% 50%"); cut(tpo, 400, 1250, 1.2); FX += [("boing", tpo, .4, .3)]
# s6 Oma
t6 = t["s6"]; cut(t6, 540, 1250, 1.1); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#hz", { opacity: 0 }, 0);'); thz = w("s6", "Hochzeitslied") - .15; pop("#hz", thz, .3, "50% 50%"); cut(thz, 540, 1000, 1.2); FX += [("chime", thz, .5, .6)]
tsi = w("s6", "summt") - .1; cut(tsi, 540, 1250, 1.0)
for k, nid in enumerate(("n6a", "n6b")): J.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: -200, duration: .9, repeat: 4, ease: "power1.out", immediateRender: false }}, {F(tsi + k * .4)});')
tsg = w("s6", "singt") - .15; cut(tsg, 540, 1400, 1.15); FX += [("pop", tsg, .45, .3)]
# s7 Klingelton
t7 = t["s7"]; cut(t7, 770, 1250, 1.2); FX += [("whoosh", t7, .3, .4)]
J.append('tl.set("#b7", { opacity: 0 }, 0); tl.set("#ms", { opacity: 0 }, 0);')
tkl = w("s7", "klingelt") - .1; pop("#b7", tkl, .25, "50% 50%"); FX += [("tick", tkl, .6, .5), ("tick", tkl + .3, .6, .5), ("tick", tkl + .6, .6, .5)]; wobble("#o7", tkl, 5, 3)
tms = w("s7", "Song") - .3; hide("#b7", tms - .05, .05); pop("#ms", tms, .3, "50% 50%"); cut(tms, 540, 900, 1.2); FX += [("hit", tms + .1, .8, .7)]; shake(tms + .1, 8, 14)
for k, nid in enumerate(("n7a", "n7b")): J.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: -160, duration: .7, repeat: 5, ease: "power1.out", immediateRender: false }}, {F(tms + k * .25)});')
tvo = w("s7", "Lautstärke") - .1; cut(tvo, 300, 1000, 1.35); FX += [("blips", tvo, .35, 1.2)]
# s8 Oma zählt mit
t8 = t["s8"]; cut(t8, 760, 1100, 1.2); FX += [("whoosh", t8, .3, .4)]
J.append('tl.set("#b8", { opacity: 0 }, 0); tl.set("#z8", { opacity: 0 }, 0); tl.set("#wd", { opacity: 0 }, 0);')
tzm = w("s8", "ich") - .1; pop("#b8", w("s8", "Schatz") - .15, .25, "50% 50%"); cut(tzm, 700, 1000, 1.3); FX += [("pop", w("s8", "Schatz") - .15, .45, .3)]
t1k = w("s8", "tausendzweihundertsiebenundvierzig") - .15; hide("#b8", t1k - .05, .05); pop("#z8", t1k, .3, "50% 50%"); cut(t1k, 760, 1000, 1.3); FX += [("klong", t1k + .1, .5, .6)]
twd = w("s8", "Wände") - .2; pop("#wd", twd, .3, "50% 50%"); cut(twd, 400, 1150, 1.2); FX += [("boing", twd, .4, .3)]; expr("i8", "panic", "shock", twd)
# s9 Alle starren
t9 = t["s9"]; cut(t9, 540, 1250, 1.0); FX += [("whoosh", t9, .3, .4)]
J.append('tl.set("#st", { opacity: 0 }, 0);'); tst = w("s9", "starrt") - .15; pop("#st", tst, .3, "50% 50%"); cut(tst, 540, 1000, 1.2); FX += [("hit", tst + .1, .6, .6)]
tbn = w("s9", "Ben") - .1; hide("#st", tbn - .05, .05); cut(tbn, 900, 1300, 1.5); FX += [("swoosh", tbn, .4, .4)]; wobble("#b9", tbn, 7, 4)
tab = w("s9", "ab") - .2; cut(tab, 400, 1000, 1.5); FX += [("riser", tab, .3, 1.0), ("pop", tab + .6, .5, .3)]; J.append(f'tl.set("#i9-hp", {{ opacity: 0 }}, {F(tab + .6)});')
# s9b Stadt singt
t9b = t["s9b"]; cut(t9b, 540, 1250, 1.0); FX += [("whoosh", t9b, .3, .4)]
J.append('tl.set("#zm", { opacity: 0 }, 0);'); tzw = w("s9b", "zweiten") - .15; pop("#zm", tzw, .3, "50% 50%"); cut(tzw, 540, 1000, 1.2); FX += [("hit", tzw + .1, .6, .6)]
tsg9 = w("s9b", "singt") - .3; hide("#zm", tsg9 - .05, .05); cut(tsg9, 540, 1250, 1.1); FX += [("chime", tsg9, .5, .6)]
for k, nid in enumerate(("n9a", "n9b", "n9c")): J.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: -200, duration: .8, repeat: 4, ease: "power1.out", immediateRender: false }}, {F(tsg9 + k * .25)});')
# s10 Papa
t10 = t["s10"]; cut(t10, 540, 1000, 1.0); FX += [("whoosh", t10, .3, .4), ("glitch", t10 + .2, .35, .4)]
tpa = w("s10", "Papa") - .15; cut(tpa, 700, 1250, 1.25); FX += [("swoosh", tpa, .4, .4)]
J.append('tl.set("#ns", { opacity: 0 }, 0);'); tns = w("s10", "nächste") - .15; pop("#ns", tns, .3, "50% 50%")
tvi = w("s10", "viertausendzweihundert") - .15; cut(tvi, 700, 800, 1.35); FX += [("klong", tvi + .2, .6, .6), ("hit", tvi + .2, .6, .6)]; shake(tvi + .2, 8, 12)
for k, nid in enumerate(("n10a", "n10b")): J.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: -160, duration: .7, repeat: 5, ease: "power1.out", immediateRender: false }}, {F(tvi + k * .25)});')
# s11 Frage
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); cam(t11 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t11, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t11 + .2)});')
# s12 CTA
t12 = t["s12"]; cut(t12, 540, 960, 1.0); FX += [("whoosh", t12, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t12 + .3)});')
tdn = w("s12", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, t["s3"]), ("BETT", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("BGM", t["s5"], t["s5b"]), ("LEHR", t["s5b"], t["s6"]), ("OMA", t["s6"], t["s7"]), ("KLING", t["s7"], t["s8"]), ("ZAEHLT", t["s8"], t["s9"]),
        ("STARR", t["s9"], t["s9b"]), ("SING", t["s9b"], t["s10"]), ("PAPA", t["s10"], t["s11"]), ("FRAGE", t["s11"], t["s12"]), ("CTA", t["s12"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; P_ = "<span style='color:#ff8fc7'>"; X = "</span>"
OBEN = [(0, f"AB 500 = {P_}LAUT{X} 🔊"), (t["s2"], f"ICH: {P_}1.247{X} | OMA: 3"), (t["s3"], "MEIN GEHEIMNIS 😬"), (t["s4"], f"KUMPEL BEN: {R}499{X} 😰"), (t["s5"], f"BÜRGERMEISTER: {P_}512{X} 🏅"),
        (t["s5b"], f"LEHRERIN: {P_}603{X} 🕺"), (t["s6"], "OMA: 3 · HOCHZEITSLIED 💍"), (t["s7"], "OMAS KLINGELTON 📱"), (t["s8"], "OMA ZÄHLT MIT 😳"), (t["s9"], "ALLE STARREN 👀"), (t["s9b"], "STADT SINGT MIT 🎶"), (t["s10"], f"PAPA: {P_}4.200{X} 😱"),
        (t["s11"], "DEINE ZAHL 👇"), (t["s12"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"LAUT", "FÜNFHUNDERT", "STADTLAUTSPRECHER", "LAUTSPRECHER", "LIEBLINGSSONG", "KOPFHÖRER", "KOPFHÖRERN", "PEINLICH", "ORDEN", "HOCHZEITSLIED", "KLINGELTON", "SONG", "OMA", "PAPA", "DREIMAL", "DREI",
       "BÜRGERMEISTER", "TEIL", "ZWEI", "ZAHL", "ZÄHLE", "WÄNDE", "DÜNN", "NÄCHSTE", "PLAY", "STARRT"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

CAPTOP = {k: 1560 for k, _, _ in sets}; CAPTOP.update({"FRAGE": 1180, "CTA": 1040, "LOOP": 1440, "SPLIT": 1560})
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
