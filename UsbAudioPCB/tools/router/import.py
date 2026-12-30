# Adds the result of router.cpp to the board:  python3 tools/router/import.py board.kicad_pcb result.txt [out.kicad_pcb]
import sys, pcbnew as K
b = K.LoadBoard(sys.argv[1]); mm = K.FromMM; L = [K.F_Cu, K.In2_Cu, K.B_Cu]; V = lambda x, y: K.VECTOR2I(mm(100 + float(x)), mm(100 + float(y)))
for line in open(sys.argv[2]):
    q = line.split(); n = b.FindNet(q[1])
    if q[0] == 'V': t = K.PCB_VIA(b); t.SetPosition(V(q[2], q[3])); t.SetWidth(mm(.5)); t.SetDrill(mm(.25))
    else: t = K.PCB_TRACK(b); t.SetLayer(L[int(q[2])]); t.SetStart(V(q[3], q[4])); t.SetEnd(V(q[5], q[6])); t.SetWidth(mm(float(q[7])))
    t.SetNet(n); b.Add(t)
K.ZONE_FILLER(b).Fill(b.Zones()); b.Save(sys.argv[3] if len(sys.argv) > 3 else sys.argv[1])
