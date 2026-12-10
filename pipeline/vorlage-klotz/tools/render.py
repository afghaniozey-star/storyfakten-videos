"""Testvideo: Spielzeugfiguren-Look (eigener Stil) – 10 s, 1080x1920, 30 fps.
Szene aus der Schneefrei-Stadt (Teil 1, Anfang) mit hoher, schnellerer Stimme."""
import cairocffi as cairo, math, random, subprocess, sys

W, H, FPS, DUR = 1080, 1920, 30, 10.0
random.seed(4)

# ---------- Wortzeiten (neue Stimme) ----------
WORDS = [(0.00,"In"),(0.20,"dieser"),(0.42,"Stadt"),(0.64,"gibt"),(0.76,"es"),(0.86,"ab"),(0.98,"zehn"),
 (1.12,"Zentimetern*"),(1.78,"Schnee*"),(2.00,"schulfrei.*"),(2.88,"Der"),(3.08,"Zähler"),(3.33,"hängt"),
 (3.56,"überm"),(3.78,"Rathaus.*"),(4.44,"Gerade:"),(4.68,"neun.*"),(6.00,"Ich:"),(6.10,"neun"),
 (6.24,"Zentimeter*"),(6.84,"vor"),(6.92,"meiner"),(7.12,"Tür."),(7.58,"Herr"),(7.78,"Krause:*"),
 (8.02,"null.*"),(8.46,"Er"),(8.66,"schippt.*")]

def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def back(t):
    t = max(0, min(1, t)); c = 2.2; return 1 + (c+1)*(t-1)**3 + c*(t-1)**2
def hexc(h, a=1):
    h = h.lstrip('#'); return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)
def shade(h, f):
    r,g,b,_ = hexc(h); return (min(1,r*f), min(1,g*f), min(1,b*f), 1)

def rrect(c, x, y, w, h, r):
    r = min(r, w/2, h/2)
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 3*math.pi/2); c.close_path()

def plastic(c, col, cx, cy, rad):
    """runder Kunststoff-Glanz: Verlauf von hell (oben links) nach dunkel"""
    g = cairo.RadialGradient(cx - rad*.35, cy - rad*.45, rad*.1, cx, cy, rad*1.25)
    g.add_color_stop_rgba(0, *shade(col, 1.35)); g.add_color_stop_rgba(.55, *hexc(col)); g.add_color_stop_rgba(1, *shade(col, .62))
    return g

def capsule(c, x0, y0, x1, y1, r, col):
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(2*r + 8); c.set_source_rgba(.12,.1,.15,1); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
    c.set_line_width(2*r); c.set_source_rgba(*hexc(col)); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
    c.set_line_width(r*.55); c.set_source_rgba(1,1,1,.28)
    dx, dy = x1-x0, y1-y0; L = math.hypot(dx,dy) or 1; nx, ny = -dy/L*r*.35, dx/L*r*.35
    c.move_to(x0+nx-abs(nx)*.3, y0+ny); c.line_to(x1+nx, y1+ny); c.stroke(); c.restore()

# ---------- Figur ----------
def figure(c, x, y, s, look, t, walk=0.0, face="happy", turn=0, act=None, flip=1):
    """x,y = Fußpunkt. s = Größe (1 = ca. 520 px hoch)."""
    c.save(); c.translate(x, y); c.scale(s*flip, s)
    ph = walk * t * 9.0
    sw = math.sin(ph) * (0.55 if walk else 0)
    bob = abs(math.cos(ph)) * 10 if walk else math.sin(t*3)*3
    # Schatten
    c.save(); c.scale(1, .22); c.arc(0, 0, 120, 0, 2*math.pi); c.set_source_rgba(0,0,.1,.18); c.fill(); c.restore()
    c.translate(0, -bob)
    hip, sh = -120, -250
    # Beine
    for side, ph2 in ((-1, sw), (1, -sw)):
        hx = side*38
        capsule(c, hx, hip, hx + math.sin(ph2)*60, -28 + (abs(math.sin(ph2))*-8), 30, look["pants"])
        fx = hx + math.sin(ph2)*60
        c.save(); c.translate(fx+8, -18); c.scale(1.35, .8); c.arc(0,0,30,0,2*math.pi); c.restore()
        c.set_source_rgba(.12,.1,.15,1); c.fill_preserve(); c.set_source_rgba(*hexc(look["shoe"])); c.save(); c.scale(1,1); c.restore()
        c.new_path(); c.save(); c.translate(fx+8, -20); c.scale(1.3, .72); c.arc(0,0,27,0,2*math.pi); c.restore(); c.set_source_rgba(*hexc(look["shoe"])); c.fill()
    # Arm hinten
    arm = look.get("arm", 0)
    def draw_arm(side, ang):
        sx = side*92
        ex = sx + math.sin(ang)*105*side*-1 if act is None else sx
        ey = sh + 40 + math.cos(ang)*105
        if act == "shovel":
            ex, ey = sx + 60, sh + 120 + math.sin(t*10)*25
        if act == "up" and side == 1:
            ex, ey = sx + 50, sh - 95
        capsule(c, sx, sh+35, ex, ey, 26, look["shirt"])
        c.arc(ex, ey, 26, 0, 2*math.pi); c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.stroke_preserve()
        c.set_source_rgba(*hexc(look["skin"])); c.fill()
        return ex, ey
    draw_arm(-1, sw)
    # Körper (abgerundete Tonne)
    rrect(c, -100, sh, 200, hip - sh + 30, 70)
    c.set_source_rgba(.12,.1,.15,1); c.set_line_width(9); c.stroke_preserve()
    c.set_source(plastic(c, look["shirt"], 0, (sh+hip)/2, 140)); c.fill()
    if look.get("vest"):
        c.rectangle(-100, sh+70, 200, 22); c.set_source_rgba(1,1,1,.85); c.fill()
    if look.get("zip"):
        c.move_to(0, sh+15); c.line_to(0, hip+20); c.set_source_rgba(0,0,0,.25); c.set_line_width(6); c.stroke()
    hand = draw_arm(1, -sw)
    if act == "shovel":
        hx, hy = hand
        c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(hx-10, hy-70); c.line_to(hx+120, hy+170); c.set_source_rgba(.45,.27,.12,1); c.set_line_width(18); c.stroke()
        c.translate(hx+125, hy+185); c.rotate(-.6); rrect(c, -55, -20, 110, 70, 14)
        c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgba(.62,.66,.72,1); c.fill(); c.restore()
    # Kopf (groß, rund – Spielzeug-Look)
    hy = sh - 150; R = 150
    c.save(); c.translate(0, hy); c.rotate(math.sin(t*2.2)*.04 + turn)
    c.save(); c.scale(1.08, 1); c.arc(0, 0, R, 0, 2*math.pi); c.restore()
    c.set_source_rgba(.12,.1,.15,1); c.set_line_width(10); c.stroke_preserve()
    c.set_source(plastic(c, look["skin"], 0, 0, R)); c.fill()
    # Haare / Mütze
    look["hair"](c, R)
    # Gesicht
    blink = (t % 3.1) < .12
    ex = 52
    for sx in (-ex, ex):
        if face in ("happy", "sad", "shock", "determined"):
            if blink and face != "shock":
                c.move_to(sx-22, 10); c.line_to(sx+22, 10); c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.stroke()
            else:
                er = 30 if face == "shock" else 25
                c.save(); c.translate(sx, 8); c.scale(.86, 1.12); c.arc(0,0,er,0,2*math.pi); c.restore()
                c.set_source_rgba(.1,.08,.14,1); c.fill()
                c.arc(sx-8, -4, 9, 0, 2*math.pi); c.set_source_rgba(1,1,1,1); c.fill()
                c.arc(sx+7, 16, 4, 0, 2*math.pi); c.fill()
        elif face == "laugh":
            c.arc(sx, 18, 22, math.pi*1.1, math.pi*1.9); c.set_source_rgba(.12,.1,.15,1); c.set_line_width(9); c.stroke()
        if face == "sad":
            c.move_to(sx-28*(1 if sx<0 else -1), -40); c.line_to(sx+18*(1 if sx<0 else -1), -28)
            c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.stroke()
        if face == "determined":
            c.move_to(sx-26*(1 if sx<0 else -1), -42); c.line_to(sx+22*(1 if sx<0 else -1), -26)
            c.set_source_rgba(.12,.1,.15,1); c.set_line_width(9); c.stroke()
    for sx in (-95, 95):
        c.save(); c.translate(sx, 55); c.scale(1.3, .8); c.arc(0,0,22,0,2*math.pi); c.restore(); c.set_source_rgba(1,.45,.55,.45); c.fill()
    c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if face in ("happy", "laugh"):
        c.arc(0, 52, 26, .15*math.pi, .85*math.pi); c.stroke()
    elif face == "shock":
        c.save(); c.translate(0, 72); c.scale(.8, 1); c.arc(0,0,20,0,2*math.pi); c.restore(); c.set_source_rgba(.45,.12,.18,1); c.fill()
    elif face == "sad":
        c.arc(0, 88, 22, 1.2*math.pi, 1.8*math.pi); c.stroke()
    else:
        c.move_to(-20, 70); c.line_to(20, 70); c.stroke()
    if look.get("stache"):
        for sd in (-1, 1):
            c.save(); c.translate(sd*30, 44); c.scale(1.6, .75); c.arc(0,0,22,0,2*math.pi); c.restore()
            c.set_source_rgba(*hexc(look["stache"])); c.fill()
    c.restore(); c.restore()

def hair_me(c, R):
    # Bommelmütze
    c.save(); c.arc(0, -10, R*1.06, math.pi*1.02, math.pi*1.98); c.close_path()
    c.set_source_rgba(.12,.1,.15,1); c.set_line_width(10); c.stroke_preserve(); c.set_source(plastic(c, "#ff4d6d", 0, -80, R)); c.fill()
    rrect(c, -R*1.12, -42, R*2.24, 48, 24); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source_rgba(*hexc("#fff1f3")); c.fill()
    c.arc(0, -R*1.1, 34, 0, 2*math.pi); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source(plastic(c, "#ffffff", 0, -R*1.1, 34)); c.fill()
    c.restore()
def hair_krause(c, R):
    c.save()
    for a in (-2.5, -2.0, -1.1, -.65):
        c.arc(math.cos(a)*R*.92, math.sin(a)*R*.92 + 10, 42, 0, 2*math.pi)
        c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.stroke_preserve(); c.set_source(plastic(c, "#b8bcc6", 0, 0, 60)); c.fill()
    c.restore()
    # Schirmmütze
    c.arc(0, -20, R*1.0, math.pi*1.05, math.pi*1.95); c.close_path()
    c.set_source_rgba(.12,.1,.15,1); c.set_line_width(10); c.stroke_preserve(); c.set_source(plastic(c, "#3a5a8c", 0, -90, R)); c.fill()
    rrect(c, 20, -48, 150, 30, 15); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source_rgba(*hexc("#2c4570")); c.fill()

ME = dict(skin="#ffd9b8", shirt="#4cc9f0", pants="#3d4a8a", shoe="#ffffff", hair=hair_me, zip=1)
KRAUSE = dict(skin="#f5c7a0", shirt="#ff8c1a", pants="#4a4f5c", shoe="#3a2a20", hair=hair_krause, vest=1, stache="#9ea3ad")

# ---------- Hintergründe ----------
def sky(c, w, h):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, .55,.78,1); g.add_color_stop_rgb(1, .86,.94,1)
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    for cx, cy, s in ((200, 260, 1), (860, 180, .8), (1500, 300, 1.1), (2300, 220, .9)):
        for dx, dy, r in ((-70, 10, 60), (0, -20, 80), (75, 5, 62), (20, 25, 60)):
            c.arc(cx+dx*s, cy+dy*s, r*s, 0, 2*math.pi); c.set_source_rgba(1,1,1,.95); c.fill()

COLS = ["#ff8fab", "#ffd166", "#7bdff2", "#b8f2a6", "#cdb4db", "#ffb4a2", "#90dbf4"]
def house(c, x, base, w, h, col, door=True, rnd=0):
    c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect(c, x, base-h, w, h, 26); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve()
    g = cairo.LinearGradient(x, 0, x+w, 0); g.add_color_stop_rgba(0, *shade(col, 1.12)); g.add_color_stop_rgba(1, *shade(col, .85))
    c.set_source(g); c.fill()
    # Dach mit Schnee
    c.move_to(x-25, base-h+20); c.line_to(x+w/2, base-h-120); c.line_to(x+w+25, base-h+20); c.close_path()
    c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source_rgba(*shade(col, .7)); c.fill()
    c.move_to(x-25, base-h+20); c.line_to(x+w/2, base-h-120); c.line_to(x+w+25, base-h+20)
    c.line_to(x+w+10, base-h+38); c.curve_to(x+w*.7, base-h+10, x+w*.3, base-h+45, x-10, base-h+36); c.close_path()
    c.set_source_rgba(1,1,1,1); c.fill()
    for row in range(int((h-160)//150)):
        for col_i in range(2):
            wx = x + w*.18 + col_i*w*.42; wy = base - h + 70 + row*150
            rrect(c, wx, wy, w*.24, 90, 18); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve()
            c.set_source_rgba(1,.93,.6,1); c.fill()
            c.rectangle(wx+6, wy+6, w*.08, 30); c.set_source_rgba(1,1,1,.6); c.fill()
    if door:
        rrect(c, x+w*.36, base-170, w*.28, 170, 30); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve()
        c.set_source_rgba(*hexc("#8d5a3b")); c.fill()
        c.arc(x+w*.58, base-85, 8, 0, 2*math.pi); c.set_source_rgba(1,.85,.3,1); c.fill()

def street_world():
    WW, WH = 2600, 1920
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, WH); c = cairo.Context(s)
    sky(c, WW, WH)
    base = 1330
    x = -40; i = 0
    while x < WW:
        w = 300 + (i*73) % 140; h = 620 + (i*131) % 380
        house(c, x, base, w, h, COLS[i % len(COLS)]); x += w + 30; i += 1
    # Gehweg + Schnee
    c.rectangle(0, base, WW, 260); c.set_source_rgba(*hexc("#eef4fb")); c.fill()
    for k in range(0, WW, 140):
        c.arc(k + 40, base+12, 60, math.pi, 2*math.pi); c.set_source_rgba(1,1,1,1); c.fill()
    c.rectangle(0, base+250, WW, 400); c.set_source_rgba(*hexc("#5b6170")); c.fill()
    for k in range(0, WW, 220):
        rrect(c, k, base+440, 120, 18, 9); c.set_source_rgba(1,1,1,.9); c.fill()
    # Laternen
    for k in range(250, WW, 700):
        c.rectangle(k-9, base-330, 18, 340); c.set_source_rgba(.2,.22,.3,1); c.fill()
        c.arc(k, base-350, 34, 0, 2*math.pi); c.set_source_rgba(.12,.1,.15,1); c.set_line_width(8); c.stroke_preserve()
        c.set_source_rgba(1,.92,.55,1); c.fill()
    return s, base

def townhall_world():
    WW, WH = 1600, 1920
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, WH); c = cairo.Context(s)
    sky(c, WW, WH); base = 1400
    house(c, -60, base, 330, 700, "#ff8fab"); house(c, 1330, base, 330, 760, "#7bdff2")
    # Rathaus
    x, w, h = 260, 1080, 640
    c.set_line_width(10)
    rrect(c, x, base-h, w, h, 30); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve()
    g = cairo.LinearGradient(x, 0, x+w, 0); g.add_color_stop_rgba(0, *hexc("#ffe8a3")); g.add_color_stop_rgba(1, *hexc("#f2c66d")); c.set_source(g); c.fill()
    c.move_to(x-40, base-h+10); c.line_to(x+w/2, base-h-200); c.line_to(x+w+40, base-h+10); c.close_path()
    c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source_rgba(*hexc("#e76f51")); c.fill()
    c.move_to(x-40, base-h+10); c.line_to(x+w/2, base-h-200); c.line_to(x+w+40, base-h+10); c.line_to(x+w+20, base-h+30)
    c.curve_to(x+w*.6, base-h-10, x+w*.4, base-h+40, x-20, base-h+28); c.close_path(); c.set_source_rgba(1,1,1,1); c.fill()
    for k in range(6):
        cx = x + 90 + k*180
        rrect(c, cx, base-h+80, 70, h-110, 30); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source_rgba(1,.97,.88,1); c.fill()
    rrect(c, x+w/2-110, base-300, 220, 300, 40); c.set_source_rgba(.12,.1,.15,1); c.stroke_preserve(); c.set_source_rgba(*hexc("#8d5a3b")); c.fill()
    c.rectangle(0, base, WW, 600); c.set_source_rgba(*hexc("#eef4fb")); c.fill()
    for k in range(0, WW, 130):
        c.arc(k + 30, base+10, 58, math.pi, 2*math.pi); c.set_source_rgba(1,1,1,1); c.fill()
    return s, base

def door_world():
    WW, WH = 1080, 1920
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, WH); c = cairo.Context(s)
    sky(c, WW, WH); base = 1450
    house(c, -80, base, 560, 900, "#cdb4db"); house(c, 600, base, 560, 860, "#b8f2a6")
    c.rectangle(0, base, WW, 500); c.set_source_rgba(*hexc("#f4f8fd")); c.fill()
    c.move_to(540, 0); c.line_to(540, WH); c.set_source_rgba(1,1,1,1); c.set_line_width(14); c.stroke()
    c.move_to(540, 0); c.line_to(540, WH); c.set_source_rgba(.12,.1,.15,1); c.set_line_width(6); c.stroke()
    return s, base

# ---------- UI ----------
def text_box(c, txt, cx, cy, size, fg="#111111", bg="#ffffff", sc=1.0, alpha=1.0, outline=True):
    if sc <= 0.01 or alpha <= 0: return
    c.save(); c.translate(cx, cy); c.scale(sc, sc)
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents(txt)
    pw, ph = tw + size*.9, size*1.45
    if bg:
        rrect(c, -pw/2+6, -ph/2+10, pw, ph, ph*.35); c.set_source_rgba(0,0,0,.22*alpha); c.fill()
        rrect(c, -pw/2, -ph/2, pw, ph, ph*.35); c.set_source_rgba(.12,.1,.15,alpha); c.set_line_width(8); c.stroke_preserve()
        c.set_source_rgba(*hexc(bg, alpha)); c.fill()
    c.move_to(-tw/2 - xb, size*.36)
    c.text_path(txt)
    if outline and not bg:
        c.set_line_width(size*.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.08,.06,.1,alpha); c.stroke_preserve()
    c.set_source_rgba(*hexc(fg, alpha)); c.fill(); c.restore()

FLAKES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(5, 13), random.uniform(.6, 1.4)) for _ in range(90)]
def snow(c, t):
    for x0, y0, r, sp in FLAKES:
        y = (y0 + t*120*sp) % (H + 40) - 20; x = x0 + math.sin(t*1.3 + y0)*25
        c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(1,1,1,.9); c.fill()

def caption(c, t):
    cur = None
    for i, (st, wd) in enumerate(WORDS):
        if t >= st: cur = (st, wd)
    if cur is None: return
    st, wd = cur
    if t - st > 0.75 and wd.rstrip('*').endswith(('.', ':')): pass
    key = wd.endswith('*'); wd = wd.rstrip('*').upper()
    sc = back((t - st) / .12) * .3 + .7
    text_box(c, wd, W/2, 1770, 96, fg="#ffd60a" if key else "#ffffff", bg=None, sc=sc)

# ---------- Szenen ----------
street, sbase = street_world()
hall, hbase = townhall_world()
doors, dbase = door_world()

def draw_world(c, surf, camx, camy, z):
    sw, sh = surf.get_width(), surf.get_height()
    camx = min(max(camx, W/2/z), sw - W/2/z); camy = min(max(camy, H/2/z), sh - H/2/z)
    c.save(); c.translate(W/2, H/2); c.scale(z, z); c.translate(-camx, -camy)
    c.set_source_surface(surf, 0, 0); c.paint()

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_antialias(cairo.ANTIALIAS_GOOD)
    if t < 2.88:
        # Ich laufe durch die Stadt, Kamera folgt
        px = 500 + t*230
        z = 1.0 + .08*ease(t/2.88)
        draw_world(c, street, px + 80, 980, z)
        figure(c, 1450, sbase+80, .9, KRAUSE, t+1, walk=1, face="happy", flip=-1) if False else None
        figure(c, px, sbase + 120, 1.0, ME, t, walk=1, face="happy")
        c.restore()
        a = back((t - .98) / .3)
        text_box(c, "AB 10 CM = SCHULFREI", W/2, 230, 64, sc=a if t > .98 else 0)
    elif t < 5.9:
        lt = t - 2.88
        z = 1.0 + .22*ease((lt-.2)/1.0) - .1*ease((lt-1.7)/.6)
        cy = 1000 - 80*ease((lt-.2)/1.0)
        draw_world(c, hall, 800, cy, z)
        figure(c, 800, hbase + 260, .95, ME, t, face="happy" if lt < 1.56 else "shock", act="up" if lt > .5 else None)
        # Zähler-Schild über dem Rathaus
        val = "9,0 cm"
        shake = math.sin(lt*60)*8 if 1.8 < lt < 2.3 else 0
        a = back((lt - .1)/.35)
        text_box(c, val, 800 + shake, 520, 150, sc=a if lt > .1 else 0)
        text_box(c, "AB 10 CM = SCHULFREI", 800, 330, 58, bg="#7bdff2", sc=a if lt > .1 else 0)
        c.restore()
    else:
        lt = t - 5.9
        z = 1.0 + .04*lt
        draw_world(c, doors, 540, 960, z)
        figure(c, 270, dbase + 160, .9, ME, t, face="sad" if lt < 1.6 else "shock")
        figure(c, 810, dbase + 160, .9, KRAUSE, t, face="determined", act="shovel" if lt > .3 else None, flip=1)
        a1 = back((lt - .2)/.3); a2 = back((lt - 1.95)/.3)
        text_box(c, "ICH", 270, 470, 54, bg="#ffffff", sc=a1 if lt > .2 else 0)
        text_box(c, "9 cm", 270, 590, 96, bg="#ffd60a", sc=a1 if lt > .2 else 0)
        text_box(c, "KRAUSE", 810, 470, 54, bg="#ffffff", sc=a2 if lt > 1.7 else 0)
        text_box(c, "0 cm", 810, 590, 96, bg="#57cc99", sc=a2 if lt > 1.95 else 0)
        # fliegender Schnee von der Schaufel
        if lt > .3:
            for k in range(14):
                p = ((lt*1.6 + k/14) % 1)
                x = 900 + p*260 - k*6; y = dbase + 40 - math.sin(p*math.pi)*420 + k*4
                c.arc(x, y, 14 - k*.5, 0, 2*math.pi); c.set_source_rgba(1,1,1,.95); c.fill()
        c.restore()
    snow(c, t)
    text_box(c, "TEST · KLOTZ-LOOK", W - 210, 90, 34, bg="#ffffff", sc=1)
    caption(c, t)
    return s

def _swap():
    import blocky as B
    global figure, ME, KRAUSE
    def figure(c, x, y, s, look, t, walk=0.0, face="happy", turn=0, act=None, flip=1):
        B.blocky(c, x, y, s*1.02, look, t, walk=walk, face=face, act=act, flip=flip)
    ME, KRAUSE = B.ME, B.KRAUSE

if __name__ == "__main__":
    _swap()
    only = sys.argv[1:]
    if only:
        for tt in only:
            frame(float(tt)).write_to_png(f"still_{tt}.png")
        sys.exit()
    n = int(DUR*FPS)
    p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                          "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","video.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(bytes(frame(i/FPS).get_data()))
    p.stdin.close(); p.wait()
