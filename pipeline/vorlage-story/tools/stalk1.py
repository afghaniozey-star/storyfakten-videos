"""STORY „In dieser Stadt …“ – „Stalk-Stadt“, TEIL 1: Wer ab 3 Jahren im Profil zurückscrollt, bekommt ein Herz an der Hand, das bei Berührung echt liked.
Ich 212 Wochen (heimlich Cousinen-/Ex-Profile) vs Cousine 2 Wochen. Twist: Das Herz auf MEINEM Daumen gehört schon der Cousine, ihr Handy lag extra offen.
Aufruf: /usr/bin/python3 tools/stalk1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

PINK = "#ff006e"; GOLD = "#ffd166"
txt_ = lambda x, y, s, size=60, col="#111": f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
def mz(uid, x, y, val, s=1.0, hot=False, vis=True):
    """Wochen-Schild über dem Kopf: ab 156 Wochen (3 Jahre) pink, sonst weiß"""
    col, fg = (PINK, "#fff") if hot else ("#f8f9fa", "#111")
    wd = 90 + 64 * len(val); h = 170
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{col}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<text id="{uid}-t" x="0" y="{h/2 - 44:.0f}" text-anchor="middle" style="font:900 110px {FONT};fill:{fg}">{val}</text></g></g></g>')
def ichp(uid, start="happy", arm=("down", "down"), extra=""):
    return ich_(uid, start, arm=arm, extra=extra)
def cousine(uid, start="neutral", arm=("down", "down")):
    return mara(uid, start, arm=arm)
def herz(uid, x, y, s=1.0, vis=False, label=""):
    lab = f'<text x="0" y="12" text-anchor="middle" style="font:900 34px {FONT};fill:#fff">{label}</text>' if label else ""
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) scale({s})"><path d="M0 40 L-60 -20 Q-90 -60 -50 -80 Q-15 -90 0 -55 Q15 -90 50 -80 Q90 -60 60 -20 Z" fill="#ff006e" stroke="#111" stroke-width="6"/>'
            f'<path d="M-52 -50 Q-40 -66 -26 -62" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>{lab}</g>')
def daumen(x, y, s=1.0, rot=-8):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-120" y="-40" width="240" height="600" rx="40" fill="#e9b88f" stroke="#111" stroke-width="8"/>'
            '<rect x="-120" y="-640" width="240" height="640" rx="120" fill="#f2c9a5" stroke="#111" stroke-width="8"/><rect x="-80" y="-560" width="160" height="150" rx="60" fill="#fde4d0" stroke="#111" stroke-width="5"/></g>')
def handy(x, y, s=1.0, rot=0, inner="", col="#8ecae6"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-190" y="-340" width="380" height="680" rx="44" fill="#222" stroke="#111" stroke-width="8"/>'
            f'<rect x="-166" y="-300" width="332" height="600" rx="20" fill="{col}"/>{inner}</g>')
def crowd(n=5, y=1650, s=.6, ex="happy", arm=("up", "up"), k0=0):
    return "".join(fig(tiny(f"c{k0}{k}", k + 1, ex, arm), 90 + k * 225, y - (k % 2) * 60, s) for k in range(n))

S = {}; FX = []
# --- SPLIT (Bild 0 = Schlussbild): links ICH 212 Wochen, rechts COUSINE 2 Wochen
def split(sfx):
    L = (street_bg() + fig(ichp(f"i{sfx}", "determined", arm=("down", "front"), extra=PHONE_R), 270, 1500, 1.15) + mz(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, "212", .8, hot=True) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (street_bg() + fig(cousine(f"o{sfx}", "neutral", arm=("front", "front")), 810, 1500, 1.15) + mz(f"zo{sfx}", 810, ZY(1500, 1.15) - 20, "2", .85) +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["COUSINE"], col="#c77dff", fg="#111", size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>' +
            sign(f"lm{sfx}", 540, 400, 960, 180, ["AB 3 JAHRE = HERZ"], col=GOLD, size=84, rot=-2) +
            sign(f"wo{sfx}", 540, 1840, 760, 90, ["WOCHEN ZURÜCKGESCROLLT"], col="#fff", size=40))
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s3 heimlich unter der Decke
S["BETT"] = (room_bg("#3c096c", "#5a189a") + '<rect x="100" y="1450" width="880" height="470" rx="30" fill="#4361ee" stroke="#111" stroke-width="10"/><rect x="100" y="1400" width="300" height="140" rx="40" fill="#fff" stroke="#111" stroke-width="8"/>' +
             fig(ichp("i3", "squint", arm=("down", "front"), extra=PHONE_R), 540, 1560, 1.25) +
             sign("hm", 540, 700, 700, 160, ["HEIMLICH 🤫"], col="#e63946", fg="#fff", size=84, vis=False, rot=-3) + sign("dk", 540, 880, 760, 150, ["UNTER DER DECKE"], col="#fff", size=62, vis=False, rot=3) +
             sign("ex", 800, 1200, 420, 120, ["EX 💔"], col="#fff", size=64, vis=False, rot=5))
# --- s4 Ben 155 -> 156
S["BEN"] = (street_bg() + fig(person("b4", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh", "sad"), start="shock", arm=("up", "up")), 540, 1800, 1.5) +
            mz("z4", 540, ZY(1800, 1.5) - 20, "155", .9) + sign("fe", 540, 520, 900, 170, ["EINE WOCHE FEHLT!"], col="#fff", size=80, vis=False, rot=-3) + herz("h4", 800, 1100, 1.8))
# --- s5 Bürgermeister 250, Herz liked Brunnen
BRUNNEN = ('<g transform="translate(230 1500)"><ellipse cx="0" cy="40" rx="220" ry="40" fill="#000" opacity=".2"/><rect x="-200" y="-60" width="400" height="100" rx="30" fill="#adb5bd" stroke="#111" stroke-width="7"/>'
           '<rect x="-24" y="-260" width="48" height="210" fill="#ced4da" stroke="#111" stroke-width="6"/><path d="M-110 -180 Q0 -330 110 -180" stroke="#4cc9f0" stroke-width="14" fill="none"/><rect x="-170" y="-40" width="340" height="40" fill="#4cc9f0" opacity=".8"/></g>')
S["BGM"] = (street_bg() + BRUNNEN + fig(bgm_("m5", "smug", arm=("up", "front")), 700, 1900, 1.5) + mz("z5", 700, ZY(1900, 1.5) - 20, "250", .85, hot=True) +
            herz("h5", 230, 1000, 1.6) + sign("od", 270, 1250, 420, 140, ["ORDEN 🏅"], col=GOLD, size=70, vis=False, rot=4) + sign("bu", 270, 640, 440, 120, ["BRUNNEN"], col="#fff", size=64, vis=False, rot=-3))
# --- s6 Cousine 2 Wochen, kein Herz
S["COUS"] = (street_bg() + fig(cousine("m6", "neutral", arm=("down", "front")), 540, 1850, 1.5) + mz("z6", 540, ZY(1850, 1.5) - 20, "2", .9) +
             sign("kh", 540, 560, 900, 160, ["KEIN HERZ 🤷"], col="#fff", size=80, vis=False, rot=-3))
# --- s7 Daumen kribbelt, Herz erscheint
S["DAUM"] = (room_bg("#ffd6e8", "#c8a27c") + daumen(540, 1500, 1.25, -6) + herz("h7", 540, 1020, 2.2) +
             sign("st", 540, 420, 900, 160, ["ICH BIN STOLZ 😌"], col="#fff", size=76, vis=False, rot=-3))
# --- s8 Handy: Herz liked Cousinen-Foto von vor 4 Jahren
S["LIKE"] = (room_bg("#caf0f8", "#c8a27c") +
             handy(540, 1000, 1.35, 0, inner=fig(cousine("m8", "smug", arm=("down", "up")), 0, 260, .5) + txt_(0, -240, "COUSINE · VOR 4 JAHREN", 21, "#111")) +
             daumen(840, 1750, .7, 18) + herz("h8", 760, 1230, 1.5) + herz("h8b", 540, 640, 2.4) +
             sign("gl", 540, 330, 900, 160, ["GELIKED!"], col=PINK, fg="#fff", size=100, vis=False, rot=-3))
# --- s9 alle starren
S["STARR"] = (street_bg() + crowd(5, 1450, .6, "shock", ("down", "down"), 2) + fig(person("b9", "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("laugh", "smug"), start="laugh", arm=("hip", "hip")), 900, 1900, 1.0) +
              fig(ichp("i9", "panic", arm=("up", "up")), 400, 1900, 1.5) + sign("st9", 540, 560, 840, 170, ["ALLE STARREN 👀"], col="#fff", size=76, vis=False, rot=-3) +
              sign("bs", 540, 800, 900, 190, ["ICH 💗 COUSINE (2022)"], col=GOLD, size=60, vis=False, rot=2))
# --- s9b Twist: Herz trägt ihren Namen, Handy lag extra offen
S["TWIST"] = (room_bg("#ffe5ec", "#c8a27c") + daumen(330, 1560, 1.1, -8) + herz("h9", 330, 1150, 2.0, vis=True, label="MARA") +
              handy(790, 1150, .9, 8, inner=txt_(0, -150, "MARA", 60, "#111") + txt_(0, -70, "🔓 OFFEN", 52, "#2dc653") + herz("h9p", 0, 120, 1.0, vis=True)) +
              fig(cousine("m9", "smug", arm=("down", "front")), 840, 1900, .8) +
              sign("ih", 540, 420, 900, 160, ["IHR NAME! 😱"], col=PINK, fg="#fff", size=84, vis=False, rot=-3) + sign("of", 540, 620, 900, 150, ["HANDY EXTRA OFFEN"], col="#fff", size=60, vis=False, rot=3))
# --- s10 Cousine grinst
S["GRIN"] = (street_bg() + fig(cousine("m10", "smug", arm=("down", "front")), 780, 1900, 1.5) + fig(ichp("i10", "panic", arm=("up", "up")), 240, 1900, 1.15) +
             mz("z10", 780, ZY(1900, 1.5) - 20, "2", .85) + herz("h10", 240, 1000, 1.2) +
             sign("lk", 540, 520, 940, 170, ["DEIN DAUMEN LIKED FÜR MICH 😏"], col="#fff", size=50, vis=False, rot=-3))
S["FRAGE"] = (street_bg() + fig(cousine("o11", "smug", arm=("down", "front")), 830, 1880, 1.0) + fig(ichp("i11", "happy", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 820, 980, 330, ["WIE VIELE JAHRE", "SCROLLST DU MAX. ZURÜCK?"], col="#fff", size=64))
S["CTA"] = (street_bg() + fig(ichp("i12", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col=GOLD, size=54))

# ---------- Zeitplan ----------
HID = lambda *ids: J.append("".join(f'tl.set("#{i}", {{ opacity: 0 }}, 0);' for i in ids))
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1+s2: Split ab 0,0 s, Zahlengrenze gesprochen "Ab drei Jahren"
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#lma-in", { scale: 1.06, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 7 }, .3);')
ts1 = w("s1", "Wer") - .15; cut(ts1, 540, 760, 1.2); FX += [("blips", ts1, .3, 1.0)]
tf1 = w("s1", "liked") - .2; cut(tf1, 540, 1000, 1.15); FX += [("chime", tf1, .4, .5)]
t2 = t["s2"]; J.append(f'tl.set("#lma", {{ opacity: 0 }}, {F(t2)});'); cut(t2, 270, 1000, 1.3); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "zweihundertzwölf") + .1, .4, .4)]
tom2 = w("s2", "Cousine") - .15; cut(tom2, 810, 1000, 1.3); FX += [("swoosh", tom2, .4, .4), ("chime", w("s2", "Wochen", 2), .4, .5)]
cut(w("s2", "Wochen", 2) + .7, 540, 960, 1.0)
# s3 heimlich
t3 = t["s3"]; cut(t3, 540, 1250, 1.0); FX += [("whoosh", t3, .3, .4)]; HID("hm", "dk", "ex")
thm = w("s3", "heimlich") - .15; pop("#hm", thm, .3, "50% 50%"); cut(thm, 540, 1000, 1.25); FX += [("hit", thm + .1, .6, .5)]; shake(thm + .1, 6, 10)
tex = w("s3", "Ex") - .15; pop("#ex", tex, .3, "50% 50%"); cut(tex, 700, 1100, 1.2); FX += [("boing", tex, .4, .3)]
tdk = w("s3", "Decke") - .2; hide("#hm", tdk - .05, .05); pop("#dk", tdk, .3, "50% 50%"); cut(tdk, 540, 1250, 1.3); FX += [("boing", tdk, .4, .3)]
# s4 Ben
t4 = t["s4"]; cut(t4, 540, 1250, 1.1); FX += [("whoosh", t4, .3, .4)]; HID("fe", "h4")
tfe = w("s4", "fehlt") - .35; pop("#fe", tfe, .3, "50% 50%"); cut(tfe, 540, 800, 1.25); FX += [("hit", tfe + .1, .5, .5)]
tzi = w("s4", "zittert") - .1; wobble("#b4", tzi, 7, 4)
tdi = w("s4", "Ding") - .1; hide("#fe", tdi - .05, .05); pop("#h4", tdi, .3, "50% 50%"); cut(tdi, 700, 1100, 1.3); FX += [("chime", tdi, .5, .6)]; settext("z4-t", tdi, "156", "155")
J.append(f'tl.to("#z4-in", {{ scale: 1.1, transformOrigin: "50% 50%", duration: .15, yoyo: true, repeat: 5 }}, {F(tdi)});'); expr("b4", "shock", "happy", tdi)
# s5 Bürgermeister
t5 = t["s5"]; cut(t5, 640, 1250, 1.1); FX += [("whoosh", t5, .3, .4)]; HID("h5", "od", "bu")
tbr = w("s5", "Stadtbrunnen") - .15; pop("#bu", tbr, .3, "50% 50%"); pop("#h5", w("s5", "liked") - .1, .3, "50% 50%"); cut(tbr, 300, 1000, 1.3); FX += [("pop", tbr, .45, .3), ("chime", w("s5", "liked"), .4, .5)]
tor = w("s5", "Orden") - .15; hide("#bu", tor - .05, .05); pop("#od", tor, .3, "50% 50%"); cut(tor, 400, 1150, 1.25); FX += [("chime", tor, .5, .6)]
# s6 Cousine
t6 = t["s6"]; cut(t6, 540, 1250, 1.1); FX += [("whoosh", t6, .3, .4)]; HID("kh")
tkh = w("s6", "Kein") - .15; pop("#kh", tkh, .3, "50% 50%"); cut(tkh, 540, 1000, 1.2); FX += [("boing", tkh, .4, .3)]
tlc = w("s6", "lächelt") - .1; expr("m6", "neutral", "smug", tlc); cut(tlc, 540, 1300, 1.3)
# s7 Daumen
t7 = t["s7"]; cut(t7, 540, 1300, 1.0); FX += [("whoosh", t7, .3, .4)]; HID("h7", "st")
tdg = w("s7", "Ding") - .1; pop("#h7", tdg, .35, "50% 50%"); cut(tdg, 540, 1050, 1.3); FX += [("chime", tdg, .6, .6), ("hit", tdg + .1, .5, .5)]; shake(tdg + .1, 6, 10)
J.append(f'tl.to("#h7", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 7 }}, {F(tdg + .4)});')
tst = w("s7", "stolz") - .2; pop("#st", tst, .3, "50% 50%"); cut(tst, 540, 600, 1.15); FX += [("boing", tst, .4, .3)]
# s8 Like
t8 = t["s8"]; cut(t8, 540, 1000, 1.0); FX += [("whoosh", t8, .3, .4)]; HID("h8", "h8b", "gl")
tbe = w("s8", "berühre") - .1; pop("#h8", tbe, .3, "50% 50%"); cut(tbe, 760, 1250, 1.3); FX += [("tick", tbe, .5, .4)]
tli = w("s8", "liked") - .15; hide("#h8", tli - .05, .05); pop("#h8b", tli, .3, "50% 50%"); pop("#gl", tli + .05, .3, "50% 50%"); cut(tli, 540, 800, 1.2); FX += [("pop", tli, .6, .3), ("hit", tli + .1, .6, .5)]; shake(tli + .1, 6, 10)
tvv = w("s8", "vor") - .15; hide("#h8b", tvv - .05, .05); hide("#gl", tvv - .05, .05); cut(tvv, 540, 900, 1.5); FX += [("klong", tvv + .3, .5, .6)]
# s9 alle starren
t9 = t["s9"]; cut(t9, 540, 1250, 1.0); FX += [("whoosh", t9, .3, .4)]; HID("st9", "bs")
tsr = w("s9", "starrt") - .15; pop("#st9", tsr, .3, "50% 50%"); cut(tsr, 540, 1000, 1.2); FX += [("hit", tsr + .1, .6, .6)]
tbi = w("s9", "Bildschirm") - .15; hide("#st9", tbi - .05, .05); pop("#bs", tbi, .3, "50% 50%"); cut(tbi, 540, 800, 1.2); FX += [("pop", tbi, .45, .3)]
tbn = w("s9", "Ben") - .1; hide("#bs", tbn - .05, .05); cut(tbn, 900, 1300, 1.5); FX += [("swoosh", tbn, .4, .4)]; wobble("#b9", tbn, 7, 4)
# s9b Twist
t9b = t["s9b"]; cut(t9b, 540, 1250, 1.0); FX += [("whoosh", t9b, .3, .4), ("glitch", t9b + .2, .35, .4)]; HID("ih", "of")
tih = w("s9b", "Namen") - .2; pop("#ih", tih, .3, "50% 50%"); cut(tih, 330, 1150, 1.5); FX += [("hit", tih + .1, .8, .7)]; shake(tih + .1, 8, 14)
tgh = w("s9b", "gehörte") - .15; cut(tgh, 540, 1100, 1.1); FX += [("swoosh", tgh, .4, .4)]
tof = w("s9b", "offen") - .3; hide("#ih", tof - .05, .05); pop("#of", tof, .3, "50% 50%"); cut(tof, 790, 1150, 1.4); FX += [("klong", tof + .1, .6, .6)]
# s10 Cousine grinst
t10 = t["s10"]; cut(t10, 780, 1250, 1.2); FX += [("whoosh", t10, .3, .4)]; HID("lk", "h10")
tgr = w("s10", "grinst") - .15; cut(tgr, 780, 1000, 1.35); FX += [("swoosh", tgr, .4, .4)]
tdm = w("s10", "Daumen") - .15; pop("#lk", tdm, .3, "50% 50%"); pop("#h10", tdm + .1, .3, "50% 50%"); cut(tdm, 540, 900, 1.2); FX += [("hit", tdm + .1, .6, .6), ("chime", tdm + .1, .4, .5)]; shake(tdm + .1, 8, 12)
# s11 Frage
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); cam(t11 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t11, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t11 + .2)});')
# s12 CTA
t12 = t["s12"]; cut(t12, 540, 960, 1.0); FX += [("whoosh", t12, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t12 + .3)});')
tdn = w("s12", "Fortsetzung") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, t["s3"]), ("BETT", t["s3"], t["s4"]), ("BEN", t["s4"], t["s5"]), ("BGM", t["s5"], t["s6"]), ("COUS", t["s6"], t["s7"]), ("DAUM", t["s7"], t["s8"]), ("LIKE", t["s8"], t["s9"]),
        ("STARR", t["s9"], t["s9b"]), ("TWIST", t["s9b"], t["s10"]), ("GRIN", t["s10"], t["s11"]), ("FRAGE", t["s11"], t["s12"]), ("CTA", t["s12"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; P_ = "<span style='color:#ff8fc7'>"; X = "</span>"
OBEN = [(0, f"AB 3 JAHRE = {P_}HERZ{X} ❤"), (t["s2"], f"ICH: {P_}212{X} | COUSINE: 2 WOCHEN"), (t["s3"], "MEIN GEHEIMNIS 😬"), (t["s4"], f"KUMPEL BEN: {R}155{X} 😰"), (t["s5"], f"BÜRGERMEISTER: {P_}250{X} 🏅"),
        (t["s6"], "COUSINE: 2 WOCHEN 🤷"), (t["s7"], "MEIN HERZ ❤"), (t["s8"], "DAS HERZ LIKED 😳"), (t["s9"], "ALLE STARREN 👀"), (t["s9b"], "DER TWIST 😱"), (t["s10"], "COUSINE GRINST 😏"),
        (t["s11"], "DEINE ZAHL 👇"), (t["s12"], "SCHREIB „TEIL 2“ 👇")]
HOT = {"JAHREN", "HERZ", "DREI", "HAND", "LIKED", "ZURÜCKSCROLLT", "HEIMLICH", "EX", "DECKE", "FEHLT", "DING", "ORDEN", "BRUNNEN", "STADTBRUNNEN", "DAUMEN", "COUSINE", "NAMEN", "OFFEN", "WOCHEN",
       "TEIL", "ZWEI", "ZAHL", "JAHRE", "MAXIMAL", "STARRT", "BÜRGERMEISTER", "STOLZ"}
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
