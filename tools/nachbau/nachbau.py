#!/usr/bin/env python3
"""Baut einen Nachbau aus <Projektordner>/tools/board.py: Footprints, Schaltplan, Layout.   nachbau.py <Projektordner> [layout]
   'layout' liest die Originalbilder (FORGE_PCBS = Ordner von bitbucket.org/forge-dsp/pcbs) und schreibt tools/layout.json."""
import sys, os, json, re
D = os.path.abspath(sys.argv[1]); sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), D + '/tools']; sys.dont_write_bytecode = True
import board as B, fp, sch
refs = [p['ref'] for p in B.PARTS]; assert len(refs) == len(set(refs)), [r for r in refs if refs.count(r) > 1]
for p in B.PARTS: assert set(p['nets']) == {q['num'] for q in fp.FPS[p['fp']]['pads'] if q['num']}, (p['ref'], set(p['nets']) ^ {q['num'] for q in fp.FPS[p['fp']]['pads'] if q['num']})
if os.path.exists(D + '/tools/modelle.py'): import modelle; modelle.write(D + '/' + B.LIB + '.3dshapes')
fp.write(D + '/' + B.LIB + '.pretty', {p['fp'] for p in B.PARTS})
for k, e, t in (('fp', 'pretty', 'fp_lib_table'), ('sym', 'kicad_sym', 'sym_lib_table')):
    open(D + '/%s-lib-table' % k, 'w').write('(%s\n  (version 7)\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.%s")(options "")(descr "%s"))\n)\n' % (t, B.LIB, B.LIB, e, B.TITLE))
if len(sys.argv) > 2:
    from rek import Rek; import match, layout
    r = Rek(os.environ['FORGE_PCBS'] + '/' + B.SRC, B.PREFIX, B.LAYERS, B.ORG, **getattr(B, 'REK', {})); getattr(B, 'fix', lambda r: None)(r)
    Q = match.original(B.PARTS); ok, M, I = match.solve(r, Q, **getattr(B, 'SOLVE', {})); assert ok or 'force' in sys.argv, 'Netze passen nicht zum Original'
    alle, B.PARTS = B.PARTS, Q; L = layout.Layout(B, r, I, B.SIZE); lagen = [a for a in sys.argv if a.endswith('.Cu')]; J = L.run(lagen, json.load(open(D + '/tools/layout.json')) if lagen else None); J['pos'] = {p['ref']: p['at'] for p in Q}; B.PARTS = alle
    print('Vias', len(J['vias']), 'Netze ohne Bauteil', sorted({v['net'] for v in J['vias'] if v['net'].startswith('N$')}))
    s = json.dumps(J, indent=0); open(D + '/tools/layout.json', 'w').write(re.sub(r'\n(?![{}\]"])', '', s))
sch.begin(B)
if hasattr(B, 'schematic'): B.schematic(sch); sch.dump(D)
json.dump({p['ref']: [p.get('sheet', ''), {k: v[0] for k, v in sch.SYM[sch.ST['used'][p['ref']]]['pins'].items()}] for p in B.PARTS}, open(D + '/tools/.sheets.json', 'w'))
