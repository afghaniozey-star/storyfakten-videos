"""ABO-WELT Tag 8 (YouTube, 1.12.2026) – EREIGNIS-Tag „ADVENTSKALENDER DER LÄNDER – TÜRCHEN 1: NORWEGEN IST FREI“ (keine neuen Besitzer).
Bild 0: rotes Adventstürchen „1“ über Norwegen (Punch-Zoom), in s3 schwingt das Türchen auf → Norwegen blinkt, FREI!-Stempel.
Fakt: Oslo schenkt London seit 1947 jedes Jahr den Weihnachtsbaum am Trafalgar Square (Dank für die Hilfe im 2. Weltkrieg;
City of Westminster) – Baum fliegt von Oslo nach London. Pflichtsatz (Abo-Aufruf) gesprochen + eingeblendet am Anfang und Ende,
Ladebalken „NORWEGEN GEHT AN … 99 %“ + Trommelwirbel, Rundflug über die 5 echten Besitzer, Frankreich/Mexiko/Italien/Japan/Türkei FREI,
Globi winkt von Russland, Zähler 5/195 → NOCH 190 LÄNDER FREI, Loop-Ende = Bild 0 (Türchen schließt sich wieder).
Aufruf (im Projektordner): /usr/bin/python3 tools/abowelt_tag8.py
liest welt.json, daten.json (= daten-tag8.json), voice.json (= voice-tag8.json), assets/vo/timing.json, weltkarte.json
Karte: @svg-maps/world (CC BY 4.0) → in der Beschreibung „Karte: svg-maps (CC BY 4.0)“ nennen."""
import json, re, subprocess, sys, random, math
sys.path.insert(0, "tools"); import globi_strich as globi
T = json.load(open("assets/vo/timing.json")); V = json.load(open("voice.json"))
W = json.load(open("welt.json")); K = json.load(open("weltkarte.json"))["laender"]
D = json.load(open("daten.json"))
F = lambda v: f"{v:.2f}".rstrip('0').rstrip('.')
norm = lambda s: re.sub(r"[^a-zäöüßå0-9]", "", s.lower())
def w(s, word, n=1):
    c = 0
    for x in T[s]["words"]:
        if norm(x["w"]) == norm(word):
            c += 1
            if c == n: return round(T[s]["start"] + x["s"], 2)
    raise KeyError((s, word, [x["w"] for x in T[s]["words"]]))
st = lambda k: T[k]["start"]
en = lambda k: round(T[k]["start"] + T[k]["slot"], 2)
END = round(max(en(k) for k in T), 2)
OWN = W["besitzer"]; NOWN = len(OWN); TOTAL = W["laender_gesamt"]; FREI = TOTAL - NOWN
owned = {o["land"]: o for o in OWN}
BAIT = ("no", "fr", "mx", "tr", "it", "jp")
assert not (set(BAIT) & set(owned)), "Norwegen/Frankreich/Mexiko/Türkei/Italien/Japan sind laut welt.json nicht mehr frei"
assert owned["de"]["name"] == "LÅKI"
assert NOWN == 5 and FREI == 190
GLOBI_COL = "#ff8a3d"; BAIT_COL = "#ffffff"; FREE_COL = "#46578a"; HI_COL = "#ff5a5f"                      # Blink-Rot
S0, MY = 1080 / 1010, 560
FX, FY = 540, 860
J, GJ = [], []

# ---------- Geometrie ----------
def polys(cid):
    toks = re.findall(r"[mz]|-?\d*\.?\d+(?:e-?\d+)?", K[cid]["path"])
    out, cur, x, y, sx, sy, i = [], [], 0.0, 0.0, 0.0, 0.0, 0
    while i < len(toks):
        t = toks[i]
        if t == "m":
            if cur: out.append(cur)
            x += float(toks[i + 1]); y += float(toks[i + 2]); sx, sy = x, y; cur = [(x, y)]; i += 3
            while i < len(toks) and toks[i] not in "mz":
                x += float(toks[i]); y += float(toks[i + 1]); cur.append((x, y)); i += 2
        elif t == "z":
            if cur: out.append(cur); cur = []
            x, y = sx, sy; i += 1
        else: i += 1
    if cur: out.append(cur)
    return out
def inside(P, px, py):
    c = False
    for poly in P:
        n = len(poly)
        for k in range(n):
            (x1, y1), (x2, y2) = poly[k], poly[(k + 1) % n]
            if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1 + 1e-12) + x1: c = not c
    return c
def zoom_for(box, zmax=8.0, fw=900, fh=900):
    return max(1.0, min(zmax, fw / max((box[2] - box[0]) * S0, 1), fh / max((box[3] - box[1]) * S0, 1)))
def wc(mx, my): return mx * S0, MY + my * S0
def campos(cx_m, cy_m, z):
    cx, cy = wc(cx_m, cy_m); return FX - z * cx, FY - z * cy
def screen(mx, my, cx_m, cy_m, z):
    x, y = campos(cx_m, cy_m, z); sx, sy = wc(mx, my); return x + z * sx, y + z * sy
ctr = lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
def dpath(P): return "".join("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in poly) + "Z" for poly in P)
def bbox(P):
    xs = [x for p in P for x, _ in p]; ys = [y for p in P for _, y in p]; return [min(xs), min(ys), max(xs), max(ys)]

SHOTS = []
def shot(t, box=None, center=None, z=None, zmax=8.0, drift=1.03):
    if center is None: center = ctr(box)
    if z is None: z = zoom_for(box, zmax)
    SHOTS.append((round(t, 2), center[0], center[1], z, drift)); return (center, z)

# ---------- Karte ----------
NOALL = polys("no"); NOP = max(NOALL, key=len); NOB = bbox([NOP]); NOC = ctr(NOB)        # Festland-Norwegen (ohne Svalbard)
Z_NO = zoom_for(NOB, 30.0, fw=900, fh=700); Z0 = Z_NO * 1.08
def inner(P, want, r=6):
    for d in range(0, 60):
        for dx, dy in ((0, d), (0, -d), (d, 0), (-d, 0), (d, d), (-d, -d), (d, -d), (-d, d)):
            x, y = want[0] + dx * .5, want[1] + dy * .5
            if all(inside(P, x + a, y + b) for a, b in ((0, 0), (r, 0), (-r, 0), (0, r), (0, -r))): return (x, y)
    return want
NOPT = inner(NOALL, (500, 240), 2.5)                                                  # Fahnen-/„?“-Punkt in Südnorwegen
OSLO = (503.7, 253.4); LONDON = (474.6, 292.6)                                        # Mercator aus Länge/Breite (59,9° N 10,75° O / 51,5° N 0,13° W)
assert inside(NOALL, *OSLO) and inside(polys("gb"), *LONDON)
NL_BOX = [462, 238, 520, 302]; NL_C = (491, 278); Z_NL = zoom_for(NL_BOX, 30, 900, 760)   # s4: Norwegen ↔ London
Z_LON = 9.0
EUW = [440, 170, 585, 345]; EUW_C = ctr(EUW); Z_EUW = zoom_for(EUW, 30, 980, 980)       # s2: Europa
FRP = max(polys("fr"), key=len); FRB = bbox([FRP]); FRC = ctr(FRB)
MXB = K["mx"]["bbox"]; MXC = (ctr(MXB)[0] - 4, ctr(MXB)[1] - 4)
ITB = K["it"]["bbox"]; ITC = ctr(ITB); JPB = K["jp"]["bbox"]; JPC = ctr(JPB); TRB = K["tr"]["bbox"]; TRC = ctr(TRB)
RU_BOX = [560, 50, 1005, 300]
RU = polys("ru")
def inner_y(x, want):
    for d in range(0, 140):
        for yy in (want + d, want - d):
            if all(inside(RU, x + dx, yy + dy) for dx, dy in ((0, 0), (6, 0), (-6, 0), (0, 6), (0, -6))): return yy
    return want
RUF = (760, inner_y(760, 150))
WORLD_C = (505, 333)

paths = []
for cid, c in K.items():
    if cid in owned: col = owned[cid]["farbe"]
    elif cid in BAIT: col = BAIT_COL
    elif cid == "ru": col = GLOBI_COL
    else: col = FREE_COL
    paths.append(f'<path id="c-{cid}" d="{c["path"]}" fill="{col}" stroke="#141c33" stroke-width="0.6" vector-effect="non-scaling-stroke"/>')

def flag(id_, mx, my, txt, col, z, k=1.0, op=0, fg="#111"):
    s = k / z / S0; wd = 46 + 30 * len(txt)
    return (f'<g id="{id_}" opacity="{op}" transform="translate({mx:.2f} {my:.2f}) scale({s:.4f})"><g id="{id_}-in">'
            f'<path d="M0 0 V-150" stroke="#111" stroke-width="8"/><rect x="0" y="-150" width="{wd}" height="70" rx="12" fill="{col}" stroke="#111" stroke-width="6"/>'
            f'<text x="{wd/2:.0f}" y="-101" text-anchor="middle" style="font:900 46px Inter,sans-serif;fill:{fg}">{txt}</text>'
            f'<circle r="14" fill="#fff" stroke="#111" stroke-width="6"/></g></g>')

FOC = {o["land"]: (o.get("fokus") or K[o["land"]]["bbox"]) for o in OWN}
CANADA_PT = (215, 150); US_PT = (215, 340)
PT = {cid: ctr(FOC[cid]) for cid in owned}; PT["ca"] = CANADA_PT; PT["us"] = US_PT
ZO = {cid: zoom_for(FOC[cid], 6.0, 820, 700) for cid in owned}
pins = ""
for o in OWN:
    cid = o["land"]
    pins += flag(f'p-{cid}', *PT[cid], o["name"], o["farbe"], ZO[cid])
    pins += flag(f'pw-{cid}', *PT[cid], o["name"], o["farbe"], 1.0, k=.62)
pins += flag("pw-globi", RUF[0], RUF[1], "GLOBI", GLOBI_COL, 1.0, k=.62)
pins += flag("pw-no", NOPT[0], NOPT[1], "NORWEGEN?", "#ffffff", 1.0, k=.62, fg="#e63946")
pins += flag("f-osl", *OSLO, "OSLO", "#ffffff", Z_NL, k=.8, fg="#e63946")
pins += flag("f-lon", *LONDON, "LONDON", "#ffffff", Z_NL, k=.8, fg="#012169")
pins += flag("n6-no", *NOPT, "NORWEGEN?", "#ffffff", Z_NO * .9, k=.85, fg="#e63946")
MAP = (f'<g id="cam"><rect x="-6000" y="-6000" width="14000" height="14000" fill="#0e3a66"/>'
       f'<g transform="translate(0 {MY}) scale({S0:.5f})">{"".join(paths)}{pins}</g></g>')

# ---------- Schnittliste ----------
shot(0, center=NOC, z=Z0, drift=1.0)                                              # Bild 0: Türchen „1“ über Norwegen (Punch-Zoom)
t_abo2 = w("s2", "Abonnier"); t_kom2 = w("s2", "kommentier"); t_nur2 = w("s2", "nur")
shot(st("s2"), center=EUW_C, z=Z_EUW)                                             # Europa
t_oef3 = w("s3", "öffnen"); t_nor3 = w("s3", "Norwegen!")
shot(st("s3"), center=NOC, z=Z_NO, drift=1.02)                                    # Türchen öffnet sich
shot(t_nor3 - .05, center=NOC, z=Z_NO, drift=1.05)
t_lon4 = w("s4", "London"); t_wei4 = w("s4", "Weihnachtsbaum!")
shot(st("s4"), center=NL_C, z=Z_NL, drift=1.0)                                    # Oslo → London
t_dan5 = w("s5", "Dank")
shot(st("s5"), center=LONDON, z=Z_LON, drift=1.0)                                 # Baum in London
t_nor6 = w("s6", "Norwegen?")
shot(st("s6"), center=NOC, z=Z_NO * .9, drift=1.03)
t_an7 = w("s7", "an"); t_hang = round(t_an7 + .35, 2)
shot(st("s7"), center=NOC, z=Z_NO * .85)                                          # großer Ladebalken
shot(t_hang, center=NOC, z=Z_NO * 1.1, drift=1.08)
RUND = [("ca", "Kanada"), ("br", "Brasilien"), ("de", "Deutschland"), ("us", "USA"), ("au", "Australien")]
TR = {}
for cid, word in RUND:
    TR[cid] = w("s8", word) - .05 if cid != "ca" else st("s8")
    shot(TR[cid], center=PT[cid] if cid in ("ca", "us") else ctr(FOC[cid]), z=ZO[cid])
t_mx9 = w("s9", "Mexiko,"); t_it9 = w("s9", "Italien,"); t_jp9 = w("s9", "Japan"); t_tr9 = w("s9", "Türkei"); t_ru9 = w("s9", "Russland"); t_glo9 = w("s9", "Globi!")
Z_FRs = zoom_for(FRB, 13.0, 820, 700); Z_MXs = zoom_for(MXB, 13.0, 820, 700); Z_TR = zoom_for(TRB, 13.0, 820, 700); Z_JP = zoom_for(JPB, 9.0, 820, 700); Z_IT = zoom_for(ITB, 13.0, 820, 700)
shot(st("s9"), center=FRC, z=Z_FRs)                                               # Frankreich FREI!
shot(t_mx9 - .05, center=MXC, z=Z_MXs)                                            # Mexiko FREI!
shot(t_it9 - .05, center=ITC, z=Z_IT)                                             # Italien FREI!
shot(t_jp9 - .05, center=(JPC[0] + 4, JPC[1]), z=Z_JP)                            # Japan FREI!
shot(t_tr9 - .2, center=TRC, z=Z_TR)                                              # Türkei FREI!
shot(t_ru9 - .05, box=RU_BOX, zmax=3)                                             # Globi winkt
t_noch10 = w("s10", "Noch")
shot(st("s10"), center=WORLD_C, z=1.0)                                            # Welt + Zähler
shot(t_noch10 - .05, center=(540, 320), z=1.08)
t_wer11 = w("s11", "Wer"); t_abo11 = w("s11", "Abonnier"); t_nur11 = w("s11", "nur")
shot(st("s11"), center=NOC, z=Z_NO * .9)
shot(t_abo11 - .05, center=EUW_C, z=Z_EUW)
LOOP_T = round(max(t_nur11 + .9, END - 2.2), 2)
SHOTS.append((LOOP_T, NOC[0], NOC[1], Z_NO, "loop"))                              # Bild-0-Einstellung, zoomt bis END auf Z0
SHOTS.sort(key=lambda s: s[0])
CUTS = []
for k, (t, cx, cy, z, drift) in enumerate(SHOTS):
    t1 = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else END
    x, y = campos(cx, cy, z)
    J.append(f'tl.set("#cam", {{ x: {x:.1f}, y: {y:.1f}, scale: {z:.3f} }}, {F(t)});')
    if drift == "loop":
        x2, y2 = campos(cx, cy, Z0)
        J.append(f'tl.to("#cam", {{ x: {x2:.1f}, y: {y2:.1f}, scale: {Z0:.3f}, duration: {END - t:.2f}, ease: "sine.inOut" }}, {F(t)});')
    elif t == 0:
        x2, y2 = campos(cx, cy, Z_NO)
        J.append(f'tl.to("#cam", {{ x: {x2:.1f}, y: {y2:.1f}, scale: {Z_NO:.3f}, duration: .6, ease: "power2.out" }}, 0);')
    elif drift != 1.0:
        x2, y2 = campos(cx, cy, z * drift)
        J.append(f'tl.to("#cam", {{ x: {x2:.1f}, y: {y2:.1f}, scale: {z * drift:.3f}, duration: {t1 - t:.2f}, ease: "none" }}, {F(t)});')
    if t > 0: CUTS.append(t)
J.insert(0, 'tl.set("#cam", { svgOrigin: "0 0" }, 0);')

# ---------- Ereignisse auf der Karte ----------
def show(id_, t0, t1, popd=.3):
    J.append(f'tl.set("#{id_}", {{ opacity: 1 }}, {F(t0)}); tl.fromTo("#{id_}-in", {{ scale: 0, transformOrigin: "0px 0px" }}, {{ scale: 1, duration: {popd}, ease: "back.out(2.5)" }}, {F(t0)});')
    J.append(f'tl.set("#{id_}", {{ opacity: 0 }}, {F(t1)});')
def blink(sel, c0, c1, t0, t1, per=.25):
    n = max(1, int((t1 - t0) / per) // 2 * 2 - 1)
    J.append(f'tl.fromTo("{sel}", {{ fill: "{c0}" }}, {{ fill: "{c1}", duration: {per}, yoyo: true, repeat: {n}, ease: "steps(1)", immediateRender: false }}, {F(t0)});')
    J.append(f'tl.set("{sel}", {{ fill: "{c0}" }}, {F(t1)});')
noblink = lambda t0, t1: blink("#c-no", BAIT_COL, HI_COL, t0, t1, .28)
noblink(t_nor3, en("s3")); noblink(st("s6") + .1, en("s7")); noblink(st("s11") + .1, t_abo11 - .05)
show("f-osl", st("s4") + .05, en("s4"), .25); show("f-lon", t_lon4 - .05, en("s4"), .25)
show("n6-no", st("s6") + .05, en("s6"), .25)
# s8: Besitzer-Fahnen
for k, (cid, _) in enumerate(RUND):
    t1 = TR[RUND[k + 1][0]] if k + 1 < len(RUND) else en("s8")
    show(f"p-{cid}", TR[cid] + .03, t1, .22)
# s9: Frankreich, Mexiko, Italien, Japan, Türkei blinken, Russland blinkt
blink("#c-fr", BAIT_COL, HI_COL, st("s9"), t_mx9 - .05)
blink("#c-mx", BAIT_COL, HI_COL, t_mx9 - .05, t_it9 - .05)
blink("#c-it", BAIT_COL, HI_COL, t_it9 - .05, t_jp9 - .05)
blink("#c-jp", BAIT_COL, HI_COL, t_jp9 - .05, t_tr9 - .2)
blink("#c-tr", BAIT_COL, HI_COL, t_tr9 - .2, t_ru9 - .05)
blink("#c-ru", GLOBI_COL, HI_COL, t_ru9, en("s9"), .2)
# s10: Weltansicht – alle Fahnen, Norwegen?, freie Länder blitzen
for cid in owned: show(f"pw-{cid}", st("s10") + .05, en("s10"), .25)
for id_ in ("pw-globi", "pw-no"): show(id_, st("s10") + .05, en("s10"), .25)
for c_ in BAIT: blink(f"#c-{c_}", BAIT_COL, HI_COL, st("s10"), en("s10"))
random.seed(9)
free = [c for c in K if c not in owned and c not in ("ru",) + BAIT and K[c]["bbox"][2] - K[c]["bbox"][0] > 10]
used = set(); t = t_noch10 + .05
while t < en("s10") - .2:
    cid = random.choice(free); used.add(cid)
    J.append(f'tl.fromTo("#c-{cid}", {{ fill: "{FREE_COL}" }}, {{ fill: "#ffffff", duration: .1, yoyo: true, repeat: 1, immediateRender: false }}, {F(t)});')
    t += .07
for cid in used: J.append(f'tl.set("#c-{cid}", {{ fill: "{FREE_COL}" }}, {F(en("s10"))});')

# ---------- HTML-Ebenen ----------
def ui(id_, t0, t1, inner, style): return f'<div id="{id_}" class="ui clip" data-start="{F(t0)}" data-duration="{F(max(.05, t1 - t0))}" style="{style}">{inner}</div>\n'
def chip(id_, txt, bg="#fff", fg="#111", size=44, extra=""):
    return f'<div id="{id_}" style="display:inline-block;max-width:1000px;background:{bg};color:{fg};font:900 {size}px/1.12 Inter,sans-serif;padding:12px 26px;border-radius:18px;border:5px solid #111;box-shadow:0 8px 0 #111;{extra}">{txt}</div>'
def pop(id_, t, s0=0, d=.3): J.append(f'tl.fromTo("#{id_}", {{ scale: {s0} }}, {{ scale: 1, duration: {d}, ease: "back.out(2.5)", immediateRender: false }}, {F(t)});')
html = ""
HEAD_TOP = 96
BAR_TOP = 222
SRC_TOP = 300
CAP_TOP = 1065
LOW1, LOW2 = 1240, 1370
html += ui("head", 0, END, chip("head-in", "🎄 ADVENTSKALENDER DER LÄNDER", "#ffd166", "#111", 46, "white-space:nowrap"), f"left:20px;right:20px;top:{HEAD_TOP}px;text-align:center")
html += ui("src", st("s4"), en("s5"), f'<div style="display:inline-block;background:rgba(0,0,0,.72);border-radius:10px;padding:4px 14px;font:700 26px Inter,sans-serif;color:#fff">{D["quellenzeile"]}</div>', f"left:30px;top:{SRC_TOP - 4}px")
CNT = f'<div style="display:inline-block;background:rgba(0,0,0,.72);border-radius:14px;padding:6px 18px;font:900 42px/1.15 Inter,sans-serif;color:#fff"><span style="color:#06d6a0">{NOWN}</span>/{TOTAL}</div>'
html += ui("cnt", 0, END, CNT, f"right:30px;top:{BAR_TOP}px")
# Fortschrittsbalken oben links „Land wird vergeben … ?“
html += ui("lb", 0, END,
           '<div style="position:relative;width:640px;height:62px;background:#fff;border:5px solid #111;border-radius:31px;box-shadow:0 6px 0 #111;overflow:hidden">'
           '<div id="lbf" style="position:absolute;left:0;top:0;bottom:0;width:4%;background:#06d6a0"></div>'
           '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 32px Inter,sans-serif;color:#111">'
           'LAND WIRD VERGEBEN …&nbsp;<span style="color:#e63946">?</span></div></div>',
           f"left:30px;top:{BAR_TOP}px")
J.append(f'tl.fromTo("#lbf", {{ width: "3%" }}, {{ width: "8%", duration: .3, yoyo: true, repeat: {int(st("s7") / .3) // 2 * 2 - 1}, ease: "sine.inOut" }}, 0);')
J.append(f'tl.to("#lbf", {{ width: "99%", duration: {t_hang - st("s7"):.2f}, ease: "power2.inOut" }}, {F(st("s7") + .1)});')
J.append(f'tl.set("#lbf", {{ width: "4%" }}, {F(LOOP_T)});')
J.append(f'tl.fromTo("#lbf", {{ width: "3%" }}, {{ width: "8%", duration: .3, yoyo: true, repeat: {max(1, int((END - LOOP_T) / .3) // 2 * 2 - 1)}, ease: "sine.inOut", immediateRender: false }}, {F(LOOP_T + .02)});')

# Adventstürchen „1“ (Bild 0 / s1, s3 bis zum Aufschwingen, Loop schließt es wieder)
DOOR_L, DOOR_T, DOOR_W, DOOR_H = 310, 500, 460, 540
def door(id_):
    return (f'<div style="position:relative;width:{DOOR_W}px;height:{DOOR_H}px">'
            f'<div style="position:absolute;inset:0;border-radius:22px;background:rgba(11,26,51,.35);border:6px dashed #ffd166"></div>'
            f'<div id="{id_}-in" style="position:absolute;inset:0;transform-origin:0% 50%;background:linear-gradient(160deg,#e63946,#9d0208);'
            f'border:14px solid #ffd166;border-radius:22px;box-shadow:0 12px 0 #111,inset 0 0 0 6px #111;display:flex;flex-direction:column;align-items:center;justify-content:center">'
            f'<div style="font:900 54px/1 Inter,sans-serif;color:#ffd166;letter-spacing:4px;-webkit-text-stroke:8px #111;paint-order:stroke fill">TÜRCHEN</div>'
            f'<div style="font:900 330px/.95 Inter,sans-serif;color:#fff;-webkit-text-stroke:16px #111;paint-order:stroke fill">1</div>'
            f'<div style="font:400 64px/1 \'Noto Color Emoji\'">🎄⭐🎁</div>'
            f'<div style="position:absolute;right:26px;top:50%;width:34px;height:34px;margin-top:-17px;border-radius:50%;background:#ffd166;border:5px solid #111"></div>'
            f'</div></div>')
DST = f"left:{DOOR_L}px;top:{DOOR_T}px"
html += ui("d0", 0, st("s2"), door("d0"), DST)
J.append(f'tl.fromTo("#d0-in", {{ rotation: -2.5 }}, {{ rotation: 2.5, duration: .3, yoyo: true, repeat: {max(1, int((st("s2") - .7) / .3) // 2 * 2 - 1)}, ease: "sine.inOut", transformOrigin: "50% 50%", immediateRender: false }}, .7);')
html += ui("d3", st("s3"), t_nor3 + .75, door("d3"), DST)
J.append(f'tl.fromTo("#d3-in", {{ x: 0 }}, {{ x: 9, duration: .07, yoyo: true, repeat: 5, ease: "none", immediateRender: false }}, {F(t_oef3)});')   # Rütteln
J.append(f'tl.fromTo("#d3-in", {{ rotationY: 0 }}, {{ rotationY: -105, transformPerspective: 1400, transformOrigin: "0% 50%", duration: .5, ease: "power2.in", immediateRender: false }}, {F(t_nor3 - .2)});')
html += ui("dL", LOOP_T, END, door("dL"), DST)
J.append(f'tl.fromTo("#dL-in", {{ rotationY: -105, transformPerspective: 1400, transformOrigin: "0% 50%" }}, {{ rotationY: 0, duration: .6, ease: "power2.out", immediateRender: false }}, {F(LOOP_T)});')
J.append(f'tl.set("#dL-in", {{ rotationY: -105, transformPerspective: 1400, transformOrigin: "0% 50%" }}, 0);')
html += ui("q1", .25, st("s2"), chip("q1-in", "WELCHES LAND STECKT DAHINTER?", "#fff", "#111", 46, "white-space:nowrap"), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
pop("q1-in", .25, .5, .18)
html += ui("qL", LOOP_T + .3, END, chip("qL-in", "WELCHES LAND STECKT DAHINTER?", "#fff", "#111", 46, "white-space:nowrap"), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")

# großes „?“ auf Norwegen (s11)
QM = lambda id_, px=200: (f'<div id="{id_}" style="display:inline-block;font:900 {px}px/1 Inter,sans-serif;color:#ffd166;-webkit-text-stroke:{px // 13}px #111;paint-order:stroke fill;'
                          'filter:drop-shadow(0 12px 0 rgba(0,0,0,.45))">?</div>')
def qm(id_, t0, t1, z, center, px):
    X, Y = screen(*NOPT, *center, z)
    global html
    html += ui(id_, t0, t1, QM(id_ + "-in", px), f"left:{X - px * .6:.0f}px;top:{Y - px * .75:.0f}px;width:{px * 1.2:.0f}px;text-align:center")
    J.append(f'tl.fromTo("#{id_}-in", {{ rotation: -8 }}, {{ rotation: 8, duration: .35, yoyo: true, repeat: {max(1, int((t1 - t0) / .35) - 1)}, ease: "sine.inOut" }}, {F(t0)});')
    J.append(f'tl.fromTo("#{id_}-in", {{ scale: 0 }}, {{ scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }}, {F(t0 + .03)});')
qm("q11", st("s11"), t_abo11 - .05, Z_NO * .9, NOC, 220)
FREIST = lambda id_, px=110: f'<div id="{id_}" style="display:inline-block;transform:rotate(-9deg);background:#fff;color:#e63946;font:900 {px}px/1 Inter,sans-serif;padding:8px 30px;border:10px solid #e63946;border-radius:22px;box-shadow:0 10px 0 #111">FREI!</div>'

# Pflichtsatz (Abo-Aufruf): Anfang bis Ende s2, Schluss ab „Abonnier“ in s11
ABO = (chip("{id}-a", "🔔 ABONNIER", "#e63946", "#fff", 60) + '<div style="height:12px"></div>' +
       chip("{id}-b", "💬 + KOMMENTIER DEIN WUNSCHLAND", "#fff", "#111", 40) + '<div style="height:12px"></div>' +
       chip("{id}-c", "NUR ABONNENTEN BEKOMMEN EIN LAND!", "#ffd166", "#111", 40))
html += ui("ab1", 0, en("s2"), ABO.replace("{id}", "ab1"), f"left:0;right:0;top:{LOW1}px;text-align:center")
html += ui("ab11", t_abo11 - .05, END, ABO.replace("{id}", "ab11"), f"left:0;right:0;top:{LOW1}px;text-align:center")
J.append(f'tl.to("#ab1-a", {{ scale: 1.08, duration: .35, yoyo: true, repeat: {int(t_abo2 / .35) // 2 * 2 - 1}, ease: "sine.inOut" }}, .4);')
J.append(f'tl.fromTo("#ab1-a", {{ scale: 1 }}, {{ scale: .82, duration: .09, yoyo: true, repeat: 1, ease: "power2.in", immediateRender: false }}, {F(t_abo2 + .12)});')
J.append(f'tl.to("#ab11-a", {{ scale: 1.08, duration: .35, yoyo: true, repeat: {int((END - t_abo11) / .35) - 1}, ease: "sine.inOut" }}, {F(t_abo11 + .3)});')
pop("ab1-b", t_kom2 - .05, 1.4, .25); pop("ab1-c", t_nur2 - .05, 1.4, .25)
pop("ab11-a", t_abo11 - .05, 1.5, .2); pop("ab11-c", t_nur11 - .05, 1.3, .2)
html += ui("hand", t_abo2 - .35, t_kom2 - .05, '<div id="hand-in" style="font:400 110px/1 \'Noto Color Emoji\';display:inline-block">👍</div>', f"left:700px;top:{LOW1 - 20}px")
J.append(f'tl.fromTo("#hand-in", {{ x: 260, y: 200 }}, {{ x: 0, y: 0, duration: .35, ease: "power2.out" }}, {F(t_abo2 - .35)});')
J.append(f'tl.to("#hand-in", {{ x: -30, duration: .09, yoyo: true, repeat: 1 }}, {F(t_abo2 + .12)});')
html += ui("bub2", t_kom2 - .05, en("s2"), chip("bub2-in", "💬 „MEIN WUNSCHLAND!“", "#fff", "#111", 60), f"left:0;right:0;top:{FY - 380}px;text-align:center")
J.append(f'tl.fromTo("#bub2-in", {{ x: 420, y: 520, scale: .4, rotation: 12 }}, {{ x: 0, y: 0, scale: 1, rotation: -4, duration: .4, ease: "back.out(1.6)" }}, {F(t_kom2 - .05)});')

# s3: Türchen geht auf → NORWEGEN + FREI!
html += ui("op3", st("s3") + .03, t_nor3 - .05, chip("op3-in", "TÜRCHEN 1 … 🥁", "#fff", "#111", 56), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
pop("op3-in", st("s3") + .03, .5, .18)
html += ui("no3n", t_nor3 - .05, en("s3"), chip("no3n-in", "NORWEGEN 🇳🇴", "#fff", "#e63946", 72), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
pop("no3n-in", t_nor3 - .05, .4, .22)
html += ui("fr3", t_nor3 + .05, en("s3"), FREIST("fr3-in", 130), f"left:0;right:0;top:{LOW1 + 10}px;text-align:center")
J.append(f'tl.fromTo("#fr3-in", {{ scale: 1.8 }}, {{ scale: 1, duration: .25, ease: "back.out(2)", immediateRender: false }}, {F(t_nor3 + .05)});')
# s4: Weihnachtsbaum fliegt Oslo → London
OSL_S = screen(*OSLO, *NL_C, Z_NL); LON_S = screen(*LONDON, *NL_C, Z_NL)
html += ui("ol4", st("s4") + .03, en("s4"), chip("ol4-in", "🇳🇴 NORWEGEN ➜ LONDON 🇬🇧", "#fff", "#111", 52, "white-space:nowrap"), f"left:0;right:0;top:{SRC_TOP + 50}px;text-align:center")
pop("ol4-in", st("s4") + .03, .5, .18)
TREE = lambda id_, px: f'<div id="{id_}" style="display:inline-block;font:400 {px}px/1 \'Noto Color Emoji\';filter:drop-shadow(0 8px 0 rgba(0,0,0,.5))">🎄</div>'
t_tree = max(st("s4") + .2, t_lon4 - .3)
html += ui("tr4", t_tree, en("s4"), TREE("tr4-in", 150), f"left:{OSL_S[0] - 75:.0f}px;top:{OSL_S[1] - 160:.0f}px;width:150px")
J.append(f'tl.fromTo("#tr4-in", {{ x: 0, y: 0, scale: .3 }}, {{ x: {LON_S[0] - OSL_S[0] - 95:.0f}, y: {LON_S[1] - OSL_S[1] - 10:.0f}, scale: 1, duration: {max(.6, t_wei4 - t_tree):.2f}, ease: "power1.inOut", immediateRender: false }}, {F(t_tree)});')
J.append(f'tl.fromTo("#tr4-in", {{ rotation: -10 }}, {{ rotation: 10, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }}, {F(t_tree)});')
html += ui("wb4", t_wei4 - .1, en("s4"), chip("wb4-in", "🎄 JEDES JAHR EIN<br>WEIHNACHTSBAUM FÜR LONDON", "#ffd166", "#111", 48), f"left:0;right:0;top:{LOW1 + 20}px;text-align:center")
pop("wb4-in", t_wei4 - .1, 1.5, .25)
# s5: großer Baum in London + SEIT 1947
html += ui("tr5", st("s5"), en("s5"), TREE("tr5-in", 300), f"left:{FX - 150}px;top:{FY - 330}px;width:300px")
J.append(f'tl.fromTo("#tr5-in", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(2)", immediateRender: false }}, {F(st("s5"))});')
J.append(f'tl.to("#tr5-in", {{ scale: 1.06, duration: .4, yoyo: true, repeat: {max(1, int((en("s5") - st("s5") - .4) / .4) // 2 * 2 - 1)}, ease: "sine.inOut" }}, {F(st("s5") + .4)});')
html += ui("y5", st("s5") + .05, en("s5"),
           f'<div id="y5-in" style="display:inline-block;background:#fff;border:6px solid #111;border-radius:22px;box-shadow:0 8px 0 #111;padding:6px 34px">'
           f'<div style="font:900 80px/1.05 Inter,sans-serif;color:#0b8f5a">SEIT <span id="y5-v">2026</span></div></div>',
           f"left:0;right:0;top:{SRC_TOP + 50}px;text-align:center")
pop("y5-in", st("s5") + .05, .4, .2)
J.append(f'(() => {{ const o = {{ v: 2026 }}; tl.fromTo(o, {{ v: 2026 }}, {{ v: 1947, duration: .9, ease: "power2.out", onUpdate: () => {{ document.getElementById("y5-v").textContent = Math.round(o.v); }} }}, {F(st("s5") + .1)}); }})();')
html += ui("dk5", t_dan5 - .1, en("s5"), chip("dk5-in", "🤝 ALS DANK FÜR DIE HILFE<br>IM 2. WELTKRIEG", "#fff", "#111", 48), f"left:0;right:0;top:{LOW1 + 20}px;text-align:center")
pop("dk5-in", t_dan5 - .1, 1.5, .25)
# s6: wer holt sich Norwegen?
html += ui("m6", st("s6") + .15, en("s6"), chip("m6-in", "💬 „NORWEGEN!“", "#fff", "#e63946", 64), f"left:0;right:0;top:{LOW1 + 30}px;text-align:center")
pop("m6-in", st("s6") + .15)
# s7: großer Ladebalken über Norwegen, bleibt bei 99 % hängen → Trommelwirbel
html += ui("big7", st("s7") + .05, en("s7"),
           '<div id="big7-in" style="position:relative;margin:0 auto;width:980px;height:130px;background:#fff;border:8px solid #111;border-radius:65px;box-shadow:0 10px 0 #111;overflow:hidden">'
           '<div id="b7f" style="position:absolute;left:0;top:0;bottom:0;width:0%;background:#06d6a0"></div>'
           '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 48px Inter,sans-serif;color:#111;white-space:nowrap">'
           '<span style="background:#fff;border:4px solid #111;border-radius:40px;padding:4px 22px">NORWEGEN GEHT AN …&nbsp;<span id="b7v" style="color:#e63946">0 %</span></span></div></div>', f"left:0;right:0;top:{FY - 400}px")
pop("big7-in", st("s7") + .05, .3, .25)
J.append(f'tl.fromTo("#b7f", {{ width: "0%" }}, {{ width: "99%", duration: {t_hang - st("s7") - .1:.2f}, ease: "power2.inOut" }}, {F(st("s7") + .15)});')
J.append(f'(() => {{ const o = {{ v: 0 }}; tl.fromTo(o, {{ v: 0 }}, {{ v: 99, duration: {t_hang - st("s7") - .1:.2f}, ease: "power2.inOut", onUpdate: () => {{ document.getElementById("b7v").textContent = Math.round(o.v) + " %"; }} }}, {F(st("s7") + .15)}); }})();')
J.append(f'tl.fromTo("#b7v", {{ opacity: 1 }}, {{ opacity: .25, duration: .25, yoyo: true, repeat: {max(1, int((en("s7") - t_hang) / .25) // 2 * 2 - 1)}, ease: "steps(1)", immediateRender: false }}, {F(t_hang + .1)});')
html += ui("hg7", t_hang + .1, en("s7"), chip("hg7-in", "… DICH? 🥁", "#e63946", "#fff", 64), f"left:0;right:0;top:{LOW1 + 30}px;text-align:center")
pop("hg7-in", t_hang + .1)
# s8: Name + Land oben
for k, (cid, _) in enumerate(RUND):
    o = owned[cid]; t1 = TR[RUND[k + 1][0]] if k + 1 < len(RUND) else en("s8")
    html += ui(f"nm{cid}", TR[cid] + .03, t1, chip(f"nm{cid}-in", f'{o["land_de"]} · {o["name"]}', o["farbe"], "#111", 56), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
    pop(f"nm{cid}-in", TR[cid] + .03, .5, .18)
html += ui("own8", st("s8") + .05, en("s8"), chip("own8-in", f"{NOWN} ECHTE BESITZER", "#fff", "#111", 48), f"left:0;right:0;top:{LOW1 + 30}px;text-align:center")
# s9: FREI!-Stempel an Frankreich / Mexiko / Italien / Japan / Türkei, Globi winkt
for id_, t0, t1, nm in (("fr9e", st("s9") + .05, t_mx9 - .05, "FRANKREICH"), ("fr9a", t_mx9, t_it9 - .05, "MEXIKO"), ("fr9b", t_it9, t_jp9 - .05, "ITALIEN"),
                        ("fr9c", t_jp9, t_tr9 - .2, "JAPAN"), ("fr9d", t_tr9 - .15, t_ru9 - .05, "TÜRKEI")):
    html += ui(id_, t0, t1, FREIST(id_ + "-in"), f"left:80px;top:{LOW1 + 20}px")
    J.append(f'tl.fromTo("#{id_}-in", {{ scale: 1.6 }}, {{ scale: 1, duration: .25, ease: "back.out(2)" }}, {F(t0)});')
    html += ui(id_ + "n", t0, t1, chip(id_ + "n-in", nm, "#fff", "#e63946", 60), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
html += ui("ru9", t_ru9 - .05, en("s9"), chip("ru9-in", "RUSSLAND: GLOBI", GLOBI_COL, "#111", 56), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
html += ui("ho9", t_glo9 - .05, en("s9"), chip("ho9-in", "HOLT ES ZURÜCK! 💬 „RUSSLAND!“", "#fff", "#111", 44), f"left:0;right:0;top:{LOW1 + 30}px;text-align:center")
pop("ho9-in", t_glo9 - .05)
# s10: Zähler groß 5/195 → NOCH 190 LÄNDER FREI
html += ui("big10", st("s10") + .05, en("s10"),
           f'<div id="big10-in" style="display:inline-block;background:rgba(11,26,51,.92);border:6px solid #fff;border-radius:28px;padding:10px 40px">'
           f'<div style="font:900 120px/1 Inter,sans-serif;color:#fff"><span style="color:#06d6a0">{NOWN}</span>/{TOTAL}</div>'
           f'<div id="big10-f" style="font:900 60px/1.1 Inter,sans-serif;color:#ffd166;margin-top:6px;opacity:0">NOCH {FREI} LÄNDER FREI!</div></div>', f"left:0;right:0;top:{LOW1}px;text-align:center")
J.append(f'tl.fromTo("#big10-in", {{ scale: 0, y: -400 }}, {{ scale: 1, y: 0, duration: .35, ease: "back.out(1.8)" }}, {F(st("s10") + .05)});')
J.append(f'tl.fromTo("#big10-f", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: .25, ease: "back.out(2)", immediateRender: false }}, {F(t_noch10 - .05)});')
# s11: „WER BEKOMMT NORWEGEN?“
html += ui("wb11", st("s11") + .05, t_abo11 - .05, chip("wb11-in", "WER BEKOMMT NORWEGEN?", "#fff", "#e63946", 60), f"left:0;right:0;top:{SRC_TOP + 30}px;text-align:center")
pop("wb11-in", st("s11") + .05)

open("compositions/welt.html", "w", encoding="utf-8").write(f'''<template>
  <style>#root {{ position: absolute; inset: 0; overflow: hidden; background: #0b1a33; }} .ui {{ position: absolute; font-family: Inter, sans-serif; }}</style>
  <div id="root" data-composition-id="welt" data-width="1080" data-height="1920">
    <svg class="clip" data-start="0" data-duration="{F(END)}" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;width:1080px;height:1920px" data-layout-ignore>{MAP}</svg>
    {html}
  </div>
  <script>(function () {{ const tl = gsap.timeline({{ paused: true }});
{chr(10).join("    " + j for j in J)}
    window.__timelines["welt"] = tl; }})();</script>
</template>
''')

# ---------- Globi (stumm, Maskottchen) ----------
GK = lambda k, X, Y: (X - 190 * k, Y - 490 * k)
def gset(t, k, X, Y, op=1):
    x, y = GK(k, X, Y); GJ.append(f'tl.set("#g-wrap", {{ x: {x:.0f}, y: {y:.0f}, scale: {k}, opacity: {op} }}, {F(t)});')
def gpop(t): GJ.append(f'tl.fromTo("#g-wrap", {{ y: "+=220" }}, {{ y: "-=220", duration: .3, ease: "back.out(2)", immediateRender: false }}, {F(t)});')
def ghide(t): GJ.append(f'tl.set("#g-wrap", {{ opacity: 0 }}, {F(t)});')
GJ.append('tl.set("#g-wrap", { transformOrigin: "0 0", opacity: 0 }, 0);')
GEST = []
gset(st("s2"), .55, 170, CAP_TOP - 10); gpop(st("s2")); GEST.append((st("s2") + .1, en("s2") - st("s2") - .2, "point")); ghide(en("s2"))
gset(st("s7") + .1, .55, 920, CAP_TOP - 20); gpop(st("s7") + .1); GEST.append((st("s7") + .1, en("s7") - st("s7") - .2, "scratch")); ghide(en("s7"))
X9, Y9 = screen(RUF[0] - 75, RUF[1] + 30, *ctr(RU_BOX), zoom_for(RU_BOX, 3))
gset(t_ru9 - .05, .62, X9, min(Y9, 1000)); gpop(t_ru9 - .05); GEST.append((t_ru9, en("s9") - t_ru9 - .1, "wave")); ghide(en("s9"))
gh = globi.build({}, END, GEST, left=0, top=0)
gh = gh.replace('window.__timelines["globi"] = tl;', "\n      ".join(GJ) + '\n      window.__timelines["globi"] = tl;')
open("compositions/globi.html", "w", encoding="utf-8").write(gh)

# ---------- Untertitel: hart wechselnd, Schlüsselwörter ≥ 0,3 s ----------
HOT = {o["name"] for o in OWN} | {norm(o["land_de"]).upper() for o in OWN} | {"FRANKREICH", "MEXIKO", "TÜRKEI", "ITALIEN", "JAPAN", "RUSSLAND", "ABONNIER", "ABONNENTEN", "GLOBI", "FREI",
       "5", "195", "190", "1947", "1", "DICH", "WUNSCHLAND", "DEUTSCHLAND", "LAND", "LÄNDER", "USA", "KANADA", "NORWEGEN", "LONDON", "WEIHNACHTSBAUM", "TÜRCHEN", "ADVENTSKALENDER", "WELTKRIEG"}
caps = []
for sc in V["scenes"]:
    sid = sc["id"]; words = T[sid]["words"]; k = 0
    for disp, sp in sc["groups"]:
        dw = [d for d in disp.split() if any(ch.isalnum() for ch in d)]; swn = sp.split()
        idx = [*range(len(dw))] if len(dw) == len(swn) else [int(j * len(swn) / len(dw)) for j in range(len(dw))]
        for j, d in enumerate(dw): caps.append([round(T[sid]["start"] + words[min(len(words) - 1, k + idx[j])]["s"], 2), d, sid])
        k += len(swn)
key = lambda d: re.sub(r"[!?.,:–… ]", "", d.upper()).replace("ß", "SS") in HOT
for j in range(1, len(caps)):
    mind = .3 if key(caps[j - 1][1]) else .14
    caps[j][0] = round(max(caps[j][0], caps[j - 1][0] + mind), 2)
items = []
for j, (t0, d, sid) in enumerate(caps):
    nxt = caps[j + 1][0] if j + 1 < len(caps) else END
    te = min(nxt, t0 + 1.3, en(sid) + .2) if j + 1 < len(caps) else min(END, t0 + 1.6)
    up = d.upper(); col = "#ffd166" if key(d) else "#fff"
    fs = min(96, int(1250 / max(1, len(up))))
    items.append(f'<div id="w{j}" class="wd clip" data-start="{F(t0)}" data-duration="{F(max(.12, te - t0))}"><span style="color:{col};font-size:{fs}px">{up}</span></div>')
open("compositions/caps.html", "w", encoding="utf-8").write(f'''<template>
  <style>#root {{ position: absolute; inset: 0; }} .wd {{ position: absolute; left: 0; right: 0; top: {CAP_TOP}px; text-align: center; }}
    .wd span {{ display: inline-block; font: 900 96px/1 Inter, sans-serif; white-space: nowrap; -webkit-text-stroke: 14px #000; paint-order: stroke fill; }}</style>
  <div id="root" data-composition-id="caps" data-width="1080" data-height="1920">{"".join(items)}</div>
  <script>(function () {{ const tl = gsap.timeline({{ paused: true }}); window.__timelines["caps"] = tl; }})();</script>
</template>
''')

# ---------- Ton (fester Hintergrund-Sound über story_musik.py → assets/bgm.mp3) ----------
subprocess.run([sys.executable, "tools/story_musik.py", F(END), "1", "2", "3"], check=True)
FXL = [("pop", 0.03, .55, .15), ("chime", .3, .3, 1.2)]
for t in CUTS:
    if t != LOOP_T: FXL.append(("swoosh", t - .05, .3, .5))
FXL += [("pop", .25, .4, .15)]
FXL += [("pop", t_abo2 + .12, .55, .15), ("whoosh", t_kom2 - .05, .2, .6), ("pop", t_kom2 - .1, .35, .15)]
FXL += [("tick", t_oef3, .5, .3), ("tick", t_oef3 + .2, .5, .3), ("riser", t_oef3 + .3, .22, max(.3, min(1.5, t_nor3 - t_oef3 - .4))),
        ("whoosh", t_nor3 - .2, .3, .6), ("klong", t_nor3, .35, 1.0), ("chime", t_nor3 + .05, .3, 1.2)]
FXL += [("whoosh", t_tree, .25, .6), ("pop", t_lon4 - .05, .4, .15), ("chime", t_wei4 - .1, .3, 1.2)]
FXL += [("blips", st("s5") + .1, .25, .9), ("pop", st("s5") + .05, .45, .15), ("pop", t_dan5 - .1, .45, .15)]
FXL += [("pop", st("s6") + .05, .45, .15), ("pop", st("s6") + .15, .4, .15)]
FXL += [("riser", st("s7") + .1, .25, min(1.5, t_hang - st("s7"))), ("klong", t_hang, .35, 1.0), ("wirbel", t_hang + .15, .45, min(2.04, en("s7") - t_hang - .15))]
for cid, _ in RUND: FXL.append(("pop", TR[cid] + .03, .45, .15))
FXL += [("pop", st("s9") + .05, .5, .15), ("pop", t_mx9, .5, .15), ("pop", t_it9, .5, .15), ("pop", t_jp9, .5, .15), ("pop", t_tr9 - .15, .5, .15), ("boing", t_ru9 - .05, .45, .55)]
FXL += [("hit", st("s10") + .05, .45, 1.6), ("blips", t_noch10 + .05, .3, 1.33)]
FXL += [("pop", st("s11") + .05, .45, .15), ("pop", t_abo11 - .05, .45, .15), ("whoosh", LOOP_T, .25, .6)]
Hh = lambda id_, ti: f'      <div id="{id_}" data-composition-id="{id_}" data-composition-src="compositions/{id_}.html" data-start="0" data-duration="{F(END)}" data-track-index="{ti}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:{ti}"></div>'
lines = [Hh("welt", 2), Hh("caps", 3), Hh("globi", 6), f'      <audio id="musik" class="clip" data-start="0" data-duration="{F(END)}" data-track-index="5" data-volume="0.15" src="assets/musik.wav"></audio>']
for k in T:
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"assets/vo/{k}.mp3"]))
    lines.append(f'      <audio id="vo-{k}" class="clip" data-start="{T[k]["start"] + T[k]["lead"]:.2f}" data-duration="{d:.2f}" data-track-index="4" data-volume="1" src="assets/vo/{k}.mp3"></audio>')
for j, (n, at, vol, dur) in enumerate(FXL):
    lines.append(f'      <audio id="fx-{j}" class="clip" data-start="{F(max(0, at))}" data-duration="{F(min(dur, END - max(0, at)))}" data-volume="{vol}" data-track-index="{20 + j}" src="assets/sfx2/{n}.mp3"></audio>')
open("index.html", "w", encoding="utf-8").write(f'''<!doctype html>
<html lang="de" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" /><script src="assets/gsap.min.js"></script>
<style>* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0b1a33; }} #root {{ width: 100%; height: 100%; }}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{F(END)}" data-width="1080" data-height="1920">
{chr(10).join(lines)}
</div><script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{ paused: true }});</script></body></html>
''')
print("Ende", END, "Schnitte", len(CUTS), [F(t) for t in CUTS])
gaps = [b - a for a, b in zip([0] + CUTS, CUTS + [END])]
print("längste Einstellung", F(max(gaps)), "s")
print("Z_NO", round(Z_NO, 2), "Z_NL", round(Z_NL, 2), "Oslo", OSL_S, "London", LON_S, "NOPT Bild0", screen(*NOPT, *NOC, Z_NO))
