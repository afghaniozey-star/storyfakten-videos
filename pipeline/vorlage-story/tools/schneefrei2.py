"""STORY „In dieser Stadt …“ – „Schneefrei-Stadt“, TEIL 2 (Fortsetzung von schneefrei1.py): Krause verpetzt den Erzähler nicht, er stellt ihn als Hilfshausmeister ein.
Es schneit auf 12,5 cm = schulfrei, aber Mathe wird im Schnee nachgeholt: Krause schippt die Aufgaben auf den Schulhof, Erzähler schreibt 10 (richtig), bekommt 9,99 Punkte (bestanden ab 10).
Aufruf: /usr/bin/python3 tools/schneefrei2.py  (liest voice.json + assets/vo/timing.json; Bausteine tools/bausteine.py + tools/helfer1.py; Musik = assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

ICE = "#4cc9f0"; GRN = "#2dc653"
txt_ = lambda x, y, s, size=60, col="#111": f'<text x="{x}" y="{y}" text-anchor="middle" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
def cmz(uid, x, y, val, s=1.0, hot=False, vis=True):
    wd = 90 + 64 * len(val); h = 170
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}" opacity="{1 if vis else 0}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 - 26}" y="{-h/2 - 26}" width="{wd + 52}" height="{h + 52}" rx="50" fill="{ICE}" opacity=".35"/>'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect id="{uid}-g" opacity="{1 if hot else 0}" x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="{ICE}" stroke="#111" stroke-width="8"/>'
            f'<text id="{uid}-t" x="0" y="{h/2 - 44:.0f}" text-anchor="middle" style="font:900 110px {FONT};fill:#111">{val}</text></g></g></g>')
SHOVEL = ('<g transform="translate(196 -330)"><path d="M-40 330 L40 -230" stroke="#7f5539" stroke-width="20" stroke-linecap="round"/>'
          '<path d="M-110 300 H10 L-10 380 H-100 Z" fill="#adb5bd" stroke="#111" stroke-width="6"/><rect x="24" y="-250" width="60" height="22" rx="8" fill="#7f5539" stroke="#111" stroke-width="5"/></g>')
SHOVEL2 = '<g transform="translate(-392 0)">' + SHOVEL + '</g>'
def rathaus(uid, val, hot=False, night=False):
    g = snowbg(night=night)
    g += ('<rect x="170" y="700" width="740" height="400" fill="#e9c46a" stroke="#111" stroke-width="8"/>' +
          "".join(f'<rect x="{230 + k * 120}" y="740" width="64" height="300" fill="#f4e3a1" stroke="#111" stroke-width="5"/>' for k in range(6)) +
          '<path d="M140 706 L540 520 L940 706 Z" fill="#9c4f1f" stroke="#111" stroke-width="8" stroke-linejoin="round"/><path d="M240 690 L540 556 L840 690 Z" fill="#fff" opacity=".9"/>'
          '<rect x="450" y="880" width="180" height="220" rx="10" fill="#6b4226" stroke="#111" stroke-width="6"/>' +
          '<rect x="340" y="480" width="26" height="60" fill="#555"/><rect x="714" y="480" width="26" height="60" fill="#555"/>')
    g += cmz(uid, 540, 400, val, 1.5, hot)
    if night: g += '<rect width="1080" height="1920" fill="#000814" opacity=".4"/>'
    return g
def yard(night=False):
    g = yard_bg() + '<rect y="1090" width="1080" height="830" fill="#f1f5f9"/><rect y="1084" width="1080" height="14" fill="#fff"/>' + \
        "".join(f'<circle cx="{(k * 197) % 1080}" cy="{(k * 313) % 1900}" r="{5 + k % 4 * 2}" fill="#fff" opacity=".85"/>' for k in range(40))
    if night: g += '<rect width="1080" height="1920" fill="#000814" opacity=".55"/>'
    return g
BEAN = BEANIE.replace("{u}", "ben")
def benf(uid, start="smug", arm=("up", "up")):
    return person(uid, "ben", "#f4d35e", "#06d6a0", skin="#c68642", exprs=("smug", "grin", "shock", "happy", "laugh", "sad"), start=start, arm=arm, head_acc=BEAN.replace("ben-bean", f"{uid}-bean"))

S = {}; FX = []
# --- SPLIT (Bild 0 = Schlussbild): links ICH 10,0 cm, rechts KRAUSE 9,99 cm
def split(sfx):
    L = (snowbg() + fig(ich_(f"i{sfx}", "happy", arm=("up", "up")), 270, 1500, 1.15) + cmz(f"zi{sfx}", 270, ZY(1500, 1.15) - 20, "10,0 cm", .72, hot=True) +
         sign(f"zr{sfx}", 270, 1730, 440, 130, ["ICH"], col="#fff", size=80))
    Rr = (snowbg(tint="#bde0fe") + fig(krause_(f"k{sfx}", "smug", arm=("front", "front"), extra=SHOVEL), 810, 1500, 1.15) + cmz(f"zk{sfx}", 810, ZY(1500, 1.15) - 20, "9,99 cm", .72) +
          sign(f"zs{sfx}", 810, 1730, 440, 130, ["KRAUSE"], col=GRN, fg="#111", size=70))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a"); S["LOOP"] = split("z")
# --- s2 Was bisher geschah: Rathaus
S["RATH"] = rathaus("r2", "10,0 cm", hot=True) + sign("k2", 540, 1300, 900, 170, ["KRAUSE: 9,99 CM"], col=GRN, fg="#111", size=80, vis=False, rot=-3) + sign("o2", 540, 1500, 900, 170, ["SCHULE OFFEN"], col="#e63946", fg="#fff", size=90, vis=False, rot=3)
# --- s3 6 Uhr Schulhof: Hilfshausmeister
S["HILF"] = (yard(night=True) + fig(krause_("k3", "smug", arm=("up", "front"), extra=SHOVEL), 790, 1900, 1.5) + fig(ich_("i3", "squint", arm=("down", "down")), 280, 1900, 1.4) +
             sign("hs", 280, 1180, 520, 200, ["HILFS-", "HAUSMEISTER"], col="#ffd166", size=56, vis=False, rot=-4) + sign("ma3", 540, 760, 640, 170, ["MATHE? ✘"], col="#e63946", fg="#fff", size=84, vis=False, rot=3) +
             sign("u3", 540, 560, 600, 130, ["6:00 UHR ⏰"], col="#fff", size=64))
# --- s4 Ben 7 cm + Oma 4 cm
S["BENOMA"] = (snowbg() + fig(benf("b4", "laugh", ("hip", "hip")), 250, 1800, 1.25) + cmz("z4", 250, ZY(1800, 1.25) - 10, "7 cm", .8) +
               fig(oma_("o4", "grin", arm=("down", "front"), extra=SHOVEL), 810, 1800, 1.25) + cmz("z4o", 810, ZY(1800, 1.25) - 10, "4 cm", .8) +
               sign("sw4", 780, 700, 560, 150, ["OMA SCHIPPT ⚡"], col="#ffd166", size=60, vis=False, rot=4))
# --- s5 Zähler steigt
S["ZAEHL"] = rathaus("r5", "10,0 cm", hot=True) + "".join(f'<circle cx="{(k * 131 + 40) % 1080}" cy="{(k * 211) % 1900}" r="{9 + k % 3 * 5}" fill="#fff" stroke="#bde0fe" stroke-width="2" opacity=".95"/>' for k in range(36))
# --- s6 Jubel
kids = "".join(fig(tiny(f"c{k}", k + 1, "happy", ("up", "up")), 90 + k * 225, 1650 - (k % 2) * 60, .6) for k in range(5))
S["JUBEL"] = (yard() + kids + fig(ich_("i6", "happy", arm=("up", "up")), 540, 1850, 1.5) + cmz("z6", 540, ZY(1850, 1.5) - 20, "12,5 cm", .8, hot=True) +
              sign("sf6", 540, 560, 880, 190, ["SCHULFREI!"], col=ICE, size=120, vis=False, rot=-3) + fig(krause_("k6", "shock", arm=("down", "down"), extra=SHOVEL), 920, 1950, .9) +
              bubble("bk6", ["NICHTS", "ZU MACHEN!"], 830, 1250, 340, tail=(1, 1), size=44))
# --- s7 Lautsprecher + Bürgermeister
SPK = ('<g transform="translate(300 780)"><rect x="-18" y="0" width="36" height="500" fill="#555" stroke="#111" stroke-width="5"/><path d="M-120 -20 L-40 -80 V80 L-120 20 Z" fill="#adb5bd" stroke="#111" stroke-width="6"/>'
       '<path d="M-40 -100 Q80 0 -40 100 M-40 -150 Q150 0 -40 150" stroke="#ffd166" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
S["BGM"] = (snowbg() + SPK + fig(bgm_("m7", "smug", arm=("up", "front")), 790, 1900, 1.5) + fig(ich_("i7", "panic", arm=("down", "down")), 210, 1900, 1.0) +
            sign("mh", 540, 620, 880, 190, ["MATHE HEUTE!"], col="#e63946", fg="#fff", size=100, vis=False, rot=-3))
# --- s8 Aufgabe im Schnee
S["AUFG"] = (yard() + fig(krause_("k8", "smug", arm=("front", "front"), extra=SHOVEL), 830, 1900, 1.35) + fig(ich_("i8", "panic", arm=("down", "down")), 230, 1900, 1.2) +
             sign("a1", 540, 830, 760, 140, ["AUFGABE 1"], col="#fff", size=80, vis=False, rot=-3) + sign("a2", 540, 1130, 1000, 190, ["9,99 + 0,01 = ?"], col="#e0f2ff", size=100, vis=False, rot=2))
# --- s9 Ich schreibe zehn
S["ZEHN"] = (yard() + fig(ich_("i9", "grin", arm=("up", "up")), 540, 1800, 1.5) + cmz("z9", 540, ZY(1800, 1.5) - 20, "10", .85, hot=True) +
             sign("zz", 540, 760, 980, 190, ["9,99 + 0,01 = 10"], col="#e0f2ff", size=92, vis=False, rot=-2) + bubble("bz", ["ZEHN!"], 860, 1050, 340, tail=(-1, 1), size=90))
# --- s10 Korrektur: 9,99 Punkte
S["KORR"] = (yard() + fig(krause_("k10", "smug", arm=("up", "front"), extra=SHOVEL), 790, 1900, 1.5) + fig(ich_("i10", "sad", arm=("down", "down")), 260, 1900, 1.25) + cmz("z10", 260, ZY(1900, 1.25) - 10, "9,99", .8) +
             sign("pz", 540, 780, 900, 170, ["MEINE PUNKTE: 9,99"], col="#fff", size=66, vis=False, rot=-3) + sign("bs", 540, 1180, 900, 190, ["BESTANDEN: AB 10"], col="#e63946", fg="#fff", size=70, vis=False, rot=3))
# --- s11 Nachsitzen, zwei Schaufeln (Nacht)
S["NACH"] = (yard(night=True) + fig(krause_("k11", "smug", arm=("down", "front"), extra=SHOVEL + SHOVEL2), 700, 1900, 1.5) + fig(ich_("i11", "panic", arm=("down", "down")), 200, 1900, 1.0) +
             bubble("b11", ["NACH-", "SITZEN!"], 340, 800, 470, tail=(1, 1), size=90) + sign("sz", 540, 760, 900, 170, ["ZWEI SCHAUFELN 🤔"], col="#ffd166", size=66, vis=False, rot=-3))
S["FRAGE"] = (snowbg() + fig(krause_("k12", "smug", arm=("down", "front"), extra=SHOVEL), 830, 1880, 1.0) + fig(ich_("i12", "panic", arm=("up", "up")), 250, 1880, 1.0) +
              sign("fr", 540, 820, 980, 330, ["9,99 + 0,01", "= ???"], col="#fff", size=96))
S["CTA"] = (snowbg() + fig(ich_("i13", "grin", arm=("up", "front")), 540, 2050, 1.6) + sign("cta", 540, 760, 1040, 300, ["FOLG MIR UND SCHREIB", "„TEIL 3“ IN DIE KOMMENTARE,", "DANN KOMMT DIE FORTSETZUNG!"], col="#ffd166", size=54))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1: Split ab 0,0 s
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
tkr1 = round(w("s1", "Krause") - .1, 2); cut(tkr1, 810, 900, 1.3); FX += [("swoosh", tkr1, .4, .4)]
tst1 = round(w("s1", "stellt") - .15, 2); cut(tst1, 540, 960, 1.0); FX += [("chime", tst1 + .1, .4, .5)]
J.append(f'tl.to("#zia-in", {{ scale: 1.1, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 3 }}, {F(.3)});')
# s2 Was bisher geschah
t2 = t["s2"]; cut(t2, 540, 700, 1.0); cam(t2 + .05, 540, 640, 1.2, 2.0, "power1.out"); FX += [("whoosh", t2, .3, .4)]
J.append('tl.set("#k2", { opacity: 0 }, 0); tl.set("#o2", { opacity: 0 }, 0);')
tk2 = w("s2", "Krause") - .1; pop("#k2", tk2, .3, "50% 50%"); cut(tk2, 540, 1000, 1.15); FX += [("pop", tk2, .45, .3)]
to2 = w("s2", "offen") - .15; hide("#k2", to2 - .05, .05); pop("#o2", to2, .3, "50% 50%"); cut(to2, 540, 1100, 1.2); FX += [("hit", to2 + .1, .6, .6)]; shake(to2 + .1, 6, 10)
# s3 Hilfshausmeister
t3 = t["s3"]; cut(t3, 540, 1250, 1.0); FX += [("whoosh", t3, .3, .4)]
J.append('tl.set("#hs", { opacity: 0 }, 0); tl.set("#ma3", { opacity: 0 }, 0);')
ths = w("s3", "Schild") - .1; pop("#hs", ths, .3, "50% 50%"); cut(ths, 300, 1250, 1.25); FX += [("boing", ths, .4, .3)]
tma3 = w("s3", "Mathe") - .15; hide("#hs", tma3 - .05, .05); pop("#ma3", tma3, .3, "50% 50%"); cut(tma3, 400, 1000, 1.2); FX += [("hit", tma3 + .1, .7, .6)]; shake(tma3 + .1, 8, 12); expr("i3", "squint", "panic", tma3)
# s4 Ben + Oma
t4 = t["s4"]; cut(t4, 250, 1200, 1.2); FX += [("whoosh", t4, .3, .4)]
tom = w("s4", "Oma") - .15; cut(tom, 810, 1200, 1.2); FX += [("swoosh", tom, .4, .4)]
J.append('tl.set("#sw4", { opacity: 0 }, 0);'); tsw = w("s4", "schneller") - .15; pop("#sw4", tsw, .3, "50% 50%"); cut(tsw, 700, 1100, 1.25); FX += [("boing", tsw, .4, .3)]
J.append(f'tl.to("#o4", {{ y: -26, duration: .2, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {F(tom)});')
# s5 Zähler steigt
t5 = t["s5"]; cut(t5, 540, 700, 1.0); FX += [("whoosh", t5, .3, .4), ("riser", t5 + .3, .25, 1.0)]
for wd_, val, prev in (("zwei", "10,2 cm", "10,0 cm"), ("Elf", "11,0 cm", "10,2 cm"), ("fünf", "12,5 cm", "11,0 cm")):
    tt = w("s5", wd_) + .02; settext("r5-t", tt, val, prev); FX += [("tick", tt, .5, .5)]
tzf = w("s5", "Zwölf") - .1; cut(tzf, 540, 700, 1.15)
tfu = w("s5", "fünf") + .1; J.append(f'tl.to("#r5-in", {{ scale: 1.12, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 5 }}, {F(tfu)}); ' ); FX += [("hit", tfu, .8, .8), ("chime", tfu, .5, .6)]; shake(tfu, 8, 12)
# s6 Jubel
t6 = t["s6"]; cut(t6, 540, 1250, 1.0); FX += [("whoosh", t6, .3, .4)]
J.append('tl.set("#sf6", { opacity: 0 }, 0); tl.set("#bk6", { opacity: 0 }, 0);'); pop("#sf6", t6 + .1, .3, "50% 50%"); FX += [("chime", t6 + .15, .5, .6), ("pop", t6 + .15, .45, .3)]
tkm = w("s6", "Krause") - .1; hide("#sf6", tkm - .05, .05); pop("#bk6", w("s6", "nichts"), .25, "50% 50%"); cut(tkm, 830, 1350, 1.4); FX += [("boing", w("s6", "nichts"), .4, .3)]
J.append(f'tl.to("#i6", {{ y: -40, duration: .25, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {F(t6 + .3)});')
ttz = w("s6", "tanzt") - .2; cut(ttz, 540, 1250, 1.1); hide("#bk6", ttz - .05, .05)
# s7 Lautsprecher
t7 = t["s7"]; cut(t7, 300, 1000, 1.3); FX += [("whoosh", t7, .3, .4), ("glitch", t7 + .3, .35, .4)]
tbm = w("s7", "Bürgermeister") - .15; cut(tbm, 780, 1250, 1.3); FX += [("swoosh", tbm, .4, .4)]
J.append('tl.set("#mh", { opacity: 0 }, 0);'); tmh = w("s7", "Mathe") - .15; pop("#mh", tmh, .3, "50% 50%"); cut(tmh, 540, 1000, 1.15); FX += [("hit", tmh + .1, .7, .6)]; shake(tmh + .1, 8, 12)
# s8 Aufgabe
t8 = t["s8"]; cut(t8, 830, 1300, 1.3); FX += [("whoosh", t8, .3, .4)]
J.append('tl.set("#a1", { opacity: 0 }, 0); tl.set("#a2", { opacity: 0 }, 0);')
tau = w("s8", "Aufgabe") - .15; hide("#a1", en("s8"), .05); pop("#a1", tau, .3, "50% 50%"); cut(tau, 540, 900, 1.15); FX += [("pop", tau, .45, .3)]
tn8 = w("s8", "Neun") - .15; pop("#a2", tn8, .3, "50% 50%"); cut(tn8, 540, 1150, 1.3); FX += [("klong", tn8 + .1, .5, .6)]
# s9 Zehn
t9 = t["s9"]; cut(t9, 540, 1250, 1.0); FX += [("whoosh", t9, .3, .4)]
J.append('tl.set("#zz", { opacity: 0 }, 0); tl.set("#bz", { opacity: 0 }, 0);')
tzh = w("s9", "Zehn") - .1; pop("#bz", tzh, .25, "50% 50%"); pop("#zz", tzh + .05, .3, "50% 50%"); cut(tzh, 640, 1150, 1.25); FX += [("chime", tzh, .5, .6), ("pop", tzh, .4, .3)]
J.append(f'tl.to("#i9", {{ y: -40, duration: .25, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {F(tzh)});')
tei = w("s9", "Einzige") - .1; cut(tei, 540, 1100, 1.3)
# s10 Korrektur
t10 = t["s10"]; cut(t10, 790, 1300, 1.3); FX += [("whoosh", t10, .3, .4), ("swoosh", t10 + .6, .35, .4)]
J.append('tl.set("#pz", { opacity: 0 }, 0); tl.set("#bs", { opacity: 0 }, 0);')
tpz = w("s10", "Punktzahl") - .15; pop("#pz", tpz, .3, "50% 50%"); cut(tpz, 400, 1050, 1.15); FX += [("klong", tpz + .2, .6, .6)]; shake(tpz + .3, 8, 12); expr("i10", "sad", "panic", tpz + .6)
tbs = w("s10", "Bestanden") - .15; pop("#bs", tbs, .3, "50% 50%"); cut(tbs, 540, 1200, 1.2); FX += [("hit", tbs + .1, .7, .6)]
# s11 Nachsitzen
t11 = t["s11"]; cut(t11, 400, 1150, 1.2); FX += [("whoosh", t11, .3, .4), ("hit", t11 + .1, .6, .6)]
tsc = w("s11", "Krause") - .15; cut(tsc, 700, 1250, 1.3); FX += [("riser", tsc, .3, 1.0)]
J.append('tl.set("#sz", { opacity: 0 }, 0);'); tzs = w("s11", "zwei") - .1; pop("#sz", tzs, .3, "50% 50%"); cut(tzs, 560, 1150, 1.15); FX += [("tick", tzs, .4, .5)]
tfw = w("s11", "Für") - .1; cut(tfw, 700, 1300, 1.5); FX += [("klong", tfw, .4, .6)]
# s12 Frage
t12 = t["s12"]; cut(t12, 540, 1000, 1.0); cam(t12 + .05, 540, 1000, 1.05, 1.5, "none"); FX += [("whoosh", t12, .3, .4)]
J.append(f'tl.to("#fr-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t12 + .2)});')
# s13 CTA
t13 = t["s13"]; cut(t13, 540, 960, 1.0); FX += [("whoosh", t13, .3, .4)]
J.append(f'tl.to("#cta-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 7 }}, {F(t13 + .3)});')
tdn = w("s13", "dann") - .1
cut(tdn, 540, 960, 1.0); FX += [("whoosh", tdn, .3, .4)]

sets = [("SPLIT", 0, t["s2"]), ("RATH", t["s2"], t["s3"]), ("HILF", t["s3"], t["s4"]), ("BENOMA", t["s4"], t["s5"]), ("ZAEHL", t["s5"], t["s6"]), ("JUBEL", t["s6"], t["s7"]), ("BGM", t["s7"], t["s8"]),
        ("AUFG", t["s8"], t["s9"]), ("ZEHN", t["s9"], t["s10"]), ("KORR", t["s10"], t["s11"]), ("NACH", t["s11"], t["s12"]), ("FRAGE", t["s12"], t["s13"]), ("CTA", t["s13"], tdn), ("LOOP", tdn, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 2</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; I_ = "<span style='color:#4cc9f0'>"; X = "</span>"
OBEN = [(0, f"AB 10 CM = {I_}SCHULFREI{X} ❄"), (t["s2"], "WAS BISHER GESCHAH 📺"), (t["s3"], "6 UHR · SCHULHOF ⏰"), (t["s4"], f"BEN {R}7 CM{X} · OMA {R}4 CM{X}"), (t["s5"], f"DER ZÄHLER STEIGT ❄"),
        (t["s6"], f"{I_}12,5 CM{X} 🎉"), (t["s7"], "DURCHSAGE 📢"), (t["s8"], "MATHE IM SCHNEE ✏"), (t["s9"], f"MEINE ANTWORT: {I_}10{X}"), (t["s10"], f"BESTANDEN AB {I_}10{X} · ICH: {R}9,99{X}"),
        (t["s11"], "NACHSITZEN 🌙"), (t["s12"], "DEINE ANTWORT 👇"), (t["s13"], "SCHREIB „TEIL 3“ 👇")]
HOT = {"SCHNEE", "ZENTIMETERN", "ZENTIMETER", "KRAUSE", "NULL", "ZEHN", "NEUN", "SIEBEN", "VIER", "MATHE", "SCHULFREI", "SCHAUFEL", "SCHAUFELN", "BESTANDEN", "KOMMA", "HILFSHAUSMEISTER", "BÜRGERMEISTER", "LAUTSPRECHER",
       "SCHULHOF", "PUNKTZAHL", "NACHSITZEN", "TEIL", "DREI", "ELF", "ZWÖLF", "FÜNF", "ZWEI", "EINS", "AUFGABE", "PLUS", "SECHS", "NACHGEHOLT"}
from clampcam import clamp_cam; clamp_cam(J)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 3?", "➕ FOLGEN"), oben_top=150, cap_top=1180, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

CAPTOP = {k: 1560 for k, _, _ in sets}; CAPTOP.update({"FRAGE": 1180, "CTA": 1040, "LOOP": 1440})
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
