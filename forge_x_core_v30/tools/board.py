"""DSP-Karte x_core V3.0 (2-3_DSP_CORE): Bauteile und Netze nach dem Original-Schaltplan (einzige Quelle für Schaltplan und Platine)."""
from fp import F, two, dual, hdr, pad, line
NAME, LIB = 'forge_x_core_v30', 'forge_x_core'
TITLE, REV, PAPER = 'Forge DSP-Karte x_core V3.0 - Nachbau', '3.0', 'A3'
SRC, PREFIX = 'x_core/V30', '2-3_DSP_CORE'
LAYERS = {'F.Cu': 'TOP', 'In1.Cu': 'ROUTE2', 'In2.Cu': 'ROUTE3', 'B.Cu': 'BOTTOM'}
ORG = (19.5, 68); PX = 11.811
mm = lambda x, y: (round((x - ORG[0]) / PX, 3), round((y - ORG[1]) / PX, 3))
OUTLINE = [[mm(*q) for q in ((19.5, 68), (399.5, 68), (399.5, 458.5), (428.5, 458.5), (428.5, 561), (415.5, 574.5), (19.5, 574.5))]]
SIZE = mm(429.5, 575.5)
PLANES = ('GND',); SOLID = ('X4.5', 'X4.6')
at = lambda x, y, r=None: (*mm(x, y), r)
F('TSSOP-38-EP', dual(38, .5, 2.88, 1.2, .3) + [pad(39, 0, 0, 3.05, 5.08, shape='rect')], (4.4, 9.7), 'Package_SO.3dshapes/TSSOP-38_4.4x9.7mm_P0.5mm.step', 'TSSOP-38 4,4x9,7 mm mit Kühlfläche (TI DCP)', 'dot', silk='sides')
F('SOIC-8W', dual(8, 1.27, 3.3, 2.3, .85), (5.3, 5.3), 'Package_SO.3dshapes/SOIC-8_5.3x5.3mm_P1.27mm.step', 'SOIC-8 5,3 mm breit (208 mil)', 'dot', silk='sides')
F('RN-4x1206', dual(8, 1.27, 1.06, 1.1, .75), (3.2, 5.1), 'Resistor_SMD.3dshapes/R_Array_Convex_4x1206.step', 'Widerstandsnetzwerk 4x, Raster 1,27 mm (CTS 743C083)', 'dot')
F('U.FL-Q', [pad(1, 1.35, 0, 1.0, 1.05, shape='rect'), pad(2, 0, -1.23, 2.35, 1.15, shape='rect'), pad(2, 0, 1.23, 2.35, 1.15, shape='rect')], (2.6, 2.6), 'Connector_Coaxial.3dshapes/U.FL_Hirose_U.FL-R-SMT-1_Vertical.step', 'U.FL Hirose U.FL-R-SMT-1, Pads wie Original')
F('SJ2', two(.75, .55, .9), (1.4, 1.0), None, 'Lötbrücke, offen', attr='jp', crtyd=())
F('SJ2-zu', two(.75, .55, .9), (1.4, 1.0), None, 'Lötbrücke, ab Werk geschlossen (Steg auftrennbar)', attr='jp', tie='1, 2', extra=line('F.Cu', (-.22, 0), (.22, 0), .2), crtyd=())
for n, a, b in (('1x20', 1, 20), ('1x04', 1, 4), ('2x03', 2, 3)):
    F('STL-' + n, hdr(a, b, 2.0, .8, 1.35, 'row'), (2.0 * a, 2.0 * b), 'Connector_PinHeader_2.00mm.3dshapes/PinHeader_%s_P2.00mm_Vertical.step' % n, 'Stiftleiste %s, Raster 2,0 mm, von unten bestückt' % n, attr='tht', silk='box', off=(-(a - 1), -(b - 1), -1.6), rot=(180, 0, 0))
PARTS = []
C100, C10U, C47U = 'GRM21BR71C104KA01L', 'GRM21BR61E106KA73L', 'GRM21BR61C475KA88L'
def P(ref, value, fp, nets, mpn='', at=None, side='F', **k):
    PARTS.append(dict(ref=ref, value=value, fp=fp, side=side, nets={str(i + 1): n for i, n in enumerate(nets)} if not isinstance(nets, dict) else nets, mpn=mpn, at=at, **k))
def dsp(ref, e, y, s, cs, sdin, out, caps, res, a0):
    n = lambda t: t + '.' + s
    P(ref, 'TAS3108', 'TSSOP-38-EP', [n('AVSS'), n('VRPLL'), 'GND', None, 'MCLK', 'GND', cs, None, '3V3', 'GND', *sdin, 'SDA.PIPE.2', 'SCL.PIPE.2', n('SDA'), n('SCL'), 'LRCLK', 'BCLK', None, None, None, *out[::-1], n('VRDIG'), 'GND', '3V3', '3V3', '~{RST.2.DEVICES}', 'GND', '3V3', 'GND', 'GND', 'GND', n('AVDD'), 'GND'], 'TAS3108DCPR', at(220, y))
    P(e, '24LC512', 'SOIC-8W', [a0, 'GND', 'GND', 'GND', n('SDA'), n('SCL'), 'GND', '3V3'], '24LC512-I/SM', at(220, y + 101))
    a = [(n('AVDD'), 'GND'), (n('AVDD'), 'GND'), ('3V3', 'GND'), ('3V3', 'GND'), (n('VRDIG'), 'GND'), (n('VRPLL'), 'GND'), ('3V3', 'GND'), ('3V3', 'GND'), ('3V3', 'GND')]
    for r, v, q, m in zip(caps, ('100nF', '10uF', '100nF', '10uF', '4,7uF', '100nF', '100nF', '10uF', '100nF'), a, (C100, C10U, C100, C10U, C47U, C100, C100, C10U, C100)): P(r, v, 'C0805', q, m)
    f, v, scl, sda = res
    P(f, '600R@100MHz', 'L0805', (n('AVSS'), 'GND'), 'BLM21AG601SN1D'); P(v, '3R3', 'R0805', (n('AVDD'), '3V3'), 'RC0805JR-073R3L')
    P(scl, '3R3', 'R0805', ('SCL.PIPE.2', n('SCL')), 'RC0805JR-073R3L'); P(sda, '3R3', 'R0805', ('SDA.PIPE.2', n('SDA')), 'RC0805JR-073R3L')
dsp('IC106', 'IC107', 435, '2', 'GND', ['DSP.IN.%d' % i for i in (1, 2, 3, 4)], ['DSP.2.OUT.%d' % i for i in (1, 2, 3, 4)], ['C113', 'C114', 'C115', 'C116', 'C117', 'C118', 'C121', 'C122', 'C123'], ('P101', 'R118', 'R120', 'R121'), 'GND')
P('R124', '1K0', 'R0805', ('3V3', 'SDA.2'), 'RC0805FR-071KL'); P('R125', '1K0', 'R0805', ('3V3', 'SCL.2'), 'RC0805FR-071KL')
dsp('IC1', 'IC2', 189, '3', '3V3', ['DSP.IN.3', 'DSP.IN.4', None, None], ['DSP.3.OUT.1', 'DSP.3.OUT.2', None, None], ['C1', 'C2', 'C5', 'C6', 'C7', 'C8', 'C3', 'C4', 'C9'], ('P1', 'R1', 'R5', 'R4'), '3V3')
P('RN100', '4x47R', 'RN-4x1206', ['DSP.2.OUT.1', 'DSP.2.OUT.2', 'RN.3', 'RN.4', 'DSP.X.OUT.4', 'DSP.X.OUT.3', 'DSP.X.OUT.2', 'DSP.X.OUT.1'], '743C083470JP', at(314, 483.5, 0))
P('JP1', 'zu', 'SJ2-zu', ('DSP.2.OUT.3', 'RN.3'), at=at(285.7, 487, 0), nobom=True); P('JP2', 'zu', 'SJ2-zu', ('DSP.2.OUT.4', 'RN.4'), at=at(285.7, 502, 0), nobom=True)
P('JP3', 'offen', 'SJ2', ('RN.3', 'DSP.3.OUT.1'), at=at(315, 523.5, 270), nobom=True); P('JP4', 'offen', 'SJ2', ('RN.4', 'DSP.3.OUT.2'), at=at(300, 523.5, 270), nobom=True)
P('JP5', 'zu', 'SJ2-zu', ('MCLK.STL', 'MCLK'), at=at(136, 343.5, 270), nobom=True)
P('X3', 'MCLK', 'U.FL-Q', ('MCLK', 'GND'), 'U.FL-R-SMT-1(10)', at(136, 367, 270))
P('X1', '1x20', 'STL-1x20', [None] * 4 + ['SCL.PIPE.2', 'SDA.PIPE.2'] + [None] * 5 + ['~{RST.2.DEVICES}', 'MCLK.STL', 'BCLK', None, 'LRCLK'] + ['DSP.IN.%d' % i for i in (1, 2, 3, 4)], '', at(382.3, 321.7, 0))
P('X2', '1x04', 'STL-1x04', ['DSP.X.OUT.%d' % i for i in (1, 2, 3, 4)], '', at(412.3, 510.7, 0)); P('X4', '2x03', 'STL-2x03', [None, None, 'GND', 'GND', '3V3', '3V3'], '', at(65.8, 321, 270))
NCNAME = {}
NEAR = {**{'C%d' % i: 'IC106' for i in (115, 116, 121, 122)}, 'C123': 'IC107', **{'C%d' % i: 'IC1' for i in (3, 4, 5, 6)}, 'C9': 'IC2'}
SOLVE = dict(near=NEAR, skip=(10, 11, 25, 26), extra=[((x, y - 11), (x, y + 11), 'F') for x in (79, 108) for y in (246, 492)])
REK = dict(cut=[('F.Cu', (286, 480), (286, 494)), ('F.Cu', (286, 495), (286, 509)), ('F.Cu', (128, 343), (144, 343))], seeds={   # massegeführte Leitungen, deren Spalt im 300-dpi-Bild stellenweise zugelaufen ist
    'In1.Cu': [[(78, 225), (85, 218), (161, 218), (165, 221), (252, 221), (258, 227), (363, 227), (365, 225), (365, 206), (382, 190)], [(99, 225), (102, 222), (160, 222), (165, 227), (250, 227), (255, 233), (363, 233), (382, 214)],
               [(270, 252), (270, 240), (273, 237), (361, 237), (365, 241), (365, 341), (382, 357)], [(136, 337), (136, 313), (141, 306), (305, 306), (320, 312), (326, 325), (326, 372), (332, 380), (382, 380)],
               [(156, 326), (161, 321), (303, 321), (310, 328), (311, 373), (320, 389), (330, 394), (350, 394), (358, 403), (382, 404)], [(165, 335), (167, 326), (303, 326), (306, 330), (306, 420), (308, 427), (358, 428), (382, 451)],
               [(200, 214), (120, 228), (200, 231), (300, 245), (260, 241), (358, 245), (358, 300), (358, 335), (200, 300), (140, 297), (125, 320), (145, 315), (200, 314), (300, 314), (317, 330), (317, 365), (325, 385), (340, 386), (350, 370), (335, 330), (335, 312), (325, 300), (300, 335), (300, 425), (305, 434), (315, 420), (315, 395), (330, 402), (360, 392), (355, 435), (270, 221), (355, 221), (95, 212), (240, 215)]],
    'F.Cu': [[(136, 347), (136, 396), (140, 403), (150, 404), (172, 404), (186, 405)], [(120, 367), (152, 367), (125, 400), (150, 395), (165, 396), (135, 411), (165, 412), (122, 388), (150, 386)]],
    'In2.Cu': [[(136, 392), (125, 392), (120, 386), (120, 165), (125, 158), (167, 158)], [(110, 392), (112, 380), (112, 250), (128, 380), (128, 250), (130, 400), (120, 400), (150, 395), (112, 180), (128, 180), (112, 155), (140, 150), (140, 168)]]})
TEXTS = [('F', 'V3.0 X-CORE', 6, 2.2, 1.1), ('F', 'MARK DUPRAU\nCC BY-NC-SA 4.0\nKiCad-Nachbau', 4.6, 5.4, .8)]

def schematic(d):
    d.supply('GND', 'gnd'); d.supply('3V3'); w, end, I, O, PW, BI, NC = d.wire, d.end, d.I, d.O, d.PW, d.BI, d.NC
    d.ic('TAS3108', [('11', 'SDIN1', I), ('12', 'SDIN2', I), ('13', 'SDIN3', I), ('14', 'SDIN4', I), None, ('19', 'LRCLK', BI), ('20', 'SCLKIN', I), ('5', 'MCLKI', I), ('3', 'XTLI', I), ('4', 'XTLO', NC), None, ('15', 'SDA1', BI), ('16', 'SCL1', BI), ('17', 'SDA2', BI), ('18', 'SCL2', BI), None,
          ('7', 'CS0', I), ('32', '~{RESET}', I), ('31', '~{PDN}', I), None, ('6', 'MICROCLK_DIV', I), ('34', 'PLL0', I), ('35', 'PLL1', I), ('36', 'PLL2', I), ('33', 'RES0', I), ('37', 'RES1', I)],
         [('27', 'SDOUT1', O), ('26', 'SDOUT2', O), ('25', 'SDOUT3', O), ('24', 'SDOUT4', O), None, ('22', 'SCLKOUT1', NC), ('23', 'SCLKOUT2', NC), ('21', 'MCLKO', NC), ('8', 'GPIO', NC), None, ('9', 'DVDD1', PW), ('30', 'DVDD2', PW), None, ('38', 'AVDD', PW), None, ('2', 'VR_PLL', 'passive'), ('28', 'VR_DIG', 'passive'), None, ('1', 'AVSS', PW), ('10', 'DVSS1', PW), ('29', 'DVSS2', PW), ('39', 'EP', PW)], 38.1, 'IC')
    d.ic('24LC512', [('1', 'A0', I), ('2', 'A1', I), ('3', 'A2', I), ('7', 'WP', I), None, ('6', 'SCL', I), ('5', 'SDA', BI)], [('8', 'VCC', PW), ('4', 'GND', PW)], 17.78, 'IC')
    d.ic('RN4', [(str(i), str(i)) for i in (1, 2, 3, 4)], [(str(i), str(i)) for i in (8, 7, 6, 5)], 12.7, 'RN')
    d.con('S20', ['NC'] * 4 + ['SCL', 'SDA'] + ['NC'] * 5 + ['~{RST}', 'MCLK', 'BCLK', 'BCLK.2', 'LRCLK', 'IN.1', 'IN.2', 'IN.3', 'IN.4']); d.con('S4', ['OUT.1', 'OUT.2', 'OUT.3', 'OUT.4']); d.con('S6', ['NC', 'NC', 'GND', 'GND', '3V3', '3V3']); d.con('U.FL', ['Mitte', 'Schirm'], 10.16)
    d.text('DSP-Karte V3.0: zwei TAS3108 an einem Audiobus. IC106 (CS0 = 0) rechnet alle vier Datenleitungen, IC1 (CS0 = 1) die Leitungen 3 und 4.', 16, 13, 2, True)
    def dsp(ti, x, ic, ee, vrp, vrd, avdd, dv, ce, fb, rv, scl, sda, s, pull):
        d.frame(ti, x, 20, x + 192, 178); d.box(ic, x + 66, 66, 'TAS3108'); n = lambda t: t + '.' + s
        d.bank(dv, x + 122, 40); d.bank(avdd, x + 122, 68, flagit=True); q = d.part(rv, x + 158, 68); d.lab(n('AVDD'), *q['1'], 'u'); d.lab('3V3', *q['2'], 'd')
        for r, k in ((vrp, 0), (vrd, 1), (fb, 2)): q = d.part(r, x + 122 + 22.86 * k, 98); d.lab(d.ST['by'][r]['nets']['1'], *q['1'], 'u'); end('GND', *q['2'], 'd'); a = q['1']
        w(a, (a[0] + 5.08, a[1])); d.flag(a[0] + 5.08, a[1]); d.text('Reglerausgänge des DSP, nur für die Kondensatoren', x + 112, 108, 1.2); d.box(ee, x + 66, 140, '24LC512'); q = d.part(ce, x + 100, 142); end('3V3', *q['1'], 'u'); end('GND', *q['2'], 'd')
        for k, r in enumerate((scl, sda)): q = d.hpart(r, x + 146, 122 + 15.24 * k); d.lab(d.ST['by'][r]['nets']['1'], *q['1'], 'l'); d.lab(d.ST['by'][r]['nets']['2'], *q['2'], 'r')
        for k, r in enumerate(pull): q = d.part(r, x + 136 + 25.4 * k, 160); end('3V3', *q['1'], 'u'); d.lab(d.ST['by'][r]['nets']['2'], *q['2'], 'd')
    dsp('DSP 2 (IC106)', 14, 'IC106', 'IC107', 'C118', 'C117', ['C113', 'C114'], ['C115', 'C116', 'C121', 'C122'], 'C123', 'P101', 'R118', 'R120', 'R121', '2', ('R124', 'R125'))
    dsp('DSP 3 (IC1)', 210, 'IC1', 'IC2', 'C8', 'C7', ['C1', 'C2'], ['C3', 'C4', 'C5', 'C6'], 'C9', 'P1', 'R1', 'R5', 'R4', '3', ())
    d.frame('Ausgangswahl', 144, 182, 290, 284)
    for k, (r, a, b) in enumerate((('JP1', 'DSP.2.OUT.3', 'RN.3'), ('JP2', 'DSP.2.OUT.4', 'RN.4'), ('JP3', 'RN.3', 'DSP.3.OUT.1'), ('JP4', 'RN.4', 'DSP.3.OUT.2'))): q = d.hpart(r, 182, 204 + 12.7 * k, sym='SJ2'); d.lab(a, *q['1'], 'l'); d.lab(b, *q['2'], 'r')
    d.box('RN100', 246, 216, 'RN4'); d.text('Ab Werk gehen alle vier Ausgänge von IC106 hinaus.\nFür IC1: JP1/JP2 auftrennen, JP3/JP4 schließen.', 160, 262, 1.2)
    d.frame('MCLK', 294, 182, 402, 246); q = d.hpart('JP5', 344, 200, sym='SJ2'); d.lab('MCLK.STL', *q['1'], 'l'); d.lab('MCLK', *q['2'], 'r'); d.box('X3', 344, 222, 'U.FL')
    d.text('Takt von der Stiftleiste oder, mit aufgetrennter Brücke JP5,\nüber das Koaxkabel.', 300, 236, 1.2)
    d.frame('Stiftleisten zum Mainboard', 14, 182, 140, 284); d.box('X1', 38, 226, 'S20'); d.box('X2', 92, 212, 'S4'); d.box('X4', 92, 238, 'S6')
    for i, n in enumerate(('3V3', 'GND')): x = 88 + 15.24 * i; d.flag(x, 268); end(n, x, 268, 'd' if n == 'GND' else 'u') if n == 'GND' else (w((x, 268), (x + 5.08, 268)), end(n, x + 5.08, 268, 'u'))
