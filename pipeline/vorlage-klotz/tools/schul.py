"""„Schulwoche-Stadt Teil 1“ im neuen Klötzchen-Look (eigenes Design), Stimme hoch + schneller.
Zeiten im Original (orig) werden durch 1,12 geteilt."""
import cairocffi as cairo, math, random, subprocess, sys
import render as R
import blocky as B
from render import hexc, shade, rrect, text_box, ease, back
from blocky import box, blocky, INK

W, H, FPS = 1080, 1920, 30
SP = 1.12
random.seed(7)

# ---------- Text pro Sprech-Abschnitt (Originalzeiten) ----------
CHUNKS = [
 (0.00, 2.59, "In dieser Stadt gibt es Extra-Unterricht,", "Extra-Unterricht"),
 (2.91, 5.04, "wenn du vor den Ferien mehr als 3-mal", "Ferien 3-mal"),
 (5.28, 6.46, "„Wann ist Schluss?“ fragst.", "Schluss?"),
 (7.06, 8.46, "Ich: erst 2-mal gefragt.", "2-mal"),
 (8.82, 10.40, "Mein Lehrer, Herr Krause: 0-mal.", "Krause 0-mal."),
 (10.75, 12.31, "Er hat Sehnsucht nach Montag.", "Sehnsucht Montag."),
 (12.92, 14.24, "Aber ich habe ein Geheimnis.", "Geheimnis."),
 (14.62, 16.16, "Unter meinem Tisch klebt ein Zettel.", "Zettel."),
 (16.80, 18.91, "Die Klasse fragt im Chor, 4-mal.", "Chor, 4-mal."),
 (19.26, 21.76, "24 Kinder, 24 Extra-Stunden.", "24 Extra-Stunden."),
 (22.02, 22.91, "Krause klatscht.", "klatscht."),
 (23.50, 27.19, "Hausmeister kriegt Panik und läutet schon um 8 Feierabend.", "Panik 8 Feierabend."),
 (27.44, 28.68, "Die Glocke bekommt Schluckauf.", "Schluckauf."),
 (29.39, 31.09, "Die Schuluhr läuft rückwärts.", "rückwärts."),
 (31.32, 32.55, "Plötzlich ist Montag,", "Montag,"),
 (32.98, 34.44, "der Zähler springt auf 100.", "100."),
 (35.15, 38.20, "Sogar der Bürgermeister fragt 4-mal, und 1000 Stunden.", "Bürgermeister 4-mal, 1000"),
 (38.64, 40.95, "Jetzt sitzt er mit Schultüte in der ersten Klasse.", "Schultüte Klasse."),
 (41.41, 42.09, "Seine Aura:", "Aura:"),
 (42.35, 42.80, "im Keller.", "Keller."),
 (43.45, 44.42, "Krause strahlt.", "strahlt."),
 (44.78, 45.95, "Er sagt: Ich frage nie.", "nie."),
 (46.24, 47.52, "Schluss ist, wenn ich es sage.", "Schluss"),
 (47.86, 49.10, "Dann zeigt er auf meinen Tisch.", "Tisch."),
 (49.70, 51.30, "Der Zettel klebt jetzt an der Tafel.", "Zettel Tafel."),
 (51.71, 55.57, "47 Striche. Ich hab heimlich 47-mal gefragt.", "47 Striche. heimlich 47-mal"),
 (56.16, 57.38, "Die Stadt hat mitgezählt.", "mitgezählt."),
 (57.69, 59.24, "47 Extra-Stunden,", "47 Extra-Stunden,"),
 (59.58, 61.16, "das sind fast 2 Tage am Stück.", "2 Tage Stück."),
 (61.49, 62.95, "Krause schmiert schon Brote.", "Brote."),
 (63.56, 65.89, "Der Bürgermeister klopft mir auf die Schulter und flüstert:", "Bürgermeister flüstert:"),
 (66.35, 67.70, "Willkommen in der ersten Klasse.", "Willkommen Klasse."),
 (68.30, 69.25, "Ich: 47.", "47."),
 (69.69, 71.64, "Was passiert bei 48?", "48?"),
 (72.94, 75.18, "Folg mir und schreib „Teil 2“ in die Kommentare,", "Folg Teil 2 Kommentare,"),
 (75.45, 77.26, "dann kommt die Fortsetzung!", "Fortsetzung!"),
]
def syl(wd):
    v = sum(1 for ch in wd.lower() if ch in "aeiouäöüy")
    return max(1, v) + (2 if any(ch.isdigit() for ch in wd) else 0)
WORDS = []
for a, b, txt, keys in CHUNKS:
    ws = txt.replace("„", "").replace("“", "").split()
    kset = {k.strip(".,:?!").lower() for k in keys.split()}
    tot = sum(syl(w) for w in ws); acc = 0
    for w in ws:
        st = a + (b - a) * acc / tot; acc += syl(w)
        WORDS.append((st / SP, w.upper(), w.strip(".,:?!").lower() in kset))
DUR = 78.3 / SP

def caption(c, t):
    cur = None
    for st, wd, key in WORDS:
        if t >= st: cur = (st, wd, key)
    if cur is None: return
    st, wd, key = cur
    # Wort ausblenden, wenn Sprechpause lang ist
    for a, b, *_ in CHUNKS:
        if a / SP <= st <= b / SP + .01 and t > b / SP + .45: return
    sc = back((t - st) / .12) * .3 + .7
    text_box(c, wd, W / 2, 1760, 92 if len(wd) < 14 else 74, fg="#ffd60a" if key else "#ffffff", bg=None, sc=sc)

def T(o): return o / SP   # Originalzeit -> neue Zeit

# ---------- Figuren-Looks (eigenes Design) ----------
def h_me(c, x, y, w, h):
    box(c, x - 6, y - 30, w + 12, 58, "#6b3e26", d=30, r=12)        # Haare
    box(c, x - 6, y + 10, 34, 60, "#6b3e26", d=8, r=6)
def h_krause(c, x, y, w, h):
    box(c, x - 12, y + 30, 30, 70, "#c9ccd3", d=10, r=6); box(c, x + w - 18, y + 30, 30, 70, "#c9ccd3", d=10, r=6)
def h_haus(c, x, y, w, h):
    box(c, x - 4, y - 40, w + 8, 66, "#2b4f8c", d=30, r=12); box(c, x + w * .45, y + 10, w * .75, 24, "#1f3b6b", d=12, r=8)
def h_mayor(c, x, y, w, h):
    box(c, x - 30, y - 6, w + 60, 26, "#1e1e24", d=30, r=6)
    box(c, x + 20, y - 150, w - 40, 150, "#1e1e24", d=26, r=8)
    c.rectangle(x + 24, y - 40, w - 48, 22); c.set_source_rgba(*hexc("#e63946")); c.fill()
def kid_hair(col, style):
    def f(c, x, y, w, h):
        if style == 0: box(c, x - 6, y - 26, w + 12, 52, col, d=30, r=12)
        elif style == 1:
            box(c, x - 6, y - 26, w + 12, 52, col, d=30, r=12); box(c, x - 18, y + 10, 34, 120, col, d=8, r=8); box(c, x + w - 16, y + 10, 34, 120, col, d=8, r=8)
        else: box(c, x - 4, y - 46, w + 8, 72, col, d=30, r=14)
    return f

ME = dict(skin="#ffd9b8", shirt="#3a86ff", pants="#22305e", shoe="#ffffff", hair=h_me)
KRAUSE = dict(skin="#f5c7a0", shirt="#a9b1bd", pants="#5a606d", shoe="#2b2b2b", hair=h_krause, glasses=1, tie="#2a9d8f", brow="#9aa0aa")
HAUS = dict(skin="#f0c09a", shirt="#4cc9f0", pants="#1f3b6b", shoe="#3a2a20", hair=h_haus, brow="#5a4030")
MAYOR = dict(skin="#f5c7a0", shirt="#3a3d46", pants="#2b2d33", shoe="#111111", hair=h_mayor, sash="#e63946", glasses=1, brow="#888888")
KC = ["#ff595e", "#ffca3a", "#8ac926", "#1982c4", "#6a4c93", "#ff924c", "#2ec4b6", "#f15bb5"]
SK = ["#ffd9b8", "#e8b48a", "#c68a5a", "#8d5a3b", "#f5c7a0"]
HC = ["#2b1d14", "#6b3e26", "#e9c46a", "#1e1e24", "#a0522d"]
KIDS = [dict(skin=SK[i % 5], shirt=KC[i % 8], pants=["#22305e", "#3d3d3d", "#5b4636"][i % 3], shoe="#ffffff",
             hair=kid_hair(HC[(i * 3) % 5], i % 3)) for i in range(16)]

# Extras an blocky: Brille, Krawatte, Schärpe
_orig = B.blocky
def fig(c, x, y, s, look, t, walk=0, face="happy", act=None, flip=1):
    _orig(c, x, y, s, look, t, walk=walk, face=face, act=act, flip=flip)
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    ph = walk * t * 9.5; bob = abs(math.cos(ph)) * 8 if walk else 0
    c.translate(0, -bob)
    sh = -170 - 190; HH = 190; hy = sh - HH - 14; cy = hy + HH * .55
    if look.get("tie"):
        c.move_to(-14, sh + 6); c.line_to(14, sh + 6); c.line_to(20, sh + 120); c.line_to(0, sh + 150); c.line_to(-20, sh + 120); c.close_path()
        c.set_source_rgba(*INK); c.set_line_width(5); c.stroke_preserve(); c.set_source_rgba(*hexc(look["tie"])); c.fill()
    if look.get("sash"):
        c.move_to(-90, sh + 10); c.line_to(-55, sh + 10); c.line_to(90, sh + 170); c.line_to(90, sh + 190); c.line_to(55, sh + 190); c.line_to(-90, sh + 40); c.close_path()
        c.set_source_rgba(*hexc(look["sash"])); c.fill()
        c.arc(0, sh + 95, 16, 0, 2 * math.pi); c.set_source_rgba(1, .82, .2, 1); c.fill()
    if look.get("glasses"):
        c.set_source_rgba(*INK); c.set_line_width(7)
        for sx in (-45, 45):
            rrect(c, sx - 30, cy - 40, 60, 52, 10); c.stroke()
        c.move_to(-15, cy - 16); c.line_to(15, cy - 16); c.stroke()
    c.restore()

def crowd(c, t, y, n=10, s=.42, x0=60, x1=1020, cheer=False, seed=0, faces="happy"):
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n + (5 if i % 2 else -5)
        yy = y + (i % 2) * 40
        jump = abs(math.sin(t * 7 + i)) * 30 if cheer else 0
        fig(c, x, yy - jump, s, KIDS[(i + seed) % 16], t + i * .37, face=faces, act="up" if cheer and i % 2 == 0 else None, flip=1 if i % 2 else -1)

# ---------- Hintergründe (einmal zeichnen) ----------
def surf(w=W, h=H):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)
def school_ext():
    s, c = surf(); R.sky(c, W, H)
    c.set_line_width(9)
    rrect(c, 40, 330, 1000, 1000, 24); c.set_source_rgba(*INK); c.stroke_preserve(); c.set_source_rgba(*hexc("#d9534f")); c.fill()
    for yy in range(360, 1320, 44):     # Ziegel
        c.move_to(44, yy); c.line_to(1036, yy); c.set_source_rgba(0, 0, 0, .08); c.set_line_width(3); c.stroke()
    for r in range(3):
        for k in range(5):
            x = 95 + k * 185; y = 420 + r * 240
            rrect(c, x, y, 120, 150, 14); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgba(*hexc("#bde0fe")); c.fill()
            c.rectangle(x + 10, y + 10, 40, 50); c.set_source_rgba(1, 1, 1, .5); c.fill()
    text_box(c, "SCHULE", 540, 360, 64, bg="#ffffff")
    c.rectangle(0, 1330, W, 600); c.set_source_rgba(*hexc("#b8bec9")); c.fill()
    for k in range(0, W, 120):
        c.move_to(k, 1330); c.line_to(k - 60, 1920); c.set_source_rgba(0, 0, 0, .06); c.set_line_width(4); c.stroke()
    return s
def classroom(board=True):
    s, c = surf()
    c.rectangle(0, 0, W, H); c.set_source_rgba(*hexc("#f7ead3")); c.fill()
    c.rectangle(0, 1180, W, 740); c.set_source_rgba(*hexc("#b07d4f")); c.fill()
    for k in range(0, W, 150):
        c.move_to(k, 1180); c.line_to(k, 1920); c.set_source_rgba(0, 0, 0, .08); c.set_line_width(4); c.stroke()
    if board:
        rrect(c, 80, 240, 920, 560, 22); c.set_source_rgba(*INK); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgba(*hexc("#2d6a4f")); c.fill()
        c.rectangle(80, 780, 920, 30); c.set_source_rgba(*hexc("#8d5a3b")); c.fill()
    return s
def bg_plain(col1="#bde0fe", col2="#e7f1ff"):
    s, c = surf(); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc(col1)[:3]); g.add_color_stop_rgb(1, *hexc(col2)[:3])
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill(); return s

BG = dict(ext=school_ext(), room=classroom(), room2=classroom(False), plain=bg_plain(), dark=bg_plain("#3a0ca3", "#7209b7"))

def desk(c, x, y, w=300):
    box(c, x - w / 2, y, w, 40, "#c8925e", d=26, r=8)
    box(c, x - w / 2 + 14, y + 40, 26, 150, "#8d5a3b", d=10, r=4); box(c, x + w / 2 - 40, y + 40, 26, 150, "#8d5a3b", d=10, r=4)

def counter(c, label, val, x, y, col="#ffffff", sc=1):
    text_box(c, label, x, y - 95, 40, bg="#ffffff", sc=sc)
    text_box(c, str(val), x, y, 110, bg=col, sc=sc, fg="#ffffff" if col not in ("#ffffff", "#ffd60a") else "#111111")

def clock(c, x, y, r, ang):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*INK); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, 1); c.fill()
    for k in range(12):
        a = k * math.pi / 6; c.set_source_rgba(*INK); c.move_to(x + math.sin(a) * r * .8, y - math.cos(a) * r * .8); c.line_to(x + math.sin(a) * r * .9, y - math.cos(a) * r * .9)
        c.set_line_width(10); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*INK)
    c.move_to(x, y); c.line_to(x + math.sin(ang / 12) * r * .5, y - math.cos(ang / 12) * r * .5); c.set_line_width(18); c.stroke()
    c.move_to(x, y); c.line_to(x + math.sin(ang) * r * .75, y - math.cos(ang) * r * .75); c.set_source_rgba(*hexc("#e63946")); c.set_line_width(10); c.stroke()

def bell(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-150, 160); c.curve_to(-140, -40, -90, -150, 0, -150); c.curve_to(90, -150, 140, -40, 150, 160); c.close_path()
    c.set_source_rgba(*INK); c.set_line_width(12); c.stroke_preserve(); c.set_source(R.plastic(c, "#ffc300", -20, -20, 200)); c.fill()
    rrect(c, -175, 150, 350, 40, 18); c.set_source_rgba(*INK); c.stroke_preserve(); c.set_source_rgba(*hexc("#e0a800")); c.fill()
    c.arc(0, 215, 34, 0, 2 * math.pi); c.set_source_rgba(*INK); c.stroke_preserve(); c.set_source_rgba(*hexc("#b5651d")); c.fill()
    c.restore()

def note(c, x, y, w, h, n, rot=0, sc=1):
    if sc <= .01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    rrect(c, -w / 2 + 8, -h / 2 + 12, w, h, 10); c.set_source_rgba(0, 0, 0, .2); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 10); c.set_source_rgba(*INK); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgba(*hexc("#fff3a6")); c.fill()
    c.set_line_width(max(4, w / 60)); c.set_source_rgba(*hexc("#e63946")); c.set_line_cap(cairo.LINE_CAP_ROUND)
    cols = 6; gw = (w - 60) / cols; gh = h / 7
    for i in range(n):
        g, k = divmod(i, 5); gx = -w / 2 + 30 + (g % cols) * gw; gy = -h / 2 + 50 + (g // cols) * gh * 1.2
        if k < 4:
            xx = gx + k * gw * .18; c.move_to(xx, gy); c.line_to(xx, gy + gh * .8); c.stroke()
        else:
            c.move_to(gx - 6, gy + gh * .7); c.line_to(gx + gw * .7, gy + gh * .1); c.stroke()
    c.restore()

def cam(c, z, cx=W / 2, cy=H / 2):
    cx = min(max(cx, W / 2 / z), W - W / 2 / z); cy = min(max(cy, H / 2 / z), H - H / 2 / z)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

FLAKES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(6, 14)) for _ in range(30)]
def sparkles(c, t, col=(1, .85, .2, .9)):
    for x0, y0, r in FLAKES:
        p = (t * .6 + y0 / H) % 1
        c.arc(x0, y0 - p * 200, r * (1 - p), 0, 2 * math.pi); c.set_source_rgba(*col); c.fill()

def shake(t, t0, d=.4, a=14):
    return (math.sin(t * 70) * a, math.cos(t * 55) * a) if t0 <= t <= t0 + d else (0, 0)

# ---------- Szenen ----------
def scene(c, t):
    o = t * SP   # Originalzeit für die Szenenlogik
    if o < 6.8:      # A: Regel an der Schule
        c.save(); cam(c, 1 + .05 * o / 6.8); c.set_source_surface(BG["ext"], 0, 0); c.paint()
        crowd(c, t, 1560, n=8, s=.5, cheer=o > 5.2, faces="shock" if o > 5.2 else "happy")
        c.restore()
        a = back((o - .3) / .4)
        text_box(c, "ÜBER 3x FRAGEN = +1 STUNDE", W / 2, 150, 54, bg="#ffffff", sc=a if o > .3 else 0)
        if o > 2.9:
            text_box(c, "REGEL:", W / 2, 700, 70, bg="#ffd60a", sc=back((o - 2.9) / .3))
            text_box(c, "„WANN IST SCHLUSS?“", W / 2, 840, 70, bg="#ffffff", sc=back((o - 3.2) / .3))
            text_box(c, "MAX. 3x", W / 2, 980, 80, bg="#e63946", fg="#ffffff", sc=back((o - 4.4) / .3))
    elif o < 12.6:   # B: Ich 2 vs Krause 0
        c.set_source_surface(BG["ext"], 0, 0); c.paint()
        c.move_to(540, 0); c.line_to(540, H); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(14); c.stroke()
        c.move_to(540, 0); c.line_to(540, H); c.set_source_rgba(*INK); c.set_line_width(5); c.stroke()
        fig(c, 270, 1640, .95, ME, t, face="happy")
        fig(c, 810, 1640, .95, KRAUSE, t, face="happy" if o < 10.7 else "laugh", flip=-1)
        counter(c, "FRAGEN", 2, 270, 680, "#ffd60a", sc=back((o - 7.1) / .3))
        counter(c, "FRAGEN", 0, 810, 680, "#57cc99", sc=back((o - 9.6) / .3) if o > 9.6 else 0)
        text_box(c, "ICH", 270, 160, 52, bg="#ffffff"); text_box(c, "KRAUSE", 810, 160, 52, bg="#57cc99")
        if o > 10.9:
            text_box(c, "SEHNSUCHT: MONTAG <3", 810, 920, 40, bg="#ffafcc", sc=back((o - 10.9) / .3))
    elif o < 16.5:   # C: Geheimnis Zettel
        lt = o - 12.6
        c.save(); cam(c, 1 + .12 * ease(lt / 3), 540, 1150 + 120 * ease((lt - 1.8) / .8))
        c.set_source_surface(BG["room"], 0, 0); c.paint()
        text_box(c, "MATHE", 540, 470, 90, bg=None, fg="#ffffff", outline=False)
        fig(c, 540, 1470, .9, ME, t, face="happy" if (t % 1.4) > .3 else "laugh")
        desk(c, 540, 1300, 520)
        note(c, 540, 1395, 150, 110, 12, rot=.1, sc=back((lt - 1.9) / .3) if lt > 1.9 else 0)
        c.restore()
        text_box(c, "MEIN GEHEIMNIS", W / 2, 150, 54, bg="#ffffff")
        if lt > 2.2: text_box(c, "PSST!", 820, 1180, 60, bg="#ffd60a", sc=back((lt - 2.2) / .3))
    elif o < 23.3:   # D: Klasse fragt im Chor
        lt = o - 16.5
        dx, dy = shake(o, 18.4, .5)
        c.save(); c.translate(dx, dy); c.set_source_surface(BG["room"], 0, 0); c.paint()
        val = 0 if o < 19.3 else (24 if o > 20.6 else int(24 * (o - 19.3) / 1.3))
        counter(c, "EXTRA-STUNDEN", val, 540, 560, "#ffffff" if val < 24 else "#e63946")
        fig(c, 540, 1300, .62, KRAUSE, t, face="laugh" if o > 22 else "happy", act="up" if o > 22 else None)
        crowd(c, t, 1700, n=8, s=.5, cheer=True, seed=3, faces="shock" if lt < 3 else "happy")
        c.restore()
        text_box(c, "DIE KLASSE FRAGT", W / 2, 150, 54, bg="#ffffff")
        if o > 18.4: text_box(c, "4x", 900, 1000, 90, bg="#e63946", fg="#ffffff", sc=back((o - 18.4) / .25))
        if o > 22.0: text_box(c, "KLATSCH!", 300, 1000, 70, bg="#ffd60a", sc=back((o - 22.0) / .25))
    elif o < 29.3:   # E: Hausmeister Panik + Glocke
        lt = o - 23.3
        c.set_source_surface(BG["ext"], 0, 0); c.paint()
        counter(c, "EXTRA-STUNDEN", 24 if o < 25 else 25, 540, 380)
        ring = math.sin(o * 22) * .35 if o > 25.2 else 0
        if o > 27.4: ring = math.sin(o * 9) * .5 + (math.sin(o * 40) * .1 if (o * 2) % 1 < .3 else 0)
        bell(c, 760, 900, .9 + (.15 if o > 27.4 and (o * 2) % 1 < .2 else 0), ring)
        fig(c, 300, 1640, 1.0, HAUS, t, face="shock", act="up" if (o * 3) % 1 < .5 else None)
        text_box(c, "DER HAUSMEISTER", W / 2, 150, 54, bg="#ffffff")
        if o > 26.0: text_box(c, "8 UHR = FEIERABEND", W / 2, 600, 56, bg="#ffffff", sc=back((o - 26.0) / .3))
        if o > 28.0: text_box(c, "HICKS!", 820, 1240, 80, bg="#ffd60a", sc=back(((o - 28.0) % .6) / .25))
    elif o < 35.0:   # F: Uhr rückwärts, Montag
        dx, dy = shake(o, 31.4, .6)
        c.save(); c.translate(dx, dy); c.set_source_surface(BG["room2"], 0, 0); c.paint()
        ang = 2.0 - max(0, o - 29.4) * 6
        clock(c, 540, 960, 300, ang)
        c.restore()
        text_box(c, "DIE UHR LÄUFT RÜCKWÄRTS", W / 2, 150, 50, bg="#ffffff")
        val = 25 if o < 33.6 else 100
        counter(c, "EXTRA-STUNDEN", val, 540, 420, "#e63946" if val == 100 else "#ffffff", sc=1 + (.15 if 33.6 < o < 33.9 else 0))
        if o > 31.6: text_box(c, "MONTAG?!", W / 2, 1420, 110, bg="#e63946", fg="#ffffff", sc=back((o - 31.6) / .3))
    elif o < 43.3:   # G: Bürgermeister
        lt = o - 35.0
        if o < 38.6:
            c.set_source_surface(BG["ext"], 0, 0); c.paint()
            fig(c, 540, 1650, 1.05, MAYOR, t, face="happy" if o < 36.6 else "shock", act="up" if o > 36.3 else None)
            val = 100 if o < 37.3 else 1000
            counter(c, "EXTRA-STUNDEN", val, 540, 420, "#e63946" if val == 1000 else "#ffffff", sc=1 + (.2 if 37.3 < o < 37.6 else 0))
            text_box(c, "DER BÜRGERMEISTER", W / 2, 150, 54, bg="#ffffff")
            if o > 36.6: text_box(c, "4x", 870, 900, 90, bg="#e63946", fg="#ffffff", sc=back((o - 36.6) / .25))
        else:
            c.save(); cam(c, 1 + .1 * ease((o - 38.6) / 4), 540, 1100); c.set_source_surface(BG["room"], 0, 0); c.paint()
            text_box(c, "1 + 1 = ?", 540, 500, 120, bg=None, fg="#ffffff", outline=False)
            fig(c, 540, 1520, .82, MAYOR, t, face="sad")
            # Schultüte
            c.save(); c.translate(760, 1150); c.rotate(.35)
            c.move_to(-60, -200); c.line_to(60, -200); c.line_to(0, 160); c.close_path()
            c.set_source_rgba(*INK); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgba(*hexc("#ff4d9d")); c.fill()
            c.move_to(-60, -200); c.curve_to(-30, -260, 30, -260, 60, -200); c.set_source_rgba(*hexc("#80ed99")); c.fill(); c.restore()
            desk(c, 540, 1340, 420)
            fig(c, 160, 1700, .45, KIDS[1], t, face="laugh"); fig(c, 920, 1700, .45, KIDS[5], t, face="laugh", flip=-1)
            c.restore()
            text_box(c, "KLASSE 1A", W / 2, 150, 54, bg="#ffd60a")
            if o > 41.4: text_box(c, "AURA: -1000", W / 2, 330, 70, bg="#e63946", fg="#ffffff", sc=back((o - 41.4) / .3))
    elif o < 49.5:   # H: Krause strahlt, zeigt auf Tisch
        c.set_source_surface(BG["room"], 0, 0); c.paint()
        fig(c, 700, 1600, 1.0, KRAUSE, t, face="laugh" if o < 47.8 else "happy", act="up" if o > 47.8 else None, flip=-1 if o > 47.8 else 1)
        fig(c, 220, 1700, .6, ME, t, face="shock" if o > 47.8 else "sad")
        if o > 44.8:
            text_box(c, "ICH FRAGE NIE!", 600, 430, 64, bg="#ffffff", sc=back((o - 44.8) / .3))
        if o > 46.2:
            text_box(c, "SCHLUSS IST, WENN ICH ES SAGE.", 540, 560, 44, bg="#ffffff", sc=back((o - 46.2) / .3))
        if o > 47.9: text_box(c, "MEIN TISCH", 220, 1000, 50, bg="#ffd60a", sc=back((o - 47.9) / .3))
        text_box(c, "HERR KRAUSE", W / 2, 150, 54, bg="#57cc99")
        if 43.4 < o < 44.6: sparkles(c, t)
    elif o < 56.0:   # I: Zettel an der Tafel
        lt = o - 49.5
        c.save(); cam(c, 1 + .1 * ease(lt / 6), 540, 900); c.set_source_surface(BG["room"], 0, 0); c.paint()
        n = 0 if o < 51.8 else min(47, int((o - 51.8) / 1.2 * 47))
        note(c, 540, 520, 820, 480, n, rot=-.03)
        fig(c, 260, 1650, .8, ME, t, face="shock")
        fig(c, 830, 1650, .8, KRAUSE, t, face="laugh", flip=-1)
        c.restore()
        text_box(c, "MEIN ZETTEL", W / 2, 150, 54, bg="#fff3a6")
        if o > 53.3: counter(c, "MEINE FRAGEN", 47, 540, 1000, "#e63946", sc=back((o - 53.3) / .3))
        if o > 53.8: text_box(c, "HEIMLICH", 540, 1180, 56, bg="#ffffff", sc=back((o - 53.8) / .3))
    elif o < 63.3:   # J: Stadt zählt mit, Brote
        lt = o - 56.0
        c.set_source_surface(BG["ext"], 0, 0); c.paint()
        crowd(c, t, 1720, n=8, s=.5, cheer=False, seed=6, faces="shock")
        fig(c, 850, 1480, .7, KRAUSE, t, face="laugh", flip=-1)
        text_box(c, "DIE STADT ZÄHLT MIT", W / 2, 150, 54, bg="#ffffff")
        if o > 57.7: text_box(c, "47 STUNDEN", W / 2, 560, 90, bg="#e63946", fg="#ffffff", sc=back((o - 57.7) / .3))
        if o > 59.6: text_box(c, "= FAST 2 TAGE", W / 2, 720, 70, bg="#ffffff", sc=back((o - 59.6) / .3))
        if o > 61.5:
            for k in range(3):
                bx = 330 + k * 210; by = 980 + math.sin(t * 4 + k) * 10
                box(c, bx - 70, by, 140, 50, "#e9c46a", d=18, r=10); box(c, bx - 64, by - 14, 128, 18, "#8ac926", d=10, r=6)
            text_box(c, "BROTE", W / 2, 1160, 56, bg="#ffd60a", sc=back((o - 61.5) / .3))
    elif o < 68.1:   # K: Bürgermeister flüstert
        lt = o - 63.3
        c.save(); cam(c, 1.05 + .2 * ease((lt - 2.4) / 1.2), 540, 1150); c.set_source_surface(BG["room"], 0, 0); c.paint()
        fig(c, 380, 1640, .95, ME, t, face="shock" if o > 66.3 else "sad")
        fig(c, 760, 1640, .95, MAYOR, t, face="happy", act="up" if 64.3 < o < 65.6 else None, flip=-1)
        c.restore()
        if o > 66.3: text_box(c, "WILLKOMMEN IN DER ERSTEN KLASSE", W / 2, 520, 42, bg="#ffffff", sc=back((o - 66.3) / .3))
        text_box(c, "PSST ...", 760, 360, 50, bg="#ffd60a", sc=back((o - 65.0) / .3) if o > 65.0 else 0)
    elif o < 72.6:   # L: 47 -> 48?
        c.set_source_surface(BG["ext"], 0, 0); c.paint()
        fig(c, 300, 1650, .95, ME, t, face="shock")
        fig(c, 800, 1650, .95, KRAUSE, t, face="laugh", flip=-1)
        v = "47" if o < 69.7 else "48?"
        counter(c, "MEINE FRAGEN", v, 300, 700, "#e63946")
        if o > 69.7: text_box(c, "WAS PASSIERT BEI 48?!", W / 2, 360, 66, bg="#ffffff", sc=back((o - 69.7) / .3))
    else:            # M: Aufruf
        c.set_source_surface(BG["ext"], 0, 0); c.paint()
        fig(c, 540, 1650, 1.05, ME, t, face="laugh", act="up")
        text_box(c, "SCHREIB „TEIL 2“", W / 2, 420, 80, bg="#ffd60a", sc=back((o - 72.7) / .3))
        if o > 73.4: text_box(c, "+ FOLGEN", W / 2, 580, 80, bg="#e63946", fg="#ffffff", sc=back((o - 73.4) / .3))
        if o > 75.5: text_box(c, "TEIL 2 KOMMT!", W / 2, 740, 64, bg="#ffffff", sc=back((o - 75.5) / .3))

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    scene(c, t)
    text_box(c, "TEIL 1", W - 90, 70, 30, bg="#ffffff")
    caption(c, t)
    return s

if __name__ == "__main__":
    if sys.argv[1:]:
        for tt in sys.argv[1:]: frame(float(tt)).write_to_png(f"sc_{tt}.png")
        sys.exit()
    n = int(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "schul_v.mp4"], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(bytes(frame(i / FPS).get_data()))
    p.stdin.close(); p.wait()
