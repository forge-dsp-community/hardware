# Routes only what changed: takes the stored result, drops the copper that no longer fits (and the nets named), adds the rest to
# the router input as fixed copper and prints the finished nets for DONE=. Needs shapely.
#   python3 tools/router/export.py old_board.kicad_pcb old_in.txt        (board before the change)
#   python3 tools/router/export.py new_board.kicad_pcb in.txt            (after gen_pcb.py and route_fixed.py)
#   D=$(python3 tools/router/keep.py tools/router/result.txt old_in.txt in.txt in2.txt NET ...)
#   DONE="$D" SKIP=1 ./router in2.txt new.txt tools/router/stages.txt 60 <seed>
#   cat in2_kept.txt new.txt > tools/router/result.txt                   (then tools/build.sh)
import os,sys,math
sys.path.insert(0, __import__('os').path.dirname(__file__) + '/..')
from placement import side
RIP=set(sys.argv[5:])
def pads(f):
    names={};P=[];last=None
    for l in open(f):
        q=l.split()
        if q[0]=='N': names[int(q[1])]=q[3]
        elif q[0]=='P': last=dict(net=int(q[2]),mask=int(q[3]),x=float(q[4]),y=float(q[5]))
        elif q[0]=='O' and last:
            v=list(map(float,q[2:])); last['p']=list(zip(v[::2],v[1::2])); P.append(last); last=None
        elif last is None: pass
        if q[0] not in('P','O'): last=None
    for p in P: p['n']=names.get(p['net'],'-')
    return names,P
from shapely.geometry import Polygon,LineString,Point,box
_,A=pads(sys.argv[2]); names,B=pads(sys.argv[3])
key=lambda p:(p['n'],p['mask'],round(p['x'],2),round(p['y'],2))
sa={key(p) for p in A}; sb={key(p) for p in B}
gone=[p for p in A if key(p) not in sb]; new=[p for p in B if key(p) not in sa]
def fixed(f): return {l for l in open(f) if l[0] in 'TV'}
def shape(q): 
    if q[0]=='V': return Point(float(q[2]),float(q[3])).buffer(.25),7
    a=list(map(float,q[3:8])); return (LineString([a[:2],a[2:4]]) if a[:2]!=a[2:4] else Point(a[:2])).buffer(a[4]/2),1<<int(q[2])
print('gone',len(gone),'new',len(new),file=sys.stderr)
for p in gone+new: p['g']=Polygon(p['p'])
oldname={k:v for k,v in _.items()}
was={' '.join([l.split()[0],oldname[int(l.split()[1])]]+l.split()[2:]) for l in fixed(sys.argv[2])}
for l in fixed(sys.argv[3]):
    q=l.split()
    if ' '.join([q[0],names[int(q[1])]]+q[2:]) not in was:
        g,m=shape(q); new.append(dict(n=names[int(q[1])],mask=m,g=g))
BOX=[float(v) for v in os.environ.get('BOX','').split(',') if v]         # x0,y0,x1,y1: drop the plane nets' copper in there
it=[]
for l in open(sys.argv[1]):
    q=l.split()
    if q[0]=='V': g=Point(float(q[2]),float(q[3])).buffer(.25);m=7
    else:
        a=list(map(float,q[3:8])); g=LineString([a[:2],a[2:4]]).buffer(a[4]/2) if a[:2]!=a[2:4] else Point(a[:2]).buffer(a[4]/2); m=1<<int(q[2])
    it.append((l,q,g,m))
PL={'GND','GNDU','+3V3','+3V3U','XMOS.VDD'}
drop=set();rip=set(RIP)
for i,(l,q,g,m) in enumerate(it):
    for p in new:
        if p['mask']&m and p['n']!=q[1] and g.distance(p['g'])<.155 or (q[0]=='V' and p['mask']!=7 and Point(g.centroid).distance(p['g'])<.27):
            if q[1] in PL: drop.add(i)
            else: rip.add(q[1])
    if BOX and q[1] in PL and side(q[1])=='USB' and g.intersects(box(*BOX)): drop.add(i)
    if q[1] in PL and q[0]=='T' and side(q[1])=='USB':
        for p in gone:
            if p['mask']&m and p['n']==q[1] and any(p['g'].distance(Point(float(q[k]),float(q[k+1])))<.05 for k in(3,5)): drop.add(i)
# copper of a plane net that no longer reaches a via or a plated hole goes too
while True:
    n0=len(drop)
    for net in ('GNDU','+3V3U','XMOS.VDD'):
        I=[i for i,x in enumerate(it) if x[1][1]==net and i not in drop]
        N=[('i',i,it[i][2],it[i][3],it[i][1][0]=='V') for i in I]+[('p',k,Polygon(p['p']),p['mask'],p['mask']==7) for k,p in enumerate(B) if p['n']==net]
        par=list(range(len(N)))
        def fd(a):
            while par[a]!=a: par[a]=par[par[a]];a=par[a]
            return a
        for a in range(len(N)):
            for b in range(a):
                if N[a][3]&N[b][3] and N[a][2].distance(N[b][2])<.001: par[fd(a)]=fd(b)
        good={fd(a) for a in range(len(N)) if N[a][4]}
        for a in range(len(N)):
            if N[a][0]=='i' and fd(a) not in good: drop.add(N[a][1])
        # supply vias without a pad or track
        if net[0]!='G':
            for a in range(len(N)):
                if N[a][0]=='i' and N[a][4] and N[a][1] not in drop and not any(b!=a and not N[b][4] and N[a][2].intersects(N[b][2]) and not(N[b][0]=='i' and N[b][1] in drop) for b in range(len(N))): drop.add(N[a][1])
        # loose ends: a track end that touches nothing else
        for a in range(len(N)):
            if N[a][0]=='i' and not N[a][4] and N[a][1] not in drop:
                q=it[N[a][1]][1]
                for k in (3,5):
                    P=Point(float(q[k]),float(q[k+1]))
                    if not any(b!=a and N[a][3]&N[b][3] and N[b][2].distance(P)<.02 and not(N[b][0]=='i' and N[b][1] in drop) for b in range(len(N))): drop.add(N[a][1])
    if len(drop)==n0: break
kept=[x for i,x in enumerate(it) if i not in drop and x[1][1] not in rip]
ids={v:k for k,v in names.items()}
open(sys.argv[4].replace('.txt','_kept.txt'),'w').writelines(x[0] for x in kept)
o=open(sys.argv[3]).read()
for l,q,g,m in kept: o+=' '.join([q[0],str(ids[q[1]])]+q[2:])+'\n'
open(sys.argv[4],'w').write(o)
print('ripped',sorted(rip),'dropped plane items',len(drop),file=sys.stderr)
print(' '.join(sorted({x[1][1] for x in kept}-PL)))
