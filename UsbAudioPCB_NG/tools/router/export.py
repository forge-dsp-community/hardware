# Board -> text file for router.cpp:  python3 tools/router/export.py board.kicad_pcb out.txt
import sys, pcbnew as K
b = K.LoadBoard(sys.argv[1]); T = lambda v: K.ToMM(v) - 100
L = {K.F_Cu: 0, K.In2_Cu: 1, K.B_Cu: 2}
WIDTH = {'XMOS.SW': .3, 'V33U.SW': .3, 'VBUS.SYS': .3, 'XMOS.5V0': .3, 'AUD.VBUS': .3, 'COM.VBUS': .3, 'USB.SHIELD': .4, 'XMOS.PLL.VDD': .2, 'XMOS.1V8': .2, 'GND': .3, 'GNDU': .3, '+3V3': .3, '+3V3U': .3, 'XMOS.VDD': .3}
out = []; ids = {}
def nid(n):
    if not n: return -1
    if n not in ids: ids[n] = len(ids) + 1; out.append(f'N {ids[n]} {WIDTH.get(n, .15)} {n}')
    return ids[n]
def poly(ps): return [[(T(o.CPoint(i).x), T(o.CPoint(i).y)) for i in range(o.PointCount())] for o in (ps.Outline(k) for k in range(ps.OutlineCount()))]
def wr(tag, pts): out.append(tag + f' {len(pts)} ' + ' '.join(f'{x:.4f} {y:.4f}' for x, y in pts))
ol = K.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(ol, False); wr('E', poly(ol)[0])
pid = 0
for f in b.GetFootprints():
    for p in f.Pads():
        ls = [i for l, i in L.items() if p.IsOnLayer(l)]; dr = K.ToMM(p.GetDrillSize().x)
        n = p.GetNetname()
        if not ls or (f.GetReference() == 'X103' and T(p.GetPosition().y) < .6): continue      # small parts of the shell pad at the edge
        net = nid(n) if n else -1
        pid += 1; q = K.SHAPE_POLY_SET(); p.TransformShapeToPolygon(q, ls[0] == 0 and K.F_Cu or K.B_Cu, 0, 5000, K.ERROR_INSIDE)
        npth = p.GetAttribute() == K.PAD_ATTRIB_NPTH
        out.append(f'P {pid} {net} {sum(1 << i for i in ls)} {T(p.GetPosition().x):.4f} {T(p.GetPosition().y):.4f} {dr:.3f} {int(npth)} {int(n.startswith("unconnected"))}')
        wr('O', poly(q)[0])
for t in b.GetTracks():
    if t.Type() == K.PCB_VIA_T: out.append(f'V {nid(t.GetNetname())} {T(t.GetPosition().x):.4f} {T(t.GetPosition().y):.4f}')
    else: out.append(f'T {nid(t.GetNetname())} {L[t.GetLayer()]} {T(t.GetStart().x):.4f} {T(t.GetStart().y):.4f} {T(t.GetEnd().x):.4f} {T(t.GetEnd().y):.4f} {K.ToMM(t.GetWidth()):.3f}')
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    if z.GetZoneName().startswith('pour'): continue
    for pts in poly(z.Outline()):
        out.append(f'Z {nid(z.GetNetname())} {b.GetLayerName(z.GetLayer())} {z.GetAssignedPriority()}'); wr('O', pts)
for z in [z for f in b.GetFootprints() for z in f.Zones()] + [z for z in b.Zones() if z.GetIsRuleArea()]:      # keep-outs for tracks / vias
    m = sum(1 << i for l, i in L.items() if z.IsOnLayer(l)) if z.GetIsRuleArea() else 0
    if m and (z.GetDoNotAllowTracks() or z.GetDoNotAllowVias()):
        for pts in poly(z.Outline()): out.append(f'K {m} {int(z.GetDoNotAllowTracks())} {int(z.GetDoNotAllowVias())}'); wr('O', pts)
out.append('K 2 1 0'); wr('O', [(18.9, 13.8), (21.0, 13.8), (21.0, 21.0), (18.9, 21.0)]); out.append('K 2 1 0'); wr('O', [(36.7, 19.6), (41.0, 19.6), (41.0, 21.9), (36.7, 21.9)])
for q in ([(32.0, 13.3), (41.0, 13.3), (41.0, 14.6), (32.0, 14.6)], [(36.6, 22.7), (38.6, 22.7), (38.6, 25.6), (36.6, 25.6)]): out.append('K 2 1 0'); wr('O', q)          # necks of the +3V3U plane
sys.path.insert(0, __import__('os').path.dirname(__file__) + '/..')
from route_fixed import KEEP_B, KEEP_VIA
from placement import REGIONS, side
for n in ids: out.append(f'S {ids[n]} {1 if side(n) == "USB" else 2}')
for k, s in enumerate(('USB', 'MB')):
    for i, l in enumerate(('F_Cu', 'In2_Cu', 'B_Cu', 'In1_Cu')):
        for pts in REGIONS[s][l]: out.append(f'R {k + 1} {i}'); wr('O', pts)
for pts in KEEP_VIA: out.append('K 7 0 1'); wr('O', pts)
for pts in KEEP_B: out.append('K 4 2 0'); wr('O', pts)          # 2: from the second stage on
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
