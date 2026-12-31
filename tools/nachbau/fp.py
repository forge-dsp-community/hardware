"""Footprints der Nachbauten. Lokale Koordinaten = Bauteilansicht (x rechts, y unten), Raster wie auf den Originalplatinen."""
import math, os, re
M3D = '${KICAD10_3DMODEL_DIR}/'
FPS = {}
def pad(num, x, y, w, h, kind='smd', drill=0.0, shape='roundrect', rr=0.12): return dict(num=str(num), x=round(x, 4), y=round(y, 4), w=w, h=h, kind=kind, drill=drill, shape=shape, rr=rr)
def F(name, pads, body, model=None, desc='', pin1=None, attr='smd', cy=0.05, off=(0, 0, 0), rot=(0, 0, 0), silk='', tie=None, extra='', center=(0, 0), crtyd=None):
    """silk: '' | 'sides' (Striche über/unter dem Gehäuse) | 'box' | 'corners';  attr: smd | tht | jp, thtjp (kein Bauteil)"""
    FPS[name] = dict(pads=pads, body=body, model=model, desc=desc, pin1=pin1, attr=attr, cy=cy, off=off, rot=rot, silk=silk, tie=tie, extra=extra, center=center, crtyd=crtyd); return name
def two(p, w, h): return [pad(1, -p / 2, 0, w, h), pad(2, p / 2, 0, w, h)]
def dual(n, pitch, row, w, h, **k):
    m = n // 2; y = lambda i: (i - (m - 1) / 2) * pitch
    return [pad(i + 1, -row, y(i), w, h, **k) for i in range(m)] + [pad(n - i, row, y(i), w, h, **k) for i in range(m)]
def quad(n, pitch, row, l, b, **k):
    m = n // 4; q = []; a = lambda i: (i - (m - 1) / 2) * pitch
    for i in range(m): q += [pad(1 + i, -row, a(i), l, b, **k), pad(1 + m + i, a(i), row, b, l, **k), pad(1 + 2 * m + i, row, -a(i), l, b, **k), pad(1 + 3 * m + i, -a(i), -row, b, l, **k)]
    return sorted(q, key=lambda p: int(p['num']))
def hdr(nx, ny, p, drill, d, order='col', sq=True):
    """Stiftleiste, Pin 1 in der Ecke oben links; order 'col': erst nach unten, 'row': erst nach rechts (2-reihig: 1 2 / 3 4)"""
    q = []; k = 1
    for a in range(nx if order == 'col' else ny):
        for b in range(ny if order == 'col' else nx):
            i, j = (a, b) if order == 'col' else (b, a)
            q.append(pad(k, (i - (nx - 1) / 2) * p, (j - (ny - 1) / 2) * p, d, d, 'tht', drill, 'rect' if k == 1 and sq else 'circle')); k += 1
    return q
C, R, L = 'Capacitor_SMD.3dshapes/C_%s.step', 'Resistor_SMD.3dshapes/R_%s.step', 'Inductor_SMD.3dshapes/L_%s.step'
for z, m, p, w, h, b in (('0603', '0603_1608Metric', 1.7, 1.0, 1.0, (1.6, .8)), ('0805', '0805_2012Metric', 1.9, 1.3, 1.5, (2.0, 1.25)), ('1206', '1206_3216Metric', 2.8, 1.7, 1.75, (3.2, 1.6))):
    for pre, mod, t in (('C', C, 'Kondensator'), ('R', R, 'Widerstand'), ('L', L, 'Ferrit')): F(pre + z, two(p, w, h), b, mod % m, '%s %s, Raster wie Original' % (t, z))
F('SOIC-8', dual(8, 1.27, 2.63, 2.2, .6), (3.9, 4.9), 'Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.step', 'SOIC-8 3.9x4.9 mm', 'dot', silk='sides')
F('SOIC-14', dual(14, 1.27, 2.63, 2.2, .6), (3.9, 8.7), 'Package_SO.3dshapes/SOIC-14_3.9x8.7mm_P1.27mm.step', 'SOIC-14 3.9x8.7 mm', 'dot', silk='sides')
F('SOT-23-5', [pad(i + 1, -1.3, .95 * i - .95, 1.3, .55) for i in range(3)] + [pad(4, 1.3, .95, 1.3, .55), pad(5, 1.3, -.95, 1.3, .55)], (1.6, 2.9), 'Package_TO_SOT_SMD.3dshapes/SOT-23-5.step', 'SOT-23-5', 'dot', silk='sides')
F('U.FL', [pad(1, 1.525, 0, 1.05, 1.0, shape='rect'), pad(2, 0, -1.475, 2.2, 1.05, shape='rect'), pad(2, 0, 1.475, 2.2, 1.05, shape='rect')], (2.6, 2.6),
  'Connector_Coaxial.3dshapes/U.FL_Hirose_U.FL-R-SMT-1_Vertical.step', 'U.FL Hirose U.FL-R-SMT-1')

def line(l, a, b, w=.12): return '\t(fp_line (start %g %g) (end %g %g) (stroke (width %g) (type solid)) (layer "%s"))\n' % (*a, *b, w, l)
def box(l, x0, y0, x1, y1, w=.12): return ''.join(line(l, *s, w) for s in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))))
def circ(l, x, y, r, w=.12, fill='no'): return '\t(fp_circle (center %g %g) (end %g %g) (stroke (width %g) (type solid)) (fill %s) (layer "%s"))\n' % (x, y, x + r, y, w, fill, l)
def frei(m, ps):
    """Linie im Bestückungsdruck um die eigenen Pads herum unterbrechen"""
    ax, ay, bx, by, w = map(float, m.groups()); n = max(1, int(math.hypot(bx - ax, by - ay) / .02)); q = []
    hit = lambda x, y: any(abs(x - p['x']) < p['w'] / 2 + w / 2 + .06 and abs(y - p['y']) < p['h'] / 2 + w / 2 + .06 for p in ps)
    k = [i for i in range(n + 1) if not hit(ax + (bx - ax) * i / n, ay + (by - ay) * i / n)]
    if len(k) == n + 1: return m.group(0)
    for i in k: q[-1].append(i) if q and q[-1][-1] == i - 1 else q.append([i])
    c = lambda i: (round(ax + (bx - ax) * i / n, 3), round(ay + (by - ay) * i / n, 3))
    return ''.join(line('F.SilkS', c(j[0]), c(j[-1]), w) for j in q if len(j) * .02 > .25)
def text(name, f):
    ps = f['pads']; x0, y0, x1, y1 = min(p['x'] - p['w'] / 2 for p in ps), min(p['y'] - p['h'] / 2 for p in ps), max(p['x'] + p['w'] / 2 for p in ps), max(p['y'] + p['h'] / 2 for p in ps)
    s = .5 if f['body'] and max(f['body']) < 3 else .8
    o = '(footprint "%s"\n\t(version 20250926)\n\t(generator "forge_fps")\n\t(layer "F.Cu")\n\t(descr "%s")\n' % (name, f['desc'])
    o += '\t(property "Reference" "REF**" (at %g %g 0) (layer "F.Fab") (effects (font (size %g %g) (thickness %g))))\n\t(property "Value" "%s" (at 0 %g 0) (layer "F.Fab") (hide yes) (effects (font (size 0.5 0.5) (thickness 0.08))))\n' % (*f['center'], s, s, s * .15, name, y1 + 1)
    o += '\t%s\n' % {'smd': '(attr smd)', 'tht': '(attr through_hole)', 'thtjp': '(attr through_hole exclude_from_pos_files exclude_from_bom)', 'jp': '(attr smd exclude_from_pos_files exclude_from_bom)'}[f['attr']]
    if f['tie']: o += '\t(net_tie_pad_groups "%s")\n' % f['tie']
    if f['body']:
        cx, cy = f['center']; bx0, by0, bx1, by1 = cx - f['body'][0] / 2, cy - f['body'][1] / 2, cx + f['body'][0] / 2, cy + f['body'][1] / 2; c = f['cy']
        if f['crtyd'] == (): pass
        elif f['crtyd']: q = f['crtyd']; o += ''.join(line('F.CrtYd', a, b, .05) for a, b in zip(q, q[1:] + q[:1]))
        else: o += box('F.CrtYd', min(x0, bx0) - c, min(y0, by0) - c, max(x1, bx1) + c, max(y1, by1) + c, .05)
        o += box('F.Fab', bx0, by0, bx1, by1, .1)
        if f['silk'] == 'sides': o += line('F.SilkS', (bx0, by0 - .1), (bx1, by0 - .1)) + line('F.SilkS', (bx0, by1 + .1), (bx1, by1 + .1))
        if f['silk'] == 'box': o += box('F.SilkS', bx0, by0, bx1, by1)
        if f['silk'] == 'corners':
            for sx, X in ((1, bx0 - .1), (-1, bx1 + .1)):
                for sy, Y in ((1, by0 - .1), (-1, by1 + .1)): e = min(.7, f['body'][0] / 8); o += line('F.SilkS', (X, Y), (X + sx * e, Y)) + line('F.SilkS', (X, Y), (X, Y + sy * e))
        if f['pin1'] == 'dot':
            p = next(p for p in ps if p['num'] == '1'); xx, yy = (p['x'], p['y'] - p['h'] / 2 - .3) if p['w'] >= p['h'] else (p['x'] - p['w'] / 2 - .3, p['y'])
            o += circ('F.SilkS', xx, yy, .1, .1, 'yes') + circ('F.Fab', bx0 + .5, by0 + .5, .2, .1)
    if f['pin1'] == 'plus':                             # Pad 1 = Plus
        X, Y = ps[0]['x'], y0 - .42; o += line('F.SilkS', (X - .22, Y), (X + .22, Y), .12) + line('F.SilkS', (X, Y - .22), (X, Y + .22), .12)
    if f['pin1'] == 'bar': o += line('F.SilkS', (x0 - .2, y0), (x0 - .2, y1), .15)
    o += f['extra']; o = re.sub(r'\t\(fp_line \(start (\S+) (\S+?)\) \(end (\S+) (\S+?)\) \(stroke \(width (\S+?)\) \(type solid\)\) \(layer "F.SilkS"\)\)\n', lambda m: frei(m, ps), o)
    for p in ps:
        k = p['kind']; size = '(size %g %g)' % (p['w'], p['h']); at = '(at %g %g%s)' % (p['x'], p['y'], ' %g' % p['a'] if p.get('a') else ''); rr = ' (roundrect_rratio %g)' % p['rr'] if p['shape'] == 'roundrect' else ''
        dr = '(drill oval %g %g)' % tuple(p['drill']) if isinstance(p['drill'], (tuple, list)) else '(drill %g)' % p['drill']
        if k == 'npth': o += '\t(pad "" np_thru_hole %s %s %s %s (layers "*.Cu" "*.Mask"))\n' % (p['shape'], at, size, dr)
        elif k == 'tht': o += '\t(pad "%s" thru_hole %s %s %s %s (layers "*.Cu" "*.Mask")%s%s)\n' % (p['num'], p['shape'], at, size, dr, rr, ' (property pad_prop_castellated)' if p.get('cast') else '')
        elif k in ('smdF', 'smdB'): o += '\t(pad "%s" smd %s %s %s (layers "%s.Cu" "%s.Mask")%s)\n' % (p['num'], p['shape'], at, size, k[3], k[3], rr)
        else: o += '\t(pad "%s" smd %s %s %s (layers "F.Cu" "F.Mask"%s)%s)\n' % (p['num'], p['shape'], at, size, '' if f['attr'] == 'jp' else ' "F.Paste"', rr)
    if f['model']: o += '\t(model "%s%s" (offset (xyz %g %g %g)) (scale (xyz 1 1 1)) (rotate (xyz %g %g %g)))\n' % ('' if f['model'][0] == '$' else M3D, f['model'], *f['off'], *f['rot'])
    return o + ')\n'
def write(d, used):
    os.makedirs(d, exist_ok=True)
    for x in os.listdir(d):
        if x.endswith('.kicad_mod'): os.remove(os.path.join(d, x))
    for n in sorted(used): open(os.path.join(d, n + '.kicad_mod'), 'w').write(text(n, FPS[n]))
