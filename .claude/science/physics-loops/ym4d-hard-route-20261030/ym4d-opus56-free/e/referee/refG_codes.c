/* Independent brute force for the side-3 cubic torus.
   Dual code W = { eta_x + eta_{x+e_i} + t_i }, eta in F2^27 mod global flip, t in F2^3 : 2^26*8 = 2^29 words.
   (a) weight distribution of W; by lattice duality it is also the list of closed Z2 surfaces (2-cycles) by area, so
       T_z(0) = sum_X z^|X| = sum_d W(d) z^d.
   (b) MacWilliams transform gives N_m = number of c in C (Eulerian, even number of links in each direction) with m links. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int nb[27][6], dirn[27][6];
int main(void){
  for(int x=0;x<27;x++){int c[3]={x%3,(x/3)%3,x/9};
    for(int i=0;i<3;i++)for(int s=0;s<2;s++){int d[3]={c[0],c[1],c[2]};d[i]=(d[i]+(s?2:1))%3;nb[x][2*i+s]=d[0]+3*d[1]+9*d[2];dirn[x][2*i+s]=i;}}
  static uint64_t W[8][82];
  uint32_t nm[27]; for(int x=0;x<27;x++){nm[x]=0;for(int j=0;j<6;j++)nm[x]|=1u<<nb[x][j];}
  uint32_t nmd[27][3]; for(int x=0;x<27;x++)for(int i=0;i<3;i++)nmd[x][i]=(1u<<nb[x][2*i])|(1u<<nb[x][2*i+1]);
  for(int t=0;t<8;t++){
    int w=0; for(int i=0;i<3;i++) if(t>>i&1) w+=27;
    uint32_t s=0; W[t][w]++;
    for(uint32_t g=1; g<(1u<<26); g++){
      int x=__builtin_ctz(g)+1;              /* flip spin x>=1, spin 0 fixed */
      uint32_t me = (s>>x&1)?0xffffffffu:0u;
      uint32_t dis = (s^me);
      int d=0; /* number of disagreeing edges at x including twist */
      for(int i=0;i<3;i++){int k=__builtin_popcount(dis&nmd[x][i]); d += (t>>i&1)? 2-k : k;}
      w += 6-2*d; s ^= 1u<<x; W[t][w]++;
    }
  }
  uint64_t tot[82]={0}; uint64_t all=0;
  for(int d=0;d<82;d++){for(int t=0;t<8;t++)tot[d]+=W[t][d]; all+=tot[d];}
  printf("words %llu (2^29=%llu)\n",(unsigned long long)all,1ull<<29);
  printf("d : count(all twists)   [t=0]   [t=single x]\n");
  for(int d=0;d<82;d++) if(tot[d]) printf("%d %llu %llu %llu\n",d,(unsigned long long)tot[d],(unsigned long long)W[0][d],(unsigned long long)W[1][d]);
  /* MacWilliams: N_m = 2^-29 sum_d W(d) K_m(d) */
  static __int128 K[82][82];
  for(int d=0;d<82;d++){ /* coefficients of (1+z)^(81-d)(1-z)^d */
    __int128 p[82]={0}; p[0]=1; int deg=0;
    for(int j=0;j<81-d;j++){for(int k=deg+1;k>0;k--)p[k]+=p[k-1];deg++;}
    for(int j=0;j<d;j++){for(int k=deg+1;k>0;k--)p[k]-=p[k-1];deg++;}
    for(int m=0;m<82;m++)K[m][d]=p[m];
  }
  for(int m=0;m<=24;m++){__int128 s=0;for(int d=0;d<82;d++)s+=(__int128)tot[d]*K[m][d]; 
     if(s% ((__int128)1<<29)) printf("non integral at %d\n",m); s/=((__int128)1<<29); printf("N_%d = %lld\n",m,(long long)s);}
  return 0;
}
