"""STORY „In dieser Stadt …“ – „Winter-Arc-Stadt“, TEIL 1: Ab 5 Tagen Training wächst ein Muskel über dem Kopf, bei Abbruch steht wieder 0 da.
Aufruf: /usr/bin/python3 tools/winter1.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

GRN = "#2dc653"
# ---------- Winter-Hintergrund, Muskel-Symbol, Tage-Schild ----------
def muskel(uid, x, y, s=1.0, vis=True, cross=False):
    X = ('<path d="M-60 -60 L60 60 M60 -60 L-60 60" stroke="#e63946" stroke-width="22" stroke-linecap="round"/>' if cross else "")
    sk = "#f2b27a"
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) scale({s})"><g id="{uid}-in">'
            f'<path d="M-80 50 H30 L52 -40" stroke="#111" stroke-width="64" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-80 50 H30 L52 -40" stroke="{sk}" stroke-width="48" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="-8" cy="14" r="42" fill="{sk}" stroke="#111" stroke-width="7"/><path d="M-26 8 Q-8 -6 10 8" stroke="#c9885a" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<rect x="28" y="-110" width="58" height="56" rx="16" fill="{sk}" stroke="#111" stroke-width="7"/>' + X + '</g></g>')
def tage(uid, x, y, n, s=1.0, label="TAGE", vis=True, muscle=True):
    ns = str(n); big = isinstance(n, int) and n >= 5
    wd = 150 + 70 * len(ns) + 40; h = 200
    mus = muskel(f"{uid}-m", 0, -h / 2 - 80, .9) if (big and muscle) else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">{mus}'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{GRN if big else "#fff"}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect id="{uid}-w" x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect id="{uid}-g" opacity="{1 if big else 0}" x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{GRN}" stroke="#111" stroke-width="8"/>'
            f'{txt(0, -h / 2 + 52, label, 40, "#111")}'
            f'<text id="{uid}-t" x="0" y="{h/2 - 34:.0f}" text-anchor="middle" style="font:900 130px {FONT};fill:#fff;stroke:#111;stroke-width:7px;paint-order:stroke">{ns}</text></g></g></g>')
def to_null(uid, t):  # Schild springt auf 0: grün weg, Muskel weg
    settext(f"{uid}-t", t, "0", "5"); J.append(f'tl.set("#{uid}-g", {{ opacity: 0 }}, {F(t)}); tl.set("#{uid}-m", {{ opacity: 0 }}, {F(t)});')
LAMP = '<rect x="-96" y="-92" width="192" height="24" fill="#333"/><rect x="-26" y="-100" width="52" height="42" rx="8" fill="#ffe066" stroke="#111" stroke-width="4"/><path d="M26 -80 L400 -190 L400 -10 Z" fill="#ffe066" opacity=".3"/>'
def wecker(uid, x, y, s=1.0):
    ticks = "".join(f'<rect x="-5" y="-150" width="10" height="26" fill="#111" transform="rotate({a})"/>' for a in range(0, 360, 90))
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><circle cx="-120" cy="-150" r="52" fill="#ffd166" stroke="#111" stroke-width="8"/><circle cx="120" cy="-150" r="52" fill="#ffd166" stroke="#111" stroke-width="8"/>'
            '<rect x="-110" y="140" width="40" height="50" fill="#111"/><rect x="70" y="140" width="40" height="50" fill="#111"/>'
            f'<circle r="170" fill="#fff" stroke="#111" stroke-width="12"/><circle r="140" fill="#fff" stroke="#e63946" stroke-width="10"/>{ticks}'
            '<path d="M0 0 V-100 M0 0 L60 36" stroke="#111" stroke-width="14" stroke-linecap="round"/><circle r="14" fill="#111"/></g>')
def foto_mit_wecker(uid, x, y, s=1.0, date="12.11.2019"):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><rect x="-232" y="-262" width="480" height="560" rx="10" fill="#000" opacity=".3"/>'
            '<rect x="-240" y="-270" width="480" height="560" rx="10" fill="#fff" stroke="#111" stroke-width="8"/><rect x="-210" y="-240" width="420" height="420" fill="#8ecae6" stroke="#111" stroke-width="5"/>'
            f'{wecker(uid + "w", 0, -30, .85)}<text x="190" y="165" text-anchor="end" style="font:900 44px {FONT};fill:#ff9f1c;stroke:#111;stroke-width:2px">{date}</text>'
            f'<text x="0" y="250" text-anchor="middle" style="font:900 44px {FONT};fill:#555">06:00</text></g>')
FOTOHAND = lambda uid: f'<g transform="translate(150 -500) rotate(10) scale(.22)">{foto_mit_wecker(uid, 0, 0, 1.0)}</g>'
PAPA = lambda uid, start="grin", arm=("up", "up"), extra="", exprs=("grin", "smug", "shock", "panic", "determined", "happy"): person(uid, "mann", "#3d2b1f", "#e76f51", exprs=exprs, start=start, arm=arm, extra=extra)
def sofa():
    return ('<rect x="520" y="1230" width="520" height="360" rx="30" fill="#6d597a" stroke="#111" stroke-width="8"/><rect x="480" y="1380" width="600" height="200" rx="30" fill="#8d6fa0" stroke="#111" stroke-width="8"/>'
            '<rect x="470" y="1300" width="70" height="280" rx="24" fill="#6d597a" stroke="#111" stroke-width="8"/><rect x="1020" y="1300" width="70" height="280" rx="24" fill="#6d597a" stroke="#111" stroke-width="8"/>')

S = {}; FX = []
# --- SPLIT: links ICH 2 TAGE (weiß), rechts PAPA 41 TAGE (grün + Muskel)
def split(sfx):
    L = (snowbg() + fig(ich_(f"i{sfx}", "panic", arm=("down", "front")), 270, 1500, 1.15) + tage(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, 2, .85) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (snowbg(tint="#bde0fe") + fig(PAPA(f"p{sfx}", "grin", ("up", "up")), 810, 1500, 1.15) + tage(f"zp{sfx}", 810, ZY(1500, 1.15) - 20, 41, .85) +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["PAPA"], col=GRN, fg="#111", size=80))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- NULL (s1 Ende): 5 Tage -> 0
S["NULL"] = snowbg() + fig(ich_("i0", "happy", arm=("up", "up")), 540, 1750, 1.5) + tage("z0", 540, ZY(1750, 1.5) + 40, 5, 1.0)
# --- JOGGER (s3)
NUMS = (5, 12, 7, 19, 33)
S["JOG"] = snowbg(night=True) + "".join(
    fig(person(f"j{k}", ("mann", "lena", "oma", "ich", "mia")[k], ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#e76f51")[k], ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b")[k],
               exprs=("determined",), start="determined", arm=("front", "up"), head_acc=LAMP if k % 2 == 0 else LAMP.replace("L400 -190 L400 -10", "L400 -170 L400 -30")), 130 + k * 205, 1880, .58) +
    sign(f"jn{k}", 130 + k * 205, 1450, 150, 130, [str(NUMS[k])], col=GRN, fg="#111", size=90) for k in range(5))
# --- PAUSE (s4)
S["PAUSE"] = (room_bg("#fff0db", "#c8a27c") + sofa() + fig(ich_("i4", "smug", arm=("down", "front")), 270, 1750, 1.3) + tage("z4", 270, ZY(1750, 1.3) + 10, 2, .85) +
              sign("ps", 760, 760, 640, 190, ["PAUSE 🛋"], col="#fff", size=100, rot=-4, vis=False) +
              '<g id="mo" opacity="0" transform="translate(790 1000) rotate(5)"><rect x="-190" y="-130" width="380" height="260" rx="18" fill="#fff" stroke="#111" stroke-width="8"/><rect x="-190" y="-130" width="380" height="80" rx="18" fill="#e63946" stroke="#111" stroke-width="8"/>' +
              txt(0, -68, "MONTAG", 58, "#fff") + txt(0, 70, "NÄCHSTE", 70, "#111") + '</g>')
# --- BEN (s5): Muskel passt nicht durch die Tür
S["BEN"] = (snowbg() + '<rect x="610" y="880" width="300" height="520" rx="12" fill="#6b4226" stroke="#111" stroke-width="10"/><rect x="640" y="910" width="240" height="460" fill="#3a2414"/>' +
            fig(ben("b5", "smug", arm=("up", "up")), 760, 1850, 1.5) + tage("z5", 760, ZY(1850, 1.5) + 10, 30, .85) +
            fig(ich_("i5", "squint", arm=("down", "down")), 200, 1850, 1.0) +
            sign("pn", 560, 900, 700, 170, ["PASST NICHT!"], col="#e63946", fg="#fff", size=96, vis=False, rot=-4))
# --- KRAUSE (s6)
steps = "".join(f'<rect x="{560 + k * 100}" y="{1500 - k * 110}" width="{520 - k * 100}" height="{110}" fill="#adb5bd" stroke="#111" stroke-width="6"/>' for k in range(5))
S["KRAUSE"] = (room_bg("#e9f5db", "#b08968", win=False) + steps + fig(krause_("k6", "smug", arm=("up", "front")), 300, 1800, 1.3) + tage("z6", 300, ZY(1800, 1.3) + 20, 19, .85) +
               bubble("bk", ["NEUN-", "ZEHN!"], 790, 780, 460, tail=(-1, 1), size=100) + sign("uhr", 830, 1100, 330, 150, ["5:00"], col="#111", fg="#ffd166", size=100, rot=4))
# --- OMA (s7)
NEEDLES = '<path d="M60 -340 L250 -230 M120 -350 L270 -200" stroke="#ddd" stroke-width="10" stroke-linecap="round"/><circle cx="-180" cy="-60" r="46" fill="#e63946" stroke="#111" stroke-width="6"/>'
S["OMA"] = (room_bg("#fff0db", "#c8a27c") + fig(oma_("o7", "happy", arm=("front", "front"), extra=NEEDLES), 540, 1850, 1.6) + tage("z7", 540, ZY(1850, 1.6) + 120, 60, .85) +
            sign("st", 540, 1500, 900, 170, ["STRICKEN ZÄHLT"], col="#fff", size=88, vis=False, rot=-3))
# --- PAPA Held (s8)
S["PAPA"] = (room_bg("#ffe8d6", "#c8a27c") + '<rect x="40" y="1230" width="1000" height="16" fill="#000" opacity=".15"/>' +
             '<g id="pp">' + fig(PAPA("p8", "determined", ("up", "up")), 540, 1850, 1.5) + '</g>' + tage("z8", 540, ZY(1850, 1.5) + 120, 41, .85) +
             sign("lg", 540, 1560, 860, 160, ["LIEGESTÜTZE"], col="#fff", size=96, vis=False, rot=3))
# --- KLATSCH (s9)
crowd = "".join(fig(tiny(f"q{k}", k + 2, "happy", ("up", "up")), 90 + k * 160 if k < 3 else 300 + k * 160, 1850 - (k % 2) * 40, .62) for k in range(6))
S["KLATSCH"] = (snowbg() + '<rect x="320" y="1480" width="440" height="340" fill="#ffd166" stroke="#111" stroke-width="8"/>' + txt(540, 1700, "1", 190) + crowd +
                fig(PAPA("p9", "grin", ("up", "up")), 540, 1480, 1.0) + fig(bgm_("bm9", "smug", arm=("up", "up")), 940, 1880, .9) + fig(ich_("i9", "squint", arm=("down", "down")), 130, 1880, 1.0) +
                sign("kl", 540, 560, 760, 160, ["KLATSCH!"], col="#ffd166", size=100, vis=False, rot=-3))
# --- SCHLEICH (s10)
S["SCHL"] = (room_bg("#1d2040", "#2b2d42", win=False) + '<rect x="40" y="620" width="260" height="1200" fill="#ffd166" opacity=".35"/><rect x="760" y="1250" width="280" height="500" rx="10" fill="#7f5539" stroke="#111" stroke-width="8"/>' +
             '<rect x="840" y="1130" width="120" height="120" rx="14" fill="#ffe066" stroke="#111" stroke-width="6"/>' +
             fig(ich_("i10", "determined", arm=("front", "down")), 360, 1850, 1.3) + sign("pst", 700, 700, 560, 170, ["PSSST …"], col="#fff", size=96, vis=False, rot=-3))
# --- FOTO (s11)
S["FOTO"] = ('<rect width="1080" height="1920" fill="#1d2040"/><rect y="1500" width="1080" height="420" fill="#7f5539" stroke="#111" stroke-width="8"/>' + foto_mit_wecker("ft", 540, 950, 1.35) +
             sign("j19", 540, 360, 600, 200, ["2019"], col="#e63946", fg="#fff", size=130, vis=False, rot=-4))
# --- PAPA mit Foto (s12/s13)
S["PFOTO"] = (snowbg() + fig(PAPA("p12", "smug", ("up", "front"), extra=FOTOHAND("fh")), 380, 1850, 1.5) + tage("z12", 380, ZY(1850, 1.5) + 120, 41, .85) +
              bubble("bsk", ["SAG ES", "KEINEM!"], 800, 1000, 480, tail=(-1, 1), size=90) + sign("s0", 800, 1400, 460, 170, ["SONST: 0"], col="#e63946", fg="#fff", size=90, vis=False, rot=4))
# --- ICH echt (s14/15)
S["ECHT"] = (snowbg() + fig(ich_("i14", "panic", arm=("down", "front")), 540, 1800, 1.5) + tage("z14", 540, ZY(1800, 1.5) + 120, 2, .85) +
             sign("ec", 540, 560, 760, 170, ["ECHT ✔"], col=GRN, fg="#111", size=110, vis=False, rot=-3) + muskel("nm", 800, 1020, 1.3, vis=False, cross=True))
S["FRAGE"] = (room_bg("#ffe8d6", "#c8a27c") + fig(ich_("i16", "panic", arm=("up", "up")), 250, 1880, 1.0) + fig(PAPA("p16", "smug", ("down", "front")), 830, 1880, 1.0) +
              sign("fr", 540, 820, 940, 330, ["WIE VIELE TAGE", "DURCHGEHALTEN?"], col="#fff", size=76))
S["CTA"] = (snowbg() + fig(ich_("i17", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 2“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split ICH 2 | PAPA 41 ab 0,0 s; "Bei Abbruch ... null" -> NULL
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
c1 = round(w("s1", "Bei") - .05, 2)
cut(c1, 540, 1500, 1.2); cam(c1 + .05, 540, 1450, 1.0, 1.4, "power1.out"); FX += [("whoosh", c1, .3, .4)]
tn0 = w("s1", "null") - .05; to_null("z0", tn0); FX += [("klong", tn0, .6, .6)]; shake(tn0, 8, 14)
# s2 Split
t2 = t["s2"]; cut(t2, 270, 900, 1.3); FX += [("whoosh", t2, .3, .4), ("hit", w("s2", "zwei") + .2, .4, .4)]
tpa = w("s2", "Mein") - .15; cut(tpa, 810, 900, 1.3); FX += [("swoosh", tpa, .4, .4), ("chime", w("s2", "einundvierzig"), .4, .5)]
cut(w("s2", "einundvierzig") + .7, 540, 960, 1.0)
# s3 Jogger
t3 = t["s3"]; cut(t3, 540, 1450, 1.0); cam(t3 + .05, 540, 1450, 1.3, 2.5, "none"); FX += [("whoosh", t3, .3, .4)]
for k in range(5): J.append(f'tl.to("#j{k}", {{ y: -22, duration: .22, yoyo: true, repeat: 17, ease: "sine.inOut" }}, {F(t3 + k * .06)});')
tsc = w("s3", "Schnee") - .3; cut(tsc, 300, 1500, 1.5); FX += [("blips", tsc, .3, .5)]
# s4 Geheimnis, Pause
t4 = t["s4"]; cut(t4, 400, 1250, 1.15); FX += [("whoosh", t4, .3, .4)]
tpz = w("s4", "pausiere") - .1; cut(tpz, 290, 1250, 1.3); to_null("z4", tpz + .2); FX += [("klong", tpz + .2, .6, .6)]; shake(tpz + .2, 8, 14)
J.append('tl.set("#ps", { opacity: 0 }, 0);'); pop("#ps", tpz + .1, .3, "50% 50%")
J.append('tl.set("#mo", { opacity: 0 }, 0);'); tmo = w("s4", "Montag") - .15; hide("#ps", tmo, .05); cut(tmo, 540, 1150, 1.1); pop("#mo", tmo + .05, .3, "50% 50%"); FX += [("hit", tmo + .1, .6, .5)]
# s5 Ben
t5 = t["s5"]; cut(t5, 700, 1250, 1.1); FX += [("whoosh", t5, .3, .4)]
tbm = w("s5", "Muskel") - .1; cut(tbm, 740, 1000, 1.35); FX += [("pop", tbm, .45, .3)]
J.append('tl.set("#pn", { opacity: 0 }, 0);'); tpn = w("s5", "passt") - .15; pop("#pn", tpn, .25, "50% 50%"); cut(tpn, 640, 1250, 1.2); FX += [("hit", tpn + .1, .8, .7)]; shake(tpn + .1, 8, 14)
# s6 Krause
t6 = t["s6"]; cut(t6, 540, 1150, 1.0); cam(t6 + .05, 520, 1150, 1.2, 2.5, "none"); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#bk", { opacity: 0 }, 0);'); tbk = w("s6", "laut") - .1; pop("#bk", tbk, .25, "50% 50%"); cut(tbk, 540, 1050, 1.15); FX += [("pop", tbk, .45, .3)]; expr("k6", "smug", "shock", tbk)
tfu = w("s6", "fünf") - .1; cut(tfu, 830, 1150, 1.5); FX += [("tick", tfu, .35, .5)]
# s7 Oma
t7 = t["s7"]; cut(t7, 540, 1150, 1.1); cam(t7 + .05, 540, 1150, 1.3, 2.0, "none"); FX += [("whoosh", t7, .3, .4)]
J.append('tl.set("#st", { opacity: 0 }, 0);'); tsk = w("s7", "Stricken") - .1; pop("#st", tsk, .3, "50% 50%"); cut(tsk, 540, 1250, 1.1); FX += [("boing", tsk, .4, .3)]
tkw = w("s7", "widerspricht") - .6; cut(tkw, 540, 1000, 1.25); FX += [("chime", tkw, .35, .5)]
# s8 Papa Held
t8 = t["s8"]; cut(t8, 540, 1150, 1.0); FX += [("whoosh", t8, .3, .4)]
tvd = w("s8", "einundvierzig") - .1; cut(tvd, 540, 1000, 1.3); FX += [("chime", tvd, .4, .5)]
J.append('tl.set("#lg", { opacity: 0 }, 0);'); tlg = w("s8", "Liegestütze") - .1; pop("#lg", tlg, .3, "50% 50%"); cut(tlg, 540, 1250, 1.1); FX += [("boing", tlg, .4, .3)]
J.append(f'tl.to("#pp", {{ y: 40, duration: .3, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(tlg)});')
# s9 Klatschen
t9 = t["s9"]; cut(t9, 540, 1350, 1.0); cam(t9 + .05, 540, 1300, 1.15, 2.0, "none"); FX += [("whoosh", t9, .3, .4)]
J.append('tl.set("#kl", { opacity: 0 }, 0);'); pop("#kl", t9 + .2, .3, "50% 50%"); FX += [("pop", t9 + .2, .45, .3)]
tbg = w("s9", "Bürgermeister") - .1; cut(tbg, 900, 1500, 1.5); hide("#kl", tbg - .05, .05)
tni = w("s9", "neidisch") - .3; cut(tni, 160, 1500, 1.6); FX += [("tick", tni, .35, .5)]; expr("i9", "squint", "squint", tni)
# s10 Schleichen
t10 = t["s10"]; cut(t10, 540, 1300, 1.0); FX += [("whoosh", t10, .3, .4)]
J.append('tl.set("#pst", { opacity: 0 }, 0);'); tsl = w("s10", "schleiche") - .1; pop("#pst", tsl, .3, "50% 50%"); cut(tsl, 400, 1350, 1.3); FX += [("tick", tsl, .35, .5)]
J.append(f'tl.fromTo("#i10", {{ x: -160 }}, {{ x: 0, duration: 1.6, ease: "none", immediateRender: false }}, {F(t10)});')
tgh = w("s10", "Geheimnis") - .2; hide("#pst", tgh - .1, .05); cut(tgh, 540, 1300, 1.15); FX += [("riser", tgh, .3, 1.0)]
# s11 Foto
t11 = t["s11"]; cut(t11, 540, 1000, 1.0); FX += [("whoosh", t11, .3, .4)]
tfo = w("s11", "Foto") - .1; cut(tfo, 540, 950, 1.25); FX += [("chime", tfo, .4, .5)]
twe = w("s11", "Wecker") - .1; cut(twe, 540, 900, 1.4); FX += [("tick", twe, .4, .5)]
J.append('tl.set("#j19", { opacity: 0 }, 0);'); tda = w("s11", "zweitausendneunzehn") - .3; cut(tda, 540, 700, 1.3); pop("#j19", tda + .15, .3, "50% 50%"); FX += [("hit", tda + .2, .9, .8), ("wirbel", tda - .2, .5, 1.0)]; shake(tda + .2, 8, 14)
# s12 Papas Foto
t12 = t["s12"]; cut(t12, 400, 1200, 1.1); FX += [("whoosh", t12, .3, .4)]
tfh = w("s12", "Foto") - .1; cut(tfh, 450, 1000, 1.35); FX += [("boing", tfh, .4, .3)]
tvs = w("s12", "Schild") - .3; cut(tvs, 380, 1000, 1.3)
J.append('tl.set("#bsk", { opacity: 0 }, 0);'); J.append('tl.set("#s0", { opacity: 0 }, 0);')
# s13 flüstert
t13 = t["s13"]; cut(t13, 600, 1250, 1.1); FX += [("whoosh", t13, .3, .4)]
tfl = w("s13", "flüstert") - .1; pop("#bsk", tfl, .25, "50% 50%"); cut(tfl, 700, 1150, 1.3); FX += [("pop", tfl, .45, .3)]; expr("p12", "smug", "panic", tfl)
tnu = w("s13", "null") - .15; hide("#bsk", tnu - .05, .05); to_null("z12", tnu + .05); pop("#s0", tnu, .3, "50% 50%"); cut(tnu, 540, 1200, 1.0); FX += [("klong", tnu + .1, .7, .7)]; shake(tnu + .1, 8, 14)
# s14 mein Schild
t14 = t["s14"]; cut(t14, 540, 1250, 1.0); FX += [("whoosh", t14, .3, .4)]
J.append('tl.set("#ec", { opacity: 0 }, 0);'); tec = w("s14", "echten") - .15; pop("#ec", tec, .3, "50% 50%"); cut(tec, 540, 1000, 1.0); FX += [("chime", tec, .4, .6)]; expr("i14", "panic", "happy", tec)
# s15 Ehrlichster
t15 = t["s15"]; cut(t15, 540, 1250, 1.05); FX += [("whoosh", t15, .3, .4)]
tin = w("s15", "Einzige") - .1; cut(tin, 540, 1100, 1.1); hide("#ec", tin - .6, .05); FX += [("boing", tin, .4, .3)]
tom = w("s15", "ohne") - .1; J.append('tl.set("#nm", { opacity: 0 }, 0);'); pop("#nm", tom, .3, "50% 50%"); FX += [("hit", tom + .1, .8, .7)]; shake(tom + .1, 8, 14); expr("i14", "happy", "sad", tom)
# s16 Frage
t16 = t["s16"]; cut(t16, 540, 1000, 1.0); cam(t16 + .05, 540, 1000, 1.06, 1.5, "none"); FX += [("whoosh", t16, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t16 + .2)});')
# s17 CTA
t17 = t["s17"]; cut(t17, 540, 960, 1.0); FX += [("whoosh", t17, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t17 + .3)});')
tdn = w("s17", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, c1), ("NULL", c1, t2), ("SPLIT", t2, t3), ("JOG", t3, t4), ("PAUSE", t4, t5), ("BEN", t5, t6), ("KRAUSE", t6, t7), ("OMA", t7, t8), ("PAPA", t8, t9),
        ("KLATSCH", t9, t10), ("SCHL", t10, t11), ("FOTO", t11, t12), ("PFOTO", t12, t14), ("ECHT", t14, t16), ("FRAGE", t16, t17), ("CTA", t17, tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"AB 5 TAGE = {G_}MUSKELN{X} 💪"), (t2, f"ICH: {R}2 TAGE{X} | PAPA: {G_}41{X}"), (t3, "6 UHR · SCHNEE ❄"), (t4, "MEINE SCHWÄCHE 😬"), (t5, f"KUMPEL BEN: {G_}30 TAGE{X}"), (t6, "HERR KRAUSE 📣"),
        (t7, f"OMA: {G_}60 TAGE{X} 🧶"), (t8, f"PAPA: {G_}41 TAGE{X}"), (t9, "ALLE KLATSCHEN 👏"), (t10, "PAPAS ZIMMER 🤫"), (t11, "DAS FOTO 📸"), (t12, "DER BETRUG"), (t14, f"MEINE {R}2 TAGE{X}"),
        (t16, "DEINE ANTWORT 👇"), (t17, "SCHREIB „TEIL 2“ 👇")]
HOT = {"MUSKEL", "MUSKELN", "NULL", "PAPA", "BEN", "KRAUSE", "OMA", "BÜRGERMEISTER", "FOTO", "WECKER", "ZWEITAUSENDNEUNZEHN", "2019", "TEIL", "ECHTEN", "EHRLICHSTE", "GEHEIMNIS", "PAUSE", "MONTAG", "SCHILD"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

# Untertitel-Lage anpassen (nicht auf Gesichter): Standard 1180; je Szene hier überschreiben
CAPTOP = {"SPLIT": 1560, "NULL": 1560, "JOG": 1560, "PAUSE": 1560, "BEN": 1560, "KRAUSE": 1560, "OMA": 1700, "PAPA": 1560, "KLATSCH": 1560, "SCHL": 1560, "FOTO": 1560, "PFOTO": 1560, "ECHT": 1560,
          "FRAGE": 1180, "CTA": 1040, "LOOP": 1440}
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
