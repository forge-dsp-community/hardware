# Austausch mit UsbAudioPCB_NG/tools/router/router.cpp:  route_io.py export brett.kicad_pcb ein.txt  |  route_io.py import brett.kicad_pcb ergebnis.txt
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew as K
from parts import WIDTH, LAYERS
b = K.LoadBoard(sys.argv[2]); T = lambda v: K.ToMM(v) - 100; mm = K.FromMM; L = [K.F_Cu, K.In3_Cu if LAYERS == 6 else K.In2_Cu, K.B_Cu]
if sys.argv[1] == 'import':
    V = lambda x, y: K.VECTOR2I(mm(100 + float(x)), mm(100 + float(y)))
    for q in map(str.split, open(sys.argv[3])):
        if q[0] == 'V': t = K.PCB_VIA(b); t.SetPosition(V(q[2], q[3])); t.SetWidth(mm(.45)); t.SetDrill(mm(.2))
        else: t = K.PCB_TRACK(b); t.SetLayer(L[int(q[2])]); t.SetStart(V(q[3], q[4])); t.SetEnd(V(q[5], q[6])); t.SetWidth(mm(float(q[7])))
        t.SetNet(b.FindNet(q[1])); b.Add(t)
    K.ZONE_FILLER(b).Fill(b.Zones()); b.Save(sys.argv[2]); sys.exit()
out, ids = [], {}
def nid(n):
    if n not in ids: ids[n] = len(ids) + 1; out.append(f'N {ids[n]} {WIDTH.get(n, .15)} {n}')
    return ids[n]
def wr(tag, pts): out.append(f'{tag} {len(pts)} ' + ' '.join(f'{x:.4f} {y:.4f}' for x, y in pts))
poly = lambda ps: [[(T(o.CPoint(i).x), T(o.CPoint(i).y)) for i in range(o.PointCount())] for o in (ps.Outline(k) for k in range(ps.OutlineCount()))]
ol = K.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(ol, False); E = poly(ol)[0]; wr('E', E); k = 0
for f in b.GetFootprints():
    for p in f.Pads():
        ls = [i for i, l in enumerate(L) if p.IsOnLayer(l)]; n = p.GetNetname()
        if not ls or not p.GetNumber(): continue
        k += 1; q = K.SHAPE_POLY_SET(); p.TransformShapeToPolygon(q, L[ls[0]], 0, 5000, K.ERROR_INSIDE)
        out.append(f'P {k} {nid(n)} {sum(1 << i for i in ls)} {T(p.GetPosition().x):.4f} {T(p.GetPosition().y):.4f} {K.ToMM(p.GetDrillSize().x):.3f} 0 {int(n.startswith("unconnected"))}'); wr('O', poly(q)[0])
for t in b.GetTracks():
    if t.Type() != K.PCB_VIA_T: out.append(f'T {nid(t.GetNetname())} {L.index(t.GetLayer())} {T(t.GetStart().x):.4f} {T(t.GetStart().y):.4f} {T(t.GetEnd().x):.4f} {T(t.GetEnd().y):.4f} {K.ToMM(t.GetWidth()):.3f}')
    else: out.append(f'V {nid(t.GetNetname())} {T(t.GetPosition().x):.4f} {T(t.GetPosition().y):.4f}')
for z in b.Zones():
    if z.GetZoneName() == 'pour': continue
    out.append(f'Z {nid(z.GetNetname())} {'In1.Cu' if LAYERS == 6 and z.GetLayer() == K.In2_Cu else b.GetLayerName(z.GetLayer())} {z.GetAssignedPriority()}'); wr('O', poly(z.Outline())[0])
if LAYERS == 4: out.append('K 2 1 0'); wr('O', [(-1, -1), (36, -1), (36, 44), (-1, 44)])      # keine Leiterbahnen in der Versorgungslage
for n in ids: out.append(f'S {ids[n]} 1')
for i in range(4): out.append(f'R 1 {i}'); wr('O', [(-1, -1), (36, -1), (36, 44), (-1, 44)])
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
