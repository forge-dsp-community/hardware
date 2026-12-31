// Grid router for UsbAudioPCB_NG (F, In2, B): negotiated congestion with exact clearances on a 0.05 mm grid.
//   g++ -O3 -march=native -o router router.cpp && ./router in.txt out.txt [stage file] [iterations] [seed]
// Nets with a plane (GND, GNDU, +3V3, +3V3U, XMOS.VDD) are done when each pad reaches a via inside the plane.
// Each net stays in the copper regions of its galvanic side (REGIONS in placement.py), vias where all four layers belong to it.
// Environment: MAXSTAGE=n stops after stage n, SKIP=n leaves stage n out (stage 1 is the mainboard side),
// DONE="net net" takes these nets as finished (partial rerouting, see keep.py).
// Stage file: one stage per line, net names separated by blanks; nets of a finished stage stay fixed. The rest is the last stage.
#include <bits/stdc++.h>
using namespace std;
const double G=0.05, X0=-20.5, Y0=-0.5, CLR=0.155, VR=0.25, DR=0.125, EDGE=0.305, HOLE=0.205;
const int NX=1720, NY=780, NL=3, NC=NX*NY; const int CLS=6; double HW[CLS]={0.075,0.15,0.2,0.25,0.1,0.25}; // last = via
const int VIA=CLS-1;
typedef vector<pair<double,double>> Poly;
struct Shape{int net;int mask;Poly p;double r;double cx,cy;double drill;bool npth;bool nc;int id;};
struct Seg{int l;double x1,y1,x2,y2;};
struct Net{string name;double w;int cls;vector<int> pads;bool plane=false;bool done=false;
  vector<vector<int>> paths; /*cells incl layer*/ vector<int> vias; bool fail=false; int nfail=0;};
map<int,Net> nets; vector<Shape> sh; vector<Shape> fixedCu; Poly edge;
struct Zone{int net;int layer;int prio;Poly p;}; vector<Zone> zones; struct Keep{int mask,tr,via;Poly p;}; vector<Keep> keeps;
static int16_t *own[CLS]; static uint8_t *occ[CLS]; static float *hist_; 
static vector<uint8_t> viaHoleBlk; static uint8_t *dom[CLS]; static map<int,int> sideOf; static int sideV[4096]; // copper regions of the two galvanic sides
static vector<int8_t> lay2; // In2 cost map
map<int,vector<uint8_t>> planeOK;
inline bool blk(int c,int cell,int nid){int o=own[c][cell];return(o&&o!=nid)||!(dom[c][cell]&sideV[nid]);}
inline int id(int l,int x,int y){return (l*NY+y)*NX+x;}
double segd(double px,double py,double x1,double y1,double x2,double y2){double dx=x2-x1,dy=y2-y1,L=dx*dx+dy*dy;double t=L==0?0:max(0.,min(1.,((px-x1)*dx+(py-y1)*dy)/L));return hypot(px-x1-t*dx,py-y1-t*dy);}
bool inside(const Poly&p,double x,double y){bool c=false;size_t n=p.size();for(size_t i=0,j=n-1;i<n;j=i++){if((p[i].second>y)!=(p[j].second>y)&&x<(p[j].first-p[i].first)*(y-p[i].second)/(p[j].second-p[i].second)+p[i].first)c=!c;}return c;}
double dpoly(const Poly&p,double x,double y,bool fill=true){if(p.size()==1)return hypot(x-p[0].first,y-p[0].second);if(p.size()==2)return segd(x,y,p[0].first,p[0].second,p[1].first,p[1].second);
  if(fill&&inside(p,x,y))return 0;double d=1e9;for(size_t i=0;i<p.size();i++){auto&a=p[i];auto&b=p[(i+1)%p.size()];d=min(d,segd(x,y,a.first,a.second,b.first,b.second));}return d;}
void stat(int c,int cell,int net){int16_t&o=own[c][cell];if(o==0)o=net;else if(o!=net)o=-1;}
template<class F> void around(const Poly&p,double r,F f){double a=1e9,b=1e9,c=-1e9,d=-1e9;for(auto&q:p){a=min(a,q.first);c=max(c,q.first);b=min(b,q.second);d=max(d,q.second);}
  int x0=max(0,(int)floor((a-r-X0)/G)),x1=min(NX-1,(int)ceil((c+r-X0)/G)),y0=max(0,(int)floor((b-r-Y0)/G)),y1=min(NY-1,(int)ceil((d+r-Y0)/G));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)f(x,y,X0+x*G,Y0+y*G);}
void addStatic(const Shape&s){double R=0.25+CLR+s.r+0.01;around(s.p,R,[&](int x,int y,double X,double Y){double d=dpoly(s.p,X,Y)-s.r;
   for(int l=0;l<NL;l++)if(s.mask>>l&1)for(int c=0;c<CLS;c++)if(d<HW[c]+CLR)stat(c,id(l,x,y),s.net);});
  if(s.drill>0){Poly q={{s.cx,s.cy}};double rr=s.drill/2+DR+0.255;around(q,rr,[&](int x,int y,double X,double Y){if(hypot(X-s.cx,Y-s.cy)<rr)viaHoleBlk[y*NX+x]=1;});}
  if(s.npth){Poly q={{s.cx,s.cy}};double rr=s.drill/2+HOLE+0.25;around(q,rr,[&](int x,int y,double X,double Y){double d=hypot(X-s.cx,Y-s.cy);for(int l=0;l<NL;l++)for(int c=0;c<CLS;c++)if(d<s.drill/2+HOLE+HW[c])own[c][id(l,x,y)]=-1;});}}
struct SegI{int l,x1,y1,x2,y2;};
vector<SegI> simp(const vector<int>&p){vector<SegI> o;size_t i=0;auto X=[&](int c){return c%NC%NX;};auto Y=[&](int c){return c%NC/NX;};
  while(i+1<p.size()){if(p[i]/NC!=p[i+1]/NC){i++;continue;}int dx=X(p[i+1])-X(p[i]),dy=Y(p[i+1])-Y(p[i]);size_t j=i+1;while(j+1<p.size()&&p[j+1]/NC==p[j]/NC&&X(p[j+1])-X(p[j])==dx&&Y(p[j+1])-Y(p[j])==dy)j++;
    o.push_back({p[i]/NC,X(p[i]),Y(p[i]),X(p[j]),Y(p[j])});i=j;}return o;}
// add/remove dynamic occupancy
void stamp(Net&n,int s){for(auto&p:n.paths)for(auto&g:simp(p)){double r=n.w/2;Poly q={{X0+g.x1*G,Y0+g.y1*G},{X0+g.x2*G,Y0+g.y2*G}};
    around(q,0.25+CLR+r,[&](int x,int y,double X,double Y){double d=dpoly(q,X,Y)-r;for(int c=0;c<CLS;c++)if(d<HW[c]+CLR)occ[c][id(g.l,x,y)]+=s;});}
  for(int v:n.vias){double vx=X0+(v%NX)*G,vy=Y0+(v/NX)*G;Poly q={{vx,vy}};around(q,0.25+CLR+VR,[&](int x,int y,double X,double Y){double d=hypot(X-vx,Y-vy)-VR;for(int l=0;l<NL;l++)for(int c=0;c<CLS;c++)if(d<HW[c]+CLR)occ[c][id(l,x,y)]+=s;});}}
int conflicts(Net&n){int k=0;for(auto&p:n.paths)for(int c:p)if(occ[n.cls][c])k++;for(int v:n.vias)for(int l=0;l<NL;l++)if(occ[VIA][l*NC+v])k++;return k;}
static vector<float> gs; static vector<int> par; static vector<int> stampv; static vector<uint8_t> dirv; int epoch=0; static vector<int> tgt,tgtS; int tep=0;
double pf=0.5;bool heat=true; double VIAC=30; double LC[3]={1.0,10.0,1.0}; mt19937 rng(1);
struct QN{float f;int c;bool operator<(const QN&o)const{return f>o.f;}};
const int DX[8]={1,1,0,-1,-1,-1,0,1},DY[8]={0,1,1,1,0,-1,-1,-1};
// pads -> cells
vector<int> padCells(const Shape&s){vector<int>o;Poly c={{s.cx,s.cy}};double mx=0;for(auto&q:s.p)mx=max(mx,hypot(q.first-s.cx,q.second-s.cy));
  double sh=0.06;around(s.p,0,[&](int x,int y,double X,double Y){if(inside(s.p,X,Y)&&dpoly(s.p,X,Y,false)>sh)for(int l=0;l<NL;l++)if(s.mask>>l&1)o.push_back(id(l,x,y));});return o;}
map<int,vector<int>> pcell; map<int,int> padIdx;
bool viaok(int nid,Net&n,int xy,const vector<int>&ov){if(viaHoleBlk[xy])return false;for(int l=0;l<NL;l++)if(blk(VIA,l*NC+xy,nid))return false;
  int vx=xy%NX,vy=xy/NX;for(int v:ov){int dx=v%NX-vx,dy=v/NX-vy;int d=dx*dx+dy*dy;if(d&&d<=101)return false;}return true;}
map<int,vector<int>> fixedVias,fixedCells;
set<int> stubVia; // pads that reach a via over hand-laid tracks
bool route(int nid,Net&n,bool hard){ // hard: no crossing of others
  n.paths.clear();n.vias.clear();n.fail=false;n.nfail=0;
  vector<int> tree;set<int> todo(n.pads.begin(),n.pads.end());vector<int> ov=fixedVias[nid];
  vector<uint8_t>*pl=n.plane?&planeOK[nid]:nullptr;
  vector<int> comp; // cells connected to plane
  if(n.plane){for(int v:ov)for(int l=0;l<NL;l+=2)comp.push_back(l*NC+v);
    
    // pads with a hole in the plane, pads holding a fixed via
    for(auto it=todo.begin();it!=todo.end();){Shape&s=sh[*it];bool ok=s.mask==7;if(!ok)for(int v:ov)if(dpoly(s.p,X0+(v%NX)*G,Y0+(v/NX)*G)<0.05)ok=true;
      if(stubVia.count(*it))ok=true;
      if(ok){auto&c=pcell[*it];comp.insert(comp.end(),c.begin(),c.end());it=todo.erase(it);}else++it;}}
  else{int first=*todo.begin();tree=pcell[first];todo.erase(first);}
  bool allok=true;
  vector<int> order(todo.begin(),todo.end());if(n.plane)shuffle(order.begin(),order.end(),rng);size_t oi=0;
  while(!todo.empty()){
    epoch++;tep++;priority_queue<QN> q;int bx0=1e9,by0=1e9,bx1=-1e9,by1=-1e9;int cur=-1;
    auto addT=[&](int c,int p){tgt[c]=p;tgtS[c]=tep;int x=c%NC%NX,y=c%NC/NX;bx0=min(bx0,x);bx1=max(bx1,x);by0=min(by0,y);by1=max(by1,y);};
    const vector<int>*src;
    if(n.plane){cur=order[oi++];src=&pcell[cur];for(int c:comp){tgt[c]=1<<20;tgtS[c]=tep;}bx0=-1;}
    else{src=&tree;for(int p:todo)for(int c:pcell[p])addT(c,p);}
    auto H=[&](int c)->float{if(n.plane)return 0;int x=c%NC%NX,y=c%NC/NX;int dx=max(0,max(bx0-x,x-bx1)),dy=max(0,max(by0-y,y-by1));int a=min(dx,dy),b=max(dx,dy);return b+0.414f*a;};
    int cx=0,cy=0;double pcx=0,pcy=0;if(n.plane){pcx=(sh[cur].cx-X0)/G;pcy=(sh[cur].cy-Y0)/G;}
    for(int c:*src){if(occ[n.cls][c]&&hard)continue;if(blk(n.cls,c,nid))continue;float g=0;if(n.plane)g=0.2*hypot(c%NC%NX-pcx,c%NC/NX-pcy);gs[c]=g;stampv[c]=epoch;par[c]=-1;dirv[c]=9;q.push({g+H(c),c});}
    int end=-1;long pops=0;bool endvia=false;
    while(!q.empty()){auto t=q.top();q.pop();int c=t.c;if(t.f>gs[c]+H(c)+1e-3)continue;pops++;
      if(tgtS[c]==tep){end=c;break;}
      int l=c/NC,xy=c%NC,x=xy%NX,y=xy/NX;int pd=dirv[c];
      if(n.plane&&l==0&&(*pl)[xy]==2&&!occ[n.cls][c]){int vn=NL*NC+xy;stampv[vn]=epoch;gs[vn]=gs[c];par[vn]=c;tgt[vn]=1<<21;tgtS[vn]=tep;q.push({gs[vn],vn});}
      else if(n.plane&&pd!=10&&(*pl)[xy]&&viaok(nid,n,xy,ov)){int oc=0;for(int k=0;k<NL;k++)oc+=occ[VIA][k*NC+xy];if(!hard||!oc){ // a via ends here: price as a virtual target
          float extra=VIAC*0.3+oc*pf*12+ (hist_[xy]+hist_[2*NC+xy])*3; // approx: accept via at once if cheap, else keep it as a candidate
          int vn=NL*NC+xy;if(stampv[vn]!=epoch||gs[c]+extra<gs[vn]){stampv[vn]=epoch;gs[vn]=gs[c]+extra;par[vn]=c;tgt[vn]=1<<21;tgtS[vn]=tep;q.push({gs[vn],vn});}}}
      if(c>=NL*NC)continue;
      for(int d=0;d<8;d++){if(pd<8){int dd=abs(pd-d);dd=min(dd,8-dd);if(dd>2)continue;}int nx=x+DX[d],ny=y+DY[d];if(nx<1||ny<1||nx>=NX-1||ny>=NY-1)continue;int nc=id(l,nx,ny);if(blk(n.cls,nc,nid))continue;int oc=occ[n.cls][nc];if(hard&&oc)continue;
        if(l==1&&lay2[ny*NX+nx]<0)continue; if(l!=1&&lay2[ny*NX+nx]==-2&&l==0&&false)continue;
        float len=(d&1)?1.4142f:1.f;float cst=len*LC[l]*(l==1&&sideV[nid]==2?4:1)*(1+hist_[nc])*(1+pf*oc);if(pd<8&&pd!=d){int dd=abs(pd-d);dd=min(dd,8-dd);cst+=dd==1?0.6f:4.f;}
        float g=gs[c]+cst;if(stampv[nc]!=epoch||g<gs[nc]-1e-4){stampv[nc]=epoch;gs[nc]=g;par[nc]=c;dirv[nc]=d;q.push({g+H(nc),nc});}}
      if(pd!=10&&!n.plane||pd!=10&&n.plane){int voc=-1;for(int nl=0;nl<NL;nl++)if(nl!=l){int nc=nl*NC+xy;if(blk(n.cls,nc,nid))continue;if(nl==1&&lay2[xy]<0)continue;
          if(voc<0){if(!viaok(nid,n,xy,ov))break;voc=0;for(int k=0;k<NL;k++)voc+=occ[VIA][k*NC+xy];}if(hard&&voc)break;
          float g=gs[c]+VIAC*(1+pf*voc*0.4f)+(hist_[xy]+hist_[NC+xy]+hist_[2*NC+xy])*4;if(stampv[nc]!=epoch||g<gs[nc]-1e-4){stampv[nc]=epoch;gs[nc]=g;par[nc]=c;dirv[nc]=10;q.push({g+H(nc),nc});}}}
    }
    if(end<0){allok=false;n.nfail++;if(n.plane){if(hard||pf>30)fprintf(stderr,"no via for %s near %.2f %.2f\n",n.name.c_str(),sh[cur].cx,sh[cur].cy);todo.erase(cur);continue;}
      // skip one pad: drop the pad nearest... treat all remaining as failed
      n.nfail+=todo.size()-1;break;}
    vector<int> path;int c=end;if(c>=NL*NC){int xy=c-NL*NC;c=par[c];if((*pl)[xy]==2&&c/NC==0)comp.push_back(xy);else{n.vias.push_back(xy);ov.push_back(xy);for(int k=0;k<NL;k+=2)comp.push_back(k*NC+xy);}}
    int tp=tgt[end];while(c>=0){path.push_back(c);c=par[c];}reverse(path.begin(),path.end());
    for(size_t i=0;i+1<path.size();i++)if(path[i]/NC!=path[i+1]/NC){int xy=path[i]%NC;if(find(n.vias.begin(),n.vias.end(),xy)==n.vias.end()){n.vias.push_back(xy);ov.push_back(xy);}}
    n.paths.push_back(path);
    if(n.plane){comp.insert(comp.end(),path.begin(),path.end());auto&pc=pcell[cur];comp.insert(comp.end(),pc.begin(),pc.end());todo.erase(cur);}
    else{tree.insert(tree.end(),path.begin(),path.end());auto&pc=pcell[tp];tree.insert(tree.end(),pc.begin(),pc.end());todo.erase(tp);}
  }
  n.fail=!allok;return allok;}
int main(int ac,char**av){ifstream f(av[1]);string t;Shape*last=nullptr;Zone*lz=nullptr;Keep*lk=nullptr,*lr=nullptr;vector<Keep> regs;
  auto rp=[&](Poly&p){int k;f>>k;p.resize(k);for(auto&q:p)f>>q.first>>q.second;};
  while(f>>t){if(t=="N"){int i;double w;string s;f>>i>>w>>s;Net n;n.name=s;n.w=w;n.cls=0;for(int c=0;c<VIA;c++)if(fabs(HW[c]-w/2)<1e-6)n.cls=c;nets[i]=n;}
    else if(t=="E")rp(edge);else if(t=="P"){Shape s;int np,nc;f>>s.id>>s.net>>s.mask>>s.cx>>s.cy>>s.drill>>np>>nc;s.npth=np;s.nc=nc;s.r=0;sh.push_back(s);last=&sh.back();lz=nullptr;}
    else if(t=="S"){int i,s;f>>i>>s;sideV[i]=s;}
    else if(t=="R"){Keep k;f>>k.tr>>k.mask;k.via=0;regs.push_back(k);lr=&regs.back();}
    else if(t=="K"){Keep k;f>>k.mask>>k.tr>>k.via;keeps.push_back(k);lk=&keeps.back();}
    else if(t=="O"){Poly p;rp(p);if(lr){lr->p=p;lr=nullptr;}else if(lk){lk->p=p;lk=nullptr;}else if(lz)lz->p=p;else last->p=p;}
    else if(t=="V"){Shape s;double x,y;f>>s.net>>x>>y;s.mask=7;s.cx=x;s.cy=y;s.p={{x,y}};s.r=VR;s.drill=0.25;s.npth=false;fixedCu.push_back(s);fixedVias[s.net].push_back((int)round((y-Y0)/G)*NX+(int)round((x-X0)/G));}
    else if(t=="T"){Shape s;int l;double a,b,c,d,w;f>>s.net>>l>>a>>b>>c>>d>>w;s.mask=1<<l;s.p={{a,b},{c,d}};s.r=w/2;s.drill=0;s.npth=false;s.cx=a;s.cy=b;fixedCu.push_back(s);}
    else if(t=="Z"){Zone z;string l;f>>z.net>>l>>z.prio;z.layer=l=="F.Cu"?0:l=="In2.Cu"?1:l=="B.Cu"?2:9;zones.push_back(z);lz=&zones.back();}}
  for(int c=0;c<CLS;c++){own[c]=(int16_t*)calloc(NL*NC,2);occ[c]=(uint8_t*)calloc(NL*NC,1);}hist_=(float*)calloc((NL+1)*NC,4);
  for(int c=0;c<CLS;c++){dom[c]=(uint8_t*)calloc(NL*NC,1);}
  {vector<uint8_t> in1(NC,0);for(auto&r:regs)around(r.p,0,[&](int x,int y,double X,double Y){if(!inside(r.p,X,Y))return;double d=dpoly(r.p,X,Y,false);
     // the In2 plane of the mainboard side stays free of tracks
     if(r.mask==3){if(d>=VR)in1[y*NX+x]|=r.tr;}else for(int c=0;c<CLS;c++)if(d>=HW[c]&&!(r.mask==1&&r.tr==2&&c<VIA))dom[c][id(r.mask,x,y)]|=r.tr;});
   for(int i=0;i<NC;i++)for(int l=0;l<NL;l++)dom[VIA][l*NC+i]&=in1[i];}
  viaHoleBlk.assign(NC,0);lay2.assign(NC,0);gs.resize((NL+1)*NC);par.resize((NL+1)*NC);stampv.assign((NL+1)*NC,0);dirv.resize((NL+1)*NC);tgt.resize((NL+1)*NC);tgtS.assign((NL+1)*NC,0);
  for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){double X=X0+x*G,Y=Y0+y*G;bool in=inside(edge,X,Y);double d=in?dpoly(edge,X,Y,false):0;for(int c=0;c<CLS;c++)if(d<EDGE+HW[c])for(int l=0;l<NL;l++)own[c][id(l,x,y)]=-1;}
  map<string,int> byname;for(auto&kv:nets)byname[kv.second.name]=kv.first;
  for(auto&s:sh)addStatic(s);for(auto&s:fixedCu)addStatic(s);
  for(auto&k:keeps)around(k.p,0.26,[&](int x,int y,double X,double Y){double d=dpoly(k.p,X,Y);for(int l=0;l<NL;l++)if(k.mask>>l&1){if(k.tr==1)for(int q=0;q<VIA;q++)if(d<HW[q])own[q][id(l,x,y)]=-1;if(k.via&&d<VR){int16_t&o=own[VIA][id(l,x,y)];int g=byname["XMOS.VDD"];o=k.mask==7&&(o==0||o==g)?g:-1;}}});
  // a pour on F (the +3V3 bridge) must not be perforated by foreign vias
  for(auto&z:zones)if(z.layer==0&&false)around(z.p,0.26,[&](int x,int y,double X,double Y){if(dpoly(z.p,X,Y)<VR)stat(VIA,id(0,x,y),z.net);});
  // no vias in or at soldered pads (solder would run into the hole), except thermal pads
  for(auto&s:sh)if(s.mask!=7&&!s.npth){double a=0;for(size_t i=0,j=s.p.size()-1;i<s.p.size();j=i++)a+=(s.p[j].first+s.p[i].first)*(s.p[j].second-s.p[i].second)/2;
    if(fabs(a)<4.)around(s.p,0.27,[&](int x,int y,double X,double Y){if(dpoly(s.p,X,Y)<0.27)viaHoleBlk[y*NX+x]=1;});}
  for(auto&s:fixedCu)if(s.p.size()==2)around(s.p,0,[&](int x,int y,double X,double Y){if(dpoly(s.p,X,Y)<0.05)for(int l=0;l<NL;l++)if(s.mask>>l&1)fixedCells[s.net].push_back(id(l,x,y));});
  set<int> fx;if(getenv("DONE")){stringstream ds(getenv("DONE"));string w;while(ds>>w)for(auto&kv:nets)if(kv.second.name==w)fx.insert(kv.first);}for(auto&s:fixedCu)if(s.p.size()==2&&(nets[s.net].name.compare(0,4,"USB.")==0||nets[s.net].name.compare(0,4,"HUB.")==0))fx.insert(s.net);
  for(auto&kv:nets){auto&n=kv.second;for(auto&z:zones)if(z.net==kv.first&&(z.layer==9||z.layer==1))n.plane=true;}
  for(auto&kv:nets)if(kv.second.plane)planeOK[kv.first].assign(NC,0);
  for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){double X=X0+x*G,Y=Y0+y*G;for(auto&z:zones){if(z.layer==0){if(nets[z.net].plane&&inside(z.p,X,Y)&&dpoly(z.p,X,Y,false)>0.3)planeOK[z.net][y*NX+x]=2;continue;}
      if(!inside(z.p,X,Y))continue;if(z.layer==9)planeOK[z.net][y*NX+x]=1;else{bool top=dpoly(z.p,X,Y,false)>0.4;for(auto&w:zones)if(w.layer==z.layer&&w.prio>z.prio&&dpoly(w.p,X,Y)<0.4)top=false;if(top&&!planeOK[z.net][y*NX+x])planeOK[z.net][y*NX+x]=1;const string&nm=nets[z.net].name;if((nm=="GND"||nm=="GNDU"||nm=="XMOS.VDD")&&lay2[y*NX+x]==0)lay2[y*NX+x]=-1;}}}
  for(size_t i=0;i<sh.size();i++){if(sh[i].net>0&&!sh[i].nc&&!fx.count(sh[i].net)){nets[sh[i].net].pads.push_back(i);}pcell[i]=padCells(sh[i]);}
  // hand-laid (or kept) copper extends the pads it touches
  {vector<Shape*> fc;for(auto&c:fixedCu)fc.push_back(&c);auto touch=[&](Shape*a,Shape*b){if(a->net!=b->net||!(a->mask&b->mask))return false;
      for(auto&q:a->p)if(dpoly(b->p,q.first,q.second)<0.05)return true;for(auto&q:b->p)if(dpoly(a->p,q.first,q.second)<0.05)return true;return false;};
    for(size_t i=0;i<sh.size();i++)if(sh[i].net>0&&!sh[i].nc&&!fx.count(sh[i].net)){vector<Shape*> st={&sh[i]};set<Shape*> seen;while(!st.empty()){Shape*a=st.back();st.pop_back();
        for(auto*c:fc)if(c->net==sh[i].net&&!seen.count(c)&&touch(a,c)){seen.insert(c);st.push_back(c);
          if(c->p.size()==1){stubVia.insert(i);int v=(int)round((c->cy-Y0)/G)*NX+(int)round((c->cx-X0)/G);for(int l=0;l<NL;l++)pcell[i].push_back(l*NC+v);}
          else around(c->p,0,[&](int x,int y,double X,double Y){if(dpoly(c->p,X,Y)<0.05)for(int l=0;l<NL;l++)if(c->mask>>l&1)pcell[i].push_back(id(l,x,y));});}}}}
  vector<vector<int>> stages;set<int> seen;
  if(ac>3){ifstream g(av[3]);string line;while(getline(g,line)){stringstream ss(line);string w;vector<int> st;while(ss>>w){if(!byname.count(w)){fprintf(stderr,"unknown net %s\n",w.c_str());continue;}int i=byname[w];if(nets[i].pads.size()>1){st.push_back(i);seen.insert(i);}}if(st.size())stages.push_back(st);}}
  vector<int> rest;for(auto&kv:nets)if(!seen.count(kv.first)&&(kv.second.pads.size()>1||(kv.second.plane&&kv.second.pads.size())))rest.push_back(kv.first);stages.push_back(rest);
  int IT=ac>4?atoi(av[4]):60;if(ac>5)rng.seed(atoi(av[5]));
  ofstream o(av[2]);int totalfail=0;
  for(size_t si=0;si<stages.size();si++){if(getenv("SKIP")&&si==atoi(getenv("SKIP")))continue;if(getenv("MAXSTAGE")&&si>atoi(getenv("MAXSTAGE")))break;auto&st=stages[si];memset(hist_,0,sizeof(float)*(NL+1)*NC);
    if(si==stages.size()-1)for(auto&k:keeps)if(k.tr==2)around(k.p,0,[&](int x,int y,double X,double Y){if(inside(k.p,X,Y))for(int l=0;l<NL;l++)if(k.mask>>l&1)for(int q=0;q<VIA;q++){int16_t&o=own[q][id(l,x,y)];int g=byname["GNDU"];o=(o==0||o==g)?g:-1;}});
    int best=1e9;map<int,Net> bestn;auto T0=chrono::steady_clock::now();pf=0.4;
    for(int it=0;it<IT;it++){shuffle(st.begin(),st.end(),rng);int rer=0;
      for(int i:st){Net&n=nets[i];if(it>0){stamp(n,-1);if(it>8&&(!heat||it<25&&it>14)&&conflicts(n)==0){stamp(n,1);continue;}}rer++;
        // own occupancy removed: route against the others
        if(it==0){}route(i,n,false);stamp(n,1);}
      // conflicts: own stamp counts once -> check occ>1
      int bad=0,fails=0;string names;for(int i:st){Net&n=nets[i];stamp(n,-1);int k=conflicts(n);if(k){bad++;names+=n.name+" ";for(auto&p:n.paths)for(int c:p)if(occ[n.cls][c])hist_[c]+=0.3f;for(int v:n.vias)for(int l=0;l<NL;l++)if(occ[VIA][l*NC+v])hist_[l*NC+v]+=0.5f;}stamp(n,1);fails+=n.nfail;}
      if(bad+fails*2<best){best=bad+fails*2;bestn.clear();for(int i:st)bestn[i]=nets[i];}
      double el=chrono::duration<double>(chrono::steady_clock::now()-T0).count();
      if(it%5==0||!bad||it==IT-1)fprintf(stderr,"stage %zu it %d rerouted %d conflicts %d fails %d pf %.2f %.0fs %s\n",si,it,rer,bad,fails,pf,el,names.substr(0,220).c_str());
      if(!bad&&it>0)break;if(!bad&&it==0)break;pf=min(pf*1.18,60.);if(it>25&&(it-25)%45==0)pf=2; // stuck: loosen everything once
      heat=pf<20;
      // nets in conflict must be rerouted: conflicts() above sees own stamp too, so nets with foreign overlap only
    }
    for(int i:st){stamp(nets[i],-1);}for(int i:st){nets[i]=bestn[i];}for(int i:st)stamp(nets[i],1);
    // hard clean-up: conflicting nets are taken out and laid again without overlap
    vector<int> cf;for(int i:st){stamp(nets[i],-1);if(conflicts(nets[i])){nets[i].paths.clear();nets[i].vias.clear();cf.push_back(i);}else stamp(nets[i],1);}
    for(int i:cf){route(i,nets[i],true);stamp(nets[i],1);}
    for(int i:st){Net&n=nets[i];if(n.nfail){totalfail+=n.nfail;fprintf(stderr,"OPEN %s %d\n",n.name.c_str(),n.nfail);}
      stamp(n,-1);for(auto&p:n.paths)for(auto&g:simp(p)){Shape s;s.net=i;s.mask=1<<g.l;s.p={{X0+g.x1*G,Y0+g.y1*G},{X0+g.x2*G,Y0+g.y2*G}};s.r=n.w/2;s.drill=0;s.npth=false;s.cx=s.cy=0;addStatic(s);o<<"T "<<n.name<<" "<<g.l<<" "<<s.p[0].first<<" "<<s.p[0].second<<" "<<s.p[1].first<<" "<<s.p[1].second<<" "<<n.w<<"\n";}
      for(int v:n.vias){Shape s;s.net=i;s.mask=7;s.cx=X0+(v%NX)*G;s.cy=Y0+(v/NX)*G;s.p={{s.cx,s.cy}};s.r=VR;s.drill=0.25;s.npth=false;addStatic(s);o<<"V "<<n.name<<" "<<s.cx<<" "<<s.cy<<"\n";}}
  }
  // ground vias through the pours of F and B, one per 2.5 mm where there is room
  int k=0;for(const char*gn:{"GNDU","GND"}){int g=byname[gn];vector<int> sv=fixedVias[g];sv.insert(sv.end(),nets[g].vias.begin(),nets[g].vias.end());
  for(int y=4;y<NY;y+=10)for(int x=4;x<NX;x+=10){int c=y*NX+x;if(!planeOK[g][c]||!viaok(g,nets[g],c,sv))continue;double X=X0+x*G,Y=Y0+y*G;bool bad=false;
    for(auto&z:zones)if(z.layer==1&&nets[z.net].name.compare(0,3,"GND")&&(nets[z.net].name=="XMOS.VDD"?dpoly(z.p,X,Y)<0.6:dpoly(z.p,X,Y,false)<0.7))bad=true;
    for(int v:sv)if(hypot(v%NX-x,v/NX-y)<50)bad=true;if(bad)continue;
    o<<"V "<<gn<<" "<<X<<" "<<Y<<"\n";sv.push_back(c);k++;}}
  fprintf(stderr,"stitching vias %d\n",k);
  fprintf(stderr,"open connections: %d\n",totalfail);}
