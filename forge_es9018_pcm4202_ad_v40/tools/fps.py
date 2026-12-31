#!/usr/bin/env python3
"""Footprint-Bibliothek forge_ad_da.pretty. Lokale Koordinaten = Bauteilansicht (x rechts, y unten)."""
import os, sys
LIB = 'forge_ad_da'
M3D = '${KICAD10_3DMODEL_DIR}/'
FPS = {}
def rect(num, x, y, w, h, layers='smd', drill=0.0, shape='roundrect', rr=0.12):
    return dict(num=str(num), x=x, y=y, w=w, h=h, kind=layers, drill=drill, shape=shape, rr=rr)
def F(name, pads, body, model=None, off=(0, 0, 0), rot=(0, 0, 0), desc='', pin1=None, attr='smd', cy=0.05, tie=None, extra='', silk=True, bodypad=True):
    FPS[name] = dict(pads=pads, body=body, model=model, off=off, rot=rot, desc=desc, pin1=pin1, attr=attr, cy=cy, tie=tie, extra=extra, silk=silk)
def two(p, w, h): return [rect(1, -p / 2, 0, w, h), rect(2, p / 2, 0, w, h)]

F('0603', two(1.7, 1.0, 1.0), (1.6, 0.8), 'Capacitor_SMD.3dshapes/C_0603_1608Metric.step', desc='Kondensator 0603, Raster wie Original')
F('R0603', two(1.7, 1.0, 1.0), (1.6, 0.8), 'Resistor_SMD.3dshapes/R_0603_1608Metric.step', desc='Widerstand 0603, Raster wie Original')
F('0805', two(1.9, 1.3, 1.5), (2.0, 1.25), 'Capacitor_SMD.3dshapes/C_0805_2012Metric.step', desc='Kondensator 0805, Raster wie Original')
F('L0805', two(1.9, 1.3, 1.5), (2.0, 1.25), 'Inductor_SMD.3dshapes/L_0805_2012Metric.step', desc='Ferrit 0805, Raster wie Original')
F('1206', two(2.8, 1.7, 1.75), (3.2, 1.6), 'Capacitor_SMD.3dshapes/C_1206_3216Metric.step', desc='Kondensator 1206, Raster wie Original')
F('TANT-C', two(4.96, 1.85, 2.25), (6.0, 3.2), 'Capacitor_Tantalum_SMD.3dshapes/CP_EIA-6032-28_Kemet-C.step', desc='Tantal Case C (6032-28), Pad 1 = Plus', pin1='bar', cy=0.04)
F('LED-HOLE', [rect(1, -0.95, 0, 0.6, 0.8), rect(2, 0.95, 0, 0.6, 0.8), dict(num='', x=0.0, y=0, w=0.8, h=0.8, kind='npth', drill=0.8, shape='circle', rr=0)],
  (1.6, 0.8), 'LED_SMD.3dshapes/LED_0603_1608Metric.step', rot=(180, 0, 0), off=(0, 0, 0.6), desc='LED 0603, Lichtaustritt zur Platine durch die 0,8-mm-Bohrung (kopfüber bestücken), Pad 1 = Kathode', pin1='bar')
F('SSOP-28', [rect(i + 1, -3.46, -4.225 + 0.65 * i, 1.35, 0.36) for i in range(14)] + [rect(28 - i, 3.46, -4.225 + 0.65 * i, 1.35, 0.36) for i in range(14)],
  (5.3, 10.2), 'Package_SO.3dshapes/SSOP-28_5.3x10.2mm_P0.65mm.step', desc='SSOP-28 5.3x10.2 mm, Raster 0,65 mm (PCM4202)', pin1='dot')
q = []
for i in range(16):
    a = -3.75 + 0.5 * i
    q += [rect(1 + i, -5.62, a, 1.5, 0.27), rect(17 + i, a, 5.62, 0.27, 1.5), rect(33 + i, 5.62, -a, 1.5, 0.27), rect(49 + i, -a, -5.62, 0.27, 1.5)]
F('LQFP-64', q, (10, 10), 'Package_QFP.3dshapes/LQFP-64_10x10mm_P0.5mm.step', desc='LQFP-64 10x10 mm, Raster 0,5 mm (ES9018S)', pin1='dot')
q = [rect(17, 0, 0, 1.6, 1.6, shape='rect')]
for i in range(4):
    a = -0.75 + 0.5 * i
    q += [rect(1 + i, -1.52, a, 0.75, 0.27), rect(5 + i, a, 1.52, 0.27, 0.75), rect(9 + i, 1.52, -a, 0.75, 0.27), rect(13 + i, -a, -1.52, 0.27, 0.75)]
F('HVQFN-16', q, (3, 3), 'Package_DFN_QFN.3dshapes/QFN-16-1EP_3x3mm_P0.5mm_EP1.7x1.7mm.step', desc='HVQFN-16 3x3 mm, SOT758-1 (PCA9554ABS3)', pin1='dot')
F('SOIC-8', [rect(i + 1, -2.63, -1.905 + 1.27 * i, 2.2, 0.6) for i in range(4)] + [rect(8 - i, 2.63, -1.905 + 1.27 * i, 2.2, 0.6) for i in range(4)],
  (3.9, 4.9), 'Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.step', desc='SOIC-8 3.9x4.9 mm', pin1='dot')
F('SOT-23-5', [rect(i + 1, -1.3, -0.95 + 0.95 * i, 1.3, 0.55) for i in range(3)] + [rect(4, 1.3, 0.95, 1.3, 0.55), rect(5, 1.3, -0.95, 1.3, 0.55)],
  (1.6, 2.9), 'Package_TO_SOT_SMD.3dshapes/SOT-23-5.step', desc='SOT-23-5', pin1='dot')
F('SOT-89', [rect(1, -1.4, -1.5, 1.1, 0.65), rect(2, -1.4, 0, 1.1, 0.65), rect(3, -1.4, 1.5, 1.1, 0.65),
             rect(2, 1.22, 0, 2.7, 2.1), rect(2, -0.45, 0, 1.2, 0.65, shape='rect')],
  (2.5, 4.5), 'Package_TO_SOT_SMD.3dshapes/SOT-89-3.step', desc='SOT-89-3, Pad 2 = Fahne', pin1='dot')
F('U.FL', [rect(1, 1.525, 0, 1.05, 1.0, shape='rect'), rect(2, 0, -1.475, 2.2, 1.05, shape='rect'), rect(2, 0, 1.475, 2.2, 1.05, shape='rect')],
  (2.6, 2.6), 'Connector_Coaxial.3dshapes/U.FL_Hirose_U.FL-R-SMT-1_Vertical.step', desc='U.FL Hirose U.FL-R-SMT-1')
def poly(layer, pts): return '\t(fp_poly (pts %s) (stroke (width 0) (type solid)) (fill yes) (layer "%s"))\n' % (' '.join('(xy %g %g)' % p for p in pts), layer)
SJ = lambda: [rect(1, 0, -1.2, 1.1, 0.8, 'jp'), rect(2, 0, 0, 1.1, 1.1, 'jp'), rect(3, 0, 1.2, 1.1, 0.8, 'jp')]
F('SJ3', SJ(), (1.1, 3.2), desc='Lötbrücke 3-polig, offen (1=GND, 3=3V3)', attr='jp')
F('SJ3-B', SJ(), (1.1, 3.2), desc='Lötbrücke 3-polig, 1-2 in Kupfer gebrückt (auftrennbar)', attr='jp', tie='1,2', extra=poly('F.Cu', [(-0.1, -0.9), (0.1, -0.9), (0.1, -0.4), (-0.1, -0.4)]))
F('SJ3L-B', [rect(1, -0.85, -0.2, 0.7, 1.0, 'jp'), rect(2, 0.55, -0.1, 1.6, 1.2, 'jp'), rect(3, 0.8, 1.15, 1.1, 0.7, 'jp')], (2.8, 2.6),
  desc='Lötbrücke 3-polig über Eck, 1-2 in Kupfer gebrückt (auftrennbar)', attr='jp', tie='1,2', extra=poly('F.Cu', [(-0.6, -0.3), (-0.1, -0.3), (-0.1, -0.1), (-0.6, -0.1)]))
F('SJ2', [rect(1, -0.65, 0, 1.05, 1.0, 'jp'), rect(2, 0.65, 0, 1.05, 1.0, 'jp')], (2.4, 1.0), desc='Lötbrücke 2-polig, offen', attr='jp')
F('IN-SLOT', [rect(1, -0.02, 0, 1.6, 0.95, shape='rect'), rect(2, -0.02, 0, 1.6, 0.95, shape='rect')], None)
for nm in ('IN-SLOT', 'IN-SLOT-R'):
    w = 1.58 if nm == 'IN-SLOT' else 1.2
    F(nm, [rect(1, 0, -1.0, w, 0.95, shape='rect'), rect(2, 0, 1.0, w, 0.95, shape='rect')], None, desc='Lötkontakte Eingangskarte am Schlitz: 1 = O-, 2 = O+', attr='jp', silk=False)
F('OUT-SLOT', [rect(i + 1, 0, 1.27 * i, 1.7, 0.72, shape='rect') for i in range(6)], None, desc='Lötkontakte I/V-Karte am Schlitz: I.2+, I.2-VREF, I.2-, I.1+, I.1-VREF, I.1-', attr='jp', silk=False)
def hdr(p, d, w, n=4): return [rect(i + 1, 0, p * i, w, w, 'tht', d, 'rect' if i == 0 else 'circle', 0) for i in range(n)]
F('HDR-2.54', hdr(2.54, 1.0, 1.6), None, '${KIPRJMOD}/forge_ad_da.3dshapes/Drahtbruecke-X102.wrl', desc='Lötfeld 1x04 2,54 mm, ab Werk Drahtbrücke 1-2 auf der Oberseite', attr='tht', extra='hdr2.54')
F('HDR-2.00', hdr(2.0, 0.8, 1.4), None, 'Connector_PinSocket_2.00mm.3dshapes/PinSocket_1x04_P2.00mm_Vertical.step', desc='Buchsenleiste 1x04 2,0 mm', attr='tht', extra='hdr2.0')
# Randkontakt: Koordinaten = Platinenkoordinaten (Ursprung = Bezugspunkt der Platine)
E = []
def area(n, x0, y0, x1, y1):
    for s in ('F', 'B'): E.append(rect(n, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, 'smd' + s, shape='rect'))
def hole(n, x, y, d, w, sh='circle'): E.append(rect(n, x, y, w, w, 'tht', d, sh, 0))
for i in range(20):
    y = 7.12 + 2.0 * i
    E.append(rect(i + 1, 0.127, y, 1.4, 1.4, 'tht', 0.7, 'roundrect', 0.2)); E.append(rect(i + 1, 1.06, y - 0.68, 0.76, 0.76, 'tht', 0.25, 'circle', 0))
    E.append(rect(i + 1, 0.7, y - 0.42, 0.7, 0.7, 'smdF', shape='circle')); E.append(rect(i + 1, 0.7, y - 0.42, 0.7, 0.7, 'smdB', shape='circle'))
for n, (hx, hy), hs, areas in (
        (21, (0.127, 0.087), [(2.752, 0.087), (4.276, 0.087)], [(0.127, 0.087, 5.0, 1.64)]),
        (25, (0.127, 56.221), [(2.752, 56.221), (4.276, 56.221)], [(0.127, 54.85, 5.0, 56.221)]),
        (26, (53.044, 56.221), [(53.044, 52.072), (53.044, 53.596), (50.419, 56.221)], [(49.65, 54.85, 53.044, 56.221), (51.65, 51.35, 53.044, 54.95)])):
    hole(n, hx, hy, 2.0, 2.5)
    for x, y in hs: hole(n, x, y, 0.8, 1.3)
    for a in areas: area(n, *a)
for n, hs, a in ((22, [(0.127, 2.796), (0.127, 4.32)], (0.127, 2.05, 1.95, 5.05)), (23, [(0.127, 48.008), (0.127, 49.532)], (0.127, 47.25, 0.87, 50.25)),
                 (24, [(0.127, 51.564), (0.127, 53.088)], (0.127, 50.8, 0.87, 53.8))):
    for x, y in hs: hole(n, x, y, 0.8, 1.3)
    area(n, *a)
hole(27, 53.044, 4.32, 0.6, 1.1)
F('EDGE', E, None, desc='Randkontakt: 20 Halblochkontakte 2,0 mm, Versorgungs- und Masseflächen an den Ecken', attr='tht', silk=False)

def bbox(ps): return min(p['x'] - p['w'] / 2 for p in ps), min(p['y'] - p['h'] / 2 for p in ps), max(p['x'] + p['w'] / 2 for p in ps), max(p['y'] + p['h'] / 2 for p in ps)
def line(l, a, b, w=0.12): return '\t(fp_line (start %g %g) (end %g %g) (stroke (width %g) (type solid)) (layer "%s"))\n' % (*a, *b, w, l)
def box(l, x0, y0, x1, y1, w): return ''.join(line(l, *s, w) for s in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))))

def text(name, f):
    o = '(footprint "%s"\n\t(version 20250926)\n\t(generator "forge_fps")\n\t(layer "F.Cu")\n\t(descr "%s")\n' % (name, f['desc'])
    x0, y0, x1, y1 = bbox([p for p in f['pads']])
    if name == 'EDGE': ref = '\t(property "Reference" "REF**" (at 3.5 26 90) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))\n\t(property "Value" "%s" (at 5 26 90) (layer "F.Fab") (hide yes) (effects (font (size 0.8 0.8) (thickness 0.12))))\n' % name
    else:
        s = 0.5 if f['body'] and max(f['body']) < 3 else 0.8
        ref = '\t(property "Reference" "REF**" (at 0 %g 0) (layer "F.Fab") (effects (font (size %g %g) (thickness %g))))\n\t(property "Value" "%s" (at 0 %g 0) (layer "F.Fab") (hide yes) (effects (font (size 0.5 0.5) (thickness 0.08))))\n' % (0, s, s, s * 0.15, name, y1 + 1)
    o += ref
    a = {'smd': '(attr smd)', 'tht': '(attr through_hole)', 'jp': '(attr smd exclude_from_pos_files exclude_from_bom)'}[f['attr']]
    if name == 'EDGE': a = '(attr through_hole exclude_from_pos_files exclude_from_bom)'
    o += '\t%s\n' % a
    if f['tie']: o += '\t(net_tie_pad_groups "%s")\n' % f['tie']
    if f['extra'].startswith('hdr'):
        h = float(f['extra'][3:]); r = h / 2 - .02; o += ''.join(line('F.SilkS', (k * (r - .1), -.6), (k * (r - .1), 3 * h + .6)) for k in (-1, 1))
        o += box('F.CrtYd', -r, -r, r, 3 * h + r, 0.05) + box('F.Fab', -r, -r, r, 3 * h + r, 0.1)
    elif f['extra']: o += f['extra']
    if f['body']:
        bw, bh = f['body'][0] / 2, f['body'][1] / 2; c = f['cy']
        if name == 'LQFP-64':                           # Kreuzform: die Ecken bleiben frei
            pts = [(-4, -6.4), (4, -6.4), (4, -5.1), (5.1, -5.1), (5.1, -4), (6.4, -4), (6.4, 4), (5.1, 4), (5.1, 5.1), (4, 5.1), (4, 6.4), (-4, 6.4), (-4, 5.1), (-5.1, 5.1), (-5.1, 4), (-6.4, 4), (-6.4, -4), (-5.1, -4), (-5.1, -5.1), (-4, -5.1)]
            o += ''.join(line('F.CrtYd', a, b, 0.05) for a, b in zip(pts, pts[1:] + pts[:1]))
        else: o += box('F.CrtYd', min(x0, -bw) - c, min(y0, -bh) - c, max(x1, bw) + c, max(y1, bh) + c, 0.05)
        if f['attr'] != 'jp': o += box('F.Fab', -bw, -bh, bw, bh, 0.1)
        if f['pin1'] == 'dot':
            p = f['pads'][0] if name != 'HVQFN-16' else f['pads'][1]
            yy = p['y'] - p['h'] / 2 - 0.3; xx = p['x']
            if name in ('LQFP-64',): xx = p['x'] + 0.3
            o += '\t(fp_circle (center %g %g) (end %g %g) (stroke (width 0.1) (type solid)) (fill yes) (layer "F.SilkS"))\n' % (xx, yy, xx + 0.1, yy)
            o += '\t(fp_circle (center %g %g) (end %g %g) (stroke (width 0.1) (type solid)) (fill no) (layer "F.Fab"))\n' % (-bw + .5, -bh + .5, -bw + .3, -bh + .5)
        if name in ('SSOP-28', 'SOIC-8', 'SOT-23-5', 'SOT-89'):
            for s in (-1, 1): o += line('F.SilkS', (-bw, s * (bh + 0.1)), (bw, s * (bh + 0.1)))
        if name == 'LQFP-64':
            k = bw + 0.1
            for sx in (-1, 1):
                for sy in (-1, 1): o += line('F.SilkS', (sx * k, sy * k), (sx * (k - .9), sy * k)) + line('F.SilkS', (sx * k, sy * k), (sx * k, sy * (k - .9)))
        if name == 'TANT-C':
            for s in (-1, 1): o += line('F.SilkS', (-3.0, s * 1.55), (3.0, s * 1.55))
            o += line('F.SilkS', (-0.75, -0.45), (-0.75, 0.45), 0.15) + line('F.SilkS', (-1.2, 0), (-0.3, 0), 0.15)
        if name == 'LED-HOLE': o += line('F.SilkS', (-1.45, -0.4), (-1.45, 0.4))
    for p in f['pads']:
        k = p['kind']; size = '(size %g %g)' % (p['w'], p['h']); at = '(at %g %g)' % (p['x'], p['y'])
        rr = ' (roundrect_rratio %g)' % p['rr'] if p['shape'] == 'roundrect' else ''
        if k == 'npth': o += '\t(pad "" np_thru_hole circle %s %s (drill %g) (layers "*.Cu" "*.Mask"))\n' % (at, size, p['drill'])
        elif k == 'tht': o += '\t(pad "%s" thru_hole %s %s %s (drill %g) (layers "*.Cu" "*.Mask")%s%s)\n' % (p['num'], p['shape'], at, size, p['drill'], rr,
              ' (property pad_prop_castellated)' if name == 'EDGE' and p['drill'] > 0.5 else '')
        elif k in ('smdF', 'smdB'): s = k[3]; o += '\t(pad "%s" smd %s %s %s (layers "%s.Cu" "%s.Mask")%s)\n' % (p['num'], p['shape'], at, size, s, s, rr)
        else: o += '\t(pad "%s" smd %s %s %s (layers "F.Cu" "F.Mask"%s)%s)\n' % (p['num'], p['shape'], at, size, '' if k == 'jp' or 'SLOT' in name else ' "F.Paste"', rr)
    if f['model']:
        o += '\t(model "%s%s" (offset (xyz %g %g %g)) (scale (xyz 1 1 1)) (rotate (xyz %g %g %g)))\n' % ('' if f['model'][0] == '$' else M3D, f['model'], *f['off'], *f['rot'])
    return o + ')\n'

if __name__ == '__main__':
    d = os.path.join(sys.argv[1], LIB + '.pretty'); os.makedirs(d, exist_ok=True)
    for x in os.listdir(d): os.remove(os.path.join(d, x))
    for n, f in FPS.items(): open(os.path.join(d, n + '.kicad_mod'), 'w').write(text(n, f))
    sys.path.insert(0, os.path.join(sys.argv[1], '../forge_board_v40/tools')); import modelle
    modelle.write(os.path.join(sys.argv[1], LIB + '.3dshapes'), {'Drahtbruecke-X102': modelle.draht((0, 0, 2.54))})
    print(len(FPS), 'Footprints')
