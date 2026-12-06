/* ym4d-annealed-fable/pairs.c   (FINISH row 2135)
   Exact integer histogram of once-used complementary links for ordered pairs of k-step
   non-backtracking arc paths with a common end arc, on the selected-link graph G of rows
   2116/2118 (colour pair {0,1}) on Z^4 (no wrap).  No floats.
   usage: pairs K FIRSTSLOT NPASS PASS [countonly]
   Output line per end arc:  key N Zeq H[0] ... H[2K]
     N    = number of paths to that end arc
     Zeq  = number of ordered pairs with every complementary link used an even number of times
     H[d] = number of ordered pairs with max(d_2, d_3) = d,
            d_c = number of colour-c links used exactly once by the 2K plaquette steps. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
static int K, R, W;                 /* W = 2R+1 */
static const int Jm[4] = {0,2,3,1};
static int colour(const int *z, int i){ int c=i; for(int j=0;j<4;j++) if(z[j]&1) c^=Jm[i^j]; return c; }
static u32 lid(const int *z, int i){ u32 x=0; for(int j=0;j<4;j++){ int v=z[j]+R; if(v<0||v>=W){fprintf(stderr,"range\n");exit(2);} x=x*W+v; } return x*4+i; }
static void unlid(u32 id, int *z, int *i){ *i=id&3; u32 x=id>>2; for(int j=3;j>=0;j--){ z[j]=(int)(x%W)-R; x/=W; } }
/* neighbours of selected node id: fills nb[6], and the unselected links by colour: u2[6], u3[6] */
static void neigh(u32 id, u32 *nb, u32 *u2, u32 *u3){
  int z[4], i; unlid(id,z,&i); int n=0;
  for(int j=0;j<4;j++){ if(j==i) continue;
    for(int sh=0; sh>=-1; sh--){
      int b[4]; memcpy(b,z,sizeof b); b[j]+=sh;
      int a=i<j?i:j, c=i<j?j:i;
      int ba[4], bc[4]; memcpy(ba,b,sizeof b); ba[a]++; memcpy(bc,b,sizeof b); bc[c]++;
      u32 L[4]; int col[4];
      L[0]=lid(b,a);  col[0]=colour(b,a);
      L[1]=lid(ba,c); col[1]=colour(ba,c);
      L[2]=lid(bc,a); col[2]=colour(bc,a);
      L[3]=lid(b,c);  col[3]=colour(b,c);
      int seen=0; for(int t=0;t<4;t++) seen|=1<<col[t];
      if(seen!=15){fprintf(stderr,"colouring fails\n");exit(3);}
      u32 other=0xffffffffu; int cnt=0;
      for(int t=0;t<4;t++){ if(col[t]<2){ cnt++; if(L[t]!=id) other=L[t]; } else if(col[t]==2) u2[n]=L[t]; else u3[n]=L[t]; }
      if(cnt!=2||other==0xffffffffu){fprintf(stderr,"selection fails\n");exit(4);}
      nb[n]=other; n++; } }
  if(n!=6){fprintf(stderr,"degree\n");exit(5);}
}
/* lazy adjacency cache */
static u32 *NB,*U2,*U3; static unsigned char *have; static u32 NID;
static inline void get(u32 id){ if(!have[id]){ neigh(id,NB+6*(u64)id,U2+6*(u64)id,U3+6*(u64)id); have[id]=1; } }
static u32 *cnt, *fillpos; static u64 *off; static u32 *store; static int mode, NPASS, PASS;
static u32 s2[64], s3[64];
static u64 npaths;
static void isort(u32 *a,int n){ for(int i=1;i<n;i++){ u32 v=a[i]; int j=i-1; while(j>=0&&a[j]>v){a[j+1]=a[j];j--;} a[j+1]=v; } }
static void dfs(u32 p, u32 c, int depth){
  if(depth==K){
    /* end arc key: p*6 + slot of c among neighbours of p */
    get(p); int sl=-1; for(int t=0;t<6;t++) if(NB[6*(u64)p+t]==c) sl=t;
    u64 key=(u64)p*6+sl;
    if((int)(key%NPASS)!=PASS && mode!=0) return;
    if(mode==0){ npaths++; if((int)(key%NPASS)==PASS) cnt[key]++; return; }
    u64 pos=off[key]+fillpos[key]; fillpos[key]++;
    u32 *d=store+pos*2*K; memcpy(d,s2,K*sizeof(u32)); memcpy(d+K,s3,K*sizeof(u32));
    isort(d,K); isort(d+K,K); return; }
  get(c);
  for(int t=0;t<6;t++){ u32 n=NB[6*(u64)c+t]; if(n==p) continue;
    s2[depth]=U2[6*(u64)c+t]; s3[depth]=U3[6*(u64)c+t]; dfs(c,n,depth+1); }
}
/* once-used count and all-even flag for two sorted lists */
static inline int once(const u32 *a,const u32 *b,int *even){
  int i=0,j=0,o=0;
  while(i<K||j<K){ u32 v; if(j>=K||(i<K&&a[i]<=b[j])) v=a[i]; else v=b[j];
    int m=0; while(i<K&&a[i]==v){i++;m++;} while(j<K&&b[j]==v){j++;m++;}
    if(m==1) o++; if(m&1) *even=0; }
  return o; }
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage\n");return 1;}
  K=atoi(argv[1]); int fs=atoi(argv[2]); NPASS=atoi(argv[3]); PASS=atoi(argv[4]); int countonly=argc>5;
  R=K+3; W=2*R+1; NID=(u32)W*W*W*W*4;
  NB=malloc(6ull*NID*4); U2=malloc(6ull*NID*4); U3=malloc(6ull*NID*4); have=calloc(NID,1);
  cnt=calloc(6ull*NID,4);
  int z0[4]={0,0,0,0}; u32 root=lid(z0,0); if(colour(z0,0)!=0){fprintf(stderr,"root\n");return 6;}
  get(root); u32 first=NB[6*(u64)root+fs];
  { int z[4],i; unlid(first,z,&i); fprintf(stderr,"K=%d first=(%d,%d,%d,%d;%d) %s\n",K,z[0],z[1],z[2],z[3],i,i==0?"parallel":"adjacent"); }
  mode=0; npaths=0; dfs(root,first,0);
  u64 tot=0, sq=0, narc=0; 
  for(u64 key=0;key<6ull*NID;key++) if(cnt[key]){ narc++; tot+=cnt[key]; sq+=(u64)cnt[key]*cnt[key]; }
  fprintf(stderr,"paths(all passes)=%llu  this pass: arcs=%llu paths=%llu sumN2=%llu\n",(unsigned long long)npaths,(unsigned long long)narc,(unsigned long long)tot,(unsigned long long)sq);
  if(countonly) return 0;
  off=malloc(6ull*NID*8); fillpos=calloc(6ull*NID,4); u64 acc=0;
  for(u64 key=0;key<6ull*NID;key++){ off[key]=acc; acc+=cnt[key]; }
  store=malloc(acc*2*K*sizeof(u32)); if(!store){fprintf(stderr,"mem\n");return 7;}
  mode=1; dfs(root,first,0);
  u64 *H=malloc((2*K+1)*sizeof(u64));
  for(u64 key=0;key<6ull*NID;key++){ u32 n=cnt[key]; if(!n) continue;
    memset(H,0,(2*K+1)*sizeof(u64)); u64 zeq=0;
    const u32 *base=store+off[key]*2*K;
    for(u32 i=0;i<n;i++){ const u32 *a=base+(u64)i*2*K;
      for(u32 j=i;j<n;j++){ const u32 *b=base+(u64)j*2*K;
        int ev=1; int d2=once(a,b,&ev); int d3=once(a+K,b+K,&ev);
        int d=d2>d3?d2:d3; u64 w=(i==j)?1:2; H[d]+=w; if(ev) zeq+=w; } }
    printf("%llu %u %llu",(unsigned long long)key,n,(unsigned long long)zeq);
    for(int d=0;d<=2*K;d++) printf(" %llu",(unsigned long long)H[d]); printf("\n"); }
  return 0; }
