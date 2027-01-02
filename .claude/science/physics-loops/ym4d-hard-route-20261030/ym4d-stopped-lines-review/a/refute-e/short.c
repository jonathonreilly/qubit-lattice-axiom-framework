// exact enumeration of cyclically nonbacktracking closed words on the selected-colour graph on Z^4
// ordinary / zero physical mark / zero two-site residue / largest multiplicity of a mark (per start arc)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64;
static int J[4]={0,2,3,1};
#define OFF 32
typedef struct {int x[4]; int i;} Link;
static int colour(const int*x,int i){int c=i;for(int j=0;j<4;j++) if(x[j]&1) c^=J[i^j];return c;}
typedef struct {Link t; Link c1,c2; int par; int rev;} Arc; // rev: index of reverse arc at t
static int same(Link a,Link b){return a.i==b.i&&!memcmp(a.x,b.x,sizeof(a.x));}
static void mk(Link l,Arc*A,int*key){ // 6 arcs; key identifies plaquette
  int n=0;
  for(int k=0;k<4;k++) if(k!=l.i) for(int s=0;s<2;s++){
    Link q[4]; int b[4]; memcpy(b,l.x,sizeof(b)); if(s) b[k]--; 
    int i=l.i;
    memcpy(q[0].x,b,sizeof(b)); q[0].i=i;
    memcpy(q[1].x,b,sizeof(b)); q[1].x[i]++; q[1].i=k;
    memcpy(q[2].x,b,sizeof(b)); q[2].x[k]++; q[2].i=i;
    memcpy(q[3].x,b,sizeof(b)); q[3].i=k;
    Link sel[4],com[4];int ns=0,nc=0;
    for(int r=0;r<4;r++){int c=colour(q[r].x,q[r].i); if(c<2) sel[ns++]=q[r]; else com[nc++]=q[r];}
    if(ns!=2||nc!=2){puts("geom");exit(1);}
    A[n].t= same(sel[0],l)?sel[1]:sel[0]; A[n].c1=com[0];A[n].c2=com[1]; A[n].par=(A[n].t.i==l.i);
    n++;
  }
}
static int plaqsame(Arc*a,Arc*b){ // same plaquette if same complementary pair
  return (same(a->c1,b->c1)&&same(a->c2,b->c2))||(same(a->c1,b->c2)&&same(a->c2,b->c1));
}
// precompute per type (parity class of x and i)
static Arc T[16][4][6];
static int REV[16][4][6];
static u64 seed=88172645463325252ULL; static u64 rnd(){seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;return seed;}
static u64 zob(Link l){ // hash of link: strong mixing
  u64 h=l.i+1; for(int j=0;j<4;j++){h=h*0x9E3779B97F4A7C15ULL+(u64)(l.x[j]+1000); h^=h>>29; h*=0xBF58476D1CE4E5B9ULL; h^=h>>32;} return h;}
static int pc(const int*x){return (x[0]&1)|((x[1]&1)<<1)|((x[2]&1)<<2)|((x[3]&1)<<3);}
static unsigned rbit(Link l){ // residue label among 32 complementary types -> bit
  static int idx[16][4]; static int init=0; if(!init){init=1;int n=0;for(int p=0;p<16;p++)for(int i=0;i<4;i++){int x[4]={p&1,(p>>1)&1,(p>>2)&1,(p>>3)&1}; idx[p][i]=colour(x,i)>=2?n++:-1;}}
  return 1u<<idx[pc(l.x)][l.i];}
static Link L0; static int A0; static int N;
static u64 cntO,cntM,cntR; static u64*H; static u64 nH,capH; static unsigned *HR;
static void add(int*x,const int*b){for(int j=0;j<4;j++)x[j]+=b[j];}
static int d1(Link a,Link b){ // l1 distance of midpoints (doubled/2) ceil
  int s=0; for(int j=0;j<4;j++){int u=2*a.x[j]+(a.i==j)-2*b.x[j]-(b.i==j); s+=abs(u);} return (s+1)/2;}
static void rec(Link cur,int last,int depth,u64 h,unsigned r){
  // cur: current vertex, last: arc index (at cur) forbidden (reverse of incoming)
  if(depth==N){ // closed? need cur==L0 and A0 != last
    if(same(cur,L0)&&A0!=last){cntO++; if(h==0)cntM++; if(r==0)cntR++; if(H){ if(nH<capH){H[nH]=h;HR[nH]=r;nH++;}else {puts("cap");exit(1);} } }
    return; }
  if(d1(cur,L0)>N-depth) return;
  int p=pc(cur.x); int base[4]; for(int j=0;j<4;j++) base[j]=cur.x[j]-((p>>j)&1);
  for(int a=0;a<6;a++) if(a!=last){ Arc*A=&T[p][cur.i][a]; Link t=A->t; add(t.x,base); Link c1=A->c1,c2=A->c2; add(c1.x,base);add(c2.x,base);
    rec(t,REV[p][cur.i][a],depth+1,h^zob(c1)^zob(c2),r^rbit(c1)^rbit(c2)); }
}
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){ int maxn=argc>1?atoi(argv[1]):10;
  for(int p=0;p<16;p++)for(int i=0;i<4;i++){Link l; for(int j=0;j<4;j++)l.x[j]=(p>>j)&1; l.i=i; if(colour(l.x,i)>=2)continue; int k; mk(l,T[p][i],&k);
    for(int a=0;a<6;a++){Arc B[6];mk(T[p][i][a].t,B,&k); REV[p][i][a]=-1; for(int b=0;b<6;b++) if(plaqsame(&T[p][i][a],&B[b])) REV[p][i][a]=b; if(REV[p][i][a]<0){puts("rev");exit(1);} } }
  // check transitivity: per-arc counts for all 32 vertices at small n, then only the first vertex
  for(N=2;N<=maxn;N+=2){ u64 sO=0,sM=0,sR=0,pk[2]={0,0},o[2]={0,0},m[2]={0,0},rr[2]={0,0}; int types=0; int uniform=1;
    for(int p=0;p<16;p++)for(int i=0;i<4;i++){ int x[4]={p&1,(p>>1)&1,(p>>2)&1,(p>>3)&1}; if(colour(x,i)>=2)continue; if(N>8&&types>0)continue; types++;
      memcpy(L0.x,x,sizeof(x));L0.i=i; u64 so=0,sm=0,sr=0;
      for(A0=0;A0<6;A0++){ Arc*A=&T[p][i][A0]; int cls=A->par; cntO=cntM=cntR=0; nH=0; capH= N<=14? 4000000:0; if(!H&&capH){H=malloc(8*4000000);HR=malloc(4*4000000);} u64*sv=H; if(N>14)H=NULL;
        rec(A->t,REV[p][i][A0],1,zob(A->c1)^zob(A->c2),rbit(A->c1)^rbit(A->c2));
        if(H){ qsort(H,nH,8,cmp); u64 best=0,run=0; for(u64 q=0;q<nH;q++){ run=(q&&H[q]==H[q-1])?run+1:1; if(H[q]!=0&&run>best)best=run;} if(best>pk[cls])pk[cls]=best; } H=sv;
        if(types==1&&(o[cls]==0)){o[cls]=cntO;m[cls]=cntM;rr[cls]=cntR;}
        else if(o[cls]!=cntO||m[cls]!=cntM||rr[cls]!=cntR) uniform=0;
        so+=cntO;sm+=cntM;sr+=cntR; }
      if(types==1){sO=so;sM=sm;sR=sr;} else if(so!=sO||sm!=sM||sr!=sR){printf("NOT vertex transitive\n");}
    }
    printf("n=%2d half j=%d: six-slot ordinary=%llu zero-mark=%llu zero-residue=%llu | square-arc (o,m,r)=(%llu,%llu,%llu) parallel=(%llu,%llu,%llu) peak nonzero mark sq=%llu par=%llu six-slot peak=%llu uniform=%d\n",N,N/2,sO,sM,sR,o[0],m[0],rr[0],o[1],m[1],rr[1],pk[0],pk[1],4*pk[0]+2*pk[1],uniform); fflush(stdout);
  }
  return 0; }
