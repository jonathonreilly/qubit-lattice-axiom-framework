// Exact integer walk counts on the two-colour projected graph G over Z^4.
// Geometry from the lane text (Carbon/Neon four colours; rows 2116, 2159, 2165, 2166):
//   colour of the positive i-link at z = i XOR XOR_j (z_j mod 2) J(i XOR j), J=(0,2,3,1);
//   selected colours {0,1}; nodes = selected links; an arc = a plaquette directed from one
//   selected side to the other; mark of an arc = its two complementary sides (mod 2).
// Modes:
//   marked RMAX   : per arc class a: D(a,r)=#{ordered pairs of r-transition nonbacktracking
//                   paths from a with the same end arc and the same mark}, r<=RMAX, and
//                   N0(a,n)=#closed cyclically nonbacktracking words of length n rooted at
//                   a with zero mark, n<=2*RMAX. Marks are compared through a fixed 64-bit
//                   XOR hash: equal marks always give equal keys, so every printed number
//                   is an upper bound for the exact count (equal unless a hash collision).
//   ord NMAX LMAX : per arc class a: C(a,n)=#closed words of length n rooted at a (no mark
//                   condition), n<=NMAX, and Dord(a,l), l<=LMAX. Exact.
//   hvec NCL      : per unselected link class: for every mark h, the vector over n<=NCL of
//                   R(h,n)=#closed words rooted at one of the 12 arcs through the link with
//                   mark h. Zero mark is detected exactly; other marks grouped by hash
//                   (merging can only increase a vector).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <map>
#include <set>
#include <unordered_map>
typedef uint64_t u64; typedef uint32_t u32;
static const int Jm[4]={0,2,3,1};
static const int OFF=16;
static inline u64 smix(u64 x){x+=0x9E3779B97F4A7C15ULL;x=(x^(x>>30))*0xBF58476D1CE4E5B9ULL;x=(x^(x>>27))*0x94D049BB133111EBULL;return x^(x>>31);}
struct Z4{int z[4];};
static inline int colour(const int*z,int i){int c=i;for(int j=0;j<4;j++) if(z[j]&1) c^=Jm[i^j];return c;}
static inline u32 lid(const int*z,int i){u32 s=0;for(int k=0;k<4;k++){int c=z[k]+OFF; if(c<0||c>31){fprintf(stderr,"range\n");exit(1);} s=(s<<5)|c;}return (s<<2)|i;}
static inline bool sel(const int*z,int i){return colour(z,i)<2;}
// per (parity class, axis): six plaquettes of the link
struct Ent{int plane; int bz[4]; int hz[4]; int hax; int uz[2][4]; int uax[2]; int oz[4]; int oax; int nsel;};
static Ent tab[16][4][6];
static int planeidx(int a,int b){static int t[4][4];static bool init=false;if(!init){int c=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){t[i][j]=t[j][i]=c++;}init=true;}return t[a][b];}
static void build(){
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){
    int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1;
    int cnt=0;
    for(int j=0;j<4;j++){ if(j==i)continue;
      for(int sh=0;sh<2;sh++){
        Ent&e=tab[pc][i][cnt++];
        int a=i<j?i:j,b=i<j?j:i;
        int bz[4];for(int k=0;k<4;k++)bz[k]=z[k]; if(sh)bz[j]-=1;
        e.plane=planeidx(a,b);
        // sides: (bz,a),(bz+ea,b),(bz+eb,a),(bz,b)
        int sz[4][4],sax[4];
        for(int k=0;k<4;k++){sz[0][k]=bz[k];sz[1][k]=bz[k];sz[2][k]=bz[k];sz[3][k]=bz[k];}
        sax[0]=a;sz[1][a]+=1;sax[1]=b;sz[2][b]+=1;sax[2]=a;sax[3]=b;
        int cols[4];bool seen[4]={0,0,0,0};
        for(int s=0;s<4;s++){cols[s]=colour(sz[s],sax[s]);seen[cols[s]]=true;}
        if(!(seen[0]&&seen[1]&&seen[2]&&seen[3])){fprintf(stderr,"colour fail\n");exit(1);}
        int nu=0,nsel=0;bool selfsel=sel(z,i);
        for(int s=0;s<4;s++){
          bool isself=(sax[s]==i); if(isself){for(int k=0;k<4;k++) if(sz[s][k]!=z[k]) isself=false;}
          if(cols[s]<2){ nsel++; if(!isself){for(int k=0;k<4;k++)e.hz[k]=sz[s][k]-z[k]; e.hax=sax[s];} }
          else { if(!isself || !selfsel){ if(nu<2){for(int k=0;k<4;k++)e.uz[nu][k]=sz[s][k]-z[k]; e.uax[nu]=sax[s];} nu++; } }
        }
        // for an unselected self link: record the two selected sides as (o, h)
        if(!selfsel){ int c2=0; for(int s=0;s<4;s++) if(cols[s]<2){ if(c2==0){for(int k=0;k<4;k++)e.oz[k]=sz[s][k]-z[k]; e.oax=sax[s];} else {for(int k=0;k<4;k++)e.hz[k]=sz[s][k]-z[k]; e.hax=sax[s];} c2++; } }
        if(nu!=2||nsel!=2){fprintf(stderr,"side count fail\n");exit(1);}
        for(int k=0;k<4;k++)e.bz[k]=bz[k]-z[k];
        e.nsel=nsel;
      }
    }
  }
}
static inline int pcof(const int*z){return (z[0]&1)|((z[1]&1)<<1)|((z[2]&1)<<2)|((z[3]&1)<<3);}
static inline u32 pid(const int*z,const Ent&e){int b[4];for(int k=0;k<4;k++)b[k]=z[k]+e.bz[k];return (lid(b,0)>>2)*8+e.plane;}
static inline u64 zl(u32 l){return smix(((u64)l<<1)|1);}
static inline u64 markof(const int*z,const Ent&e){int u[4];u64 m=0;for(int s=0;s<2;s++){for(int k=0;k<4;k++)u[k]=z[k]+e.uz[s][k];m^=zl(lid(u,e.uax[s]));}return m;}
static inline u64 arcmix(u32 p,u32 node){return smix((((u64)p)<<24)^(u64)node^0x5555000000000000ULL);}

// ---------- marked mode ----------
static int RMAX;
static std::vector<u64> buf[16];
static int gmode; static u64 Mroot;
static void rec(int d,u32 p,u32 tailid,const int*hz,int hax,u64 Mfull,u64 Mcur){
  if(d>=1){ u32 hid=lid(hz,hax);
    if(gmode==0) buf[d].push_back(arcmix(p,hid)^Mfull^Mcur);
    else buf[d].push_back(arcmix(p,tailid)^Mfull^Mroot);
    if(d==RMAX) return; }
  int pc=pcof(hz); u32 hid=lid(hz,hax);
  for(int k=0;k<6;k++){ const Ent&e=tab[pc][hax][k]; u32 q=pid(hz,e); if(q==p)continue;
    int nz[4];for(int t=0;t<4;t++)nz[t]=hz[t]+e.hz[t];
    u64 m=markof(hz,e);
    rec(d+1,q,hid,nz,e.hax,Mfull^m,m);
  }
}
static u64 sumsq(const std::vector<u64>&v){u64 s=0;size_t i=0,n=v.size();while(i<n){size_t j=i;while(j<n&&v[j]==v[i])j++;u64 c=j-i;s+=c*c;i=j;}return s;}
static u64 joincnt(const std::vector<u64>&A,const std::vector<u64>&B){u64 s=0;size_t i=0,j=0,na=A.size(),nb=B.size();while(i<na&&j<nb){if(A[i]<B[j])i++;else if(A[i]>B[j])j++;else{u64 v=A[i];size_t i2=i,j2=j;while(i2<na&&A[i2]==v)i2++;while(j2<nb&&B[j2]==v)j2++;s+=(u64)(i2-i)*(u64)(j2-j);i=i2;j=j2;}}return s;}
static void marked(int first,int last){
  static std::vector<u64> FA[16];
  {size_t c=1;for(int d=1;d<=RMAX;d++){c*=5;buf[d].reserve(c);FA[d].reserve(c);}}
  int idx=0;
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){
    int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1; if(!sel(z,i))continue;
    for(int k=0;k<6;k++,idx++){ if(idx<first||idx>=last)continue;
      const Ent&e=tab[pc][i][k]; u32 p=pid(z,e); int hz[4];for(int t=0;t<4;t++)hz[t]=z[t]+e.hz[t];
      u64 m=markof(z,e); Mroot=m;
      for(int d=0;d<=RMAX;d++){buf[d].clear();}
      gmode=0; rec(0,p,lid(z,i),hz,e.hax,m,m);
      printf("A %d pc %d ax %d k %d D",idx,pc,i,k);
      for(int d=1;d<=RMAX;d++){std::sort(buf[d].begin(),buf[d].end());printf(" %llu",(unsigned long long)sumsq(buf[d]));FA[d].swap(buf[d]);}
      // reversed arc: tail = head node, head = (z,i); its plaquette entry at the head node
      for(int d=0;d<=RMAX;d++){buf[d].clear();}
      gmode=1; rec(0,p,lid(hz,e.hax),z,i,m,m);
      for(int d=1;d<=RMAX;d++)std::sort(buf[d].begin(),buf[d].end());
      printf(" N0");
      for(int n=2;n<=2*RMAX;n++){int mm=(n+1)/2,mp=n-mm; printf(" %llu",(unsigned long long)joincnt(FA[mm],buf[mp]));}
      printf("\n");fflush(stdout);
    }
  }
}
// ---------- ordinary mode ----------
struct Arc{u32 p; u32 tail; int hz[4]; int hax;};
static void ordmode(int NMAX,int LMAX){
  int idx=0;
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){
    int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1; if(!sel(z,i))continue;
    for(int k=0;k<6;k++,idx++){
      const Ent&e=tab[pc][i][k]; u32 p0=pid(z,e); u32 root=lid(z,i);
      std::unordered_map<u64,std::pair<Arc,u64> > cur,nxt;
      Arc a;a.p=p0;a.tail=root;for(int t=0;t<4;t++)a.hz[t]=z[t]+e.hz[t];a.hax=e.hax;
      cur[(((u64)a.p)<<24)|lid(a.hz,a.hax)]=std::make_pair(a,(u64)1);
      printf("A %d C",idx);
      std::vector<u64> Dl;
      for(int t=1;t<=NMAX-1;t++){
        nxt.clear();
        // only keep arcs that can still matter: distance pruning for closure (t<=NMAX-1) unless t<=LMAX
        for(auto&kv:cur){ const Arc&b=kv.second.first; u64 c=kv.second.second; int pcb=pcof(b.hz); u32 hid=lid(b.hz,b.hax);
          for(int q=0;q<6;q++){const Ent&f=tab[pcb][b.hax][q]; u32 pp=pid(b.hz,f); if(pp==b.p)continue;
            Arc nb;nb.p=pp;nb.tail=hid;for(int s=0;s<4;s++)nb.hz[s]=b.hz[s]+f.hz[s];nb.hax=f.hax;
            if(t>LMAX){ // prune: head must be able to return to root within NMAX-1-t more transitions
              int dist2=0; // twice the L1 distance between link midpoints
              for(int s=0;s<4;s++){int da=2*nb.hz[s]+(s==nb.hax?1:0)-2*z[s]-(s==i?1:0); dist2+=da<0?-da:da;}
              if(dist2>2*(NMAX-1-t)) continue; }
            u64 key=(((u64)nb.p)<<24)|lid(nb.hz,nb.hax);
            auto it=nxt.find(key); if(it==nxt.end()) nxt[key]=std::make_pair(nb,c); else it->second.second+=c; } }
        cur.swap(nxt);
        // closed words of length t+1: arcs b with head = root and plaquette != p0
        u64 cl=0; for(auto&kv:cur){const Arc&b=kv.second.first; if(lid(b.hz,b.hax)==root && b.p!=p0) cl+=kv.second.second;}
        printf(" %llu",(unsigned long long)cl);
        if(t<=LMAX){ unsigned __int128 s=0; for(auto&kv:cur){ s+=(unsigned __int128)kv.second.second*kv.second.second; } Dl.push_back((u64)s); if((s>>64)!=0){fprintf(stderr,"overflow\n");exit(1);} }
      }
      printf(" Dord"); for(u64 v:Dl)printf(" %llu",(unsigned long long)v); printf("\n"); fflush(stdout);
    }
  }
}
// ---------- hvec mode ----------
static int NCL; static u32 rootnode; static u32 rootp; static int rz2[4];
static unsigned char* par; static int nodd;
struct W{u64 h; int n;};
static std::vector<W> words;
static inline void toggle(u32 l){ if(par[l]^=1) nodd++; else nodd--; }
static void rec2(int d,u32 p,const int*hz,int hax,u64 Mfull){
  // d = number of arcs so far; current arc ends at head (hz,hax)
  u32 hid=lid(hz,hax);
  if(hid==rootnode && p!=rootp && d>=2){ W w; w.h=(nodd==0)?0:(Mfull==0?1:Mfull); w.n=d; words.push_back(w); }
  if(d==NCL) return;
  int dist2=0; for(int s=0;s<4;s++){int da=2*hz[s]+(s==hax?1:0)-rz2[s]; dist2+=da<0?-da:da;}
  if(dist2>2*(NCL-d)) return;
  int pc=pcof(hz);
  for(int k=0;k<6;k++){ const Ent&e=tab[pc][hax][k]; u32 q=pid(hz,e); if(q==p)continue;
    int nz[4];for(int t=0;t<4;t++)nz[t]=hz[t]+e.hz[t];
    int u[4]; u32 l0,l1; for(int t=0;t<4;t++)u[t]=hz[t]+e.uz[0][t]; l0=lid(u,e.uax[0]); for(int t=0;t<4;t++)u[t]=hz[t]+e.uz[1][t]; l1=lid(u,e.uax[1]);
    toggle(l0);toggle(l1);
    rec2(d+1,q,nz,e.hax,Mfull^zl(l0)^zl(l1));
    toggle(l0);toggle(l1);
  }
}
static void hvec(){
  par=(unsigned char*)calloc(1u<<22,1);
  std::set<std::vector<u64> > all;
  int idx=0;
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){
    int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1; if(sel(z,i))continue;
    words.clear(); u32 self=lid(z,i);
    for(int k=0;k<6;k++){ const Ent&e=tab[pc][i][k];
      int oz[4],hz[4];for(int t=0;t<4;t++){oz[t]=z[t]+e.oz[t];hz[t]=z[t]+e.hz[t];}
      // the plaquette's mark: the two unselected sides uz[0],uz[1], one of which is the root link
      int u[4];for(int t=0;t<4;t++)u[t]=z[t]+e.uz[0][t]; u32 u0=lid(u,e.uax[0]);
      for(int t=0;t<4;t++)u[t]=z[t]+e.uz[1][t]; u32 u1=lid(u,e.uax[1]);
      if(u0!=self&&u1!=self){fprintf(stderr,"self not a side\n");exit(1);}
      u32 other=(u0==self)?u1:u0; if(other==self){fprintf(stderr,"dup\n");exit(1);}
      u32 p=pid(z,e);
      for(int orient=0;orient<2;orient++){
        const int*tz=orient?hz:oz; int tax=orient?e.hax:e.oax; const int*hh=orient?oz:hz; int hax=orient?e.oax:e.hax;
        rootnode=lid(tz,tax); rootp=p; for(int s=0;s<4;s++) rz2[s]=2*tz[s]+(s==tax?1:0);
        nodd=0; toggle(self);toggle(other);
        rec2(1,p,hh,hax,zl(self)^zl(other));
        toggle(self);toggle(other);
        if(nodd!=0){fprintf(stderr,"parity leak\n");exit(1);}
      }
    }
    std::sort(words.begin(),words.end(),[](const W&a,const W&b){return a.h<b.h;});
    std::set<std::vector<u64> > loc; std::vector<u64> zero(NCL+1,0);
    size_t a=0,n=words.size();
    while(a<n){size_t b=a;std::vector<u64> v(NCL+1,0);while(b<n&&words[b].h==words[a].h){v[words[b].n]++;b++;}
      if(words[a].h==0) zero=v; else loc.insert(v); a=b;}
    printf("L %d pc %d ax %d words %zu marks %zu ZERO",idx,pc,i,n,loc.size()+1);
    for(int t=2;t<=NCL;t++)printf(" %llu",(unsigned long long)zero[t]); printf("\n");
    for(auto&v:loc) all.insert(v);
    idx++; fflush(stdout);
  }
  // print Pareto-maximal vectors only would lose nothing for sup; print all distinct ones that are not dominated
  std::vector<std::vector<u64> > vs(all.begin(),all.end()),keep;
  for(size_t a=0;a<vs.size();a++){bool dom=false;for(size_t b=0;b<vs.size()&&!dom;b++){if(a==b)continue;bool ge=true;for(int t=0;t<=NCL;t++)if(vs[b][t]<vs[a][t]){ge=false;break;} if(ge&&vs[b]!=vs[a])dom=true;} if(!dom)keep.push_back(vs[a]);}
  printf("DISTINCT %zu MAXIMAL %zu\n",vs.size(),keep.size());
  for(auto&v:keep){printf("V");for(int t=2;t<=NCL;t++)printf(" %llu",(unsigned long long)v[t]);printf("\n");}
}
static int arcindex(const int*tz,int tax,u32 p){
  // index (0..191) of the class of the arc with tail (tz,tax) and plaquette p
  int idx=0; int pc0=pcof(tz);
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){ int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1; if(!sel(z,i))continue;
    if(pc==pc0&&i==tax){ for(int k=0;k<6;k++) if(pid(tz,tab[pc][i][k])==p) return idx+k; fprintf(stderr,"arc not found\n");exit(1);} idx+=6; }
  fprintf(stderr,"node not found\n");exit(1);
}
static void classes(){
  int idx=0;
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){ int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1; if(!sel(z,i))continue;
    for(int k=0;k<6;k++,idx++){ const Ent&e=tab[pc][i][k]; int hz[4];for(int t=0;t<4;t++)hz[t]=z[t]+e.hz[t];
      printf("REV %d %d NODE %d\n",idx,arcindex(hz,e.hax,pid(z,e)),idx/6); } }
  int li=0;
  for(int pc=0;pc<16;pc++)for(int i=0;i<4;i++){ int z[4];for(int k=0;k<4;k++)z[k]=(pc>>k)&1; if(sel(z,i))continue;
    printf("LINK %d",li++);
    for(int k=0;k<6;k++){ const Ent&e=tab[pc][i][k]; int oz[4],hz[4];for(int t=0;t<4;t++){oz[t]=z[t]+e.oz[t];hz[t]=z[t]+e.hz[t];}
      u32 p=pid(z,e); printf(" %d %d",arcindex(oz,e.oax,p),arcindex(hz,e.hax,p)); }
    printf("\n"); }
}
int main(int argc,char**argv){
  build();
  if(argc>=2&&!strcmp(argv[1],"classes")){classes();return 0;}
  if(argc>=3&&!strcmp(argv[1],"marked")){RMAX=atoi(argv[2]);int f=argc>3?atoi(argv[3]):0,l=argc>4?atoi(argv[4]):192;marked(f,l);}
  else if(argc>=4&&!strcmp(argv[1],"ord")){ordmode(atoi(argv[2]),atoi(argv[3]));}
  else if(argc>=3&&!strcmp(argv[1],"hvec")){NCL=atoi(argv[2]);hvec();}
  return 0;
}
