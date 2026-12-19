// Row 2176, F-c GUIDE ONLY (floating point): g-weighted k-step nonbacktracking path sums on the
// two-colour graph G of rows 2116/2172 (selected colours {0,1}) on Z^4.
// R_d(a) = sum over d-transition paths from arc a of prod_v g(#junction visits of v), junctions v_0..v_{d-1}.
// pi_m(a) = fraction of m-transition paths whose m-th junction equals the first (v_m = v_0).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstdint>
static const int J[4]={0,2,3,1};
struct Link{int x[4];int ax;};
static inline int colour(const Link&l){int c=l.ax;for(int j=0;j<4;j++) if(l.x[j]&1) c^=J[l.ax^j];return c;}
static inline bool sel(const Link&l){return colour(l)<2;}
static inline bool eq(const Link&a,const Link&b){return a.ax==b.ax&&a.x[0]==b.x[0]&&a.x[1]==b.x[1]&&a.x[2]==b.x[2]&&a.x[3]==b.x[3];}
// plaquette index at link l: (j != ax, sign) -> id 0..5 ; returns other selected side
static Link step(const Link&l,int pid,int&planej,int&sgn){
  int i=l.ax; int js[3],n=0; for(int j=0;j<4;j++) if(j!=i) js[n++]=j;
  int j=js[pid/2]; int s=pid%2; planej=j; sgn=s;
  Link y=l; if(s) y.x[j]-=1;            // base corner; plaquette (y; i,j)
  Link c[4]; c[0]=y; c[0].ax=i; c[1]=y; c[1].ax=i; c[1].x[j]+=1; c[2]=y; c[2].ax=j; c[3]=y; c[3].ax=j; c[3].x[i]+=1;
  Link out; int cnt=0;
  for(int k=0;k<4;k++){ if(sel(c[k])&&!eq(c[k],l)){out=c[k];cnt++;} }
  if(cnt!=1){fprintf(stderr,"geometry error cnt=%d\n",cnt);exit(1);}
  return out;
}
// plaquette identity for nonbacktracking: canonical (base corner, plane)
struct Pl{int x[4];int a,b;};
static Pl plq(const Link&l,int pid){int i=l.ax;int js[3],n=0;for(int j=0;j<4;j++) if(j!=i) js[n++]=j;int j=js[pid/2];Pl p;for(int k=0;k<4;k++)p.x[k]=l.x[k];if(pid%2)p.x[j]-=1;p.a=i<j?i:j;p.b=i<j?j:i;return p;}
static inline bool peq(const Pl&a,const Pl&b){return a.a==b.a&&a.b==b.b&&a.x[0]==b.x[0]&&a.x[1]==b.x[1]&&a.x[2]==b.x[2]&&a.x[3]==b.x[3];}
static int K; static double t0,rho;
static double R[32], RET[32], PAIRS[32]; static double NP[32];
static Link junc[32]; static int vis[32];
static void dfs(int d,const Link&v,const Pl&prev,double w,int pairs){
  // v is junction number d (0-based); add its visit
  int s=0; for(int i=0;i<d;i++) if(eq(junc[i],v)) s++;
  double w2=w; int pairs2=pairs+s;
  if(s>=1) w2*= (2.0*t0/(s+2));        // g(s+1)/g(s)
  junc[d]=v;
  // after d+1 junctions = d+1 transitions counted once the next arc is chosen: record at depth d+1
  if(d>=1 && eq(v,junc[0])) RET[d]+=1.0;
  NP[d]+=1.0;
  // weight with junctions v_0..v_d  == (d+1)-transition kernel row sum contribution times #choices handled below
  if(d+1>K) return;
  for(int pid=0;pid<6;pid++){
    Pl p=plq(v,pid); if(peq(p,prev)) continue;
    int pj,sg; Link nx=step(v,pid,pj,sg);
    R[d+1]+=w2; PAIRS[d+1]+=pairs2;
    if(d+1<K) dfs(d+1,nx,p,w2,pairs2);
  }
}
int main(int argc,char**argv){
  K=argc>1?atoi(argv[1]):10; double beta0=argc>2?atof(argv[2]):0.85;
  t0=1.0+beta0*beta0/24.0; rho=2.0*t0/3.0;
  printf("K=%d beta0=%.4f t0=%.8f rho=%.8f\n",K,beta0,t0,rho);
  // find a selected link at the origin and its 6 out-plaquettes; classify arc type
  Link v0; bool found=false; for(int ax=0;ax<4&&!found;ax++){Link l;for(int k=0;k<4;k++)l.x[k]=0;l.ax=ax;if(sel(l)){v0=l;found=true;}}
  for(int pid0=0;pid0<6;pid0+=4){
    // incoming arc a0 = plaquette pid0 at v0, arriving at v0 (prev plaquette = that plaquette)
    Pl prev=plq(v0,pid0); int pj,sg; Link other=step(v0,pid0,pj,sg);
    int type=(other.ax==v0.ax)?1:0;    // 1 = parallel selected sides (B), 0 = adjacent (A)
    for(int i=0;i<32;i++){R[i]=RET[i]=PAIRS[i]=NP[i]=0;}
    dfs(0,v0,prev,1.0,0);
    printf("arc pid0=%d type=%c\n",pid0,type?'B':'A');
    for(int d=1;d<=K;d++){
      double n=pow(5.0,d);
      printf("  d=%2d R_d/5^d=%.9f lambda_d=%.6f  E[pairs]=%.6f  pi_d=%.8f\n",d,R[d]/n,5.0*pow(R[d]/n,1.0/d),PAIRS[d]/n, d<K? RET[d]/NP[d]:-1.0);
    }
  }
  return 0;
}
