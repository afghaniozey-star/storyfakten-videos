"""Kleiner Baukasten für Teil-1-Videos (9.12.2026): Szenen-Zeitplan aus Wort-Ereignissen + Zähler-Schild (rot ab Schwelle) + gemeinsamer Abschluss.
Benutzt von suchverlauf1.py und foto2016_1.py: from teil1kit import *"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helfer1 import *

FX = []
POPS = []
def scene(sid, cam0, events=(), sfx=("whoosh", .3, .4)):
    """events: dict(pop=uid, word=, n=1, cam=(x,y,z)|None, sfx='pop', hide=uid|None, dt=-.15) oder dict(expr=(uid, von, nach), word=, n=1) oder dict(fx=name, word=, vol=)"""
    t0 = st(sid); cut(t0, *cam0); FX.append((sfx[0], t0, sfx[1], sfx[2]))
    for e in events:
        t = w(sid, e["word"], e.get("n", 1)) + e.get("dt", -.15)
        if "pop" in e:
            if e["pop"] not in POPS:
                POPS.append(e["pop"]); J.append(f'tl.set("#{e["pop"]}", {{ opacity: 0 }}, 0);')
            if e.get("hide"): hide(f'#{e["hide"]}', t - .05, .05)
            pop(f'#{e["pop"]}', t, .3, "50% 50%")
            FX.append((e.get("sfx", "pop"), t, .45, .3))
            if e.get("cam"): cut(t, *e["cam"])
            if e.get("shake"): shake(t + .1, 8, 12)
        elif "expr" in e:
            u, a, b = e["expr"]; expr(u, a, b, t)
        else:
            if "fx" in e: FX.append((e["fx"], t, e.get("vol", .5), e.get("d", .5)))
            if e.get("cam"): cut(t, *e["cam"])
    return t0

def rotzahl(uid, x, y, val, s=1.0, label="", red=False):
    """Zähler-Schild, das per settext die Zahl wechselt und per Rot-Schicht (uid-r) rot wird."""
    wd = 150 + 70 * len(str(val)) + (40 if label else 0); h = 150 + (50 if label else 0)
    lab = txt(0, -h / 2 + 52, label, min(40, int((wd - 30) / (len(label) * .74))), "#111") if label else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g id="{uid}"><g id="{uid}-in">'
            f'<rect x="{-wd/2 + 8}" y="{-h/2 + 8}" width="{wd}" height="{h}" rx="34" fill="#000" opacity=".3"/>'
            f'<rect x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect id="{uid}-r" opacity="{1 if red else 0}" x="{-wd/2}" y="{-h/2}" width="{wd}" height="{h}" rx="34" fill="#e63946" stroke="#111" stroke-width="8"/>{lab}'
            f'<text id="{uid}-t" x="0" y="{h/2 - 34:.0f}" text-anchor="middle" style="font:900 130px {FONT};fill:#111;stroke:#fff;stroke-width:0px">{val}</text></g></g></g>')

def laptop(x, y, s=1.0, lines=(), title="", col="#cfe8ff", scr_w=620, scr_h=380):
    body = "".join(txt(-scr_w / 2 + 30, -scr_h / 2 + 100 + k * 62, l, 40, "#111", "start") for k, l in enumerate(lines))
    ttl = txt(0, -scr_h / 2 + 50, title, 44, "#e63946") if title else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="{-scr_w/2 - 20}" y="{-scr_h/2 - 20}" width="{scr_w + 40}" height="{scr_h + 40}" rx="22" fill="#343a40" stroke="#111" stroke-width="8"/>'
            f'<rect x="{-scr_w/2}" y="{-scr_h/2}" width="{scr_w}" height="{scr_h}" rx="8" fill="{col}"/>{ttl}{body}'
            f'<path d="M{-scr_w/2 - 80} {scr_h/2 + 20} H{scr_w/2 + 80} L{scr_w/2 + 40} {scr_h/2 + 60} H{-scr_w/2 - 40} Z" fill="#adb5bd" stroke="#111" stroke-width="8" stroke-linejoin="round"/></g>')

def desk(y=1450, col="#8d6e63"):
    return f'<rect x="60" y="{y}" width="960" height="{1920 - y}" fill="{col}" stroke="#111" stroke-width="10"/>'

def split_scene(bgL, bgR, figL, figR, sfx, nameL="ICH", nameR="PAPA", colR="#2dc653"):
    return (f'<defs><clipPath id="cl{sfx}"><rect width="540" height="1920"/></clipPath><clipPath id="cr{sfx}"><rect x="540" width="540" height="1920"/></clipPath></defs>'
            f'<g clip-path="url(#cl{sfx})">{bgL}{figL}{sign(f"zr{sfx}", 270, 1730, 440, 130, [nameL], col="#fff", size=80)}</g>'
            f'<g clip-path="url(#cr{sfx})">{bgR}{figR}{sign(f"zs{sfx}", 810, 1730, 440, 130, [nameR], col=colR, fg="#111", size=70)}</g>'
            f'<rect x="532" width="16" height="1920" fill="#fff" stroke="#111" stroke-width="4"/>')

def patch_and_caps(sets, CAPTOP, wide_banner=True):
    h = open("compositions/welt.html", encoding="utf-8").read()
    h = h.replace("padding:14px 40px;font:900 96px/1 Inter", "padding:14px 30px;white-space:nowrap;font:900 84px/1 Inter")
    open("compositions/welt.html", "w", encoding="utf-8").write(h)
    import re as _re
    c = open("compositions/caps.html", encoding="utf-8").read()
    def _top(t0):
        for k, a, b in sets:
            if a <= t0 < b: return CAPTOP.get(k)
        return None
    def _rep(m):
        tp = _top(float(m.group(2)))
        return m.group(0) if tp is None else f'<div id="{m.group(1)}" style="top:{tp}px" class="wd clip" data-start="{m.group(2)}"'
    c = _re.sub(r'<div id="(w\d+)" class="wd clip" data-start="([0-9.]+)"', _rep, c)
    open("compositions/caps.html", "w", encoding="utf-8").write(c)
