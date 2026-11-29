"""STORY-FORMAT „In dieser Stadt …“ – Serie „Sprachnachrichten-Stadt“, TEIL 2: Meine 6 Stunden verraten – ich rappe heimlich Omas Kartoffelsalat-Rezept.
Aufruf: /usr/bin/python3 tools/sprach2.py  (liest voice.json = voice-sprach2.json + assets/vo/timing.json; Bausteine aus tools/bausteine.py, Figuren/Requisiten wie sprach1.py;
Musik = fester Hintergrund-Sound assets/bgm.mp3 über tools/story_musik.py)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bausteine import *

# ---------- zusätzliche Mimik / Haare / Zubehör ----------
FACES["sneeze"] = ('<path d="M-46 -4 L-16 -4 M16 -4 L46 -4" stroke="#111" stroke-width="8" stroke-linecap="round"/><path d="M-50 -24 L-14 -14 M50 -24 L14 -14" stroke="#111" stroke-width="6" stroke-linecap="round"/>'
                   '<ellipse cx="0" cy="40" rx="22" ry="20" fill="#5a1a1a" stroke="#111" stroke-width="4"/>')
FACES["angry"] = (E(-30, 2) + E(30, 2) + '<path d="M-52 -34 L-12 -14 M52 -34 L12 -14" stroke="#111" stroke-width="9" stroke-linecap="round"/>'
                  '<path d="M-26 46 Q0 28 26 46" stroke="#111" stroke-width="8" fill="none" stroke-linecap="round"/>')
FACES["smug"] = ('<path d="M-46 -6 H-14" stroke="#111" stroke-width="8" stroke-linecap="round"/>' + E(30, -5) +
                 '<path d="M-24 34 Q4 48 30 28" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>')
HAIR["jonas"] = lambda c: (f'<path d="M-100 -30 V-96 Q-100 -112 -84 -112 H84 Q100 -112 100 -96 V-30 L80 -70 H-80 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
                           '<path d="M-104 -70 Q-104 -150 0 -150 Q104 -150 104 -70 Z" fill="#e63946" stroke="#111" stroke-width="5"/><rect x="-150" y="-86" width="90" height="26" rx="10" fill="#c1121f" stroke="#111" stroke-width="4"/>')
HAIR["ich"] = lambda c: f'<path d="M-100 -36 V-100 Q-100 -114 -86 -114 H86 Q100 -114 100 -100 V-36 L74 -64 L40 -80 L0 -66 L-40 -84 L-76 -62 Z" fill="{c}" stroke="#111" stroke-width="4"/>'
HAIR["cap"] = lambda c: (f'<path d="M-104 -60 Q-104 -150 0 -150 Q104 -150 104 -60 Z" fill="{c}" stroke="#111" stroke-width="5"/><rect x="-20" y="-82" width="190" height="26" rx="10" fill="{c}" stroke="#111" stroke-width="4"/>')
HAIR["beanie"] = lambda c: (f'<path d="M-104 -40 V-110 Q-104 -150 -60 -152 H60 Q104 -150 104 -110 V-40 Z" fill="{c}" stroke="#111" stroke-width="5"/><rect x="-110" y="-62" width="220" height="40" rx="12" fill="#111" opacity=".3"/>')
HAIR["hut"] = lambda c: ('<path d="M-100 -30 V-90 L-80 -70 H80 L100 -90 V-30 Z" fill="#ccc"/><rect x="-140" y="-120" width="280" height="30" rx="10" fill="#111"/><rect x="-80" y="-250" width="160" height="140" rx="10" fill="#111"/><rect x="-80" y="-150" width="160" height="26" fill="#e63946"/>')
JONAS_EX = ("happy", "angry", "shock", "laugh", "confused", "sneeze", "panic", "joy" if "joy" in FACES else "laugh", "neutral")
JONAS_EX = tuple(dict.fromkeys(JONAS_EX))
def jonas(uid, start="happy", shirt="#e63946", arm=("down", "down"), arm2=None, extra=""):
    return person(uid, "jonas", "#f4d35e", shirt, exprs=JONAS_EX, start=start, arm=arm, arm2=arm2, extra=extra)
ICH_EX = ("happy", "smug", "shock", "laugh", "determined", "neutral")
MONO = '<rect x="12" y="-26" width="40" height="40" rx="8" fill="#cde" fill-opacity=".4" stroke="#d4a017" stroke-width="6"/><path d="M52 0 Q70 60 50 110" stroke="#d4a017" stroke-width="4" fill="none"/>'
BOW = '<g transform="translate(0 -292)"><path d="M0 0 L-60 -32 V32 Z M0 0 L60 -32 V32 Z" fill="#7b2cbf" stroke="#111" stroke-width="5"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#5a189a" stroke="#111" stroke-width="4"/></g>'
def ich(uid, start="happy", fancy=False, arm=("down", "down")):
    return person(uid, "ich", "#6b3e26", "#118ab2", exprs=ICH_EX, start=start, arm=arm, head_acc=MONO if fancy else "", extra=BOW if fancy else "")
KR_ACC = '<rect x="-62" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><rect x="14" y="-22" width="48" height="36" rx="8" fill="none" stroke="#111" stroke-width="6"/><path d="M-14 -6 H14" stroke="#111" stroke-width="6"/>'
OMA_ACC = '<rect x="-64" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/><rect x="18" y="-20" width="46" height="34" rx="16" fill="none" stroke="#555" stroke-width="5"/>'
SASH = '<path d="M-90 -290 L90 -80" stroke="#e63946" stroke-width="34"/><rect x="-24" y="-240" width="48" height="48" rx="24" fill="#ffd166" stroke="#111" stroke-width="4"/>'
def bgm_(uid, start="neutral", arm=("down", "down"), extra=""):
    return person(uid, "hut", "#ccc", "#264653", exprs=("neutral", "shock", "confused", "happy", "determined"), start=start, arm=arm, extra=SASH + extra)
def hamster(uid, s=1.0, x=0, y=0):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><rect x="-150" y="-260" width="300" height="260" rx="90" fill="#f4a261" stroke="#111" stroke-width="7"/>'
            '<rect x="-100" y="-150" width="200" height="150" rx="70" fill="#fff1e0"/><rect x="-130" y="-300" width="70" height="70" rx="30" fill="#f4a261" stroke="#111" stroke-width="6"/><rect x="60" y="-300" width="70" height="70" rx="30" fill="#f4a261" stroke="#111" stroke-width="6"/>'
            + E(-50, -190, 14) + E(50, -190, 14) + '<rect x="-14" y="-160" width="28" height="18" rx="8" fill="#ff8fa3" stroke="#111" stroke-width="3"/>'
            '<rect x="-95" y="-150" width="50" height="34" rx="16" fill="#ff8fa3" opacity=".6"/><rect x="45" y="-150" width="50" height="34" rx="16" fill="#ff8fa3" opacity=".6"/></g>')
def cm_badge(uid, text, y=-600, size=70, vis=True, col="#ffd166"):
    return badge(uid, text, col=col, fg="#111", size=size, y=y, vis=vis, chars=max(4, len(text)))
def grow(sel, t, a, b, d=.22, ease="back.out(2)"):
    J.append(f'tl.fromTo("{sel}", {{ scale: {a}, transformOrigin: "50% 100%" }}, {{ scale: {b}, duration: {d}, ease: "{ease}", immediateRender: false }}, {F(t)});')
def wrap(uid, content, x, fy, s):  # Figur mit eigener Schrumpf-Gruppe (Ursprung = Füße)
    return f'<g transform="translate({x} {fy})"><g id="{uid}" transform="scale({s})">{content}</g></g>'
def puff(uid, x, y, r=60):
    return (f'<g id="{uid}" opacity="0" transform="translate({x} {y})">' + "".join(f'<rect x="{dx - r / 2:.0f}" y="{dy - r / 2:.0f}" width="{r}" height="{r}" rx="{r / 2:.0f}" fill="#fff" stroke="#111" stroke-width="4"/>'
            for dx, dy in ((-r, 0), (r, 0), (0, -r), (0, r * .6), (-r * .7, -r * .7), (r * .7, -r * .7))) +
            f'<text x="0" y="{r * .25:.0f}" text-anchor="middle" style="font:900 {r * .8:.0f}px {FONT};fill:#e63946;stroke:#111;stroke-width:3px;paint-order:stroke">PLOPP</text></g>')
def plopp(uid, t, d=.45):
    J.append(f'tl.fromTo("#{uid}", {{ opacity: 1, scale: .3, transformOrigin: "50% 50%" }}, {{ opacity: 0, scale: 1.5, duration: {d}, ease: "power2.out", immediateRender: false }}, {F(t)});')


# ---------- Teil 2: Figuren-Varianten + neue Requisiten ----------
JONAS_EX = ("happy", "angry", "shock", "laugh", "confused", "panic", "neutral", "determined", "grin", "relief")
def jonas(uid, start="happy", shirt="#e63946", arm=("down", "down"), arm2=None, extra=""):
    return person(uid, "jonas", "#f4d35e", shirt, exprs=JONAS_EX, start=start, arm=arm, arm2=arm2, extra=extra)
def krause(uid, start="neutral", arm=("down", "front"), exprs=("neutral", "shock", "confused", "laugh", "happy"), extra=""):
    return person(uid, "glatze", "#555", "#6c757d", exprs=exprs, start=start, arm=arm, head_acc=KR_ACC, extra=extra)
SOCKPULLI = "#80ed99"
STRIPES = '<path d="M-98 -250 H98 M-98 -190 H98 M-98 -130 H98" stroke="#38b000" stroke-width="12"/>'
def oma(uid, start="happy", arm=("up", "up"), exprs=("happy", "laugh", "shock", "grin", "wink")):
    return person(uid, "oma", "#e0e0e0", SOCKPULLI, exprs=exprs, start=start, arm=arm, head_acc=OMA_ACC, extra=STRIPES)
def tiny(uid, k, ex="happy", arm=("up", "up")):
    hair = ("mann", "lena", "oma", "ich", "cap", "beanie")[k % 6]
    hc = ("#3d2b1f", "#f4d35e", "#ddd", "#111", "#7b2cbf", "#2d6a4f")[k % 6]
    sh = ("#e76f51", "#3a86ff", "#9d4edd", "#06d6a0", "#ffbe0b", "#ef476f")[k % 6]
    return person(uid, hair, hc, sh, skin=("#f2c9a5", "#c68642", "#8d5524")[k % 3], exprs=(ex,), start=ex, arm=arm)
def txt(x, y, s, size=60, col="#111", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font:900 {size}px {FONT};fill:{col}" {extra}>{s}</text>'
def sign(uid, x, y, wd, h, lines, col="#fff", fg="#111", size=70, vis=True, rot=0):
    t = "".join(txt(0, -h / 2 + 30 + (k + .85) * size * 1.15 - 10, l, size, fg) for k, l in enumerate(lines))
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) rotate({rot})"><g id="{uid}-in"><rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="26" fill="#000" opacity=".25"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="26" fill="{col}" stroke="#111" stroke-width="8"/>{t}</g></g>')
def teacup(uid, x, y, s=1.0, inner=""):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="10" rx="230" ry="40" fill="#fff" stroke="#111" stroke-width="7"/>'
            f'{inner}'
            '<path d="M-170 -170 H170 L140 0 Q0 40 -140 0 Z" fill="#fff" stroke="#111" stroke-width="8"/><path d="M-160 -120 H160" stroke="#e63946" stroke-width="14"/>'
            '<path d="M168 -140 Q260 -130 240 -60 Q220 -10 150 -30" stroke="#111" stroke-width="30" fill="none"/><path d="M168 -140 Q260 -130 240 -60 Q220 -10 150 -30" stroke="#fff" stroke-width="16" fill="none"/>'
            '<g transform="translate(110 -170)"><rect x="-10" y="-210" width="30" height="210" fill="#ff006e" stroke="#111" stroke-width="5"/><rect x="-10" y="-210" width="30" height="40" fill="#fff" opacity=".6"/></g>'
            '<g opacity=".7"><rect x="100" y="-470" width="50" height="50" rx="25" fill="#ddd"/><rect x="130" y="-540" width="70" height="70" rx="35" fill="#eee"/></g></g>')
def chalkbox(uid, x, y, s=1.0, inner=""):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})">{inner}<rect x="-160" y="-170" width="320" height="170" rx="10" fill="#4361ee" stroke="#111" stroke-width="8"/>'
            f'<rect x="-160" y="-170" width="320" height="40" fill="#fff" opacity=".35"/>{txt(0, -60, "KREIDE", 62, "#fff")}</g>')
def matchbox(uid, x, y, s=1.0, inner=""):
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})">{inner}<rect x="-220" y="-150" width="440" height="150" rx="8" fill="#f4a261" stroke="#111" stroke-width="8"/>'
            f'<rect x="-190" y="-130" width="380" height="110" fill="#e63946" stroke="#111" stroke-width="5"/>{txt(0, -55, "ZÜNDHÖLZER", 46, "#fff")}</g>')
def pigeon(uid, x, y, s=1.0, scrap=False):
    sc = '<g id="scrapb" opacity="0"><rect x="-480" y="-380" width="120" height="80" fill="#f1e3c4" stroke="#111" stroke-width="5" transform="rotate(-15 -420 -340)"/></g>' if scrap else ""
    return (f'<g id="{uid}" transform="translate({x} {y}) scale({s})"><g id="{uid}-in"><rect x="-230" y="-260" width="460" height="300" rx="140" fill="#adb5bd" stroke="#111" stroke-width="8"/><rect x="-330" y="-480" width="230" height="230" rx="80" fill="#8d99ae" stroke="#111" stroke-width="8"/>'
            '<rect x="-300" y="-300" width="170" height="60" rx="20" fill="#7b2cbf" opacity=".5"/>' + WEYE(-250, -400, -8, 0) + '<path d="M-330 -380 L-420 -350 L-330 -330 Z" fill="#fb8500" stroke="#111" stroke-width="5"/>'
            f'{sc}<rect x="100" y="-240" width="220" height="80" rx="30" fill="#6c757d" stroke="#111" stroke-width="6"/><path d="M-60 40 V120 M60 40 V120" stroke="#fb8500" stroke-width="16"/></g></g>')
def rapper(uid, hair, col, shirt):
    return person(uid, hair, col, shirt, exprs=("determined", "laugh"), start="determined", arm=("mic", "up"),
                  extra='<g transform="translate(74 -300)"><rect x="-14" y="-10" width="28" height="90" rx="8" fill="#333"/><rect x="-26" y="-60" width="52" height="56" rx="20" fill="#888" stroke="#111" stroke-width="4"/></g>'
                        '<path d="M-60 -290 Q0 -200 60 -290" stroke="#ffd166" stroke-width="14" fill="none"/>')
def ant_head(x, y, s):  # Fühler über Klötzchen-Kopf
    return f'<path d="M{x - 40 * s} {y - 90 * s} L{x - 80 * s} {y - 170 * s} M{x + 40 * s} {y - 90 * s} L{x + 80 * s} {y - 170 * s}" stroke="#111" stroke-width="{8 * s}" stroke-linecap="round"/>'
def notes(uid, x, y, n=4, col="#7b2cbf"):
    return (f'<g id="{uid}" opacity="0">' + "".join(f'<g transform="translate({x + (k % 2) * 160 - 80} {y - k * 110}) rotate({(-1) ** k * 12})"><rect x="0" y="-70" width="12" height="80" fill="{col}"/><rect x="-34" y="0" width="46" height="34" rx="16" fill="{col}" stroke="#111" stroke-width="3"/><path d="M12 -70 L50 -50 V-30 L12 -50 Z" fill="{col}"/></g>' for k in range(n)) + '</g>')
def mini_rathaus(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-200" width="280" height="200" fill="#f8f9fa" stroke="#111" stroke-width="7"/><path d="M-160 -196 L0 -300 L160 -196 Z" fill="#ced4da" stroke="#111" stroke-width="7"/>'
            + "".join(f'<rect x="{-110 + k * 80}" y="-160" width="50" height="70" fill="#bde0fe" stroke="#111" stroke-width="4"/>' for k in range(3)) +
            f'<rect x="-30" y="-80" width="60" height="80" fill="#6b4226" stroke="#111" stroke-width="5"/>{txt(0, -212, "RATHAUS", 34)}</g>')
def ruler_v(uid, x, y0, y1, label, wd=110):
    n = int((y0 - y1) / 60)
    return (f'<g id="{uid}"><rect x="{x}" y="{y1}" width="{wd}" height="{y0 - y1}" fill="#ffd166" stroke="#111" stroke-width="7"/>' +
            "".join(f'<rect x="{x}" y="{y0 - k * 60}" width="{40 if k % 2 else 70}" height="7" fill="#111"/>' for k in range(1, n)) +
            f'<rect x="{x - 40}" y="{y1 - 100}" width="{wd + 80}" height="96" rx="22" fill="#111"/>{txt(x + wd / 2, y1 - 30, label, 64, "#ffd166")}</g>')
def confetti(uid, n=40, y0=200):
    cols = ("#e63946", "#ffd166", "#06d6a0", "#118ab2", "#ef476f", "#8338ec")
    return f'<g id="{uid}" opacity="0">' + "".join(f'<rect class="cf" x="{(k * 97) % 1060}" y="{y0 + (k * 53) % 500}" width="22" height="36" fill="{cols[k % 6]}" transform="rotate({k * 37 % 90} {(k * 97) % 1060} {y0 + (k * 53) % 500})"/>' for k in range(n)) + '</g>'
SEPIA = '<filter id="sepia"><feColorMatrix type="matrix" values=".39 .77 .19 0 0 .35 .69 .17 0 0 .27 .53 .13 0 0 0 0 0 1 0"/></filter>'

# ---------- Sprachnachrichten-Stadt: Figuren + Requisiten ----------
ICH_EX2 = ("happy", "smug", "shock", "panic", "determined", "neutral", "grin", "laugh", "confused")
def ich_(uid, start="happy", arm=("down", "down"), extra="", exprs=ICH_EX2):
    return person(uid, "ich", "#6b3e26", "#118ab2", exprs=exprs, start=start, arm=arm, extra=extra)
CURLERS = "".join(f'<rect x="{x - 22}" y="-132" width="44" height="34" rx="12" fill="{c}" stroke="#111" stroke-width="4"/>' for x, c in ((-60, "#ff8fab"), (0, "#4cc9f0"), (60, "#ffd166")))
def oma_(uid, start="happy", arm=("down", "front"), extra="", exprs=("happy", "laugh", "grin", "wink", "smug", "determined")):
    return person(uid, "oma", "#e0e0e0", "#9d4edd", exprs=exprs, start=start, arm=arm, head_acc=OMA_ACC + CURLERS, extra=extra)
def emil(uid, start="happy", arm=("down", "front"), extra="", exprs=("happy", "shock", "panic", "laugh", "sad", "neutral")):
    return person(uid, "cap", "#e63946", "#f77f00", skin="#c68642", exprs=exprs, start=start, arm=arm, extra=extra)
TIE = '<path d="M0 -296 L-18 -270 L0 -150 L18 -270 Z" fill="#2d6a4f" stroke="#111" stroke-width="4"/>'
def krause_(uid, start="neutral", arm=("down", "mic"), extra="", exprs=("neutral", "smug", "wink", "shock", "determined", "happy")):
    return person(uid, "glatze", "#555", "#adb5bd", exprs=exprs, start=start, arm=arm, head_acc=KR_ACC, extra=TIE + extra)
PHONE_R = '<g transform="translate(196 -330)"><rect x="-30" y="-56" width="60" height="104" rx="12" fill="#222" stroke="#111" stroke-width="4"/><rect x="-22" y="-46" width="44" height="80" rx="6" fill="#8ecae6"/></g>'
PHONE_M = '<g transform="translate(74 -300)"><rect x="-30" y="-56" width="60" height="104" rx="12" fill="#222" stroke="#111" stroke-width="4"/><rect x="-22" y="-46" width="44" height="80" rx="6" fill="#8ecae6"/><rect x="-8" y="-6" width="16" height="16" rx="8" fill="#e63946"/></g>'
TABLET = '<g transform="translate(196 -330)"><rect x="-70" y="-90" width="140" height="170" rx="16" fill="#222" stroke="#111" stroke-width="5"/><rect x="-58" y="-78" width="116" height="146" rx="8" fill="#cdb4db"/><rect x="-14" y="-20" width="28" height="28" rx="14" fill="#e63946"/></g>'
def mast(uid, x, y, s=1.0, rot=0):
    horn = lambda dx, r: (f'<g transform="translate({dx} -560) rotate({r})"><path d="M0 -30 L130 -90 V90 L0 30 Z" fill="#adb5bd" stroke="#111" stroke-width="7"/>'
                          f'<rect x="-40" y="-36" width="50" height="72" rx="10" fill="#6c757d" stroke="#111" stroke-width="6"/><rect x="120" y="-90" width="22" height="180" rx="8" fill="#ced4da" stroke="#111" stroke-width="5"/></g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-18" y="-560" width="36" height="560" fill="#495057" stroke="#111" stroke-width="6"/>'
            f'<g id="{uid}" transform="rotate({rot} 0 -560)">{horn(30, 0)}<g transform="scale(-1 1)">{horn(30, 0)}</g></g>'
            f'<g id="{uid}-w" opacity="0">' + "".join(f'<path d="M{200 + k * 50} {-640 + k * 10} Q{240 + k * 60} -560 {200 + k * 50} {-480 - k * 10}" stroke="#ffd166" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)) +
            "".join(f'<path d="M{-200 - k * 50} {-640 + k * 10} Q{-240 - k * 60} -560 {-200 - k * 50} {-480 - k * 10}" stroke="#ffd166" stroke-width="12" fill="none" stroke-linecap="round"/>' for k in range(3)) + '</g></g>')
def duck(uid, x, y, s=1.0, vis=True):
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="6" rx="130" ry="18" fill="#000" opacity=".2"/>'
            '<rect x="-120" y="-150" width="240" height="150" rx="60" fill="#ffd60a" stroke="#111" stroke-width="7"/><rect x="-40" y="-300" width="150" height="150" rx="50" fill="#ffd60a" stroke="#111" stroke-width="7"/>'
            '<path d="M100 -230 L180 -215 L100 -195 Z" fill="#fb8500" stroke="#111" stroke-width="5"/>' + E(50, -240, 11) +
            '<path d="M20 -268 L80 -256" stroke="#111" stroke-width="7" stroke-linecap="round"/><path d="M-30 6 V30 M30 6 V30" stroke="#fb8500" stroke-width="14"/></g>')
def wave(x, y, n=18, wd=520, h=70, col="#2dc653", uid=None):
    idp = f' id="{uid}"' if uid else ""
    return f'<g{idp}>' + "".join(f'<rect x="{x + k * wd / n:.0f}" y="{y - (h * (.3 + .7 * abs(((k * 37) % 11) / 10))) / 2:.0f}" width="{wd / n * .55:.0f}" height="{h * (.3 + .7 * abs(((k * 37) % 11) / 10)):.0f}" rx="6" fill="{col}"/>' for k in range(n)) + '</g>'
def vbadge(uid, x, y, t, col, wd=330, vis=True, size=86):
    return sign(uid, x, y, wd, 130, [t], col=col, fg="#fff", size=size, vis=vis)
def bus_bg():
    return ('<rect width="1080" height="1920" fill="#8ecae6"/>' + street_bg().replace('<rect width="1080" height="1920" fill="#8ecae6"/>', ''))


# ---------- Teil 2: zusätzliche Mimik / Requisiten ----------
FACES["gap"] = (E(-30, -8) + E(30, -8) + '<path d="M-40 18 Q0 72 40 18 Z" fill="#5a1a1a" stroke="#111" stroke-width="5"/>'
                '<rect x="-30" y="20" width="22" height="16" fill="#fff"/><rect x="8" y="20" width="22" height="16" fill="#fff"/>')
CHAIN = '<path d="M-70 -290 Q0 -170 70 -290" stroke="#ffd166" stroke-width="16" fill="none"/><rect x="-22" y="-215" width="44" height="44" rx="8" fill="#ffd166" stroke="#111" stroke-width="4"/>'
SHADES = '<rect x="-70" y="-26" width="58" height="36" rx="10" fill="#111"/><rect x="12" y="-26" width="58" height="36" rx="10" fill="#111"/><path d="M-12 -12 H12" stroke="#111" stroke-width="6"/>'
MICX = '<g transform="translate(74 -300)"><rect x="-12" y="-6" width="24" height="96" rx="8" fill="#333"/><rect x="-28" y="-62" width="56" height="60" rx="24" fill="#888" stroke="#111" stroke-width="4"/></g>'
CARD = '<g transform="translate(196 -330) rotate(10)"><rect x="-60" y="-80" width="120" height="160" rx="10" fill="#fff" stroke="#111" stroke-width="5"/><rect x="-36" y="-60" width="72" height="72" rx="12" fill="#f2c9a5" stroke="#111" stroke-width="3"/><rect x="-36" y="-66" width="72" height="20" rx="8" fill="#e0e0e0"/><path d="M-36 40 Q0 20 36 50" stroke="#7b2cbf" stroke-width="6" fill="none"/></g>'
def ichk(uid, start="happy", arm=("down", "down"), extra="", exprs=ICH_EX2):  # ich mit Kopfhörer-Cap-losem Rap-Look
    return person(uid, "ich", "#6b3e26", "#118ab2", exprs=exprs, start=start, arm=arm, extra=extra)
def driver(uid, start="determined"):
    return person(uid, "mann", "#3d2b1f", "#264653", exprs=("determined", "laugh"), start=start, arm=("front", "mic"), head_acc=SHADES, extra=MICX)
def crowd(prefix, n, y0, s, x0=60, dx=None, ex="laugh", arm=("up", "up"), rows=1, dy=120):
    dx = dx or (960 / max(1, n - 1))
    out = ""
    for r in range(rows):
        for k in range(n):
            out += f'<g class="{prefix}">' + fig(tiny(f"{prefix}t{r}_{k}", k + r * 2, ex, arm=arm), x0 + k * dx + (r % 2) * dx / 2, y0 + r * dy, s * (1 - .12 * r)) + '</g>'
    return out
def folder(uid, x, y, label, sub, col="#ffd166", vis=True):
    return (f'<g id="{uid}" opacity="{1 if vis else 0}" transform="translate({x} {y})"><g id="{uid}-in"><path d="M-200 -130 H-60 L-30 -100 H200 V130 H-200 Z" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<rect x="-200" y="-70" width="400" height="200" rx="10" fill="{col}" stroke="#111" stroke-width="8"/>{txt(0, 20, label, 56)}{txt(0, 95, sub, 36, "#333")}</g></g>')
def stage_bg(sfx):
    return ('<rect width="1080" height="1920" fill="#14213d"/>' + "".join(f'<rect x="{(k * 137) % 1060}" y="{40 + (k * 71) % 500}" width="6" height="6" fill="#fff"/>' for k in range(30)) +
            '<path d="M120 0 L-200 1500 H500 Z" fill="url(#cone)"/><path d="M960 0 L580 1500 H1280 Z" fill="url(#cone)"/>' +
            '<rect x="40" y="420" width="1000" height="160" rx="20" fill="#e63946" stroke="#111" stroke-width="8"/>' + txt(540, 530, "🎉 STADTFEST 🎉", 90, "#fff") +
            mast(f"ms{sfx}1", 90, 1250, 1.0) + mast(f"ms{sfx}2", 990, 1250, 1.0) +
            '<rect x="0" y="1180" width="1080" height="120" fill="#6b4226" stroke="#111" stroke-width="8"/><rect y="1300" width="1080" height="620" fill="#0d1321"/>')

S = {}; FX = []
# --- SPLIT (s1 + Loop s21): links ich 6:00:00 mit Mikro, rechts Oma 14:00
def split(sfx, ich_label="6:00:00", oma_label="14:00"):
    L = (street_bg() + fig(ich_(f"i{sfx}", "grin", arm=("up", "mic"), extra=MICX), 270, 1450, 1.15) + notes(f"n{sfx}", 120, 1000, 3) +
         vbadge(f"bi{sfx}", 270, 700, ich_label, "#e63946", wd=470))
    crowdR = "".join(fig(tiny(f"cr{sfx}{k}", k, "laugh", arm=("up", "up")), 600 + k * 170, 1900, .55) for k in range(3))
    Rr = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + street_bg().replace('#8ecae6', '#ffd6a5') + mast(f"m{sfx}", 980, 1330, 1.1) +
          fig(oma_(f"o{sfx}", "smug", arm=("down", "front"), extra=TABLET), 790, 1450, 1.15) + crowdR + vbadge(f"bo{sfx}", 800, 700, oma_label, "#7b2cbf", wd=420))
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{L}</g><g clip-path="url(#cr{sfx})">{Rr}</g><rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')
S["SPLIT"] = split("a")
S["LOOP"] = split("z", "6:00:00", "6 JAHRE")
# --- BUSR (s2): Rückblende – ich flüstere im Bus ins Handy, alle schlafen
S["BUSR"] = (f'<defs>{SEPIA}</defs><g filter="url(#sepia)"><rect width="1080" height="1920" fill="#ffd60a"/><rect x="60" y="300" width="960" height="700" rx="40" fill="#bde0fe" stroke="#111" stroke-width="12"/>' +
             "".join(fig(tiny(f"bs{k}", k + 2, "neutral", arm=("down", "down")), x, 1500, .6) for k, x in enumerate((150, 930))) +
             txt(150, 1120, "zzz", 60, "#555") + txt(930, 1120, "zzz", 60, "#555") +
             fig(ich_("i2", "grin", arm=("down", "mic"), extra=PHONE_M), 540, 1800, 1.7) +
             bubble("bub2", ["PSST …"], 790, 780, 360, tail=(-1, 1), size=70) + '<rect y="1400" width="1080" height="520" fill="#264653" opacity=".2"/></g>' +
             f'<rect x="330" y="1640" width="420" height="90" rx="20" fill="#000" opacity=".6"/>{txt(540, 1705, "JEDEN TAG", 56, "#f1e3c4")}')
# --- RAP (s3): ich rappe das Rezept, Zutaten hüpfen
ingr = "".join(f'<text class="ig" x="{x}" y="{y}" text-anchor="middle" style="font:130px Noto Color Emoji">{e}</text>' for x, y, e in ((170, 760, "🧅"), (400, 620, "🧅"), (680, 640, "🥒"), (910, 760, "🥔"), (180, 1080, "🥔"), (900, 1080, "🥚")))
S["RAP"] = ('<rect width="1080" height="1920" fill="#7b2cbf"/>' + "".join(f'<path d="M540 1100 L{540 + 1500 * __import__("math").cos(k * .5236):.0f} {1100 + 1500 * __import__("math").sin(k * .5236):.0f}" stroke="#9d4edd" stroke-width="110"/>' for k in range(12)) +
            f'<g id="ingr">{ingr}</g>' + fig(ich_("i3", "grin", arm=("up", "mic"), extra=MICX, exprs=("grin", "laugh")), 540, 1950, 2.0) + notes("n3", 860, 1300, 4, "#ffd166") +
            bubble("bub3", ["2 ZWIEBELN, 1 GURKE,", "MAYO REIN! 🎤"], 540, 380, 900, tail=(0, 1), size=64))
# --- STADT (s4): Totale, alle Masten dröhnen, alle wippen, Riesen-Zähler
S["STADT"] = (street_bg() + mast("m4a", 150, 1250, 1.0) + mast("m4b", 930, 1250, 1.0) + notes("n4", 540, 900, 4) + crowd("c4", 5, 1800, .6, x0=110, dx=215) +
              f'<g id="cnt4"><rect x="190" y="1200" width="700" height="170" rx="40" fill="#111" stroke="#fff" stroke-width="8"/><text id="c4t" x="540" y="1315" text-anchor="middle" style="font:900 96px {FONT};fill:#ffd166">🔁 0×</text></g>')
# --- BUS2 (s5): Busfahrer mit Sonnenbrille rappt die Haltestellen
S["BUS2"] = ('<rect width="1080" height="1920" fill="#ffd60a"/><rect x="60" y="260" width="960" height="900" rx="40" fill="#bde0fe" stroke="#111" stroke-width="12"/>' +
             '<g transform="translate(860 700)"><rect x="-10" y="0" width="20" height="400" fill="#555"/><rect x="-130" y="-120" width="260" height="130" rx="20" fill="#2d6a4f" stroke="#111" stroke-width="6"/>' + txt(0, -40, "H", 80, "#ffd60a") + '</g>' +
             fig(driver("drv5"), 480, 1560, 1.5) +
             '<g transform="translate(480 1330)"><rect x="-260" y="-40" width="520" height="80" rx="40" fill="none" stroke="#111" stroke-width="30"/></g>' +
             bubble("bub5", ["NÄCHSTER HALT:", "GURKE REIN! 🥒"], 540, 420, 760, tail=(-1, 1), size=64) + '<rect y="1160" width="1080" height="760" fill="#264653" opacity=".25"/>')
# --- DOOR (s6): Emil + Enten wippen
S["DOOR"] = ('<rect width="1080" height="1920" fill="#e9c46a"/>' + "".join(f'<rect x="0" y="{k * 80}" width="1080" height="6" fill="#000" opacity=".06"/>' for k in range(24)) +
             '<rect x="200" y="520" width="680" height="1200" fill="#3d2b1f" stroke="#111" stroke-width="12"/>' +
             '<g id="emw">' + fig(emil("e6", "panic", arm=("front", "front"), exprs=("panic", "shock")), 540, 1900, 1.2) + '</g>' +
             '<rect y="1720" width="1080" height="200" fill="#adb5bd"/>' + notes("n6", 160, 1100, 3) +
             '<g id="dk1">' + duck("d61", 250, 1880, .8) + '</g><g id="dk2">' + duck("d62", 560, 1890, .7) + '</g><g id="dk3">' + duck("d63", 860, 1880, .8) + '</g>' +
             sign("emn", 540, 420, 520, 120, ["KUMPEL EMIL"], col="#fff", size=64))
# --- MATHE (s7): Krause mit Goldkette + Mikro, Tafel Ei-Brüche
S["MATHE"] = (room_bg("#e9f5db", "#b08968", win=False) + '<rect x="90" y="250" width="900" height="420" rx="16" fill="#2d6a4f" stroke="#6b4226" stroke-width="18"/>' +
              f'<g id="tf1">{txt(540, 420, "½ 🥚 + ½ 🥚", 96, "#fff")}</g><g id="tf2" opacity="0">{txt(540, 580, "= 1 🥚", 110, "#ffd166")}</g>' +
              fig(krause_("k7", "smug", arm=("up", "mic"), extra=CHAIN + MICX, exprs=("smug", "wink", "determined")), 540, 2250, 2.1) + notes("n7", 900, 1250, 3, "#2d6a4f"))
# --- PLAKAT (s8): Bürgermeister zeigt aufs Stadtfest-Plakat
S["PLAKAT"] = ('<rect width="1080" height="1920" fill="#dde5b6"/>' + mini_rathaus(780, 1150, 1.6) + '<rect y="1150" width="1080" height="770" fill="#adb5bd"/>' +
               fig(bgm_("bm8", "happy", arm=("down", "mic"), extra=PHONE_M.replace('fill="#e63946"', 'fill="#2dc653"')), 300, 2000, 1.6) +
               sign("pl8", 720, 1450, 560, 360, ["STADTFEST", "HAUPTACT:", "DU! 🎤"], col="#fff", size=74, vis=False))
# --- OMA50 (s9): Oma mit Rechnung 50 %
S["OMA50"] = ('<rect width="1080" height="1920" fill="#ffd6a5"/>' + room_bg("#ffd6a5", "#c8a27c").replace('<rect width="1080" height="1920" fill="#ffe8d6"/>', '') +
              fig(oma_("o9", "determined", arm=("front", "front"), exprs=("determined", "smug")), 540, 2150, 2.0) +
              sign("p50", 540, 1640, 640, 260, ["50 % FÜR OMA", "REZEPT © OMA"], col="#fff", size=72, vis=False))
# --- AUTOGR (s10): Stapel Autogrammkarten mit Omas Gesicht
cards = "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-150" y="-200" width="300" height="400" rx="16" fill="#fff" stroke="#111" stroke-width="7"/>'
                f'<g transform="translate(0 -40) scale(.9)"><rect x="-96" y="-96" width="192" height="192" rx="26" fill="#f2c9a5" stroke="#111" stroke-width="5"/>{HAIR["oma"]("#e0e0e0")}{FACES["wink"]}{OMA_ACC}{CURLERS}</g>'
                f'<path d="M-90 130 Q-40 90 0 140 Q40 180 90 120" stroke="#7b2cbf" stroke-width="8" fill="none"/></g>' for x, y, r in ((300, 850, -12), (780, 850, 10), (540, 800, 0)))
S["AUTOGR"] = ('<rect width="1080" height="1920" fill="#cdb4db"/><rect y="1350" width="1080" height="570" fill="#9c6644" stroke="#111" stroke-width="8"/>' + cards +
               fig(oma_("o10", "wink", arm=("front", "front"), exprs=("wink", "smug"), extra=CARD), 540, 2250, 1.5))
# --- PROB (s11): ich nervös, Zuhörer-Anzeige
S["PROB"] = (street_bg(night=True) + fig(ich_("i11", "neutral", arm=("down", "mic"), extra=MICX, exprs=("neutral", "panic")), 540, 1950, 2.1) +
             f'<g id="z11"><rect x="160" y="420" width="760" height="150" rx="34" fill="#111" stroke="#fff" stroke-width="6"/><text id="z11t" x="540" y="522" text-anchor="middle" style="font:900 70px {FONT};fill:#2dc653">ZUHÖRER: 0 = 🎤 ✅</text></g>')
# --- BUEHNE (s12): Totale Stadtfest-Bühne, 5.000 Leute, ich klein mit Mikro
S["BUEHNE"] = (stage_bg("b") + fig(ich_("i12", "neutral", arm=("down", "mic"), extra=MICX, exprs=("neutral", "shock")), 540, 1180, .8) +
               crowd("c12", 6, 1640, .55, x0=60, dx=190, ex="happy", rows=3, dy=110))
# --- PIEP (s13): Nahaufnahme, nur ein winziges Piep
S["PIEP"] = (stage_bg("p") + fig(ich_("i13", "shock", arm=("down", "mic"), extra=MICX, exprs=("shock", "panic")), 540, 2350, 2.3) +
             bubble("bub13", ["piep."], 820, 1020, 260, tail=(-1, 1), size=50) + '<g id="crk" opacity="0">' + txt(540, 1820, "* GRILLE ZIRPT *", 54, "#adb5bd") + '</g>')
# --- KNACK (s14a): Masten drehen sich / ANZ (s14b): Rathaus-Anzeige OMA · 6 JAHRE
S["KNACK"] = ('<rect width="1080" height="1920" fill="#5e6472"/>' + street_bg(night=False).replace('#8ecae6', '#9aa5b1') + mast("m14a", 160, 1500, 1.1) + mast("m14b", 540, 1350, 1.1) + mast("m14c", 920, 1500, 1.1) +
              '<g id="bolts" opacity="0">' + "".join(f'<path d="M{x} 520 L{x + 40} 600 L{x - 10} 620 L{x + 50} 720" stroke="#ffd166" stroke-width="12" fill="none"/>' for x in (130, 510, 890)) + '</g>')
S["ANZ"] = ('<rect width="1080" height="1920" fill="#dde5b6"/><rect x="60" y="400" width="960" height="1300" fill="#f8f9fa" stroke="#111" stroke-width="8"/><path d="M40 410 L540 200 L1040 410 Z" fill="#ced4da" stroke="#111" stroke-width="8"/>' +
            txt(540, 370, "RATHAUS", 64) + '<rect x="120" y="480" width="840" height="760" rx="20" fill="#111" stroke="#333" stroke-width="12"/>' +
            f'<g transform="translate(540 780) scale(1.2)"><rect x="-96" y="-96" width="192" height="192" rx="26" fill="#f2c9a5" stroke="#111" stroke-width="5"/>{HAIR["oma"]("#e0e0e0")}{FACES["smug"]}{OMA_ACC}{CURLERS}</g>' +
            txt(540, 1060, "ABSENDER: OMA", 70, "#fff") + f'<g id="l14" opacity="0">{txt(540, 1170, "LÄNGE: 6 JAHRE", 90, "#e63946")}</g>' +
            '<rect y="1700" width="1080" height="220" fill="#adb5bd"/>' + "".join('<g class="azc">' + fig(tiny(f"az{k}", k, "shock", arm=("down", "down")), 150 + k * 260, 1900, .45) + '</g>' for k in range(4)))
# --- TABLET (s15 + s18): Omas Tablet mit Ordnern
S["TABLET"] = ('<rect width="1080" height="1920" fill="#cdb4db"/><rect x="90" y="260" width="900" height="1400" rx="70" fill="#222" stroke="#111" stroke-width="12"/><rect x="130" y="320" width="820" height="1280" rx="30" fill="#f1faee"/>' +
               txt(540, 440, "OMAS SPEICHER 💾", 64) + folder("f1", 540, 720, "ORDNER 1", "ENKEL 🎤 – 2.190 STÜCK") +
               folder("f2", 540, 1180, "ORDNER 2 🔒", "NIEMALS ABSPIELEN", col="#ff8fa3", vis=False) +
               '<g transform="translate(860 1700)"><rect x="-60" y="-40" width="120" height="120" rx="40" fill="#f2c9a5" stroke="#111" stroke-width="5"/></g>')
# --- KID (s16a): Rückblende, ich klein mit Zahnlücke / MITRAP (s16b): ganze Menge rappt mit
S["KID"] = (f'<defs>{SEPIA}</defs><g filter="url(#sepia)">' + room_bg("#ffe8d6", "#c8a27c") +
            fig(ich_("i16", "gap", arm=("up", "mic"), extra=MICX, exprs=("gap",)), 540, 2000, 1.5) + bubble("bub16", ["KARTOFFEL-", "SALAAAT! 🎤"], 540, 520, 640, tail=(0, 1), size=70) + '</g>' +
            f'<rect x="300" y="1700" width="480" height="90" rx="20" fill="#000" opacity=".6"/>{txt(540, 1765, "VOR 6 JAHREN", 56, "#f1e3c4")}')
S["MITRAP"] = (stage_bg("m") + fig(ich_("i16b", "shock", arm=("down", "mic"), extra=MICX, exprs=("shock", "laugh")), 540, 1180, .8) + notes("n16", 540, 900, 4, "#ffd166") +
               crowd("c16", 6, 1640, .55, x0=60, dx=190, ex="laugh", rows=3, dy=110))
# --- OMAMIC (s17): Oma auf der Bühne mit Mikro
S["OMAMIC"] = (stage_bg("o") + fig(oma_("o17", "smug", arm=("down", "mic"), extra=MICX, exprs=("smug", "wink")), 540, 2150, 2.0) +
               bubble("bub17", ["DAS WAR NUR", "ORDNER 1."], 540, 420, 700, tail=(0, 1), size=72))
# --- START (s19): Omas Finger auf dem roten Knopf, ich renne
S["START"] = ('<rect width="1080" height="1920" fill="#3d405b"/>' + fig(oma_("o19", "wink", arm=("front", "front"), exprs=("wink", "smug")), 540, 1650, 1.6) +
              '<g transform="translate(540 1500)"><rect x="-300" y="-30" width="600" height="320" rx="30" fill="#343a40" stroke="#111" stroke-width="8"/>'
              '<g id="btn"><rect x="-150" y="-110" width="300" height="160" rx="70" fill="#e63946" stroke="#111" stroke-width="10"/></g>' + txt(0, 220, "START ▶", 80, "#fff") + '</g>' +
              '<g id="run19">' + fig(ich_("i19", "panic", arm=("up", "up"), exprs=("panic",)), -200, 1900, .9) + '</g>' + bubble("bub19", ["NEEEIN!"], 330, 760, 420, tail=(-1, 1), size=70))
# --- TIPP (s20): ich panisch mit Schild ORDNER 2: ___?
S["TIPP"] = (street_bg(night=True) + mast("m20a", 140, 1250, 1.0) + mast("m20b", 940, 1250, 1.0) + fig(ich_("i20", "panic", arm=("front", "front"), exprs=("panic",)), 540, 1850, 1.9) +
             sign("st20", 540, 1500, 800, 260, ["ORDNER 2:", "___ ?"], col="#ff8fa3", size=86))

# ---------- Zeitplan ----------
J.append('tl.set("#cam", { x: 0, y: 0, scale: 1, svgOrigin: "0 0" }, 0);')
t = {k: st(k) for k in T}
CNT = []  # (Zeit, Zahl) für den Wiederholungs-Zähler oben links
# s1 Hook: Split ab 0,0 s, Punch-Zoom; bei "verraten" Zoom auf mich mit Mikro
cut(0, 540, 960, 1.08); cam(.02, 540, 960, 1.0, .35, "power3.out"); FX += [("hit", 0, .5, .8)]
pop("#bia", .05, .25, "50% 50%"); pop("#boa", .2, .25, "50% 50%")
J.append(f'tl.set("#ma-w", {{ opacity: 1 }}, 0); tl.to("#ma-w", {{ opacity: .2, duration: .15, yoyo: true, repeat: 30 }}, 0);')
J.append(f'tl.set("#na", {{ opacity: 1 }}, 0); tl.to("#na", {{ y: -20, duration: .25, yoyo: true, repeat: 30 }}, 0);')
for k in range(3): J.append(f'tl.to("#cra{k}", {{ y: -14, duration: .2, yoyo: true, repeat: 20 }}, 0);')
cut(1.6, 860, 1250, 1.6); cam(1.65, 860, 1200, 1.75, 1.0, "none"); FX += [("whoosh", 1.6, .3, .4)]
cut(w("s1", "Lautsprecher.") - .1, 540, 960, 1.0)
tver = w("s1", "Und") - .05
cut(tver, 270, 1150, 1.3); cam(tver + .05, 270, 1120, 1.4, 1.5, "none"); FX += [("whoosh", tver, .3, .4)]
trap = w("s1", "rappe") - .1
cut(trap, 270, 1150, 1.25); shake(trap, 8, 10); FX += [("hit", trap, .5, .5)]
# s2 Rückblende Bus
t2 = t["s2"]
cut(t2, 540, 1200, 1.0); cam(t2 + .05, 600, 1100, 1.2, 1.8, "none"); FX += [("glitch", t2, .3, .4)]
pop("#bub2", w("s2", "ganz") - .1, .2, "50% 50%")
tom = w("s2", "Omas") - .1
cut(tom, 540, 1350, 1.5)
# s3 Rap
t3 = t["s3"]
cut(t3, 540, 1100, 1.0); FX += [("hit", t3, .4, .4)]; pop("#bub3", t3, .2, "50% 50%")
J.append(f'tl.to("#ingr .ig", {{ y: -60, duration: .22, yoyo: true, repeat: 15, stagger: .08 }}, {F(t3)}); tl.set("#n3", {{ opacity: 1 }}, {F(t3)}); tl.to("#n3", {{ y: -30, duration: .22, yoyo: true, repeat: 15 }}, {F(t3)});')
J.append(f'tl.to("#bub3-in", {{ scale: 1.06, transformOrigin: "50% 50%", duration: .22, yoyo: true, repeat: 7 }}, {F(t3 + .2)});')
tks = w("s3", "Kartoffelsalat") - .1
cut(tks, 540, 1250, 1.35); expr("i3", "grin", "laugh", tks); FX += [("tick", t3 + .1, .3, max(.5, t["s4"] - t3 - .2))]
# s4 Stadt hört – 10.000
t4 = t["s4"]
cut(t4, 540, 1100, 1.0); FX += [("whoosh", t4, .3, .4)]
J.append(f'tl.set("#m4a-w, #m4b-w, #n4", {{ opacity: 1 }}, {F(t4)}); tl.to("#m4a-w, #m4b-w", {{ opacity: .2, duration: .15, yoyo: true, repeat: 16 }}, {F(t4)});')
J.append(f'tl.to(".c4", {{ y: -24, duration: .22, yoyo: true, repeat: 11 }}, {F(t4)});')
t10k = w("s4", "zehntausend") - .2
count("c4t", t10k, 0, 10000, .8, prefix="🔁 ", suffix="×"); cut(t10k, 540, 1280, 1.3); FX += [("blips", t10k, .3, .8), ("chime", t10k + .8, .4, .6)]
CNT.append((t10k, 10000))
# s5 Busfahrer
t5 = t["s5"]
cut(t5, 480, 1250, 1.15); cam(t5 + .05, 480, 1200, 1.35, 1.5, "none"); pop("#bub5", w("s5", "Nächster") - .1, .2, "50% 50%")
cut(w("s5", "Nächster") - .1, 540, 1000, 1.0); expr("drv5", "determined", "laugh", w("s5", "Gurke"))
J.append(f'tl.to("#drv5", {{ rotation: 4, transformOrigin: "50% 100%", duration: .2, yoyo: true, repeat: 9 }}, {F(t5)});'); FX += [("boing", w("s5", "Gurke"), .4, .3)]
# s6 Emil + Enten
t6 = t["s6"]
cut(t6, 540, 1650, 1.6); FX += [("whoosh", t6, .3, .4)]
for k, dl in ((1, 0), (2, .11), (3, .05)):
    J.append(f'tl.to("#dk{k}", {{ rotation: {(-1) ** k * 10}, y: -18, transformOrigin: "50% 100%", duration: .22, yoyo: true, repeat: 15 }}, {F(t6 + dl)});')
J.append(f'tl.set("#n6", {{ opacity: 1 }}, {F(t6)});')
tem = w("s6", "Emil") - .1
cut(tem, 540, 1100, 1.0)
tzi = w("s6", "zittert") - .1
cut(tzi, 540, 1250, 1.6); J.append(f'tl.to("#emw", {{ x: 10, duration: .04, yoyo: true, repeat: 30 }}, {F(tzi)});'); expr("e6", "panic", "shock", tzi); FX += [("boing", tzi, .4, .3)]
# s7 Krause
t7 = t["s7"]
cut(t7, 540, 1250, 1.2); cam(t7 + .05, 540, 1200, 1.35, 1.8, "none")
th = w("s7", "Halbes") - .1
J.append(f'tl.set("#n7", {{ opacity: 1 }}, {F(t7)}); tl.to("#n7", {{ y: -30, duration: .22, yoyo: true, repeat: 12 }}, {F(t7)});')
cut(th, 540, 700, 1.0)
tei = w("s7", "Ei", 3) - .15
J.append(f'tl.set("#tf2", {{ opacity: 1 }}, {F(tei)});'); pop("#tf2", tei, .25, "50% 50%"); expr("k7", "smug", "wink", tei); FX += [("chime", tei, .4, .7)]
cut(tei, 540, 900, 1.1)
# s8 100.000 + Bürgermeister bucht mich
t8 = t["s8"]
cut(t8, 540, 1280, 1.3); J.append(f'tl.set("#setSTADT", {{ opacity: 1 }}, {F(t8)});')
count("c4t", t8 + .05, 10000, 100000, .7, prefix="🔁 ", suffix="×"); FX += [("blips", t8, .3, .7)]
CNT.append((t8 + .05, 100000))
tbm = w("s8", "Der") - .1
cut(tbm, 420, 1300, 1.0); cam(tbm + .05, 540, 1300, 1.12, 1.5, "none")
tst = w("s8", "Stadtfest!") - .25
pop("#pl8", tst, .3, "50% 50%"); FX += [("pop", tst, .5, .3)]
# s9 Oma 50 %
t9 = t["s9"]
cut(t9, 540, 1150, 1.3); FX += [("whoosh", t9, .3, .4)]
t50 = w("s9", "fünfzig") - .1
pop("#p50", t50, .3, "50% 50%"); FX += [("klong", t50, .4, .5)]; cut(t50, 540, 1200, 1.0)
tir = w("s9", "Ist") - .05
expr("o9", "determined", "smug", tir); cut(tir, 540, 1250, 1.3)
# s10 Autogrammkarten
t10 = t["s10"]
cut(t10, 540, 1150, 1.0); cam(t10 + .05, 540, 1100, 1.15, 1.6, "none"); FX += [("pop", t10, .4, .3)]
tvs = w("s10", "Von") - .1
cut(tvs, 540, 1050, 1.8); FX += [("boing", tvs, .4, .3)]
# s11 Mein Problem
t11 = t["s11"]
cut(t11, 540, 1100, 1.0); cam(t11 + .05, 540, 1050, 1.25, 1.5, "none")
tich = w("s11", "wenn") - .1
settext("z11t", tich, "ZUHÖRER: 1 = 🤐", "ZUHÖRER: 0 = 🎤 ✅"); J.append(f'tl.set("#z11t", {{ fill: "#e63946" }}, {F(tich)});'); expr("i11", "neutral", "panic", tich)
cut(tich, 540, 1250, 1.5)
# s12 Stadtfest – 5.000 Leute, Trommelwirbel
t12 = t["s12"]
cut(t12, 540, 1300, 1.0); FX += [("riser", t12, .3, 1.0)]
J.append(f'tl.set("#msb1-w, #msb2-w", {{ opacity: 1 }}, {F(t12)});')
J.append(f'tl.to(".c12", {{ y: -18, duration: .25, yoyo: true, repeat: 7 }}, {F(t12)});')
t5k = w("s12", "Fünftausend") - .1
cut(t5k, 540, 1650, 1.15)
tmk = w("s12", "Mikro") - .1
cut(tmk, 540, 950, 1.0); cam(tmk + .05, 540, 900, 1.8, t["s13"] - tmk, "power1.in"); FX += [("wirbel", tmk, .5, min(2.5, t["s13"] - tmk + .2))]
# s13 Piep
t13 = t["s13"]
cut(t13, 540, 1150, 1.0); expr("i13", "shock", "panic", t13 + .5)
tpp = w("s13", "Piep.") - .05
pop("#bub13", tpp, .15, "0% 100%"); FX += [("blips", tpp, .2, .25)]
J.append(f'tl.set("#crk", {{ opacity: 1 }}, {F(tpp + .6)});'); cut(tpp + .6, 540, 1300, 1.2)
# s14 Lautsprecher knacken – Absender Oma, 6 Jahre
t14 = t["s14"]
cut(t14, 540, 1100, 1.0)
tkn = t14 + .3
J.append(f'tl.set("#bolts", {{ opacity: 1 }}, {F(tkn)}); tl.to("#bolts", {{ opacity: 0, duration: .1, yoyo: true, repeat: 7 }}, {F(tkn)});')
for m in ("m14a", "m14b", "m14c"): J.append(f'tl.to("#{m}", {{ rotation: 360, duration: .7, ease: "power2.inOut" }}, {F(tkn)});')
shake(tkn, 8, 12); FX += [("hit", tkn, .25, .5), ("glitch", tkn + .2, .35, .5)]
tabs = w("s14", "Absender:") - .1
cut(tabs, 540, 850, 1.35); FX += [("hit", tabs, .4, .5)]
tlg = w("s14", "Länge:") - .1
J.append(f'tl.set("#l14", {{ opacity: 1 }}, {F(tlg)});'); pop("#l14", tlg, .25, "50% 50%"); cut(tlg, 540, 1050, 1.15)
J.append(f'tl.to(".azc", {{ y: -30, duration: .1, yoyo: true, repeat: 3 }}, {F(tlg + .5)});')
# s15 Oma hat alles gespeichert
t15 = t["s15"]
cut(t15, 540, 900, 1.0); cam(t15 + .05, 540, 800, 1.25, 1.8, "none"); FX += [("whoosh", t15, .3, .4)]
J.append(f'tl.to("#f1-in", {{ scale: 1.06, transformOrigin: "50% 50%", duration: .25, yoyo: true, repeat: 5 }}, {F(t15 + .3)});')
tgs = w("s15", "gespeichert.") - .2
cut(tgs, 540, 760, 1.5)
# s16 Rückblende erster Rap / alle rappen mit
t16 = t["s16"]
cut(t16, 540, 1200, 1.0); FX += [("glitch", t16, .3, .4)]
tmz = w("s16", "Mit") - .1
pop("#bub16", t16 + .3, .2, "50% 50%"); cut(tmz, 540, 1350, 1.5); FX += [("boing", tmz + .3, .4, .3)]
tal = w("s16", "Und") - .1
cut(tal, 540, 1300, 1.0); cam(tal + .05, 540, 1450, 1.2, 1.5, "none"); FX += [("riser", tal, .3, .8)]
J.append(f'tl.set("#n16", {{ opacity: 1 }}, {F(tal)}); tl.to(".c16", {{ y: -40, duration: .2, yoyo: true, repeat: 9 }}, {F(tal)});')
expr("i16b", "shock", "laugh", tal + .6)
count("ctr", tal + .1, 100000, 1000000, .8, prefix="🔁 ", suffix="×")
# s17 Oma am Mikro
t17 = t["s17"]
cut(t17, 540, 1300, 1.25); FX += [("whoosh", t17, .3, .4)]
tdw = w("s17", "Das") - .1
pop("#bub17", tdw, .2, "50% 50%"); cut(tdw, 540, 1050, 1.0); expr("o17", "smug", "wink", w("s17", "eins.") - .1)
# s18 Ordner 2
t18 = t["s18"]
cut(t18, 540, 1000, 1.0); J.append(f'tl.set("#f2", {{ opacity: 1 }}, {F(t18)});'); pop("#f2", t18 + .1, .3, "50% 50%"); FX += [("klong", t18 + .1, .4, .5)]
tnm = w("s18", "Niemals") - .1
cut(tnm, 540, 1350, 1.4); J.append(f'tl.to("#f2-in", {{ opacity: .4, duration: .15, yoyo: true, repeat: 9, ease: "steps(1)" }}, {F(tnm)}); tl.set("#f2-in", {{ opacity: 1 }}, {F(tnm + 1.6)});')
FX += [("wirbel", tnm, .45, min(2.0, t["s19"] - tnm + .2))]
# s19 Oma drückt auf Start
t19 = t["s19"]
cut(t19, 540, 1300, 1.0)
J.append(f'tl.fromTo("#run19", {{ x: 0 }}, {{ x: 420, duration: 1.0, ease: "power1.in", immediateRender: false }}, {F(t19)});')
pop("#bub19", t19 + .3, .2, "0% 100%")
tsx = w("s19", "Start.") - .1
J.append(f'tl.to("#btn", {{ y: 40, duration: .1, yoyo: true, repeat: 1 }}, {F(tsx)});'); expr("o19", "wink", "smug", tsx); hide("#bub19", tsx, .05)
cut(tsx, 540, 1450, 1.6); shake(tsx + .5, 8, 12); FX += [("hit", tsx + .55, .5, .5), ("glitch", tsx + .8, .3, .5)]
# s20 Frage
t20 = t["s20"]
cut(t20, 540, 1050, 1.15); cam(t20 + .05, 540, 1050, 1.25, 1.5, "none"); FX += [("whoosh", t20, .3, .4)]
J.append(f'tl.set("#m20a-w, #m20b-w", {{ opacity: 1 }}, {F(t20)}); tl.to("#m20a-w, #m20b-w", {{ opacity: .2, duration: .15, yoyo: true, repeat: 16 }}, {F(t20)});')
J.append(f'tl.to("#st20-in", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .3, yoyo: true, repeat: 5 }}, {F(t20 + .2)});')
# s21 Loop – Split mit neuer Zahl: Oma 6 JAHRE
t21 = t["s21"]
cut(t21, 800, 1100, 1.6); cam(t21 + .3, 540, 960, 1.0, 1.2, "power2.inOut"); FX += [("whoosh", t21, .3, .4)]
J.append(f'tl.set("#mz-w, #nz", {{ opacity: 1 }}, {F(t21)}); tl.to("#nz", {{ y: -20, duration: .25, yoyo: true, repeat: 20 }}, {F(t21)});')
pop("#boz", t21 + .1, .3, "50% 50%")

sets = [("SPLIT", 0, t2), ("BUSR", t2, t3), ("RAP", t3, t4), ("STADT", t4, t5), ("BUS2", t5, t6), ("DOOR", t6, t7), ("MATHE", t7, t8), ("STADT", t8, tbm), ("PLAKAT", tbm, t9),
        ("OMA50", t9, t10), ("AUTOGR", t10, t11), ("PROB", t11, t12), ("BUEHNE", t12, t13), ("PIEP", t13, t14), ("KNACK", t14, tabs), ("ANZ", tabs, t15), ("TABLET", t15, t16),
        ("KID", t16, tal), ("MITRAP", tal, t17), ("OMAMIC", t17, t18), ("TABLET", t18, t19), ("START", t19, t20), ("TIPP", t20, t21), ("LOOP", t21, END)]
J[:] = [j for j in J if '"#setSTADT", { opacity: 1 }' not in j]

# Wiederholungs-Zähler oben links (Dauer-Element)
ctr_html = (f'<div id="ctrb" class="ui" style="left:24px;top:34px;background:#111;border:5px solid #fff;border-radius:40px;padding:8px 24px;font:900 40px Inter,sans-serif;color:#ffd166;white-space:nowrap">'
            f'<span id="ctr">🔁 0×</span></div>')
for tt, n in CNT:
    count("ctr", tt, {10000: 0, 100000: 10000}[n], n, .8, prefix="🔁 ", suffix="×")
    J.append(f'tl.fromTo("#ctrb", {{ scale: 1.25, transformOrigin: "0% 0%" }}, {{ scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }}, {F(tt)});')
J.append(f'tl.fromTo("#ctrb", {{ scale: 1.25, transformOrigin: "0% 0%" }}, {{ scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }}, {F(tal + .1)});')
J.append('tl.call(() => { document.getElementById("ctr").textContent = "🔁 0×"; }, null, 0.001);')
tag = f'<div class="ui clip" data-start="0" data-duration="{F(END)}" style="right:24px;top:40px;font:900 30px Inter,sans-serif;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:12px">TEIL 2</div>'
R = "<span style='color:#ff4d5a'>"; G_ = "<span style='color:#2dc653'>"; Y = "<span style='color:#ffd166'>"; X = "</span>"
OBEN = [(0, f"ÜBER 1 MIN = {R}ALLE HÖREN MIT{X}"), (tver, f"GEHEIMNIS: {Y}ICH RAPPE 🎤{X}"), (t2, "🤫 NUR WENN KEINER ZUHÖRT"), (t3, "🥔 OMAS REZEPT-RAP"), (t4, f"{Y}10.000×{X} GEHÖRT"),
        (t5, "🚌 HALTESTELLEN-RAP"), (t6, "🦆🦆🦆 IM TAKT"), (t7, "MATHE-RAP ½ + ½"), (t8, f"{Y}100.000×{X}"), (tbm, "🎉 STADTFEST-STAR?"), (t9, f"OMA: {R}50 %{X}"),
        (t10, "✍️ OMA-AUTOGRAMME"), (t11, f"MEINE SCHWÄCHE: {R}PUBLIKUM{X}"), (t12, "👥 5.000 LEUTE"), (t13, f"{R}🔇 0 TÖNE{X}"), (t14, "NEUE NACHRICHT …"), (tabs, f"OMA: {R}6 JAHRE{X}"),
        (t15, "💾 ALLES GESPEICHERT"), (t16, "MEIN 1. RAP 🦷"), (tal, f"{Y}1.000.000×{X}"), (t17, "NUR ORDNER 1?!"), (t18, f"ORDNER 2: {R}🔒{X}"), (t19, f"{R}▶ START{X}"),
        (t20, "WAS IST IN ORDNER 2?"), (t21, f"ICH {R}6:00:00{X} vs OMA {R}6 JAHRE{X}")]
HOT = {"SPRACHNACHRICHT", "LAUTSPRECHER", "OMA", "OMAS", "EMIL", "ENTEN", "RAPPE", "RAP", "RAPPEN", "STUNDEN", "JAHRE", "PIEP", "ORDNER", "START", "STADTFEST!", "STADTFEST", "GURKE", "EI", "PROZENT", "HEIMLICH", "ZAHNLÜCKE", "NIEMALS", "TEIL", "FOLG"}
from clampcam import clamp_cam; clamp_cam(J)  # tools/clampcam.py
finish(S, sets, OBEN, FX, HOT, tag, extra_ui=ctr_html, banner=("TEIL 3?", "➕ FOLGEN"), oben_top=150, cap_top=1150, banner_top=360)

# Endbanner einzeilig halten
_h = open("compositions/welt.html", encoding="utf-8").read()
_h = _h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
open("compositions/welt.html", "w", encoding="utf-8").write(_h)
