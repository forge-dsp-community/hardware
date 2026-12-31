"""Schaltplan-Werkzeug der Nachbauten: Symbole, Bauteile, Leitungen, Rahmen. board.py zeichnet damit in schematic()."""
import uuid, os
G = 2.54; SYM = {}; ST = {}
def begin(B):
    """neuer Schaltplan"""
    ns = uuid.uuid5(uuid.NAMESPACE_URL, 'forge-nachbau/' + B.NAME)
    ST.update(B=B, uid=lambda s: str(uuid.uuid5(ns, s)), outs={'': []}, cur='', used={}, pc=0, cnt=0, sheets=[], by={p['ref']: p for p in B.PARTS}, syms={'': set()}, paper={'': getattr(B, 'PAPER', 'A3')}, gnd=set(), sup=set())
def sheet(name, title, paper='A3'):
    """neues Unterblatt; danach gezeichnete Teile landen dort"""
    ST['sheets'].append((name, title)); ST['outs'][name] = []; ST['syms'][name] = set(); ST['cur'] = name; ST['paper'][name] = paper
class _O:
    def append(s, t): ST['outs'][ST['cur']].append(t)
OUTS = _O(); uid = lambda s: ST['uid'](s)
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
def supply(name, kind=None):
    """Versorgungssymbol; kind 'gnd', 'agnd', 'pos', 'neg'"""
    if kind in ('gnd', 'agnd'): S('PWR_' + name, tri() + (ln((-.6, 1.6), (.6, 1.6), w=.15) if kind == 'agnd' else ''), {'1': (name, 0, 0, 'd', 'power_in', 0)}, '#PWR', True, True); ST['gnd'].add(name)
    elif kind == 'neg': S('PWR_' + name, ln((0, 0), (0, 1.6)) + ln((-1, 1.6), (1, 1.6), w=.4), {'1': (name, 0, 0, 'd', 'power_in', 0)}, '#PWR', True, True); ST['gnd'].add(name)
    else: S('PWR_' + name, ln((0, 0), (0, -1.6)) + ln((-1, -1.6), (1, -1.6), w=.4), {'1': (name, 0, 0, 'u', 'power_in', 0)}, '#PWR', True, True); ST['sup'].add(name)
tri = lambda: ln((0, 0), (0, 1.27)) + ln((-1.27, 1.27), (1.27, 1.27), (0, 2.54), (-1.27, 1.27))
I, O, PW, PO, BI, NC, PA = 'input', 'output', 'power_in', 'power_out', 'bidirectional', 'no_connect', 'passive'
S('PWR_FLAG', ln((0, 0), (0, -1.27), (-1, -1.9), (0, -2.54), (1, -1.9), (0, -1.27)), {'1': ('~', 0, 0, 'u', PO, 0)}, '#FLG', True, True)
def con(name, names, w=12.7, ref='X'): ic(name, [], [(str(i + 1), n) if not isinstance(n, tuple) else n for i, n in enumerate(names)], w, ref)
def symdef(n, pre=''):
    s = SYM[n]; o = '(symbol "%s%s"%s (pin_numbers%s) (pin_names (offset 0.6)%s) (exclude_from_sim no) (in_bom yes) (on_board yes)' % (pre, n, ' (power global)' if s['power'] else '', ' (hide yes)' if s['hide'] else '', ' (hide yes)' if s['hide'] else '')
    o += '(property "Reference" "%s" (at 0 5 0) %s)(property "Value" "%s" (at 0 -5 0) %s)(property "Footprint" "" (at 0 0 0) (hide yes) %s)(property "Datasheet" "" (at 0 0 0) (hide yes) %s)(property "Description" "" (at 0 0 0) (hide yes) %s)' % (s['ref'], fnt(), n, fnt(), fnt(), fnt(), fnt())
    o += '(symbol "%s_0_1" %s)(symbol "%s_1_1"' % (n, s['body'], n)
    un = s.get('units')
    if un:
        for k, (body, pins) in un.items():
            o += ')' if k == 1 else ''
            if k == 1: o = o[:o.rindex('(symbol "%s_1_1"' % n)]
            o += '(symbol "%s_%d_1" %s' % (n, k, body)
            for num, (nm, x, y, d, t, L) in pins.items(): o += '(pin %s line (at %g %g %d) (length %g) (name "%s" %s) (number "%s" %s))' % (t, x, -y, {'r': 0, 'l': 180, 'u': 90, 'd': 270}[d], L, nm, fnt(1.1), num, fnt(1.0))
            o += ')'
        return o + ')'
    for num, (nm, x, y, d, t, L) in s['pins'].items(): o += '(pin %s line (at %g %g %d) (length %g) (name "%s" %s) (number "%s" %s))' % (t, x, -y, {'r': 0, 'l': 180, 'u': 90, 'd': 270}[d], L, nm, fnt(1.1), num, fnt(1.0))
    return o + '))'
def u(): ST['cnt'] += 1; return uid('item%d' % ST['cnt'])
R2 = lambda v: round(round(v / 1.27) * 1.27, 4)          # alles auf dem 1,27-mm-Raster
def put(sym, ref, x, y, value, rx, ry, vx, vy, jr='left', jv='left', fp='', mpn='', dnp=False, board=True, bom=True, vis=True, ds='', rot=0, note='', rv=True, sz=1.27, unit=1, suid=None):
    o = '(symbol (lib_id "%s:%s") (at %g %g %d) (unit %d) (exclude_from_sim no) (in_bom %s) (on_board %s) (dnp %s) (uuid "%s")' % (ST['B'].LIB, sym, x, y, rot, unit, 'yes' if bom else 'no', 'yes' if board else 'no', 'yes' if dnp else 'no', suid or uid('sym' + ref))
    fa = 90 if rot % 180 else 0
    o += '(property "Reference" "%s" (at %g %g %d)%s %s)' % (ref, rx, ry, fa, '' if rv else ' (hide yes)', fnt(sz, jr))
    o += '(property "Value" "%s" (at %g %g %d)%s %s)(property "Footprint" "%s" (at %g %g 0) (hide yes) %s)(property "Datasheet" "%s" (at %g %g 0) (hide yes) %s)(property "Description" "%s" (at %g %g 0) (hide yes) %s)' % (value, vx, vy, fa, '' if vis else ' (hide yes)', fnt(1.1, jv), fp, x, y, fnt(), ds, x, y, fnt(), note, x, y, fnt())
    if not ref.startswith('#') and not ref.startswith('TP'): o += '(property "MPN" "%s" (at %g %g 0) (hide yes) %s)' % (mpn, x, y, fnt())
    ST['syms'][ST['cur']].add(sym)
    for n in SYM[sym]['pins']: o += '(pin "%s" (uuid "%s"))' % (n, uid(ref + 'pin' + n + ('' if unit == 1 else 'u%d' % unit)))
    OUTS.append(o + '(instances (project "%s" (path "/%s" (reference "%s") (unit %d)))))' % (ST['B'].NAME, uid('root') + ('/' + uid(ST['cur']) if ST['cur'] else ''), ref, unit))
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
    ST['pc'] += 1; dn = n in ST['gnd']; put('PWR_' + n, '#PWR%03d' % ST['pc'], R2(x), R2(y), n, x, y, x, y + (3.6 if dn else -2.7), '', '', rv=False)
def flag(x, y): ST['pc'] += 1; put('PWR_FLAG', '#FLG%03d' % ST['pc'], R2(x), R2(y), 'PWR_FLAG', x, y, x, y - 3.4, '', '', rv=False, vis=False)
def text(t, x, y, s=1.5, b=False, c=''): OUTS.append('(text "%s" (exclude_from_sim no) (at %g %g 0) (effects (font (size %g %g)%s%s) (justify left top)) (uuid "%s"))' % (t.replace('\n', '\\n'), x, y, s, s, ' (bold yes)' if b else '', c, u()))
def frame(t, x0, y0, x1, y1): OUTS.append('(rectangle (start %g %g) (end %g %g) (stroke (width 0.2) (type dash) (color 110 110 110 1)) (fill (type none)) (uuid "%s"))' % (x0, y0, x1, y1, u())); text(t, x0 + 1.5, y0 + 1.5, 2.2, True)
def end(n, x, y, d):
    """Netz am Leitungsende: Versorgung als Symbol, sonst Label"""
    if n in ST['gnd'] and d == 'd' or n in ST['sup'] and d == 'u': pwr(n, x, y)
    else: lab(n, x, y, d)
KIND = lambda p: p.get('sym') or {'R': 'R', 'F': 'FB', 'P': 'FB', 'D': 'LED'}.get(p['ref'][0]) or ('CP' if p.get('pol') else 'C')
def part(ref, x, y, sym=None, tx=None):
    """setzt ein Bauteil, liefert Pin -> (x, y)"""
    p = ST['by'][ref]; sym = sym or KIND(p); assert ref not in ST['used'], ref; p['sheet'] = ST['cur']; ST['used'][ref] = sym; x, y = R2(x), R2(y); f = 1
    if 'box' in SYM[sym]: t, bt = SYM[sym]['box']; k = (x, y + t - 3.4, x, y + t - 1.3, '', '')
    else: k = (x + (tx or 2.0), y - 1.0, x + (tx or 2.0), y + 1.1, 'left', 'left')
    put(sym, ref, x, y, p['value'], *k, fp=ST['B'].LIB + ':' + p['fp'], mpn=p['mpn'] if p['mpn'] != '-' else '', dnp=bool(p.get('dnp')), bom=not p.get('dnp') and not p.get('nobom'), sz=1.1 if 'box' not in SYM[sym] else 1.4)
    return {n: (R2(x + f * q[1]), R2(y + f * q[2])) for n, q in SYM[sym]['pins'].items()}
def hpart(ref, x, y, pin1='l', sym=None, below=False):
    """zweipoliges Teil waagerecht, Pin 1 links oder rechts"""
    p = ST['by'][ref]; sym = sym or KIND(p); assert ref not in ST['used'], ref; ST['used'][ref] = sym; p['sheet'] = ST['cur']; x, y = R2(x), R2(y)
    put(sym, ref, x, y, p['value'], x, y + (3.2 if below else -4.6), x, y + (4.9 if below else -2.8), '', '', fp=ST['B'].LIB + ':' + p['fp'], mpn=p['mpn'], dnp=bool(p.get('dnp')), bom=not p.get('dnp') and not p.get('nobom'), rot=90 if pin1 == 'l' else 270, sz=1.1)
    return {'1' if pin1 == 'l' else '2': (R2(x - 3.81), y), '2' if pin1 == 'l' else '1': (R2(x + 3.81), y)}
def opamp(name, secs, vp, vn):
    """mehrteiliger Operationsverstärker: secs = [(ausgang, minus, plus)], vp/vn = Versorgungspins (letzte Einheit)"""
    tri_ = ln((-5.08, -5.08), (-5.08, 5.08), (5.08, 0), (-5.08, -5.08), f='background') + ln((-4.4, -2.54), (-3.2, -2.54), w=.2) + ln((-3.8, -3.1), (-3.8, -1.98), w=.2) + ln((-4.4, 2.54), (-3.2, 2.54), w=.2)
    un = {i + 1: (tri_, {str(pl): ('~', -7.62, -2.54, 'r', I, G), str(mi): ('~', -7.62, 2.54, 'r', I, G), str(o): ('~', 7.62, 0, 'l', O, G)}) for i, (o, mi, pl) in enumerate(secs)}
    un[len(secs) + 1] = ('(text "%s" (at 0 0 0) (effects (font (size 1 1))))' % '', {str(vp): ('~', 0, -7.62, 'd', PW, 5.08), str(vn): ('~', 0, 7.62, 'u', PW, 5.08)}); un[len(secs) + 1] = (rc(-2.54, -2.54, 2.54, 2.54, 'background'), un[len(secs) + 1][1])
    S(name, '', {k: v for _, q in un.values() for k, v in q.items()}, 'IC'); SYM[name]['units'] = un
def unit(ref, sym, k, x, y):
    """ein Teil eines mehrteiligen Bausteins"""
    p = ST['by'][ref]; ST['used'][ref] = sym; p['sheet'] = ST['cur']; x, y = R2(x), R2(y); last = k == len(SYM[sym]['units'])
    put(sym, ref, x, y, p['value'], x + (3.2 if last else 1), y - (1 if last else 5.2), x + (3.2 if last else 1), y + (1 if last else -3.5), fp=ST['B'].LIB + ':' + p['fp'], mpn=p['mpn'], unit=k, suid=uid('sym' + ref + ('' if k == 1 else 'u%d' % k)), vis=not last or True)
    return {n: (R2(x + q[1]), R2(y + q[2])) for n, q in SYM[sym]['units'][k][1].items()}
def box(ref, x, y, sym, stub=G, skip=()):
    """IC/Stecker mit kurzen Anschlussleitungen und Netznamen"""
    q = part(ref, x, y, sym); p = ST['by'][ref]
    for n, (a, b) in q.items():
        if n in skip: continue
        net = p['nets'].get(n); d = SYM[sym]['pins'][n][3]; dx, dy, o = {'r': (-1, 0, 'l'), 'l': (1, 0, 'r'), 'u': (0, 1, 'd')}[d]
        if net is None: ncx(a, b); continue
        e = (a + dx * stub, b + dy * stub); wire((a, b), e); lab(net, *e, o)
    return q
def bank(refs, x, y, dx=12.7, top=None, bot=None, flagit=False, cap=True):
    """Stützkondensatoren zwischen zwei Schienen"""
    n = len(refs); pads = ST['by'][refs[0]]['nets']; a, b = pads['1'], pads['2']
    for i, r in enumerate(refs):
        q = part(r, x + i * dx, y); assert [ST['by'][r]['nets'][k] for k in '12'] == [a, b], r
        wire(q['1'], (x + i * dx, y - 5.08)); wire(q['2'], (x + i * dx, y + 5.08))
        if i < n - 1: dot(x + i * dx, y - 5.08)
        if 0 < i < n - 1: dot(x + i * dx, y + 5.08)
    wire((x - 2.54, y - 5.08), *[(x + i * dx, y - 5.08) for i in range(n)]); wire(*[(x + i * dx, y + 5.08) for i in range(n)])
    lab(a, x - 2.54, y - 5.08, 'l'); end(b, x, y + 5.08, 'd')
    if flagit: flag(x + (n - 1) * dx, y - 5.08)


def dump(D):
    B = ST['B']; miss = set(ST['by']) - set(ST['used']); assert not miss, miss
    allsym = sorted(set().union(*ST['syms'].values()))
    open(D + '/%s.kicad_sym' % B.LIB, 'w').write('(kicad_symbol_lib (version 20251024) (generator "forge_gen") (generator_version "10.0")\n' + '\n'.join(symdef(n) for n in allsym) + '\n)\n')
    ST['cur'] = ''
    for i, (n, t) in enumerate(ST['sheets']):
        x, y = 25.4 + 88.9 * (i % 4), 50.8 + 45.72 * (i // 4)
        OUTS.append('(sheet (at %g %g) (size 76.2 25.4) (stroke (width 0.2) (type solid)) (fill (color 0 0 0 0)) (uuid "%s") (property "Sheetname" "%s" (at %g %g 0) %s) (property "Sheetfile" "%s.kicad_sch" (at %g %g 0) %s) (instances (project "%s" (path "/%s" (page "%d")))))' % (x, y, uid(n), n, x, y - .8, fnt(1.8, 'left bottom'), n, x, y + 26.2, fnt(1.2, 'left top'), B.NAME, uid('root'), i + 2)); text(t, x + 3, y + 4, 1.6)
    for n, o in ST['outs'].items():
        open(D + '/%s.kicad_sch' % (n or B.NAME), 'w').write('(kicad_sch (version 20260306) (generator "eeschema") (generator_version "10.0") (uuid "%s") (paper "%s")\n(title_block (title "%s") (rev "%s") (comment 1 "Original: Mark Duprau, CC BY-NC-SA 4.0"))\n(lib_symbols %s)\n%s\n%s(embedded_fonts no))\n' % (
            uid('root') if not n else uid('file' + n), ST['paper'][n], B.TITLE + (' - ' + dict(ST['sheets'])[n].split('\n')[0] if n else ''), B.REV, '\n'.join(symdef(q, B.LIB + ':') for q in sorted(ST['syms'][n])), '\n'.join(o), '(sheet_instances (path "/" (page "1")))\n' if not n else ''))
    print('Schaltplan:', len(ST['used']), 'Bauteile')
