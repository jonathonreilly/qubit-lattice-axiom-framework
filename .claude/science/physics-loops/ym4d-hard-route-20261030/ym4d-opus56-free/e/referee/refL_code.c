/* Referee L: independent recount of (1998) of run 2456 (number of closed even subgraphs c of the 3^3 torus with trivial winding, by size), used in section 4.5.
   Direct enumeration of the dual code (2^26 spin states mod flip, 8 direction bits), then MacWilliams with exact 128-bit integers. */
#include <stdio.h>
#include <stdint.h>
static int id(int a,int b,int c){return a+3*b+9*c;}
int main(){ uint32_t mA[3],mB[3]; int st[3]={1,3,9}; for(int m=0;m<3;m++){mA[m]=mB[m]=0;for(int c=0;c<3;c++)for(int b=0;b<3;b++)for(int a=0;a<3;a++){int z[3]={a,b,c};if(z[m]<2)mA[m]|=1u<<id(a,b,c);else mB[m]|=1u<<id(a,b,c);}}
  static uint64_t W[82]; const uint32_t F=(1u<<27)-1;
  for(int t=0;t<8;t++) for(uint32_t s=0;s<(1u<<26);s++){ int d=0; for(int m=0;m<3;m++){ uint32_t r=((s&mA[m])<<st[m])|((s&mB[m])>>(2*st[m])); uint32_t e=(s^r)^((t>>m)&1?F:0); d+=__builtin_popcount(e);} W[d]++; }
  uint64_t tot=0; for(int d=0;d<=81;d++)tot+=W[d]; printf("dual words %llu (2^29=%llu)\n",(unsigned long long)tot,1ull<<29);
  /* K_m(d): coefficient of z^m in (1+z)^(81-d)(1-z)^d */
  static __int128 K[82][14]; for(int d=0;d<=81;d++){ __int128 p[14]={0}; p[0]=1; for(int i=0;i<81;i++){ int sg=i<d?-1:1; for(int j=13;j>0;j--)p[j]+=sg*p[j-1]; } for(int j=0;j<14;j++)K[d][j]=p[j]; }
  for(int m=0;m<=13;m++){ __int128 s=0; for(int d=0;d<=81;d++) s+=(__int128)W[d]*K[d][m]; long long q=(long long)(s/((__int128)1<<29)); long long r=(long long)(s%((__int128)1<<29)); printf("N_%d = %lld (remainder %lld)\n",m,q,r); }
  return 0;}
