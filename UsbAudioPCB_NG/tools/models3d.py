# Simplified 3D bodies for the parts without a model in the KiCad library (or whose model is missing in the packages of
# KiCad 10): python3 tools/models3d.py   (needs cadquery, writes 3d/*.step; the results are in the repository)
# They are plain boxes with openings, NOT the models of the manufacturers. Outlines from the footprints, heights:
#   DM3BT 1.83 mm (Hirose), UQFN-10 0.55 mm (TI RSW/RSE max.), Micro-USB 2.7 mm (KiCad model of the Molex 47346-0001),
#   USB-B 10.9 mm (usual shape), EVPAE 0.95 mm above and 0.35 mm below the board (Panasonic, 2.9 mm in all).
import os
import cadquery as cq
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '3d')
def box(x0, x1, y0, y1, z0, z1): return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))
METAL, BLACK, GOLD, WHITE = cq.Color(.42, .42, .45), cq.Color(.12, .12, .12), cq.Color(.85, .7, .35), cq.Color(.92, .92, .9)
def save(name, *parts):
    a = cq.Assembly(name=name)
    for i, (s, c) in enumerate(parts): a.add(s, name=f'p{i}', color=c)
    a.export(os.path.join(OUT, name + '.step')); print(name)
# USB-B, opening towards +x, legs through the board
save('USB_B_vereinfacht',
     (box(-1.5, 15.0, -7.25, 4.75, .1, 10.9).cut(box(6, 15.1, -5.5, 3.0, 1.6, 9.4)), METAL), (box(6, 14, -4.1, 1.6, 3.9, 7.1), WHITE),
     *[(cq.Workplane('XY').circle(.45).extrude(3).translate((x, y, -2.9)), GOLD) for x in (0, 2) for y in (0, -2.5)],
     *[(box(3.7, 5.7, y - .3, y + .3, -2.9, .2), METAL) for y in (4.77, -7.27)])
# microSD push-push, card from -y... seen from the top of the footprint
save('microSD_DM3BT_vereinfacht', (box(-6.97, 6.97, -8.2, 7.9, .05, 1.83).cut(box(-5.6, 5.6, -8.3, 6, .45, 1.45)), METAL),
     *[(box(x - .35, x + .35, 6.9, 8.3, 0, .3), GOLD) for x in [-2.77 + 1.1 * i for i in range(8)]])
# side push button with metal frame
save('SW_EVPAE_vereinfacht', (box(-1.65, 1.65, -1.6, -.42, -1.95, .9), METAL), *[(box(min(a, b), max(a, b), -1.9, -.42, .02, .3), METAL) for a, b in ((-2.4, -1.65), (1.65, 2.4))],
     (box(-1.35, 1.35, -2.5, -.9, .02, .95), BLACK), (box(-1.2, 1.2, -.42, .15, -1.35, .35), BLACK), *[(box(x - .3, x + .3, -3.2, -2.4, 0, .15), GOLD) for x in (-1.19, 0, 1.19)])
# micro USB with legs through the board
save('USB_Micro-B_105017_vereinfacht', (box(-3.75, 3.75, -3.4, 1.6, .05, 2.7).cut(box(-3.4, 3.4, -3.5, 1.0, .5, 2.35)), METAL), (box(-1.8, 1.8, -2.9, 1.0, 1.25, 1.85), BLACK),
     *[(box(x - .11, x + .11, 1.3, 2.1, 0, .15), GOLD) for x in [-1.3 + .65 * i for i in range(5)]],
     *[(box(x - .15, x + .15, -1.7, -.7, -1.0, .3), METAL) for x in (-3.5, 3.5)], *[(box(x - .3, x + .3, 1.35, 1.6, -1.0, .3), METAL) for x in (-2.5, 2.5)])
# TI UQFN-10, 1.5 x 2.0 mm
save('UQFN-10_1.5x2mm_vereinfacht', (box(-.75, .75, -1, 1, .02, .55), BLACK), (box(-.72, .72, -.97, .97, 0, .1), GOLD), (cq.Workplane('XY').circle(.12).extrude(.02).translate((-.45, .7, .54)), WHITE))
