/* referee Y: the claim of (F36) without probability: rule o_j of range 1 on loops over q states, s=8, symmetric under tau (shift by 4) and theta.
   de = max |O_8| over all loops of length 8; compare max |O_8k| (exact, max-plus) with 3 k de and 4 k de. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define Q 3
static double f[4][Q][Q][Q];
static double rnd(void){return 2*(random()+.5)/2147483648.0-1;}
/* max and -min of the sum over loops of length n (multiple of 4) */
static double ext(int n,double sg){int a,b,x,y,z,j;double best=-1e300;static double m[Q][Q],mm[Q][Q];
 for(a=0;a<Q;a++)for(b=0;b<Q;b++){ /* omega_0=a, omega_1=b */
  for(x=0;x<Q;x++)for(y=0;y<Q;y++)m[x][y]=(x==a&&y==b)?0:-1e300;
  for(j=1;j<=n;j++){for(y=0;y<Q;y++)for(z=0;z<Q;z++){mm[y][z]=-1e300;for(x=0;x<Q;x++){double t=m[x][y]+sg*f[j%4][x][y][z];if(t>mm[y][z])mm[y][z]=t;}}
   for(x=0;x<Q;x++)for(y=0;y<Q;y++)m[x][y]=mm[x][y];}
  /* after n steps the pair (omega_n,omega_{n+1}) must be (a,b) */
  if(m[a][b]>best)best=m[a][b];}
 return best;}
static double mx(int n){double p=ext(n,1),q=ext(n,-1);return p>q?p:q;}
int main(void){int it,a,b,c,j,k;srandom(9);double worst[7]={0};long bad3=0,cnt=0;
 for(it=0;it<20000;it++){double g[4][Q][Q],e=pow(10,-3*(rnd()+1)/2);
  for(a=0;a<Q;a++)for(b=0;b<Q;b++){g[0][a][b]=rnd();g[1][a][b]=rnd();}
  for(a=0;a<Q;a++)for(b=0;b<Q;b++){g[3][b][a]=-g[0][a][b];g[2][b][a]=-g[1][a][b];}
  for(a=0;a<Q;a++)for(b=0;b<Q;b++)for(c=0;c<Q;c++){f[1][a][b][c]=e*rnd();f[3][c][b][a]=f[1][a][b][c];}
  for(j=0;j<4;j+=2)for(a=0;a<Q;a++)for(b=0;b<Q;b++)for(c=0;c<=a;c++)f[j][a][b][c]=f[j][c][b][a]=e*rnd();
  for(j=0;j<4;j++)for(a=0;a<Q;a++)for(b=0;b<Q;b++)for(c=0;c<Q;c++)f[j][a][b][c]+=g[j][b][c]-g[(j+3)%4][a][b];
  double de=mx(8);for(k=2;k<=6;k++){double r=mx(8*k)/(k*de);cnt++;if(r>worst[k])worst[k]=r;if(r>3+1e-9)bad3++;}}
 printf("%ld cases, above 3 k de: %ld; largest max|O_ks|/(k de) for k=2..6:",cnt,bad3);for(k=2;k<=6;k++)printf(" %.4f",worst[k]);printf("\n");return 0;}
