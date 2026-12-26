/* exact weight distributions of binary arrays on the 3^3 torus with direction bits, own transfer calculation */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef unsigned long long U; typedef __int128 I;
static U f[512][82],g[512][82]; static U W[2][82];
int main(void){
  for(int t=0;t<2;t++){ int h[512]; for(int s=0;s<512;s++){ h[s]=0; for(int r=0;r<3;r++)for(int c=0;c<3;c++){ int a=s>>(3*r+c)&1,b=s>>(3*r+(c+1)%3)&1,d=s>>(3*((r+1)%3)+c)&1; h[s]+=(a^b^t)+(a^d); } }
    for(int s0=0;s0<512;s0++){ memset(f,0,sizeof f); f[s0][h[s0]]=1;
      for(int st=0;st<3;st++){ for(int b=0;b<9;b++){ for(int s=0;s<512;s++){ int s1=s^(1<<b); for(int d=0;d<82;d++) g[s][d]=f[s][d]+(d?f[s1][d-1]:0); } memcpy(f,g,sizeof f); }
        if(st<2)for(int s=0;s<512;s++){ memset(g[s],0,sizeof g[s]); for(int d=0;d+h[s]<82;d++)g[s][d+h[s]]=f[s][d]; memcpy(f[s],g[s],sizeof f[s]); } }
      for(int d=0;d<82;d++)W[t][d]+=f[s0][d]; } }
  U tot0=0,tot1=0; for(int d=0;d<82;d++){tot0+=W[0][d];tot1+=W[1][d];} printf("totals %llu %llu (2^27=%d)\n",tot0,tot1,1<<27);
  double zs[3]={0.415,0.26,0.234}; for(int i=0;i<3;i++){ long double T=0; for(int d=0;d<82;d++){ T+=(long double)(W[0][d]+3*W[1][d])*(powl(zs[i],d)+powl(zs[i],81-d)); } T/=2; printf("T_%.3f(0) = %.6Lf\n",zs[i],T); }
  printf("closed surfaces by area: "); for(int a=0;a<=12;a++){ U n=(W[0][a]+3*W[1][a]+3*W[1][81-a]+W[0][81-a])/2; if(n)printf("%d:%llu ",a,n);} printf("\n");
  for(int m=0;m<=14;m+=2){ I s=0; for(int d=0;d<82;d++){ I K0=1,K1=81-2*d; I K=m==0?K0:K1; for(int l=1;l<m;l++){ I n=((I)(81-2*d)*K1-(I)(82-l)*K0)/(l+1); K0=K1;K1=n;K=n;} s+=(I)(W[0][d]+3*W[1][d])*K; } s/=((I)1<<29); printf("N_%d = %lld\n",m,(long long)s); }
  return 0; }
