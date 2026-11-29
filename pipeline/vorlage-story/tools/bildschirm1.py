"""STORY „In dieser Stadt …“ – NEUE SERIE „Bildschirmzeit-Stadt“, TEIL 1: Jede Handyzeit über 4 Stunden wird sonntags vom Bürgermeister
über die Stadt-Lautsprecher vorgelesen. Ich 3:59 vs. Jonas 11:20 – mein Geheimnis: Omas altes Handy (zweites Konto) … hing am selben Konto.
Aufruf: /usr/bin/python3 tools/bildschirm1.py  (liest voice.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py; Figuren wie sprach1/akku1;
Musik = fester Hintergrund-Sound assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

# ---------- Figuren (wie Sprachnachrichten-/Akku-Stadt) ----------
FACES.setdefault("smug", '<path d="M-46 -6 H-14" stroke="#111" stroke-width="8" stroke-linecap="round"/>' + E(30, -5) + '<path d="M-24 34 Q4 48 30 28" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
FACES.setdefault("sweat", WEYE(-30, -6, 6, 4) + WEYE(30, -6, 6, 4) + '<path d="M-24 40 Q-12 30 0 40 Q12 50 24 40" stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/>'
                 '<path d="M66 -50 q-12 24 0 34 q12 -10 0 -34" fill="#4cc9f0" stroke="#111" stroke-width="2"/><path d="M-70 -30 q-10 20 0 28 q10 -8 0 -28" fill="#4cc9f0" stroke="#111" stroke-width="2"/>')
HAIR.setdefault("ich", lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>')
HAIR.setdefault("jonas", lambda c: (f'<path d="M-100 -30 V-96 Q-100 -112 -84 -112 H84 Q100 -112 100 -96 V-30 L80 -70 H-80 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
                 '<path d="M-104 -70 Q-104 -150 0 -150 Q104 -150 104 -70 Z" fill="#e63946" stroke="#111" stroke-width="5"/><rect x="-150" y="-86" width="90" height="26" rx="10" fill="#c1121f" stroke="#111" stroke-width="4"/>'))
HAIR.setdefault("hut", lambda c: '<path d="M-100 -30 V-90 L-80 -70 H80 L100 -90 V-30 Z" fill="#ccc"/><rect x="-140" y="-120" width="280" height="30" rx="10" fill="#111"/><rect x="-80" y="-250" width="160" height="140" rx="10" fill="#111"/><rect x="-80" y="-150" width="160" height="26" fill="#e63946"/>')
KR_ACC = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
CURLERS = "".join(f'<rect x="{x - 22}" y="-132" width="44" height="34" rx="12" fill="{c}" stroke="#111" stroke-width="4"/>' for x, c in ((-60, "#ff8fab"), (0, "#4cc9f0"), (60, "#ffd166")))
TIE = '<path d="M0 -296 L-18 -270 L0 -150 L18 -270 Z" fill="#2d6a4f" stroke="#111" stroke-width="4"/>'
SASH = '<path d="M-90 -290 L90 -80" stroke="#e63946" stroke-width="34"/><rect x="-24" y="-240" width="48" height="48" rx="24" fill="#ffd166" stroke="#111" stroke-width="4"/>'
PHONE_R = '<g transform="translate(196 -330)"><rect x="-30" y="-56" width="60" height="104" rx="12" fill="#222" stroke="#111" stroke-width="4"/><rect x="-22" y="-46" width="44" height="80" rx="6" fill="#8ecae6"/></g>'
# Omas altes Klapp-/Tastenhandy (beige, Blumen-Aufkleber)
OLD_L = ('<g transform="translate(-196 -330)"><rect x="-34" y="-70" width="68" height="130" rx="14" fill="#e9d8a6" stroke="#111" stroke-width="4"/><rect x="-24" y="-60" width="48" height="40" rx="4" fill="#94d2bd" stroke="#111" stroke-width="3"/>'
         + "".join(f'<rect x="{-22 + (k % 3) * 16}" y="{-10 + (k // 3) * 16}" width="12" height="11" rx="3" fill="#6c757d"/>' for k in range(9)) +
         '<circle cx="18" cy="48" r="9" fill="#ff8fab" stroke="#111" stroke-width="2"/></g>')
TABLET = '<g transform="translate(196 -330)"><rect x="-70" y="-90" width="140" height="170" rx="16" fill="#222" stroke="#111" stroke-width="5"/><rect x="-58" y="-78" width="116" height="146" rx="8" fill="#cdb4db"/><rect x="-14" y="-20" width="28" height="28" rx="14" fill="#e63946"/></g>'
NEEDLES = '<g transform="translate(-196 -330)"><path d="M-60 -60 L40 40 M60 -60 L-40 40" stroke="#bc6c25" stroke-width="9" stroke-linecap="round"/><rect x="-40" y="0" width="80" height="50" rx="20" fill="#ff8fab" stroke="#111" stroke-width="4"/></g>'
NEWS = '<g transform="translate(196 -330)"><rect x="-80" y="-90" width="150" height="180" rx="6" fill="#f8f9fa" stroke="#111" stroke-width="5"/><rect x="-66" y="-76" width="122" height="22" fill="#111"/>' + "".join(f'<rect x="-66" y="{-40 + k * 22}" width="{122 - (k % 2) * 40}" height="9" fill="#adb5bd"/>' for k in range(5)) + '</g>'
PAPER = '<g transform="translate(0 -330)"><rect x="-120" y="-80" width="240" height="160" rx="8" fill="#fff" stroke="#111" stroke-width="5"/>' + "".join(f'<rect x="-96" y="{-56 + k * 26}" width="{190 - (k % 3) * 40}" height="10" fill="#adb5bd"/>' for k in range(5)) + '</g>'
# Ladekabel als Halskette (mit Stecker auf der Brust)
CABLE_NECK = ('<path d="M-78 -300 Q-40 -150 0 -150 Q40 -150 78 -300" stroke="#111" stroke-width="22" fill="none"/><path d="M-78 -300 Q-40 -150 0 -150 Q40 -150 78 -300" stroke="#fff" stroke-width="13" fill="none"/>'
              '<g transform="translate(0 -150)"><rect x="-22" y="0" width="44" height="58" rx="9" fill="#fff" stroke="#111" stroke-width="5"/><rect x="-11" y="56" width="22" height="22" rx="4" fill="#adb5bd" stroke="#111" stroke-width="3"/></g>'
              '<path d="M-66 -258 l-14 -10 M66 -258 l14 -10" stroke="#ffd166" stroke-width="6" stroke-linecap="round"/>')
EXI = ("happy", "smug", "shock", "panic", "determined", "neutral", "grin", "confused", "sad")
def ich_(uid, start="happy", arm=("down", "down"), extra="", exprs=EXI): return person(uid, "ich", "#6b3e26", "#118ab2", exprs=exprs, start=start, arm=arm, extra=extra)
JEX = ("happy", "grin", "smug", "laugh", "neutral", "shock", "determined")
def jonas_(uid, start="grin", arm=("down", "down"), extra="", exprs=JEX):
    return person(uid, "jonas", "#f4d35e", "#06d6a0", exprs=exprs, start=start, arm=arm, extra=CABLE_NECK + extra)
def oma_(uid, start="happy", arm=("front", "front"), extra="", exprs=("happy", "laugh", "grin", "wink", "smug")):
    return person(uid, "oma", "#e0e0e0", "#9d4edd", exprs=exprs, start=start, arm=arm, head_acc=OMA_ACC + CURLERS, extra=extra)
def krause_(uid, start="determined", arm=("down", "front"), extra="", exprs=("neutral", "smug", "shock", "determined", "panic")):
    return person(uid, "glatze", "#555", "#adb5bd", exprs=exprs, start=start, arm=arm, head_acc=KR_ACC, extra=TIE + extra)
def bgm_(uid, start="neutral", arm=("front", "front"), extra="", exprs=("neutral", "happy", "sweat", "shock")):
    return person(uid, "hut", "#ccc", "#264653", exprs=exprs, start=start, arm=arm, extra=SASH + extra)
def tiny(uid, k, ex="happy", arm=("down", "down"), ex2=None):
    hair = ("mann", "lena", "oma", "ich", "mann", "lena")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#7b2cbf", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    ex_ = tuple(dict.fromkeys((ex,) + ((ex2,) if ex2 else ())))
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=ex_, start=ex, arm=arm)
def txt(x, y, s, size=60, col="#111", anchor="middle"): return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font:900 {size}px {FONT};fill:{col}">{s}</text>'
def sign(uid, x, y, wd, h, lines, col="#fff", fg="#111", size=70, vis=True, rot=0):
    t = "".join(txt(0, -h / 2 + 30 + (k + .85) * size * 1.15 - 10, l, size, fg) for k, l in enumerate(lines))
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) rotate({rot})"><g id="{uid}-in"><rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="26" fill="#000" opacity=".25"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="26" fill="{col}" stroke="#111" stroke-width="8"/>{t}</g></g>')
# Bildschirmzeit-Schild (Zeit + „STD“), Textfeld per id änderbar
def zeit(uid, x, y, t, col, wd=440, size=74, vis=True):
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y})"><g id="{uid}-in"><rect x="{-wd/2 + 8}" y="-57" width="{wd}" height="130" rx="26" fill="#000" opacity=".25"/>'
            f'<rect id="{uid}-r" x="{-wd/2}" y="-65" width="{wd}" height="130" rx="26" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<text id="{uid}-t" x="0" y="26" text-anchor="middle" style="font:900 {size}px {FONT};fill:#fff;stroke:#111;stroke-width:5px;paint-order:stroke">{t}</text></g></g>')
def mast(uid, x, y, s=1.0):
    horn = (f'<g transform="translate(30 -560)"><path d="M0 -30 L130 -90 V90 L0 30 Z" fill="#adb5bd" stroke="#111" stroke-width="7"/>'
            f'<rect x="-40" y="-36" width="50" height="72" rx="10" fill="#6c757d" stroke="#111" stroke-width="6"/><rect x="120" y="-90" width="22" height="180" rx="8" fill="#ced4da" stroke="#111" stroke-width="5"/></g>')
    waves = ("".join(f'<path d="M{200 + k * 50} {-640 + k * 10} Q{240 + k * 60} -560 {200 + k * 50} {-480 - k * 10}" stroke="#ffd166" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)) +
             "".join(f'<path d="M{-200 - k * 50} {-640 + k * 10} Q{-240 - k * 60} -560 {-200 - k * 50} {-480 - k * 10}" stroke="#ffd166" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-18" y="-560" width="36" height="560" fill="#495057" stroke="#111" stroke-width="6"/>'
            f'<g id="{uid}">{horn}<g transform="scale(-1 1)">{horn}</g></g><g id="{uid}-w">{waves}</g></g>')
def podium(x, y, wd=360):
    return (f'<g transform="translate({x} {y})"><rect x="{-wd/2}" y="0" width="{wd}" height="300" rx="14" fill="#6b4226" stroke="#111" stroke-width="8"/>'
            f'<rect x="{-wd/2 + 30}" y="40" width="{wd - 60}" height="70" rx="10" fill="#ffd166" stroke="#111" stroke-width="5"/>{txt(0, 92, "RATHAUS", 46)}'
            '<rect x="-8" y="-90" width="16" height="90" fill="#333"/><rect x="-26" y="-140" width="52" height="60" rx="22" fill="#888" stroke="#111" stroke-width="5"/></g>')
def wavepulse(uid, t, n=7):
    J.append(f'tl.to("#{uid}-w", {{ opacity: .1, duration: .18, yoyo: true, repeat: {n}, ease: "steps(1)" }}, {F(t)}); tl.set("#{uid}-w", {{ opacity: 1 }}, {F(t + .18 * (n + 1) + .01)});')
def drawer(x, y, open_=True):
    return (f'<g transform="translate({x} {y})"><rect x="-260" y="-40" width="520" height="300" rx="10" fill="#bc6c25" stroke="#111" stroke-width="8"/>'
            f'<rect x="-230" y="{-130 if open_ else -10}" width="460" height="130" rx="8" fill="#dda15e" stroke="#111" stroke-width="7"/><rect x="-50" y="{-80 if open_ else 40}" width="100" height="24" rx="10" fill="#6b4226"/></g>')
def bigphone(inner, bg="#111", scr="#e9ecef"):
    return (f'<rect width="1080" height="1920" fill="{bg}"/><rect x="190" y="220" width="700" height="1440" rx="80" fill="#111" stroke="#555" stroke-width="12"/>'
            f'<rect x="230" y="320" width="620" height="1240" rx="30" fill="{scr}"/>{inner}')

R = "#e63946"; G = "#2dc653"
S = {}; FX = []
# --- SPLIT: links ich 3:59 (grün), rechts Jonas 11:20 (rot, Kabel um den Hals)
def split(sfx, ilab, icol, iface):
    L = street_bg() + fig(ich_(f"i{sfx}", iface, arm=("down", "front"), extra=PHONE_R), 270, 1480, 1.15) + zeit(f"zi{sfx}", 270, 720, ilab, icol)
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffadad') +
          fig(jonas_(f"j{sfx}", "grin", arm=("down", "front"), extra=PHONE_R), 800, 1480, 1.15) + zeit(f"zj{sfx}", 800, 720, "11:20 STD", R))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a", "3:59 STD", G, "smug")
S["LOOP"] = split("z", "11:40 STD", R, "panic")
S["MAST"] = (street_bg() + mast("m1", 540, 1500, 1.6) + "".join(fig(tiny(f"t1{k}", k, "shock", arm=("up", "up")), 120 + k * 210, 1900, .5) for k in range(5)))
S["RATHAUS"] = ('<rect width="1080" height="1920" fill="#8ecae6"/><rect x="80" y="420" width="920" height="900" fill="#f8f9fa" stroke="#111" stroke-width="10"/><path d="M50 430 L540 180 L1030 430 Z" fill="#ced4da" stroke="#111" stroke-width="10"/>'
                + "".join(f'<rect x="{150 + k * 220}" y="520" width="120" height="170" fill="#bde0fe" stroke="#111" stroke-width="6"/>' for k in range(4)) +
                sign("sg3", 540, 330, 520, 110, ["WOCHENBERICHT"], col="#ffd166", size=56) + '<rect y="1320" width="1080" height="600" fill="#6c757d"/>' +
                mast("m3a", 110, 1500, .9) + mast("m3b", 970, 1500, .9) + fig(bgm_("b3", "happy", arm=("front", "front"), extra=PAPER), 540, 1200, 1.0) + podium(540, 1050))
S["JONAS"] = (room_bg("#ffd6a5", "#c8a27c") + fig(jonas_("j4", "smug", arm=("hip", "hip")), 540, 1850, 2.0) +
              '<g id="sp4">' + "".join(txt(x, y, "✦", 70, "#ffd166") for x, y in ((360, 1300), (720, 1260), (300, 1100), (780, 1050))) + '</g>')
S["PROFI"] = (room_bg("#caf0f8", "#c8a27c", win=True) + drawer(760, 1500) + fig(ich_("i5", "determined", arm=("down", "front")), 330, 1800, 1.5) + zeit("z5", 330, 640, "3:59 STD", G) +
              '<g id="fly5" transform="translate(624 1305)"><g transform="rotate(-20)"><rect x="-45" y="-80" width="90" height="156" rx="16" fill="#222" stroke="#111" stroke-width="5"/><rect x="-33" y="-66" width="66" height="120" rx="8" fill="#8ecae6"/></g></g>')
S["GEHEIM"] = ('<rect width="1080" height="1920" fill="#1b1b3a"/>' + room_bg("#3c3c6e", "#2b2d42", win=False).replace('<rect width="1080" height="1920" fill="#3c3c6e"/>', '') +
               '<rect width="1080" height="1920" fill="url(#cone)" opacity=".5"/>' + fig(ich_("i6", "smug", arm=("front", "front"), extra=PHONE_R + OLD_L), 540, 1850, 1.9) +
               sign("sg6", 540, 560, 820, 230, ["🤫 GEHEIMNIS:", "OMAS ALTES HANDY"], col="#ffd166", size=66, vis=False))
crowd7 = "".join(fig(tiny(f"t7{k}", k, "neutral", arm=("down", "down")), 90 + k * 180, 1900, .5) for k in range(6))
S["PLATZ"] = (street_bg() + mast("m7a", 200, 1400, 1.0) + mast("m7b", 880, 1400, 1.0) + crowd7)
crowd8 = "".join(fig(tiny(f"t8{k}", k, "happy", arm=("up", "up")), 110 + k * 215, 1920, .45) for k in (0, 1, 3, 4))
S["OMA"] = (street_bg() + mast("m8", 940, 1350, .9) + fig(oma_("o8", "happy", arm=("down", "front"), extra=NEEDLES.replace("-196", "196")), 540, 1650, 1.4) +
            zeit("z8", 540, 640, "HANDY 0:00", G, wd=560) + crowd8 +
            '<g id="tab8" opacity="0">' + fig('<g transform="translate(-196 -330)"><rect x="-90" y="-110" width="180" height="210" rx="16" fill="#222" stroke="#111" stroke-width="5"/><rect x="-76" y="-96" width="152" height="182" rx="8" fill="#cdb4db"/>' + txt(0, 20, "▶", 80, "#fff") + '</g>', 540, 1650, 1.4) + '</g>')
S["KRAUSE"] = (street_bg() + fig(krause_("k10", "determined", arm=("down", "front"), extra=NEWS), 420, 1750, 1.6) + zeit("z10", 420, 600, "6:00 STD", R) +
               bubble("bub10", ["Ich lese nur", "Nachrichten!"], 780, 300, 520, tail=(-1, 1), size=58))
S["KATZE"] = (street_bg() + mast("m11", 300, 1450, 1.2) + fig(krause_("k11", "shock", arm=("down", "front"), extra=NEWS), 800, 1800, 1.2) +
              sign("sg11", 540, 420, 760, 140, ["DAVON 5 STD 🐱"], col="#ffd166", size=72, vis=False) +
              '<g id="cats" opacity="0">' + "".join(txt(x, y, "🐱", 90) for x, y in ((150, 1500), (420, 1650), (980, 1300), (640, 1000), (220, 900))) + '</g>')
crowd12 = "".join(fig(tiny(f"t12{k}", k, "laugh" if k < 3 else "sad", arm=("up", "up") if k < 3 else ("down", "down")), 90 + k * 180, 1920, .5) for k in range(6))
S["JONASB"] = (street_bg() + '<rect x="290" y="1100" width="500" height="160" rx="12" fill="#e63946" stroke="#111" stroke-width="8"/>' + fig(jonas_("j12", "grin", arm=("up", "up")), 540, 1110, 1.0) +
               crowd12 + sign("sg12a", 330, 1260, 260, 100, ["JUBEL"], col=G, fg="#fff", size=56) + sign("sg12b", 730, 1260, 280, 100, ["STÖHN"], col="#adb5bd", size=56))
S["BGM"] = ('<rect width="1080" height="1920" fill="#8ecae6"/><rect x="80" y="420" width="920" height="900" fill="#f8f9fa" stroke="#111" stroke-width="10"/>' +
            '<rect y="1320" width="1080" height="600" fill="#6c757d"/>' + fig(bgm_("b13", "neutral", arm=("front", "front"), extra=PAPER), 540, 1500, 1.5) + podium(540, 1350, 460) +
            zeit("z13", 540, 520, "BÜRGERMEISTER: ?", "#264653", wd=820, size=64))
S["ICH"] = (street_bg() + mast("m14", 920, 1350, .9) + fig(ich_("i14", "smug", arm=("hip", "hip")), 480, 1800, 1.6) + zeit("z14", 480, 640, "3:59 STD", G))
S["TWIST"] = ('<rect width="1080" height="1920" fill="#ffe8d6"/>' + "".join(f'<path d="M540 900 L{540 + 1500 * __import__("math").cos(k * .5236):.0f} {900 + 1500 * __import__("math").sin(k * .5236):.0f}" stroke="#ffd6a5" stroke-width="110"/>' for k in range(12)) +
              fig(ich_("i15", "shock", arm=("up", "up")), 540, 1950, 1.5) +
              zeit("g1", 540, 330, "GERÄT 1: 3:59", G, wd=700) + zeit("g2", 540, 500, "GERÄT 2: 7:41", R, wd=700, vis=False) +
              zeit("gs", 540, 720, "= 11:40 STD", R, wd=760, size=96, vis=False))
S["KONTO"] = ('<rect width="1080" height="1920" fill="#e0fbfc"/>' +
              '<g transform="translate(540 520)"><rect x="-230" y="-110" width="460" height="220" rx="110" fill="#fff" stroke="#111" stroke-width="8"/>' + txt(0, 25, "1 KONTO", 76) + '</g>' +
              '<g id="lines16" opacity="0"><path d="M280 1100 Q300 800 420 620" stroke="#e63946" stroke-width="14" fill="none" stroke-dasharray="30 18"/><path d="M800 1100 Q780 800 660 620" stroke="#e63946" stroke-width="14" fill="none" stroke-dasharray="30 18"/></g>' +
              '<g transform="translate(280 1300) scale(2.2)"><rect x="-45" y="-80" width="90" height="156" rx="16" fill="#222" stroke="#111" stroke-width="5"/><rect x="-33" y="-66" width="66" height="120" rx="8" fill="#8ecae6"/></g>' +
              '<g transform="translate(800 1300) scale(2.2)">' + OLD_L.replace('translate(-196 -330)', 'translate(0 0)') + '</g>' +
              txt(280, 1560, "MEINS", 54) + txt(800, 1560, "OMAS ALTES", 54) + sign("sg16", 540, 1760, 760, 150, ["+20 MIN vs JONAS"], col=R, fg="#fff", size=70, vis=False))
S["KLUB"] = (street_bg() + fig(ich_("i17", "panic", arm=("down", "down")), 270, 1750, 1.2) + zeit("z17i", 270, 860, "11:40", R, wd=300) +
             fig(jonas_("j17", "smug", arm=("front", "front")), 790, 1750, 1.2) + zeit("z17j", 790, 860, "11:20", R, wd=300) +
             bubble("bub17", ["Willkommen", "im Klub."], 700, 420, 600, tail=(.5, 1), size=70))
S["APP"] = (bigphone('<g id="app18">' + "".join(f'<rect x="{300 + (k % 3) * 170}" y="{420 + (k // 3) * 190}" width="130" height="130" rx="30" fill="{c}" opacity=".35"/>' for k, c in enumerate(("#ffbe0b", "#3a86ff", "#06d6a0", "#ef476f", "#8338ec", "#fb8500"))) +
                     '<rect x="400" y="900" width="280" height="280" rx="60" fill="#111" stroke="#ffd166" stroke-width="10"/>' + txt(540, 1090, "?", 200, "#ffd166") + '</g>', bg="#0b132b", scr="#22223b") + '<rect id="dark18" width="1080" height="1920" fill="#000" opacity="0"/>' +
            zeit("z18", 540, 1350, "9:00 STD", R, wd=480, vis=False))
S["FRAGE"] = (street_bg(night=True) + fig(ich_("i19", "confused", arm=("up", "up")), 540, 1880, 1.8) + sign("st19", 540, 420, 760, 160, ["WELCHE APP?"], col="#ffd166", size=92))

# ---------- Zeitplan ----------
def wf(s, word, frac=.5, n=1):
    try: return w(s, word, n)
    except KeyError: return round(st(s) + frac * T[s]["slot"], 2)
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
# s1 Hook: Split sofort + Punch-Zoom, bei „vorgelesen“ Schnitt auf dröhnenden Mast
cut(0, 540, 960, 1.1); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
J.append('tl.to("#zja-in", { scale: 1.08, transformOrigin: "50% 50%", duration: .2, yoyo: true, repeat: 7 }, 0);')
tv = round(min(wf("s1", "laut", .7) - .05, max(1.4, t["s2"] - 1.2)), 2)
cut(tv, 540, 950, 1.1); cam(tv + .05, 540, 900, 1.35, max(.3, t["s2"] - tv - .1), "none"); wavepulse("m1", tv, 9); FX += [("klong", tv, .5, .6)]
# s2 Split: ich vs. Jonas
t2 = t["s2"]; cut(t2, 270, 1050, 1.4); tj = wf("s2", "Kumpel", .5) - .1
cut(tj, 800, 1050, 1.4); FX += [("swoosh", tj, .4, .4), ("boing", wf("s2", "elf", .75), .35, .4)]
# s3 Rathaus + Bürgermeister
t3 = t["s3"]; cut(t3, 540, 1000, 1.0); cam(t3 + .05, 540, 900, 1.25, 1.6, "none")
tb3 = wf("s3", "Wochenbericht", .4) - .1; cut(tb3, 540, 500, 1.4); FX += [("chime", tb3, .4, .6)]
tl3 = wf("s3", "Lautsprecher", .7) - .15; cut(tl3, 970, 1000, 1.3); wavepulse("m3b", tl3, 7); wavepulse("m3a", tl3, 7)
# s4 Jonas mit Ladekabel-Kette
t4 = t["s4"]; cut(t4, 540, 1100, 1.0); th4 = wf("s4", "Halskette", .7) - .1
cut(th4, 540, 1300, 1.6); J.append(f'tl.fromTo("#sp4", {{ opacity: 0 }}, {{ opacity: 1, duration: .1, yoyo: true, repeat: 7, immediateRender: false }}, {F(th4)});'); FX += [("chime", th4, .45, .8)]
# s5 Profi: Handy fliegt in die Schublade
t5 = t["s5"]; cut(t5, 400, 1000, 1.15); tfl = wf("s5", "fliegt", .6) - .05
cut(wf("s5", "drei", .3) - .1, 330, 700, 1.5)
fly("#fly5", tfl, {"x": 0, "y": 0, "rotation": 0}, {"x": 140, "y": 160, "rotation": 200}, .5, "power2.in"); cut(tfl, 640, 1200, 1.1); FX += [("whoosh", tfl, .4, .4), ("klong", tfl + .5, .45, .5)]
J.append(f'tl.set("#fly5", {{ opacity: 0 }}, {F(tfl + .5)});')
# s6 Geheimnis (Banner)
t6 = t["s6"]; cut(t6, 540, 1000, 1.0); cam(t6 + .05, 540, 1100, 1.2, 1.5, "none")
toh = wf("s6", "Omas", .45) - .1; cut(toh, 330, 1200, 1.7); pop("#sg6", toh, .3, "50% 50%"); FX += [("pop", toh, .5, .3), ("glitch", toh + .1, .3, .4)]
tz6 = wf("s6", "Zweites", .7) - .1; cut(tz6, 540, 900, 1.15)
# s7 Platz unter den Lautsprechern
t7 = t["s7"]; cut(t7, 540, 1300, 1.3); cam(t7 + .05, 540, 1000, 1.0, max(.5, T["s7"]["slot"] - .2), "power1.inOut"); FX += [("riser", t7, .3, 1.0)]
wavepulse("m7a", t7 + .3, 9); wavepulse("m7b", t7 + .3, 9)
# s8/s9 Oma 0:00 -> Tablet 40:00
t8 = t["s8"]; cut(t8, 540, 1100, 1.1); tn8 = wf("s8", "null", .35) - .1; cut(tn8, 540, 700, 1.3); FX += [("chime", tn8, .45, .6)]
tk8 = wf("s8", "klatscht", .8) - .15; cut(tk8, 540, 1500, 1.0); FX += [("blips", tk8, .3, .8)]
for k in (0, 1, 3, 4): J.append(f'tl.to("#t8{k}", {{ y: -30, duration: .12, yoyo: true, repeat: 5 }}, {F(tk8)});')
t9 = t["s9"]; cut(t9, 540, 900, 1.25); ttb = wf("s9", "Tablet", .4) - .05
settext("z8-t", ttb, "TABLET 40:00", "HANDY 0:00"); J.append(f'tl.set("#z8-r", {{ attr: {{ fill: "{R}" }} }}, {F(ttb)}); tl.set("#z8-r", {{ attr: {{ fill: "{G}" }} }}, {F(max(0, ttb - .03))}); tl.set("#tab8", {{ opacity: 1 }}, {F(ttb)});')
cut(ttb, 540, 820, 1.3); shake(ttb + .05, 7, 12); FX += [("hit", ttb, .6, .6)]
tst = wf("s9", "strickt", .75) - .15; cut(tst, 540, 1250, 1.3); expr("o8", "happy", "smug", tst); wobble("#o8", tst, 5, 3, .15)
# s10/s11 Krause
t10 = t["s10"]; cut(t10, 420, 1000, 1.1); tr10 = wf("s10", "ruft", .45) - .1
cut(tr10, 600, 800, 1.0); pop("#bub10", tr10 + .05, .25, "50% 50%"); expr("k10", "determined", "smug", tr10); FX += [("pop", tr10 + .05, .4, .3)]
J.append('tl.set("#bub10", { opacity: 0 }, 0);')
t11 = t["s11"]; cut(t11, 300, 900, 1.3); wavepulse("m11", t11, 9); FX += [("klong", t11, .4, .5)]
tk11 = wf("s11", "Davon", .5) - .1; cut(tk11, 540, 1000, 1.0); pop("#sg11", tk11, .3, "50% 50%")
J.append(f'tl.fromTo("#cats", {{ opacity: 0, scale: .4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false }}, {F(wf("s11", "Katzenvideos", .8) - .1)});')
FX += [("boing", wf("s11", "Katzenvideos", .8) - .1, .4, .3)]
# s12 Jonas wird vorgelesen
t12 = t["s12"]; cut(t12, 540, 700, 1.3); FX += [("hit", t12 + .2, .5, .6)]
thj = wf("s12", "halbe", .4) - .1; cut(thj, 380, 1450, 1.2); FX += [("blips", thj, .35, .8)]
for k in range(3): J.append(f'tl.to("#t12{k}", {{ y: -40, duration: .12, yoyo: true, repeat: 7 }}, {F(thj)});')
tsh = wf("s12", "stöhnt", .8) - .25; cut(tsh, 700, 1450, 1.2); FX += [("splat", tsh, .3, .4)]
# s13 Bürgermeister stockt bei seiner eigenen Zahl
t13 = t["s13"]; cut(t13, 540, 1000, 1.0); cam(t13 + .05, 540, 900, 1.2, 1.3, "none")
tez = wf("s13", "Zahl", .45) - .1; cut(tez, 540, 600, 1.15); FX += [("tick", tez, .35, .8)]
tsk = wf("s13", "stockt", .6) - .1; cut(tsk, 540, 900, 1.9); expr("b13", "neutral", "sweat", tsk)
thu = wf("s13", "Hustet", .75) - .05; shake(thu, 7, 10); cut(thu, 540, 1100, 1.4); FX += [("hit", thu, .3, .3)]
tnx = wf("s13", "Nächster", .85) - .1; cut(tnx, 540, 1000, 1.0); FX += [("whoosh", tnx, .4, .4)]
# s14 Mein Name – ich grinse
t14 = t["s14"]; cut(t14, 480, 1000, 1.1); tgr = wf("s14", "grinse", .5) - .1; cut(tgr, 480, 1150, 1.7); expr("i14", "smug", "grin", tgr)
cut(wf("s14", "immer", .75) - .1, 480, 800, 1.2)
# s15 Twist: Gerät 1 / Gerät 2 / Zusammen
t15 = t["s15"]; cut(t15, 540, 700, 1.2); FX += [("tick", t15, .35, 1.0)]
tg2 = wf("s15", "zwei", .4) - .1; pop("#g2", tg2, .25, "50% 50%"); cut(tg2, 540, 650, 1.1); FX += [("pop", tg2, .5, .3)]
tzs = wf("s15", "Zusammen", .75) - .1; cut(tzs, 540, 900, 1.0); FX += [("riser", tzs - .6, .4, .7)]
pop("#gs", tzs + .2, .35, "50% 50%"); shake(tzs + .6, 9, 16); FX += [("hit", tzs + .6, .8, .8)]
cut(wf("s15", "vierzig", .95) - .1, 540, 1250, 1.35)
# s16 Konto
t16 = t["s16"]; cut(t16, 540, 1100, 1.0); J.append(f'tl.fromTo("#lines16", {{ opacity: 0 }}, {{ opacity: 1, duration: .4, immediateRender: false }}, {F(wf("s16", "selben", .4) - .2)});')
FX += [("glitch", wf("s16", "selben", .4) - .2, .4, .5)]
tzm = wf("s16", "Zwanzig", .55) - .1; cut(tzm, 540, 1500, 1.25); pop("#sg16", tzm, .3, "50% 50%"); FX += [("klong", tzm, .5, .5)]
# s17 Jonas klatscht langsam
t17 = t["s17"]; cut(t17, 700, 1150, 1.1); J.append('tl.set("#bub17", { opacity: 0 }, 0);')
for k in range(3): FX += [("splat", t17 + .3 + k * .55, .35, .3)]
J.append(f'tl.to("#j17-a1", {{ scaleX: .85, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t17 + .2)});')
twk = wf("s17", "Willkommen", .55) - .1; cut(twk, 540, 900, 1.0); pop("#bub17", twk, .3, "50% 50%")
cut(wf("s17", "Klub", .85) - .1, 270, 1150, 2.0)
# s18 App mit 9 Stunden + Trommelwirbel-Pause
t18 = t["s18"]; cut(t18, 540, 1000, 1.0); cam(t18 + .05, 540, 1050, 1.3, max(.5, T["s18"]["slot"] - .2), "none")
tn18 = wf("s18", "neun", .7) - .1; pop("#z18", tn18, .3, "50% 50%"); FX += [("hit", tn18, .5, .5)]
J.append(f'tl.to("#app18", {{ opacity: .4, duration: .12, yoyo: true, repeat: 9, ease: "steps(1)" }}, {F(tn18 + .4)}); tl.to("#dark18", {{ opacity: .35, duration: .8 }}, {F(tn18 + .3)});')
FX += [("wirbel", tn18 + .3, .45, max(.8, en("s18") - tn18 - .3))]
# s19 Frage
t19 = t["s19"]; cut(t19, 540, 1000, 1.1); cam(t19 + .05, 540, 1000, 1.3, max(.5, T["s19"]["slot"] - .2), "none"); FX += [("whoosh", t19, .3, .4)]
J.append(f'tl.to("#st19-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t19 + .3)});')
# s20 Loop zurück zum Split – jetzt ich 11:40 vs. Jonas 11:20
t20 = t["s20"]; cut(t20, 540, 960, 1.15); cam(t20 + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", t20, .3, .4)]
J.append(f'tl.to("#ziz-in", {{ opacity: .3, duration: .25, yoyo: true, repeat: 11, ease: "steps(1)" }}, {F(t20)});')
cut(wf("s20", "Teil", .4) - .1, 270, 1150, 1.3); cut(wf("s20", "dann", .7) - .1, 540, 960, 1.0)

sets = [("SPLIT", 0, tv), ("MAST", tv, t2), ("SPLIT", t2, en("s2")), ("RATHAUS", t3, en("s3")), ("JONAS", t4, en("s4")), ("PROFI", t5, en("s5")), ("GEHEIM", t6, en("s6")), ("PLATZ", t7, en("s7")),
        ("OMA", t8, en("s9")), ("KRAUSE", t10, en("s10")), ("KATZE", t11, en("s11")), ("JONASB", t12, en("s12")), ("BGM", t13, en("s13")), ("ICH", t14, en("s14")), ("TWIST", t15, en("s15")),
        ("KONTO", t16, en("s16")), ("KLUB", t17, en("s17")), ("APP", t18, en("s18")), ("FRAGE", t19, en("s19")), ("LOOP", t20, END)]
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 1</div>'
r_ = "<span style='color:#ff4d5a'>"; g_ = "<span style='color:#2dc653'>"; X = "</span>"
OBEN = [(0, f"ÜBER {r_}4 STD{X} = VORGELESEN"), (t2, f"ICH {g_}3:59{X} vs JONAS {r_}11:20{X}"), (t3, "📢 SONNTAG: WOCHENBERICHT"), (t4, "🔌 KABEL = KETTE"),
        (t5, f"{g_}3:59{X} → SCHUBLADE"), (t6, "🤫 ZWEITES HANDY"), (t7, "📢 SONNTAG 18:00"), (t8, f"OMA: {g_}0:00{X}"), (t9, f"TABLET: {r_}40:00{X}"),
        (t10, f"KRAUSE: {r_}6:00{X}"), (t11, "🐱 5 STD KATZEN"), (t12, f"JONAS: {r_}11:20{X}"), (t13, "BÜRGERMEISTER: …"), (t14, f"ICH: {g_}3:59{X} 😎"),
        (t15, f"{g_}3:59{X} + {r_}7:41{X}"), (t16, f"ICH {r_}11:40{X} > JONAS"), (t17, "WILLKOMMEN IM KLUB"), (t18, f"1 APP: {r_}9 STD{X}"), (t19, "WELCHE APP?"),
        (t20, f"ICH {r_}11:40{X} vs JONAS {r_}11:20{X}")]
OBEN.sort(key=lambda x: x[0])
HOT = {"HANDYZEIT", "STUNDEN", "VORGELESEN", "JONAS", "OMA", "OMAS", "HANDY", "GEHEIMNIS", "KONTO", "TABLET", "KRAUSE", "NACHRICHTEN", "KATZENVIDEOS",
       "BÜRGERMEISTER", "ZUSAMMEN", "APP", "TEIL", "KLUB", "ZWEITES", "LADEKABEL", "SCHUBLADE"}
try:
    from clampcam import clamp_cam; clamp_cam(J)
except Exception as e:
    print("clampcam übersprungen:", e)
finish(S, sets, OBEN, FX, HOT, tag, banner=("TEIL 2?", "➕ FOLGEN"), oben_top=150, cap_top=1620, banner_top=360)
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)

import re as _re
_rng = [(st("s7"), en("s8")), (st("s12"), en("s12"))]
def _hi(m):
    t0 = float(m.group(2))
    return m.group(0).replace('class="wd clip"', 'class="wd clip" style="top:1450px"') if any(a - .01 <= t0 < b - .01 for a, b in _rng) else m.group(0)
_c = open("compositions/caps.html", encoding="utf-8").read()
_c = _re.sub(r'<div id="(w\d+)" class="wd clip" data-start="([0-9.]+)"', _hi, _c)
open("compositions/caps.html", "w", encoding="utf-8").write(_c)
print("Untertitel hoch:", _c.count('style="top:1450px"'))
