# Footprint LQFP-120 mit Kühlfläche 5,4 x 5,4 mm (ADI SW-120-4: Körper 14 x 14, über die Beine 16 x 16, Raster 0,4 mm, Höhe höchstens 1,6 mm)
import os
N = 'LQFP-120-1EP_14x14mm_P0.4mm_EP5.4mm'
o = [f'(footprint "{N}"\n\t(version 20250926)\n\t(generator "forge_fps")\n\t(layer "F.Cu")\n\t(descr "ADI SW-120-4, LQFP-120 14x14 mm, Raster 0,4 mm, Kühlfläche 5,4 mm")',
     '\t(property "Reference" "REF**" (at 0 0 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))', f'\t(property "Value" "{N}" (at 0 9.4 0) (layer "F.Fab") (hide yes) (effects (font (size 1 1) (thickness 0.15))))', '\t(attr smd)']
def box(a, w, l): o.extend(f'\t(fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width {w}) (type solid)) (layer "{l}"))' for (x1, y1), (x2, y2) in zip([(-a, -a), (a, -a), (a, a), (-a, a)], [(a, -a), (a, a), (-a, a), (-a, -a)]))
box(8.65, .05, 'F.CrtYd'); box(7, .1, 'F.Fab')
for sx in (-1, 1):
    for sy in (-1, 1):
        for dx, dy in ((.9, 0), (0, .9)): o.append(f'\t(fp_line (start {sx*7.1} {sy*7.1}) (end {round(sx*(7.1-dx),2)} {round(sy*(7.1-dy),2)}) (stroke (width 0.12) (type solid)) (layer "F.SilkS"))')
o.append('\t(fp_circle (center -8.1 -6.6) (end -7.95 -6.6) (stroke (width 0.2) (type solid)) (fill yes) (layer "F.SilkS"))')
for i in range(120):
    s, k = divmod(i, 30); a = round(-5.8 + .4 * k, 2)
    x, y, w, h = ((-7.7, a, 1.45, .22), (a, 7.7, .22, 1.45), (7.7, -a, 1.45, .22), (-a, -7.7, .22, 1.45))[s]
    o.append(f'\t(pad "{i+1}" smd roundrect (at {x} {y}) (size {w} {h}) (layers "F.Cu" "F.Mask" "F.Paste") (roundrect_rratio 0.25))')
o.append('\t(pad "121" smd rect (at 0 0) (size 5.4 5.4) (layers "F.Cu" "F.Mask") (zone_connect 2))')
o += [f'\t(pad "" smd rect (at {x} {y}) (size 1.4 1.4) (layers "F.Paste"))' for x in (-1.7, 0, 1.7) for y in (-1.7, 0, 1.7)]
o.append('\t(model "${KICAD10_3DMODEL_DIR}/Package_QFP.3dshapes/TQFP-120_14x14mm_P0.4mm.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n)')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'forge_x_core_fir.pretty', N + '.kicad_mod'), 'w').write('\n'.join(o) + '\n')
