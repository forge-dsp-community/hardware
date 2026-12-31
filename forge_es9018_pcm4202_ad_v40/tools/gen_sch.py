#!/usr/bin/env python3
"""parts.py -> Symbolbibliothek und lesbarer Schaltplan. Aufruf: gen_sch.py <Projektordner>
   Jeder Block wird von Hand platziert; am Ende wird geprüft, dass jeder Pin aus parts.py genau einmal gesetzt ist."""
import sys, uuid
import parts, fps
D = sys.argv[1]; NAME = 'forge_es9018_pcm4202_ad_v40'; LIB = 'forge_ad_da'
NS = uuid.UUID('6f1d3c1e-4202-4918-9018-000000000040'); uid = lambda s: str(uuid.uuid5(NS, s)); ROOT = uid('root')
SYM = {}; G = 2.54
fnt = lambda s=1.27, j='': '(effects (font (size %g %g))%s)' % (s, s, ' (justify %s)' % j if j else '')
def S(name, body, pins, ref='U', hide=False, power=False):
    """pins: num -> (name, x, y, richtung, typ, länge); Schaltplan-y nach unten"""
    SYM[name] = dict(body=body, pins=pins, ref=ref, hide=hide, power=power)
def ln(*p, w=0.254, f='none'): return '(polyline (pts %s) (stroke (width %g) (type default)) (fill (type %s)))' % (' '.join('(xy %g %g)' % (x, -y) for x, y in p), w, f)
def rc(x0, y0, x1, y1, f='none', w=0.254): return '(rectangle (start %g %g) (end %g %g) (stroke (width %g) (type default)) (fill (type %s)))' % (x0, -y0, x1, -y1, w, f)
V2 = lambda a='1', b='2', l=2.54: {a: ('~', 0, -3.81, 'd', 'passive', l), b: ('~', 0, 3.81, 'u', 'passive', l)}
S('C', ln((-1.5, -.6), (1.5, -.6), w=.4) + ln((-1.5, .6), (1.5, .6), w=.4), V2(l=3.2), 'C', True)
S('C_2o', ln((-1.5, -.6), (1.5, -.6), w=.4) + ln((-1.5, .6), (1.5, .6), w=.4), V2('2', '1', l=3.2), 'C', True)
S('CP', ln((-1.5, -.6), (1.5, -.6), w=.4) + rc(-1.5, .4, 1.5, .9, 'outline', .1) + ln((-1.6, -1.6), (-.8, -1.6), w=.15) + ln((-1.2, -2), (-1.2, -1.2), w=.15), V2(l=3.2), 'C', True)
S('R', rc(-.9, -2.1, .9, 2.1), V2(l=1.7), 'R', True)
S('FB', rc(-.9, -2.1, .9, 2.1, 'outline') , V2(l=1.7), 'FB', True)
S('LED', ln((-1.2, -1.2), (1.2, -1.2), (0, 1.1), (-1.2, -1.2)) + ln((-1.2, 1.1), (1.2, 1.1)) + ln((1.6, -.3), (2.8, -1.5), w=.15) + ln((1.6, .7), (2.8, -.5), w=.15), V2('2', '1', 2.6), 'D', True)
jb = rc(-1, -3.0, 1, -1.4, 'outline', .1) + rc(-1, -.8, 1, .8, 'outline', .1) + rc(-1, 1.4, 1, 3.0, 'outline', .1)
S('SJ3', jb, {'3': ('H', 0, -5.08, 'd', 'passive', 2.1), '2': ('C', 5.08, 0, 'l', 'passive', 4.1), '1': ('L', 0, 5.08, 'u', 'passive', 2.1)}, 'JP', True)
S('SJ3_12', jb + rc(-.3, -1.5, .3, -.7, 'outline', .1), {'1': ('A', 0, -5.08, 'd', 'passive', 2.1), '2': ('C', 5.08, 0, 'l', 'passive', 4.1), '3': ('B', 0, 5.08, 'u', 'passive', 2.1)}, 'JP', True)
S('SJ2', rc(-1, -1.6, 1, -.2, 'outline', .1) + rc(-1, .2, 1, 1.6, 'outline', .1), V2(l=2.2), 'JP', True)
S('TP', '(circle (center 0 2.6) (radius 0.8) (stroke (width 0.2) (type default)) (fill (type none)))', {'1': ('~', 0, 0, 'u', 'passive', 1.8)}, 'TP', True)
def ic(name, left, right, w, ref='U', types={}, title=''):
    n = max(len(left), len(right)); pins = {}; h = (n + 1) * G / 2; y0 = -((n - 1) // 2) * G
    for k, side in enumerate((left, right)):
        for i, q in enumerate(side):
            if q: pins[q[0]] = (q[1], (w / 2 + G) * (1 if k else -1), y0 + i * G, 'l' if k else 'r', types.get(q[0], q[2] if len(q) > 2 else 'passive'), G)
    S(name, rc(-w / 2, y0 - G, w / 2, y0 + n * G, 'background'), pins, ref); SYM[name]['box'] = (y0 - G, y0 + n * G)
I, O, PW, PO, BI, NC = 'input', 'output', 'power_in', 'power_out', 'bidirectional', 'no_connect'
ic('PCM4202', [('4', 'VINL+', I), ('5', 'VINL-', I), None, ('25', 'VINR+', I), ('24', 'VINR-', I), None, ('1', 'VREFL', O), ('3', 'VCOML', O), ('28', 'VREFR', O), ('26', 'VCOMR', O), None, ('22', 'VCC', PW), ('14', 'VDD', PW), ('2', 'AGNDL', PW), ('27', 'AGNDR', PW), ('23', 'AGND', PW), ('13', 'DGND', PW)],
   [('15', 'SDOUT', O), ('16', 'BCK', I), ('17', 'LRCK', I), ('18', 'SCKI', I), None, ('19', '~{RST}', I), ('21', 'CLIPL', O), ('20', 'CLIPR', O), None, ('9', 'FS0', I), ('10', 'FS1', I), ('11', 'FS2', I), ('12', 'HPFD', I), ('8', 'S/~{M}', I), ('6', 'FMT0', I), ('7', 'FMT1', I)], 27.94, 'IC')
ic('PCA9554ABS3', [('12', 'SCL', I), ('13', 'SDA', BI), ('11', '~{INT}', 'open_collector'), None, ('15', 'A0', I), ('16', 'A1', I), ('1', 'A2', I), None, ('14', 'VDD', PW), ('6', 'VSS', PW), ('17', 'EP', 'passive')],
   [('2', 'IO0', BI), ('3', 'IO1', BI), ('4', 'IO2', BI), ('5', 'IO3', BI), ('7', 'IO4', BI), ('8', 'IO5', BI), ('9', 'IO6', BI), ('10', 'IO7', BI)], 20.32, 'IC')
l = [('24', 'XI', I), ('23', 'XO', NC), ('60', 'DATA_CLK', I), ('59', 'DATA1/LRCK', I), ('58', 'DATA2', I), ('57', 'DATA3', I), ('56', 'DATA4', I), ('55', 'DATA5', I), ('54', 'DATA6', I), ('53', 'DATA7', I), ('52', 'DATA8', I), None,
     ('22', 'SCL', I), ('21', 'SDA', BI), ('41', 'ADDR', I), ('8', 'RESET', I), ('26', 'LOCK', O), ('40', 'AUTOMUTE', O), ('27', 'NC', NC), ('28', 'NC', NC), None,
     ('62', 'DVCC_T', PW), ('25', 'DVCC_B', PW), ('20', 'VDD', PW), ('29', 'VDD', PW), ('61', 'VDD', PW), ('9', 'GND', PW), ('19', 'GND', PW), ('30', 'GND', PW), ('51', 'GND', PW)]
r = [('2', 'VOUT1+', O), ('3', 'VOUT1-', O), ('47', 'VOUT2+', O), ('46', 'VOUT2-', O), ('5', 'VOUT3+', O), ('4', 'VOUT3-', O), ('44', 'VOUT4+', O), ('45', 'VOUT4-', O), ('12', 'VOUT5+', O), ('13', 'VOUT5-', O), ('37', 'VOUT6+', O), ('36', 'VOUT6-', O), ('15', 'VOUT7+', O), ('14', 'VOUT7-', O), ('34', 'VOUT8+', O), ('35', 'VOUT8-', O), None,
     *[(n, 'VDD_L', PW) for n in ('1', '16')], *[(n, 'VDD_R', PW) for n in ('33', '48')], *[(n, 'AVCC_L', PW) for n in ('7', '10', '17', '64')], *[(n, 'AVCC_R', PW) for n in ('32', '39', '42', '49')], None]
ic('ES9018S', l, r, 33.02, 'IC')
# AGND-Pins unten am Gehäuse
b = SYM['ES9018S']['box'][1]
for i, n in enumerate(('6', '11', '18', '63', '31', '38', '43', '50')): SYM['ES9018S']['pins'][n] = ('AGND', (i - 4) * G + G, b + G, 'u', PW, G)
ic('TPS7A20xx', [('1', 'IN', PW), ('3', 'EN', I), ('2', 'GND', PW)], [('5', 'OUT', PO), ('4', 'NC', 'passive')], 12.7)
ic('MCP1700-SOT89', [('2', 'VIN', PW), None, ('1', 'GND', PW)], [('3', 'VOUT', PO)], 12.7)
ic('OPA2365', [('5', '+A', I), ('6', '-A', I), None, ('3', '+B', I), ('2', '-B', I)], [('7', 'OUT A', PO), None, ('8', 'V+', PW), ('4', 'V-', PW), ('1', 'OUT B', PO)], 15.24)
con = lambda name, names, w=12.7, ref='J': ic(name, [], [(str(i + 1), n) for i, n in enumerate(names)], w, ref)
con('IN-SLOT', ['O-', 'O+']); con('OUT-SLOT', ['I.2+', 'I.2-VREF', 'I.2-', 'I.1+', 'I.1-VREF', 'I.1-']); con('U.FL', ['Mitte', 'Schirm'], 10.16, 'X'); con('HDR4', ['1', '2', '3', '4'], 7.62, 'X')
XF = ['OVF-AD', 'nRST.1', 'SDA.1', 'SCL.1', 'SCL.2', 'SDA.2', 'AD.OUT.3', 'AD.OUT.2', 'AD.OUT.1', 'AD.OUT.4', 'LOCK', 'nRST.2', 'MCLK', 'BCLK.IN', 'BCLK.OUT', 'LRCLK', 'DA.IN.1', 'DA.IN.2', 'DA.IN.3', 'DA.IN.4', 'GND', '3V3', '5V0', 'frei', 'AGND', 'AGND', 'frei']
con('X100', XF, 15.24, 'X')
tri = lambda: ln((0, 0), (0, 1.27)) + ln((-1.27, 1.27), (1.27, 1.27), (0, 2.54), (-1.27, 1.27))
S('GND', tri(), {'1': ('GND', 0, 0, 'd', PW, 0)}, '#PWR', True, True)
S('AGND', tri() + ln((-.6, 1.6), (.6, 1.6), w=.15), {'1': ('AGND', 0, 0, 'd', PW, 0)}, '#PWR', True, True)
for n in ('3V3', '5V0'): S(n, ln((0, 0), (0, -1.6)) + ln((-1, -1.6), (1, -1.6), w=.4), {'1': (n, 0, 0, 'u', PW, 0)}, '#PWR', True, True)
S('PWR_FLAG', ln((0, 0), (0, -1.27), (-1, -1.9), (0, -2.54), (1, -1.9), (0, -1.27)), {'1': ('~', 0, 0, 'u', PO, 0)}, '#FLG', True, True)

RS = {}
def symdef(n, pre=''):
    s = SYM[n]; o = '(symbol "%s%s"%s (pin_numbers%s) (pin_names (offset 0.6)%s) (exclude_from_sim no) (in_bom yes) (on_board yes)' % (pre, n, ' (power global)' if s['power'] else '', ' (hide yes)' if s['hide'] else '', ' (hide yes)' if s['hide'] else '')
    o += '(property "Reference" "%s" (at 0 5 0) %s)(property "Value" "%s" (at 0 -5 0) %s)(property "Footprint" "" (at 0 0 0) (hide yes) %s)(property "Datasheet" "" (at 0 0 0) (hide yes) %s)(property "Description" "" (at 0 0 0) (hide yes) %s)' % (s['ref'], fnt(), n, fnt(), fnt(), fnt(), fnt())
    o += '(symbol "%s_0_1" %s)(symbol "%s_1_1"' % (n, s['body'], n)
    for num, (nm, x, y, d, t, L) in s['pins'].items(): o += '(pin %s line (at %g %g %d) (length %g) (name "%s" %s) (number "%s" %s))' % (t, x, -y, {'r': 0, 'l': 180, 'u': 90, 'd': 270}[d], L, nm, fnt(1.1), num, fnt(1.0))
    return o + '))'
OUTS = []; USED = {}; pc = [0]; cnt = [0]
def u(): cnt[0] += 1; return uid('item%d' % cnt[0])
R2 = lambda v: round(round(v / 1.27) * 1.27, 4)          # alles auf dem 1,27-mm-Raster
def put(sym, ref, x, y, value, rx, ry, vx, vy, jr='left', jv='left', fp='', mpn='', dnp=False, board=True, bom=True, vis=True, ds='', rot=0, note='', rv=True, sz=1.27):
    o = '(symbol (lib_id "%s:%s") (at %g %g %d) (unit 1) (exclude_from_sim no) (in_bom %s) (on_board %s) (dnp %s) (uuid "%s")' % (LIB, sym, x, y, rot, 'yes' if bom else 'no', 'yes' if board else 'no', 'yes' if dnp else 'no', uid('sym' + ref))
    o += '(property "Reference" "%s" (at %g %g 0)%s %s)' % (ref, rx, ry, '' if rv else ' (hide yes)', fnt(sz, jr))
    o += '(property "Value" "%s" (at %g %g 0)%s %s)(property "Footprint" "%s" (at %g %g 0) (hide yes) %s)(property "Datasheet" "%s" (at %g %g 0) (hide yes) %s)(property "Description" "%s" (at %g %g 0) (hide yes) %s)' % (value, vx, vy, '' if vis else ' (hide yes)', fnt(1.1, jv), fp, x, y, fnt(), ds, x, y, fnt(), note, x, y, fnt())
    if not ref.startswith('#') and not ref.startswith('TP'): o += '(property "MPN" "%s" (at %g %g 0) (hide yes) %s)' % (mpn, x, y, fnt())
    for n in SYM[sym]['pins']: o += '(pin "%s" (uuid "%s"))' % (n, uid(ref + 'pin' + n))
    OUTS.append(o + '(instances (project "%s" (path "/%s" (reference "%s") (unit 1)))))' % (NAME, ROOT, ref))
def wire(*p):
    for a, b in zip(p, p[1:]):
        a, b = (R2(a[0]), R2(a[1])), (R2(b[0]), R2(b[1]))
        if a != b: OUTS.append('(wire (pts (xy %g %g) (xy %g %g)) (stroke (width 0) (type default)) (uuid "%s"))' % (R2(a[0]), R2(a[1]), R2(b[0]), R2(b[1]), u()))
def dot(x, y): OUTS.append('(junction (at %g %g) (diameter 0) (color 0 0 0 0) (uuid "%s"))' % (R2(x), R2(y), u()))
def lab(n, x, y, d):
    a, j = {'r': (0, 'left'), 'l': (180, 'right'), 'u': (90, 'left'), 'd': (270, 'right')}[d]
    OUTS.append('(global_label "%s" (shape passive) (at %g %g %d) (fields_autoplaced yes) %s (uuid "%s"))' % (n, R2(x), R2(y), a, fnt(1.1, j), u()))
def ncx(x, y): OUTS.append('(no_connect (at %g %g) (uuid "%s"))' % (R2(x), R2(y), u()))
def pwr(n, x, y):
    pc[0] += 1; dn = n in ('GND', 'AGND'); put(n, '#PWR%03d' % pc[0], R2(x), R2(y), n, x, y, x, y + (3.6 if dn else -2.7), '', '', rv=False)
def flag(x, y): pc[0] += 1; put('PWR_FLAG', '#FLG%03d' % pc[0], R2(x), R2(y), 'PWR_FLAG', x, y, x, y - 3.4, '', '', rv=False, vis=False)
def text(t, x, y, s=1.5, b=False, c=''): OUTS.append('(text "%s" (exclude_from_sim no) (at %g %g 0) (effects (font (size %g %g)%s%s) (justify left top)) (uuid "%s"))' % (t.replace('\n', '\\n'), x, y, s, s, ' (bold yes)' if b else '', c, u()))
def frame(t, x0, y0, x1, y1): OUTS.append('(rectangle (start %g %g) (end %g %g) (stroke (width 0.2) (type dash) (color 110 110 110 1)) (fill (type none)) (uuid "%s"))' % (x0, y0, x1, y1, u())); text(t, x0 + 1.5, y0 + 1.5, 2.2, True)
def end(n, x, y, d):
    """Netz am Leitungsende: Versorgung als Symbol, sonst Label"""
    if n in ('GND', 'AGND') and d == 'd' or n in ('3V3', '5V0') and d == 'u': pwr(n, x, y)
    else: lab(n, x, y, d)
KIND = lambda p: {'R': 'R', 'F': 'FB', 'D': 'LED'}.get(p['ref'][0]) or ('CP' if p['fp'] == 'TANT-C' else 'C')
def part(ref, x, y, sym=None, tx=None):
    """setzt ein Bauteil, liefert Pin -> (x, y)"""
    p = parts.BYREF[ref]; sym = sym or KIND(p); assert ref not in USED, ref; USED[ref] = sym; x, y = R2(x), R2(y); f = 1
    if 'box' in SYM[sym]: t, bt = SYM[sym]['box']; k = (x, y + t - 3.4, x, y + t - 1.3, '', '')
    else: k = (x + (tx or 2.0), y - 1.0, x + (tx or 2.0), y + 1.1, 'left', 'left')
    put(sym, ref, x, y, p['value'], *k, fp=LIB + ':' + p['fp'], mpn=p['mpn'] if p['mpn'] != '-' else '', dnp=bool(p.get('dnp')), bom=not p.get('dnp') and p['ref'][0] != 'J' and p['ref'] != 'X100', sz=1.1 if 'box' not in SYM[sym] else 1.4)
    return {n: (R2(x + f * q[1]), R2(y + f * q[2])) for n, q in SYM[sym]['pins'].items()}
def box(ref, x, y, sym, stub=G, skip=()):
    """IC/Stecker mit kurzen Anschlussleitungen und Netznamen"""
    q = part(ref, x, y, sym); p = parts.BYREF[ref]
    for n, (a, b) in q.items():
        if n in skip: continue
        net = p['pads'][n][0]; d = SYM[sym]['pins'][n][3]; dx, dy, o = {'r': (-1, 0, 'l'), 'l': (1, 0, 'r'), 'u': (0, 1, 'd')}[d]
        if net is None: ncx(a, b); continue
        e = (a + dx * stub, b + dy * stub); wire((a, b), e); lab(net, *e, o)
    return q
def bank(refs, x, y, dx=12.7, top=None, bot=None, flagit=False, cap=True):
    """Stützkondensatoren zwischen zwei Schienen"""
    n = len(refs); pads = parts.BYREF[refs[0]]['pads']; a, b = pads['1'][0], pads['2'][0]
    for i, r in enumerate(refs):
        q = part(r, x + i * dx, y); assert [parts.BYREF[r]['pads'][k][0] for k in '12'] == [a, b], r
        wire(q['1'], (x + i * dx, y - 5.08)); wire(q['2'], (x + i * dx, y + 5.08))
        if 0 < i < n - 1 or i == 0: dot(x + i * dx, y - 5.08)
        if 0 < i < n - 1: dot(x + i * dx, y + 5.08)
    wire((x - 2.54, y - 5.08), *[(x + i * dx, y - 5.08) for i in range(n)]); wire(*[(x + i * dx, y + 5.08) for i in range(n)])
    if n == 1: OUTS.pop(next(i for i in range(len(OUTS) - 1, -1, -1) if OUTS[i].startswith('(junction')))
    lab(a, x - 2.54, y - 5.08, 'l'); pwr(b, x, y + 5.08)
    if n > 1: dot(x, y + 5.08); OUTS.pop()
    if flagit: flag(x + (n - 1) * dx, y - 5.08)

# =================================================================== Blätterteilung (A2, 594 x 420)
# ---- Randkontakt
frame('Randkontakt X100 zum Mainboard', 12, 12, 78, 106)
box('X100', 30, 58, 'X100')
text('Pin 2, 10, 12, 17-20, 24: auf der Originalplatine nicht\nweitergeführt. DAC-Daten kommen über X101 (x_core).', 14, 98.5, 1.3)
for i, n in enumerate(('3V3', '5V0', 'GND', 'AGND')):
    x = 86 + 12.7 * i
    if n in ('GND', 'AGND'): wire((x, 25.4), (x, 27.94)); flag(x, 25.4); pwr(n, x, 27.94)
    else: wire((x - 2, 27.94), (x, 27.94), (x, 25.4)); flag(x, 25.4); pwr(n, x - 2, 27.94)
q = part('JP6', 90, 45, 'SJ2'); end('GND', *q['1'], 'u'); end('AGND', *q['2'], 'd'); text('JP6 offen: GND und AGND treffen\nsich auf dem Mainboard (SW102).', 103, 42, 1.2)
frame('Versorgung, Masse', 80, 12, 136, 56)
# ---- X101, X103, MCLK
frame('Takt und DAC-Daten', 80, 58, 136, 106)
box('X101', 92, 72, 'HDR4'); box('X103', 116, 72, 'U.FL')
q = part('C35', 100, 90); q2 = part('R10', 100, 97.62); end('MCLK', *q['1'], 'u'); wire(q['2'], q2['1']); end('GND', *q2['2'], 'd'); lab('MCLK.RC', *q['2'], 'l')
text('X103: MCLK für den\nES9018 per Koaxkabel', 106, 83, 1.2)
# ---- Portexpander
frame('Portexpander', 12, 108, 136, 168)
box('IC104', 48, 140, 'PCA9554ABS3'); bank(['C131'], 80, 126)
q = part('R12', 102, 136); end('nRST.PCM4202', *q['1'], 'u'); end('GND', *q['2'], 'd')
q = part('R11', 122, 128); end('3V3', *q['1'], 'u'); end('RST.ES9018', *q['2'], 'd')
text('7-Bit-Adresse 0x3F (PCA9554A), 0x27 mit PCA9554\nReset der ADC aktiv niedrig, Reset des DAC aktiv hoch:\nR12 und R11 halten beide bis zum Start im Reset.', 74, 152, 1.3)
# ---- Betriebsart
frame('Betriebsart der ADC', 12, 170, 136, 206)
for i, r in enumerate(('JP1', 'JP2', 'JP3')):
    x = 26 + 26 * i; q = part(r, x, 188, 'SJ3', tx=-9); end('3V3', *q['3'], 'u'); end('GND', *q['1'], 'd'); lab(parts.BYREF[r]['pads']['2'][0], *q['2'], 'r')
text('Lötbrücken setzen (im Original offen):\n96 kHz Slave: FS0 = H, FS1 = L\nHochpass an: HPFD = L', 94, 182, 1.3)
# ---- Analogeingänge
frame('Analogeingänge: Eingangskarten und HF-Filter', 12, 208, 136, 408)
for k, (j, a, c, e) in enumerate((('J11', 'C41', 'C42', 'C40'), ('J12', 'C39', 'C36', 'C19'), ('J13', 'C47', 'C52', 'C46'), ('J14', 'C43', 'C44', 'C45'), ('J15', 'C51', 'C54', 'C50'), ('J16', 'C48', 'C53', 'C49'))):
    y = 230 + 30.48 * k; y = R2(round(y / 1.27) * 1.27); q = part(j, 26, y, 'IN-SLOT'); im, ip = q['1'], q['2']; nm, np_ = (parts.BYREF[j]['pads'][n][0] for n in '12')
    yt, yb = im[1] - 0, im[1] + 15.24
    # IN- Schiene oben, IN+ Schiene 7,62 darunter
    ym, yp = im[1], im[1] + 7.62
    x1, x2, x3 = 50.8, 68.58, 86.36
    q = part(c, x1, ym + 3.81, 'C_2o'); wire(im, (x1, ym), (x2, ym), (110, ym)); wire(ip, (40.64, ip[1]), (40.64, yp), (x1, yp), (x3, yp), (110, yp)); dot(x1, ym); dot(x1, yp)
    q = part(a, x2, ym - 3.81 - 2.54, 'C_2o'); wire(q['1'], (x2, ym)); dot(x2, ym); wire(q['2'], (x2 - 5.08, q['2'][1])); pwr('GND', x2 - 5.08, q['2'][1]) 
    q = part(e, x3, yp + 3.81); dot(x3, yp); pwr('GND', *q['2']); lab(nm, 110, ym, 'r'); lab(np_, 110, yp, 'r')
# ---- ADC
for k, n in enumerate((3, 2, 1)):
    a = parts.NAMES[n]; y0 = 12 + 98 * k; frame('ADC %d' % n, 140, y0, 330, y0 + 96)
    box('IC10%d' % n, 178, y0 + 46, 'PCM4202')
    for i, (c1, c2) in enumerate(((a[0], a[4]), (a[1], a[6]))): bank([c1, c2], 230 + 52 * i, y0 + 20)
    for i, c in enumerate((a[5], a[7])): bank([c], 230 + 52 * i, y0 + 45)
    for i, (c1, c2) in enumerate(((a[2], a[8]), (a[3], a[9]))): bank([c1, c2], 230 + 52 * i, y0 + 72)
# ---- ES9018
frame('DAC ES9018S', 334, 12, 582, 168)
box('IC105', 392, 78, 'ES9018S', skip=('6', '11', '18', '63', '31', '38', '43', '50'))
b = SYM['ES9018S']['pins']; ps = [(392 + b[n][1], R2(78 + b[n][2])) for n in ('6', '11', '18', '63', '31', '38', '43', '50')]
by = R2(ps[0][1] + G)
for i, (x, y) in enumerate(ps):
    wire((x, y), (x, by))
    if 0 < i < 7: dot(x, by)
wire(*[(x, by) for x, _ in ps]); pwr('AGND', ps[0][0], by)
put('TP', 'TP1', R2(350), R2(128), 'A.MUTE', 351.5, 124.5, 351.5, 126.5, board=False, bom=False); wire((350, 128), (350, 131)); lab('AUTOMUTE', 350, 131, 'd')
text('I2C-Adresse 0x90 (ADDR = GND)', 338, 150, 1.3)
for i, rs in enumerate((['C6', 'C16', 'C28', 'C29'], ['C23', 'C24', 'C26', 'C27'], ['C20', 'C21', 'C22', 'C25'], ['C31', 'C32', 'C34'], ['C30', 'C33'])): bank(rs, 478, 30 + 27 * i, 14)
# ---- Versorgungen DAC
frame('ES9018 digital: 3V3.NOHF und 1V2_DVCC', 334, 170, 582, 208)
def chain(fb, src, x, y, out):
    q = part(fb, x, y); end(src, *q['1'], 'u'); lab(out, *q['2'], 'd')
chain('FB201', '3V3', 346, 188, '3V3.NOHF'); bank(['C201'], 384, 190, flagit=True); box('U202', 426, 190, 'MCP1700-SOT89'); bank(['C202', 'C203'], 478, 190)
frame('ES9018 analog, Kern: 1V2_AVCC', 334, 210, 582, 262)
chain('FB202', '5V0', 346, 228, '5V0_1V2'); bank(['C204'], 384, 228, flagit=True)
q = part('JP5', 384, 249, 'SJ3_12', tx=-12); lab('5V0_1V2', *q['1'], 'l'); lab('EN_1V2', *q['2'], 'r'); end('AGND', *q['3'], 'd')
box('U201', 432, 228, 'TPS7A20xx'); bank(['C205', 'C206'], 486, 228)
q = part('R201', 530, 224); r = part('R202', 530, 231.62); end('1V2_AVCC', *q['1'], 'u'); lab('ADJ_1V2', *q['2'], 'l'); end('AGND', *r['2'], 'd')
text('JP5 ist in Kupfer auf 1-2 gebrückt (Regler ein).\nR201/R202 nur für einstellbare Regler, nicht bestücken.', 410, 246, 1.3)
frame('ES9018 analog: 3,3-V-Referenz und Puffer für AVCC_L und AVCC_R', 140, 308, 582, 408)
chain('FB203', '5V0', 152, 328, '5V0_F'); bank(['C207'], 182, 328, flagit=True)
box('U204', 226, 328, 'TPS7A20xx'); bank(['C208'], 272, 328)
q = part('R203', 300, 324); r = part('R204', 300, 331.62); end('REF_3V3', *q['1'], 'u'); lab('ADJ_REF', *q['2'], 'l'); end('AGND', *r['2'], 'd')
q = part('JP4', 164, 352, 'SJ3_12', tx=-12); lab('5V0_F', *q['1'], 'l'); lab('EN_REF', *q['2'], 'r'); end('AGND', *q['3'], 'd')
q = part('D201', 200, 348, 'LED', tx=3.4); r = part('R211', 200, 355.62); lab('REF_3V3', *q['2'], 'u'); lab('LED.K', *q['1'], 'l'); end('AGND', *r['2'], 'd')
box('X102', 226, 352, 'HDR4'); bank(['C211', 'C212'], 272, 354, flagit=True)
text('Kurzschlussbrücke X102 1-2 muss gesteckt sein (Versorgung des Puffers,\nhöchstens 5,5 V). JP4 ist in Kupfer auf 1-2 gebrückt.\nLED leuchtet durch die Bohrung zur Oberseite. R203/R204 nicht bestücken.', 146, 380, 1.3)
for i, (rr, c, nn) in enumerate((('R205', 'C209', 'REF_L'), ('R206', 'C210', 'REF_R'))):
    x = 338 + 32 * i; q = part(rr, x, 328); lab('REF_3V3', *q['1'], 'u'); r = part(c, x, 335.62); lab(nn, *q['2'], 'l'); end('AGND', *r['2'], 'd')
box('U203', 418, 330, 'OPA2365'); bank(['C213'], 470, 328); bank(['C214'], 510, 328)
for i, (a, b2, c, vr, av) in enumerate((('R207', 'R208', 'C215', 'I.1-VREF', '3V3_AVCC_L'), ('R209', 'R210', 'C216', 'I.2-VREF', '3V3_AVCC_R'))):
    x = 346 + 64 * i; y = 366; q = part(a, x, y); r = part(b2, x, y + 7.62); s = part(c, x + 14, y + 7.62); lab(av, *q['1'], 'u'); wire(q['2'], s['1']); dot(*q['2']); wire(s['1'], (x + 22, s['1'][1])); dot(*s['1']); lab(vr, x + 22, s['1'][1], 'r')
    end('AGND', *r['2'], 'd'); end('AGND', *s['2'], 'd')
text('Halbe AVCC als Bezug der I/V-Wandler\nauf den Ausgangskarten', 470, 366, 1.3)
# ---- Ausgangskarten
frame('I/V-Ausgangskarten', 334, 264, 582, 306)
for k in range(4): box('J%d' % (k + 1), 352 + 60 * k, 286, 'OUT-SLOT')
miss = set(parts.BYREF) - set(USED); assert not miss, miss

# =================================================================== Ausgabe
open(D + '/%s.kicad_sym' % LIB, 'w').write('(kicad_symbol_lib (version 20251024) (generator "forge_gen") (generator_version "10.0")\n' + '\n'.join(symdef(n) for n in SYM) + '\n)\n')
used = sorted(set(USED.values()) | {'TP', 'GND', 'AGND', '3V3', '5V0', 'PWR_FLAG'})
open(D + '/%s.kicad_sch' % NAME, 'w').write('(kicad_sch (version 20260306) (generator "eeschema") (generator_version "10.0") (uuid "%s") (paper "A2")\n(title_block (title "Forge ES9018/PCM4202 AD/DA V4.0 - Nachbau") (rev "4.0") (comment 1 "Original: Mark Duprau, CC BY-NC-SA 4.0"))\n(lib_symbols %s)\n%s\n(sheet_instances (path "/" (page "1")))\n(embedded_fonts no))\n' % (ROOT, '\n'.join(symdef(n, LIB + ':') for n in used), '\n'.join(OUTS)))
print('Schaltplan:', len(USED), 'Bauteile')
