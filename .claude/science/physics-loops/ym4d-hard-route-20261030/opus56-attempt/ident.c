/* Exact integer check of Z_{bD}(moved f) = A^{#} Z_D(R f), group Z2, d=3, b=2, D=1 (24 links, full sum over 2^24).
   e^f(+,-)=(p,q). d=3: kept plaquettes (third coordinate even) carry (p,q)^(b^(d-2))=(p^2,q^2); others 1. Rf = 4-fold convolution, Haar average. */
#include <stdio.h>
#include <stdint.h>
typedef __int128 I;
static int id(int x,int y,int z,int m){return 3*((x&1)+2*(y&1)+4*(z&1))+m;}
int main(void){int pq[3][2]={{3,1},{5,2},{7,4}};uint32_t mk[12];int n=0;
 for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<2;z++)for(int m=0;m<3;m++)for(int v=m+1;v<3;v++){int c[3]={x,y,z},o=3-m-v;if(c[o])continue;
  int a[3]={x,y,z},b[3]={x,y,z};a[m]++;b[v]++;mk[n++]=(1u<<id(x,y,z,m))^(1u<<id(a[0],a[1],a[2],v))^(1u<<id(b[0],b[1],b[2],m))^(1u<<id(x,y,z,v));}
 int64_t h[13]={0};for(uint32_t u=0;u<(1u<<24);u++){int k=0;for(int i=0;i<12;i++)k+=__builtin_parity(u&mk[i]);h[k]++;}
 printf("kept plaquettes %d\n",n);
 for(int t=0;t<3;t++){I P=pq[t][0]*pq[t][0],N=pq[t][1]*pq[t][1],Z=0;for(int k=0;k<=12;k++){I w=h[k];for(int i=0;i<k;i++)w*=N;for(int i=k;i<12;i++)w*=P;Z+=w;}
  /* D=1 abelian: every coarse plaquette is the identity. Rf(+)= ((P+N)^4+(P-N)^4)/2^4 */
  I s=1,d=1;for(int i=0;i<4;i++){s*=P+N;d*=P-N;}I R=s+d;I rhs=R*R*R;/* over 2^12 ; lhs over 2^24 */
  printf("e^f=(%d,%d): 2^-24 sum = 2^-12 prod ? %s\n",pq[t][0],pq[t][1],Z==rhs*4096?"EQUAL (exact)":"DIFFERENT");}}
