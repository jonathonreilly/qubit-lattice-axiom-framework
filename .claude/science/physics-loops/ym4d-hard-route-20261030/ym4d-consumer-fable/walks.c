/* ym4d-consumer-fable/walks.c  (FINISH row 2138)
   Exact integer histograms for the annealed integration-by-parts majorant.
   All n-step nearest-neighbour walks (backtracking allowed) on the selected-link graph G
   (colour pair {0,1}, rows 2116/2118) on Z^4, no wrap.  No floats.
   usage: walks N ROOTDIR FIRSTSLOT   (FIRSTSLOT in 0..5, or -1 for all six first steps)
   For every depth n <= N and every walk: d = max(d2,d3), d_c = number of colour-c links in
   exactly one of the n plaquette steps; P = product over sites of (visits+1)!, visits counted
   over positions 0..n-1.  Output lines:  n d P count   and   SAW n count (walks with all sites
   0..n distinct). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
static int N, R, W;
static const int Jm[4] = {0,2,3,1};
static int colour(const int *z, int i){ int c=i; for(int j=0;j<4;j++) if(z[j]&1) c^=Jm[i^j]; return c; }
static u32 lid(const int *z, int i){ u32 x=0; for(int j=0;j<4;j++){ int v=z[j]+R; if(v<0||v>=W){fprintf(stderr,"range\n");exit(2);} x=x*W+v; } return x*4+i; }
static void unlid(u32 id, int *z, int *i){ *i=id&3; u32 x=id>>2; for(int j=3;j>=0;j--){ z[j]=(int)(x%W)-R; x/=W; } }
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
static u32 *NB,*U2,*U3; static unsigned char *have; static u32 NID;
static inline void get(u32 id){ if(!have[id]){ neigh(id,NB+6*(u64)id,U2+6*(u64)id,U3+6*(u64)id); have[id]=1; } }
#define MAXN 16
#define HS 4096
static u64 hkey[MAXN+1][2*MAXN][HS]; static u64 hcnt[MAXN+1][2*MAXN][HS];
static u64 saw[MAXN+1];
static inline void add(int n,int d,u64 P){ u64 h=(P*0x9E3779B97F4A7C15ull)>>52; h&=HS-1;
  for(;;){ if(hkey[n][d][h]==P){hcnt[n][d][h]++;return;} if(hkey[n][d][h]==0){hkey[n][d][h]=P;hcnt[n][d][h]=1;return;} h=(h+1)&(HS-1);} }
static u32 site[MAXN+1], l2[MAXN], l3[MAXN];
static void dfs(int n, int d2, int d3, u64 P, int selfav){
  /* walk has n steps, sites site[0..n]; P covers visits at positions 0..n-1 */
  if(n>0){ add(n, d2>d3?d2:d3, P); if(selfav) saw[n]++; }
  if(n==N) return;
  u32 c=site[n];
  /* integrate by parts at position n: visit count of c among positions 0..n */
  int vis=1; for(int i=0;i<n;i++) if(site[i]==c) vis++;
  u64 P2=P*(u64)(vis+1);
  get(c);
  for(int t=0;t<6;t++){
    u32 nx=NB[6*(u64)c+t], a=U2[6*(u64)c+t], b=U3[6*(u64)c+t];
    int m2=0,m3=0; for(int i=0;i<n;i++){ if(l2[i]==a) m2++; if(l3[i]==b) m3++; }
    int e2=d2+(m2==0?1:(m2==1?-1:0)), e3=d3+(m3==0?1:(m3==1?-1:0));
    int sa=selfav; if(sa){ for(int i=0;i<=n;i++) if(site[i]==nx){sa=0;break;} }
    l2[n]=a; l3[n]=b; site[n+1]=nx; dfs(n+1,e2,e3,P2,sa); }
}
int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage\n");return 1;}
  N=atoi(argv[1]); int rd=atoi(argv[2]); int fs=atoi(argv[3]);
  if(N>MAXN) return 1;
  R=N+3; W=2*R+1; NID=(u32)W*W*W*W*4;
  NB=malloc(6ull*NID*4); U2=malloc(6ull*NID*4); U3=malloc(6ull*NID*4); have=calloc(NID,1);
  int z0[4]={0,0,0,0}; u32 root=lid(z0,rd); int rc=colour(z0,rd);
  if(rc>1){fprintf(stderr,"root not selected (colour %d)\n",rc);return 6;}
  site[0]=root;
  if(fs<0) dfs(0,0,0,1,1);
  else { get(root); u32 nx=NB[6*(u64)root+fs]; l2[0]=U2[6*(u64)root+fs]; l3[0]=U3[6*(u64)root+fs]; site[1]=nx; dfs(1,1,1,2,1); }
  for(int n=1;n<=N;n++){ for(int d=0;d<2*MAXN;d++) for(int h=0;h<HS;h++) if(hkey[n][d][h])
      printf("%d %d %llu %llu\n",n,d,(unsigned long long)hkey[n][d][h],(unsigned long long)hcnt[n][d][h]);
    printf("SAW %d %llu\n",n,(unsigned long long)saw[n]); }
  return 0; }
