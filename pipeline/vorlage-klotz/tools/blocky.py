import cairocffi as cairo, math
from render import hexc, shade, rrect
INK = (.12,.1,.15,1)
def box(c, x, y, w, h, col, d=22, r=10):
    """3D-Klotz: Vorderseite + rechte Seite + Oberseite"""
    c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # Seite
    c.move_to(x+w, y+4); c.line_to(x+w+d, y-d*.55+4); c.line_to(x+w+d, y+h-d*.55-4); c.line_to(x+w, y+h-4); c.close_path()
    c.set_source_rgba(*INK); c.stroke_preserve(); c.set_source_rgba(*shade(col,.68)); c.fill()
    # Oberseite
    c.move_to(x+4, y); c.line_to(x+d+4, y-d*.55); c.line_to(x+w+d, y-d*.55); c.line_to(x+w, y); c.close_path()
    c.set_source_rgba(*INK); c.stroke_preserve(); c.set_source_rgba(*shade(col,1.25)); c.fill()
    # Vorderseite
    rrect(c, x, y, w, h, r); c.set_source_rgba(*INK); c.stroke_preserve()
    g = cairo.LinearGradient(x, y, x, y+h); g.add_color_stop_rgba(0, *shade(col,1.12)); g.add_color_stop_rgba(1, *shade(col,.9))
    c.set_source(g); c.fill()
    rrect(c, x+8, y+8, w*.35, h*.18, 6); c.set_source_rgba(1,1,1,.18); c.fill()

def limb(c, jx, jy, ang, w, h, col, end_col=None, end_h=0):
    c.save(); c.translate(jx, jy); c.rotate(ang)
    box(c, -w/2, 0, w, h, col, d=18, r=8)
    if end_col: box(c, -w/2, h-end_h, w, end_h, end_col, d=18, r=8)
    c.restore()

def blocky(c, x, y, s, look, t, walk=0, face="happy", act=None, flip=1):
    c.save(); c.translate(x, y); c.scale(s*flip, s)
    ph = walk*t*9.5; sw = math.sin(ph)*.5 if walk else 0
    bob = abs(math.cos(ph))*8 if walk else 0
    c.save(); c.scale(1,.2); c.arc(10,0,135,0,2*math.pi); c.set_source_rgba(0,0,.1,.18); c.fill(); c.restore()
    c.translate(0, -bob)
    LW, LH = 72, 170; TW, TH = 180, 190
    hip = -LH; sh = hip - TH
    # Beine
    limb(c, -46, hip, sw, LW, LH, look["pants"], look["shoe"], 34)
    limb(c, 46, hip, -sw, LW, LH, look["pants"], look["shoe"], 34)
    # Arm hinten
    a_l = -sw*1.1
    limb(c, -TW/2-34, sh+6, a_l, 66, 175, look["shirt"], look["skin"], 40)
    # Torso
    box(c, -TW/2, sh, TW, TH, look["shirt"], d=26)
    if look.get("vest"):
        c.rectangle(-TW/2+4, sh+95, TW-8, 22); c.set_source_rgba(1,1,1,.9); c.fill()
    if look.get("logo"):
        c.arc(0, sh+80, 30, 0, 2*math.pi); c.set_source_rgba(1,1,1,.9); c.fill()
        c.move_to(-14, sh+82); c.line_to(-3, sh+94); c.line_to(16, sh+68); c.set_source_rgba(*hexc(look["shirt"])); c.set_line_width(8); c.stroke()
    # Arm vorne
    a_r = sw*1.1
    if act == "up": a_r = -2.7 + math.sin(t*6)*.08
    if act == "shovel": a_r = -.5 + math.sin(t*10)*.35
    c.save()
    limb(c, TW/2+34, sh+6, a_r, 66, 175, look["shirt"], look["skin"], 40)
    if act == "shovel":
        c.translate(TW/2+34, sh+6); c.rotate(a_r); c.translate(0, 165)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(0, -30); c.line_to(0, 210); c.set_source_rgba(.45,.27,.12,1); c.set_line_width(16); c.stroke()
        box(c, -55, 200, 110, 60, "#9aa3ad", d=12, r=8)
    c.restore()
    # Kopf (Klotz)
    HW, HH = 210, 190; hx, hy = -HW/2, sh - HH - 14
    c.save()
    box(c, -42, sh-22, 84, 26, look["skin"], d=14, r=6)  # Hals
    box(c, hx, hy, HW, HH, look["skin"], d=30, r=22)
    look["hair"](c, hx, hy, HW, HH)
    # Gesicht
    cx, cy = 0, hy + HH*.55
    blink = (t % 3.3) < .12
    for sx in (-45, 45):
        if face == "shock":
            rrect(c, sx-20, cy-40, 40, 52, 14); c.set_source_rgba(1,1,1,1); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(6); c.stroke()
            rrect(c, sx-10, cy-24, 20, 26, 8); c.set_source_rgba(*INK); c.fill()
        elif blink:
            c.rectangle(sx-18, cy-14, 36, 8); c.set_source_rgba(*INK); c.fill()
        else:
            rrect(c, sx-14, cy-32, 28, 40, 9); c.set_source_rgba(*INK); c.fill()
            c.rectangle(sx-8, cy-26, 9, 11); c.set_source_rgba(1,1,1,1); c.fill()
        # Augenbrauen (eckig)
        c.save(); c.translate(sx, cy-52)
        rot = {"sad": .28, "determined": -.3, "shock": 0}.get(face, 0) * (1 if sx < 0 else -1)
        c.rotate(-rot); c.rectangle(-22, -6, 44, 12); c.set_source_rgba(*hexc(look.get("brow", "#3a2a20"))); c.fill(); c.restore()
    for sx in (-78, 78):
        c.rectangle(sx-16, cy+12, 32, 14); c.set_source_rgba(1,.45,.55,.45); c.fill()
    c.set_source_rgba(*INK)
    if face == "happy":
        c.move_to(-30, cy+30); c.line_to(-18, cy+44); c.line_to(18, cy+44); c.line_to(30, cy+30)
        c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_MITER); c.stroke()
    elif face == "shock":
        rrect(c, -16, cy+28, 32, 36, 8); c.set_source_rgba(.45,.12,.18,1); c.fill()
    elif face == "sad":
        c.move_to(-26, cy+50); c.line_to(-14, cy+38); c.line_to(14, cy+38); c.line_to(26, cy+50); c.set_line_width(8); c.stroke()
    else:
        c.rectangle(-24, cy+36, 48, 9); c.fill()
    if look.get("stache"):
        rrect(c, -50, cy+18, 100, 22, 8); c.set_source_rgba(*hexc(look["stache"])); c.fill()
    c.restore()
    c.restore()

def hair_me(c, x, y, w, h):
    # Klotz-Mütze mit Bommel
    box(c, x-8, y-46, w+16, 74, "#ff4d6d", d=30, r=14)
    box(c, x-14, y+10, w+28, 34, "#fff1f3", d=30, r=10)
    box(c, x+w/2-26, y-96, 52, 50, "#ffffff", d=14, r=12)
def hair_krause(c, x, y, w, h):
    box(c, x-12, y+40, 30, 90, "#b8bcc6", d=10, r=6)
    box(c, x+w-18, y+40, 30, 90, "#b8bcc6", d=10, r=6)
    box(c, x-4, y-40, w+8, 66, "#3a5a8c", d=30, r=12)
    box(c, x+w*.45, y+10, w*.75, 24, "#2c4570", d=12, r=8)

ME = dict(skin="#ffd9b8", shirt="#4cc9f0", pants="#3d4a8a", shoe="#ffffff", hair=hair_me, logo=1)
KRAUSE = dict(skin="#f5c7a0", shirt="#ff8c1a", pants="#4a4f5c", shoe="#3a2a20", hair=hair_krause, vest=1, stache="#9ea3ad", brow="#8a8f99")
