#!/usr/bin/env python3
"""Original-Kupfer (polys.json) -> saubere Leiterbahnen und Flächen für die Bauteile aus parts.py. Ergebnis: layout.json
   A* je Netz und Lage im Korridor des Originalkupfers, 45-Grad-Raster 0,05 mm, harte Abstände zu fremden Pads/Vias/Bahnen."""
import json, sys, heapq, math, collections
import multiprocessing as mp
import numpy as np, cv2, numba
from scipy import ndimage as nd
import parts, fps
REK = sys.argv[1]; OUT = sys.argv[2]; ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else ('F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu')   # nur diese Lagen neu, übrige aus OUT
S = 20; W, H = int(53.4 * S), int(56.6 * S)          # 0,05-mm-Raster
CL, TW = 0.135, 0.1524
LAY = ('F.Cu', 'In1.Cu', 'In2.Cu', 'B.Cu')
ALIAS = {'/MCLK.DA': 'MCLK.DA', '/Net-(C257-1)': 'MCLK.RC', '/Net-(R201-1)': 'REF_3V3', '/Net-(U201-1)': '5V0_1V2', '/Net-(U201-5)': 'ADJ_1V2',
         '/Net-(U204-3)': 'ADJ_REF', '/Net-(X102-1)': 'X102.34', 'Net-(C255-1)': 'LED.K', 'Net-(U203-2)': 'REF_R', 'Net-(U203-5)': 'V+_AVCC',
         'Net-(U203-8)': 'REF_L', 'Net-(U204-2)': '5V0_F', 'ES_AUTOMUTE': 'AUTOMUTE', 'ES_DATA2': 'DA.X.1', 'ES_DATA3': 'DA.X.2',
         'ES_DATA4': 'DA.X.3', 'ES_DATA5': 'DA.X.4'}
def al(n): n = ALIAS.get(n, ALIAS.get('/' + n, n)); return n[1:] if n.startswith('/') else n

# ---- Kupfermasken je (Lage, Netz)
PL = json.load(open(REK + '/polys.json')); MASK = {}
def ring(r): return np.round(np.array([[x * S, (56.39 - y) * S] for x, y in r]) * 16).astype(np.int32)
for L in LAY:
    for it in PL['copper'][L]:
        if not it['net']: continue
        n = al(it['net']); m = MASK.setdefault((L, n), np.zeros((H, W), np.uint8)); t = np.zeros((H, W), np.uint8)
        cv2.fillPoly(t, [ring(it['outer'])] + [ring(h) for h in it['holes']], 1, shift=4); m |= t

# ---- Pads und Vias
class T:                                                # Anschluss
    def __init__(s, net, x, y, w, h, layers, kind, round_=False, drill=0): s.net, s.x, s.y, s.w, s.h, s.layers, s.kind, s.round, s.drill = net, x, y, w, h, layers, kind, round_, drill; s.id = None
OBJ = []
def place(p):
    """Footprint-Pads -> Platinenkoordinaten; Drehung/Spiegelung aus den Solllagen in parts.py"""
    f = fps.FPS[p['fp']]; tgt = p['pads']; best = None; mir = p['side'] == 'B'
    if p['fp'] == 'EDGE': return 0, (0, 0), [(q, q['x'], q['y'], 0) for q in f['pads']]
    # (Kontakte am Schlitz: Reihenfolge ohne Spiegelung -> alle vier Drehungen und beide Ansichten erlaubt)
    loc = {}
    for q in f['pads']: loc.setdefault(q['num'], q)
    for rot in (0, 90, 180, 270):
        c, s = round(math.cos(math.radians(rot))), round(math.sin(math.radians(rot)))
        def tr(x, y):                                   # KiCad: Drehung gegen den Uhrzeigersinn (y nach unten), Spiegeln an der x-Achse
            if mir: y = -y
            return (c * x + s * y, -s * x + c * y)
        d = [(tgt[n][1] - tr(loc[n]['x'], loc[n]['y'])[0], tgt[n][2] - tr(loc[n]['x'], loc[n]['y'])[1]) for n in tgt]
        ox, oy = np.mean([a for a, _ in d]), np.mean([b for _, b in d]); e = max(math.hypot(a - ox, b - oy) for a, b in d)
        if best is None or e < best[0] - 1e-6: best = (e, rot, (round(ox, 3), round(oy, 3)), [(q, *(np.array(tr(q['x'], q['y'])) + (round(ox, 3), round(oy, 3))), rot) for q in f['pads']])
    if best[0] > 0.2: print('!! Lage', p['ref'], p['fp'], 'Fehler %.2f' % best[0])
    return best[1], best[2], best[3]
POS = {}
for p in parts.PARTS:
    rot, org, pads = place(p); POS[p['ref']] = (org[0], org[1], rot)
    for q, x, y, r in pads:
        w, h = (q['w'], q['h']) if r % 180 == 0 else (q['h'], q['w'])
        net = p['pads'].get(q['num'], (None,))[0]
        if q['kind'] == 'npth': OBJ.append(T(None, x, y, w, h, LAY, 'npth', True, q['drill'])); continue
        lay = LAY if q['kind'] == 'tht' else ({'smdF': 'F.Cu', 'smdB': 'B.Cu'}.get(q['kind']) or ('B.Cu' if p['side'] == 'B' else 'F.Cu'),)
        OBJ.append(T(net or ('nc_%s_%s' % (p['ref'], q['num'])), x, y, w, h, lay, 'pad', q['shape'] == 'circle', q['drill'])); OBJ[-1].id = (p['ref'], q['num'])
M = json.load(open(REK + '/model.json')); VIAS = []
edge = [(o.x, o.y) for o in OBJ if o.drill and o.kind == 'pad'] + [(49.39, 51.42)]
EN = {(8.55, 50.15): 'EN_1V2', (49.5, 49.3): 'EN_REF'}
for v in M['vias']:
    x, y = v['x'], round(56.39 - v['y'], 3)
    if min(math.hypot(x - a, y - b) for a, b in edge) < 0.5: continue
    n = al(v['net'])
    for (a, b), e in EN.items():
        if math.hypot(x - a, y - b) < 0.3: n = e
    d = {0.76: 0.6, 0.93: 0.8}.get(v['dia'], v['dia'])
    if v['drill'] == 0.3: d = 0.65
    if v['drill'] == 0.4: d = 0.75
    if v['drill'] == 0.5: d = 0.85
    VIAS.append(dict(x=x, y=y, dia=d, drill=v['drill'], net=n)); OBJ.append(T(n, x, y, d, d, LAY, 'via', True, v['drill']))
print('Vias', len(VIAS), 'ohne Netz', [(v['x'], v['y']) for v in VIAS if not v['net']])
# Netze ES: EN-Pads vom Eingang trennen
def pt(x, y): return int(round(x * S)), int(round(y * S))
YY, XX = np.mgrid[0:H, 0:W] / S
def shape(o, g):
    """Bereich mit Abstand < g zum Objekt (Maske über Fenster)"""
    x0, x1 = max(0, int((o.x - o.w / 2 - g) * S) - 1), min(W, int((o.x + o.w / 2 + g) * S) + 2)
    y0, y1 = max(0, int((o.y - o.h / 2 - g) * S) - 1), min(H, int((o.y + o.h / 2 + g) * S) + 2)
    X, Y = XX[y0:y1, x0:x1], YY[y0:y1, x0:x1]
    if o.round: m = np.hypot(X - o.x, Y - o.y) < o.w / 2 + g
    else: m = np.hypot(np.maximum(abs(X - o.x) - o.w / 2, 0), np.maximum(abs(Y - o.y) - o.h / 2, 0)) < g
    return (slice(y0, y1), slice(x0, x1)), m

# ---- Flächen: breite Kupferteile (Öffnen mit 0,5 mm) -> Zonenumrisse
def disk(mm): r = int(round(mm * S)); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
ZNETS = {'GND', 'AGND', '3V3', '5V0', '3V3.NOHF', '1V2_DVCC', '1V2_AVCC', '3V3_AVCC_L', '3V3_AVCC_R', '5V0_F', 'I.1-VREF', 'I.2-VREF', 'REF_3V3', 'V+_AVCC'} | {'VREF%s.%d' % (a, n) for a in 'LR' for n in (1, 2, 3)}
OPEN = {}
for (L, n), m in MASK.items():
    if n not in ZNETS: continue
    m2 = m.copy()
    if L in ('F.Cu', 'B.Cu'):                          # Pads allein sind keine Fläche
        for o in OBJ:
            if o.kind == 'pad' and o.net == n and L in o.layers and not o.drill:
                pass
    k = disk(0.32); o = cv2.morphologyEx(m2, cv2.MORPH_OPEN, k)
    lab, c = nd.label(o); keep = np.zeros_like(o)
    for i, sl in enumerate(nd.find_objects(lab), 1):
        r = lab[sl] == i; pa = np.zeros((H, W), np.uint8)
        for q in OBJ:
            if q.net == n and L in q.layers and q.kind == 'pad': s2, mm = shape(q, 0.12); pa[s2] |= mm.astype(np.uint8)
        if (r & (pa[sl] == 0)).sum() / S / S > 0.9: keep[sl] |= r.astype(np.uint8)
    if keep.any(): OPEN[(L, n)] = keep
ZONES = []; ZM = {}
for (L, n), o in OPEN.items():
    other = np.zeros((H, W), np.uint8)
    for (L2, n2), o2 in OPEN.items():
        if L2 == L and n2 != n: other |= o2
    big = n in ('GND', 'AGND', '3V3', '5V0')
    z = cv2.morphologyEx(o, cv2.MORPH_CLOSE, disk(0.75 if big else 0.4)); z = cv2.dilate(z, disk(0.05)) & (1 - cv2.dilate(other, disk(0.08)))
    # fremde Pad-Gruppen nicht überdecken kann KiCad selbst; Umrisse vereinfachen
    cs, hi = cv2.findContours(z, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    zm = np.zeros((H, W), np.uint8)
    for i, c in enumerate(cs):
        if hi[0][i][3] >= 0 or cv2.contourArea(c) / S / S < 0.5: continue
        a = cv2.approxPolyDP(c, 1.6, True)[:, 0, :] / S
        if len(a) < 3: continue
        ZONES.append(dict(layer=L, net=n, pts=[[round(float(x), 3), round(float(y), 3)] for x, y in a], area=cv2.contourArea(c) / S / S))
        cv2.fillPoly(zm, [np.round(a * S).astype(np.int32)], 1)
    ZM[(L, n)] = zm
print('Zonen', len(ZONES))

# ---- Bahnen
TRACKS = []; blocked_cache = {}
def width_for(m, path):
    dt = cv2.distanceTransform(m, cv2.DIST_L2, 5) / S; v = [2 * dt[y, x] for x, y in path if m[y, x]]
    w = np.percentile(v, 40) if v else TW
    for c in (1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.254, 0.2):
        if w >= c + 0.05: return c
    return TW
@numba.njit(cache=True)
def _astar(cost, sx, sy, goal):
    """Dijkstra über (Feld, Richtung); cost inf = gesperrt"""
    H, W = cost.shape; N = H * W * 9
    dist = np.full(N, 1e18, np.float32); prev = np.full(N, -1, np.int32)
    DX = (1, 1, 0, -1, -1, -1, 0, 1); DY = (0, 1, 1, 1, 0, -1, -1, -1); B = (0.0, 7.0, 30.0)
    q = [(np.float32(0), np.int64(0))]; q.pop()
    for i in range(len(sx)):
        k = (sy[i] * W + sx[i]) * 9 + 8; dist[k] = 0; heapq.heappush(q, (np.float32(0), np.int64(k)))
    while len(q):
        d, k = heapq.heappop(q)
        if d > dist[k]: continue
        c = k // 9; di = k % 9; y = c // W; x = c % W
        if goal[y, x]:
            out = [k]
            while prev[k] >= 0: k = np.int64(prev[k]); out.append(k)
            return out
        for n in range(8):
            bend = 0.0
            if di < 8:
                t = abs(n - di); t = min(t, 8 - t)
                if t > 2: continue
                bend = B[t]
            X = x + DX[n]; Y = y + DY[n]
            if X < 0 or Y < 0 or X >= W or Y >= H: continue
            co = cost[Y, X]
            if not co < 1e9: continue
            v = np.float32(d + co * (1.4142 if n % 2 else 1.0) + bend); K = (Y * W + X) * 9 + n
            if v < dist[K]: dist[K] = v; prev[K] = k; heapq.heappush(q, (v, np.int64(K)))
    return [np.int64(-1)]
def astar(cost, starts, goal, hard):
    if not goal.any() or not starts: return None
    ys, xs = np.nonzero(cost < 1e9); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    st = np.array([s for s in starts if x0 <= s[0] < x1 and y0 <= s[1] < y1], np.int64)
    if not len(st): return None
    r = _astar(cost[y0:y1, x0:x1].astype(np.float32), st[:, 0] - x0, st[:, 1] - y0, goal[y0:y1, x0:x1].copy())
    if r[0] < 0: return None
    w = x1 - x0; out = []
    for k in r[::-1]:
        c = (int(k // 9 % w + x0), int(k // 9 // w + y0))
        if not out or out[-1] != c: out.append(c)
    return out
def simplify(path):
    out = [path[0]]
    for a, b, c in zip(path, path[1:], path[2:]):
        if (b[0] - a[0], b[1] - a[1]) != (c[0] - b[0], c[1] - b[1]): out.append(b)
    out.append(path[-1]); return out
def segdist(px_, py_, a, b):
    ax, ay, bx, by = *a, *b; L2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = np.clip(((px_ - ax) * (bx - ax) + (py_ - ay) * (by - ay)) / L2, 0, 1) if L2 else 0
    return np.hypot(px_ - ax - t * (bx - ax), py_ - ay - t * (by - ay))
FAIL = []
GAP = {('In2.Cu', 'VOUT4+'): 1.0}                       # im 300-dpi-Bild unterbrochene Bahn, im Eagle-Bild durchgehend
def comp_label(L, n):
    k = cv2.dilate(MASK[(L, n)], disk(GAP.get((L, n), 0.2))); lab, c = nd.label(k); return lab
jobs = []
for (L, n), m in MASK.items():
    lab = comp_label(L, n); nets = [n] + {'5V0_1V2': ['EN_1V2'], '5V0_F': ['EN_REF']}.get(n, [])
    for nn in nets:
        term = collections.defaultdict(list)
        for o in OBJ:
            if o.net == nn and L in o.layers:
                x, y = pt(min(max(o.x, .2), 52.9), min(max(o.y, .2), 56.1)); c = lab[y, x]
                if c: term[c].append(o)
        for c, os in term.items(): jobs.append((L, n, nn, c, os, lab == c))
def key(j): return (j[2] in ZNETS, j[0] != 'B.Cu', -len(j[4]) if False else sum(o.kind == 'pad' for o in j[4]), j[2])
ROUTED = {L: [] for L in LAY}
_ob = {}
def slots():                                            # Abstand zu den Frässchlitzen
    m = np.ones((H, W), np.uint8)
    for k in range(6): x = 10.41 + 7.62 * k; m[(abs(XX - x) < .96) & (YY < 3.66) | (np.hypot(XX - x, YY - 3.66) < .96)] = 0
    for k in range(4): x = 12.955 + 10.16 * k; m[(abs(XX - x) < .975) & (YY > 48.525) | (np.hypot(XX - x, YY - 48.525) < .975)] = 0
    return cv2.distanceTransform(m, cv2.DIST_L2, 5) / S
SLOT = slots()
def obstacles(L, net, w):
    g = CL + w / 2
    if (L, net, w) not in _ob:
        b = SLOT < 0.22 + w / 2
        for o in OBJ:
            if L in o.layers and o.net != net: s2, mm = shape(o, g + (0.06 if o.kind == 'npth' else 0)); b[s2] |= mm
        _ob[(L, net, w)] = b
    b = _ob[(L, net, w)].copy()
    for (n2, w2, a, c) in ROUTED[L]:
        if n2 == net: continue
        e = w2 / 2 + g; x0, x1 = max(0, int((min(a[0], c[0]) - e) * S)), int((max(a[0], c[0]) + e) * S) + 2
        y0, y1 = max(0, int((min(a[1], c[1]) - e) * S)), int((max(a[1], c[1]) + e) * S) + 2
        b[y0:y1, x0:x1] |= segdist(XX[y0:y1, x0:x1], YY[y0:y1, x0:x1], a, c) < e - 1e-6
    b[:, :int(0.33 * S)] |= True; b[:, int(52.85 * S):] |= True; b[:int(.29 * S)] |= True; b[int(56.0 * S):] |= True
    return b
def route(job, relax=False):
    L, n, nn, c, os, comp = job; m = MASK[(L, n)]
    zm = ZM.get((L, nn)); groups = []
    onz = []
    for o in os:
        x, y = pt(o.x, o.y)
        if zm is not None and 0 <= y < H and 0 <= x < W and zm[y, x]: onz.append(o)      # hängt an der Fläche
        else:                                           # mehrere Formen eines Pads berühren sich bereits
            g = next((g for g in groups if o.id and g[0].id == o.id), None)
            g.append(o) if g else groups.append([o])
    zl = None
    if zm is not None:
        lz, k = nd.label(zm); ids = [i for i in np.unique(lz[comp]) if i]
        zl = [(lz == i) for i in ids]
    if len(groups) + (len(zl) if zl else 0) < 2: return True
    corr = cv2.dilate(m & comp.astype(np.uint8), disk(GAP.get((L, n), 0.3 if relax else 0.2))) > 0
    if relax == 2: corr = cv2.dilate(m & comp.astype(np.uint8), disk(1.5)) > 0
    dt = cv2.distanceTransform(m, cv2.DIST_L2, 5) / S
    ok = True
    def gm(g):
        z = np.zeros((H, W), bool)
        for o in g:
            if isinstance(o, np.ndarray): z |= cv2.erode(o.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            else:
                X, Y = pt(o.x, o.y); X = min(max(X, 7), W - 1); z[min(Y, H - 1), X] = True
        return z
    if zl:
        for z in zl: groups.append([z])
    # Startgruppe: Kruskal-artig, immer nächste Gruppe an den wachsenden Baum
    tree = groups.pop(0); pts = None; treepts = []
    while groups:
        goal = np.zeros((H, W), bool); own = []
        for g in groups: z = gm(g); own.append(z); goal |= z
        w = TW; b = obstacles(L, nn, w)
        cost = np.where(m > 0, 1 + 6 * np.clip(0.1 - dt, 0, .1) / .1 * .5, 6.0); cost = np.where(corr & ~b, cost, np.inf)
        st = np.zeros((H, W), bool); st |= gm(tree)
        for a, c2 in treepts:
            N = max(abs(a[0] - c2[0]), abs(a[1] - c2[1])); 
            for i in range(N + 1): st[a[1] + (c2[1] - a[1]) * i // max(N, 1), a[0] + (c2[0] - a[0]) * i // max(N, 1)] = True
        cost[st | goal] = np.where(np.isinf(cost[st | goal]) & ~b[st | goal], 1.0, cost[st | goal])
        ys, xs = np.nonzero(st)
        p = astar(cost, list(zip(xs.tolist(), ys.tolist())), goal, b)
        if p is None:
            ok = False
            if not relax: return False
            FAIL.append((L, nn, [(o.x, o.y) if isinstance(o, T) else 'Zone' for o in tree][:3], [[(o.x, o.y) if isinstance(o, T) else 'Zone' for o in g] for g in groups])); tree = groups.pop(0); continue
        i = next(i for i, z in enumerate(own) if z[p[-1][1], p[-1][0]]); tree = tree + groups.pop(i)
        s = simplify(p)
        # Breite: so breit wie das Original, soweit der Abstand reicht
        w = width_for(m, p[len(p) // 5: max(len(p) * 4 // 5, 1)] or p)
        while w > TW:
            bb = obstacles(L, nn, w)
            if not any(bb[y, x] for x, y in p): break
            w = {1.0: .8, .8: .6, .6: .5, .5: .4, .4: .3, .3: .254, .254: .2, .2: TW}[w]
        for a, c2 in zip(s, s[1:]):
            A, C = (a[0] / S, a[1] / S), (c2[0] / S, c2[1] / S); ROUTED[L].append((nn, w, A, C)); treepts.append((a, c2))
    return ok
jobs.sort(key=key)
def layer(L):
    """Lagen sind unabhängig voneinander -> je Lage ein Prozess"""
    js = [j for j in jobs if j[0] == L]
    for it in range(4):                                 # was nicht passt, kommt im nächsten Durchgang zuerst dran
        ROUTED[L].clear(); again = [j for j in js if not route(j)]
        if not again: break
        js = again + [j for j in js if not any(j is a for a in again)]
    for j in again:
        n = len(ROUTED[L]); f = len(FAIL)
        if not route(j, 1): del ROUTED[L][n:]; del FAIL[f:]; route(j, 2)
    return L, ROUTED[L], FAIL, [(j[2]) for j in again], len(js)
_astar(np.ones((3, 3), np.float32), np.array([0]), np.array([0]), np.eye(3) > 5)      # einmal übersetzen, dann aufteilen
with mp.get_context('fork').Pool(4) as pool:
    for L, r, f, a, n in pool.imap_unordered(layer, [l for l in LAY if l in ONLY]):
        ROUTED[L] = r; print(L, 'Verbindungen', n, 'zweiter Anlauf', a, 'offen', len(f)); [print('   ', x) for x in f]
# Enden exakt auf Pad-/Via-Mitte
def snap(L, net, a):
    for o in OBJ:
        if o.net == net and L in o.layers and math.hypot(o.x - a[0], o.y - a[1]) < 0.04: return (round(o.x, 3), round(o.y, 3))
    return a
for L in LAY:
    for n, w, a, c in ROUTED[L]:
        a, c = snap(L, n, a), snap(L, n, c)
        if a != c: TRACKS.append(dict(layer=L, net=n, w=w, a=a, b=c))
TRACKS += [t for t in json.load(open(OUT))['tracks'] if t['layer'] not in ONLY] if len(ONLY) < 4 else []
print('Segmente', len(TRACKS), collections.Counter(t['w'] for t in TRACKS))
json.dump(dict(pos=POS, vias=VIAS, zones=ZONES, tracks=TRACKS), open(OUT, 'w'), indent=0)
