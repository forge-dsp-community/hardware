# Hand-laid copper: the USB high-speed pairs (all on B over the GND field of In2, no vias), the ground vias along
# them and under the hub. Coordinates in board mm. Everything else is laid by tools/router.
#   python3 tools/route_fixed.py UsbAudioPCB_NG.kicad_pcb
import sys, math
import pcbnew
W = 0.25
TRACKS = {
    # hub upstream port - choke
    'USB.UP.DM': [[(39.6, 20.9), (39.6, 22.0), (41.2, 23.6), (42.9, 23.6), (43.2, 23.3), (43.2, 22.8)]],
    'USB.UP.DP': [[(39.1, 20.9), (39.1, 22.1), (41.0, 24.0), (43.5, 24.0), (44.0, 23.5), (44.0, 22.8)]],
    # choke - ESD (the lines run through its pads) - USB-B socket
    'USB.B.DM': [[(43.2, 21.0), (43.45, 20.75), (43.45, 19.62), (43.25, 19.42), (43.25, 18.05), (44.85, 16.45), (44.85, 15.0), (45.059, 14.784)]],
    'USB.B.DP': [[(44.0, 21.0), (44.15, 20.85), (44.15, 19.62), (44.35, 19.42), (44.35, 17.72), (46.2, 15.87), (46.2, 13.5), (45.485, 12.784), (45.059, 12.784)]],
    # hub port 1 - XMOS
    # They lie the other way round on the XU316: D+ crosses D- through R133
    'USB.1.DP.X': [[(16.26, 11.7), (16.26, 11.1), (16.66, 10.7), (19.6, 10.7), (20.1, 11.2), (20.1, 16.46), (20.94, 17.3), (25.0, 17.3), (25.175, 17.1)]],
    'USB.1.DP': [[(26.825, 17.1), (27.0, 16.9), (33.6, 16.9), (35.9, 19.2), (36.46, 19.2)]],
    'USB.1.DM': [[(15.86, 11.7), (15.86, 10.934), (16.494, 10.3), (19.766, 10.3), (20.5, 11.034), (20.5, 16.294), (21.106, 16.9), (24.0, 16.9), (24.6, 16.3), (25.7, 16.3), (26.0, 16.6), (26.0, 17.6), (26.3, 17.9), (27.4, 17.9), (28.0, 17.3),
                  (33.434, 17.3), (35.834, 19.7), (36.46, 19.7)]],
}
GND_VIAS = [(37.8, 18.3), (37.8, 19.5), (39.0, 18.3), (39.0, 19.5), (43.8, 18.3), (23.4, 21.3), (25.6, 21.3), (15.9, 9.4), (20.6, 10.15), (21.1, 13.0), (21.1, 15.6)]
POWER = []
POWER_VIAS = []
# kept free of other tracks on B (router only): the pairs with choke and ESD part
KEEP_B = [[(38.85, 21.4), (39.85, 21.4), (39.85, 21.9), (41.3, 23.2), (42.6, 23.2), (42.6, 20.4), (42.9, 20.4), (42.9, 17.9), (44.5, 16.2), (44.5, 15.6), (46.5, 15.6), (46.5, 16.4), (44.7, 18.2), (44.7, 23.7), (43.7, 24.3), (40.8, 24.3), (38.85, 22.3)],
          [(16.4, 10.0), (19.9, 10.0), (20.8, 10.9), (20.8, 16.2), (21.2, 16.6), (23.8, 16.6), (24.4, 16.0), (26.0, 16.0), (26.6, 16.6), (33.8, 16.6), (36.0, 18.9), (36.0, 20.0), (35.7, 20.0), (33.3, 17.6), (28.1, 17.6), (27.5, 18.2), (24.6, 18.2), (24.0, 17.6), (20.8, 17.6), (19.8, 16.6), (19.8, 11.3), (19.5, 11.0), (16.8, 11.0)]]
KEEP_VIA = []
# XU316: core pins to the supply paddles inside, I/O supply pins straight to their capacitors
CX, CY = 13.86, 15.3
XU = [('XMOS.VDD', 'B', .2, [(CX + a * 3.5, CY + b), (CX + a * 2.5, CY + b)]) for a in (-1, 1) for b in (-1.6, 1.6)] \
   + [('XMOS.VDD', 'B', .2, [(CX + b, CY + a * 3.5), (CX + b, CY + a * 2.5)]) for a in (-1, 1) for b in (-1.6, 1.6)] \
   + [('+3V3U', 'B', .2, [(10.36, 15.3), (9.18, 15.3)]), ('+3V3U', 'B', .2, [(17.36, 15.3), (18.47, 15.3)]), ('+3V3U', 'B', .2, [(14.26, 18.8), (14.26, 19.92)]),
      ('+3V3U', 'B', .2, [(16.66, 11.6), (18.47, 11.6)]), ('XMOS.1V8', 'B', .2, [(17.36, 12.5), (18.47, 12.5)]),
      ('XMOS.1V8', 'B', .2, [(15.06, 11.8), (15.06, 10.08)]), ('XMOS.1V8', 'B', .2, [(11.46, 11.8), (11.46, 9.8)]),
      ('XMOS.PLL.VDD', 'B', .15, [(13.46, 11.8), (13.46, 9.8)]), ('XMOS.PLL.VDD', 'B', .2, [(12.29, 9.785), (13.26, 9.785)]), ('XMOS.VDD', 'B', .3, [(12.29, 8.815), (12.05, 8.45)]),
      # reset and JTAG between the capacitors
      ('JTAG.TDI', 'B', .15, [(11.86, 11.8), (11.86, 11.1), (11.97, 10.95)]), ('JTAG.TDO', 'B', .15, [(12.66, 11.8), (12.66, 11.36), (12.46, 11.16), (12.46, 10.5)]),
      ('XMOS.POR', 'B', .15, [(13.06, 11.8), (13.06, 11.15), (12.97, 10.95)])]
HUB = XU + [# crystal and supply of the hub, beside the USB pair
       ('HUB.XI', 'B', .15, [(38.15, 20.9), (38.15, 21.4), (38.25, 21.5), (38.25, 23.6), (39.2, 24.55), (39.3, 25.2)]),
       ('HUB.XI', 'B', .15, [(39.3, 25.4), (38.9, 25.4), (38.3, 26.0), (38.3, 27.8), (38.95, 28.45)]),
       ('HUB.XO', 'B', .15, [(38.65, 20.9), (38.65, 23.2), (39.85, 24.4), (40.25, 24.4), (40.45, 24.6), (40.45, 26.6), (40.95, 27.1), (41.5, 27.1), (43.5, 27.1), (43.6, 27.0)]),
       # supply pins 6 to 8 of the CP2102N
       ('+3V3U', 'B', .2, [(37.95, 35.4), (37.95, 35.9), (38.4, 36.35), (39.4, 36.35)]),
       ('+3V3U', 'B', .2, [(39.35, 36.35), (39.35, 36.95)]),
       ('+3V3U', 'B', .2, [(36.46, 20.2), (36.75, 21.4), (37.15, 22.4), (37.75, 22.4)]),
       # input of the core supply IC110: short way to its capacitor C25
       ('+3V3U', 'F', .3, [(18.2, 6.8), (18.2, 8.7), (19.0, 8.7)]), ('+3V3U', 'F', .3, [(18.2, 8.7), (18.2, 9.7)])]
HUB_VIAS = [('XMOS.VDD', (12.05, 8.45)), ('JTAG.TDI', (11.97, 10.95)), ('JTAG.TDO', (12.46, 10.5)), ('XMOS.POR', (12.97, 10.95)), ('+3V3U', (37.75, 22.4)), ('+3V3U', (39.35, 36.95)), ('+3V3U', (19.0, 8.7)), ('+3V3U', (18.2, 9.7))]
GND_STUBS = [((43.8, 18.775), (43.8, 18.3))]     # SC102
if __name__ == '__main__':
    b = pcbnew.LoadBoard(sys.argv[1]); mm = pcbnew.FromMM; V = lambda p: pcbnew.VECTOR2I(mm(100 + p[0]), mm(100 + p[1]))
    for net, lines in TRACKS.items():
        for l in lines:
            for a, c in zip(l, l[1:]):
                t = pcbnew.PCB_TRACK(b); t.SetStart(V(a)); t.SetEnd(V(c)); t.SetLayer(pcbnew.B_Cu); t.SetWidth(mm(W)); t.SetNet(b.FindNet(net)); t.SetLocked(True); b.Add(t)
        print(net, 'length %.2f mm' % sum(math.dist(a, c) for l in lines for a, c in zip(l, l[1:])))
    for net, w, l, lay in [(n, w, l, 'B') for n, w, l in POWER] + [(n, w, l, y) for n, y, w, l in HUB]:
        for a, c in zip(l, l[1:]):
            t = pcbnew.PCB_TRACK(b); t.SetStart(V(a)); t.SetEnd(V(c)); t.SetLayer(pcbnew.B_Cu if lay == 'B' else pcbnew.F_Cu); t.SetWidth(mm(w)); t.SetNet(b.FindNet(net)); t.SetLocked(True); b.Add(t)
    for a, c in GND_STUBS:
        t = pcbnew.PCB_TRACK(b); t.SetStart(V(a)); t.SetEnd(V(c)); t.SetLayer(pcbnew.B_Cu); t.SetWidth(mm(0.2)); t.SetNet(b.FindNet('GNDU')); t.SetLocked(True); b.Add(t)
    for net, p in [('GNDU', p) for p in GND_VIAS] + POWER_VIAS + HUB_VIAS:
        v = pcbnew.PCB_VIA(b); v.SetPosition(V(p)); v.SetWidth(mm(0.5)); v.SetDrill(mm(0.25)); v.SetNet(b.FindNet(net)); v.SetLocked(True); b.Add(v)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(sys.argv[1])
