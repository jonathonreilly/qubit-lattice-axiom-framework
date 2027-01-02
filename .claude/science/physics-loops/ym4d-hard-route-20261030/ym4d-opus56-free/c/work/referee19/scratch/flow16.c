#include <stdio.h>
#include <math.h>
static int M;static double g[40][40],g0[40][40],R[40][40];
static void ric(void){for(int a=0;a<=M/2;a++)for(int b=0;b<=a;b++){if(!a&&!b)continue;double s=0;for(int c=0;c<M;c++)for(int d=0;d<M;d++){if(!c&&!d)continue;int e=(a-c+M)%M,f=(b-d+M)%M;if(!e&&!f)continue;s+=g[e][f]/g[c][d]-g[a][b]*g[a][b]/(2*g[c][d]*g[e][f]);}
 double r=1-s/(M*M);int A[2]={a,(M-a)%M},B[2]={b,(M-b)%M};for(int i=0;i<2;i++)for(int j=0;j<2;j++){R[A[i]][B[j]]=r;R[B[j]][A[i]]=r;}}}
int main(void){int Ms[]={2,4,8,16};for(int q=0;q<4;q++){M=Ms[q];for(int a=0;a<M;a++)for(int b=0;b<M;b++)g[a][b]=g0[a][b]=(4-2*cos(2*M_PI*a/M)-2*cos(2*M_PI*b/M))/4;double s=0,top=1;static double sv[40][40];
 for(int it=0;it<200000;it++){ric();double ds=0.05,mn=1e9;for(int a=0;a<M;a++)for(int b=0;b<M;b++)if(a||b){ds=fmin(ds,3e-3*g[a][b]*2*M_PI/(fabs(R[a][b])+1e-12));sv[a][b]=g[a][b];}
  for(int a=0;a<M;a++)for(int b=0;b<M;b++)if(a||b)g[a][b]=sv[a][b]-0.5*ds*R[a][b]/(2*M_PI);ric();for(int a=0;a<M;a++)for(int b=0;b<M;b++)if(a||b){g[a][b]=sv[a][b]-ds*R[a][b]/(2*M_PI);mn=fmin(mn,g[a][b]);top=fmax(top,g[a][b]/g0[a][b]);}
  s+=ds;if(mn<1e-4||s>40)break;}
 double mx=0;for(int a=0;a<M;a++)for(int b=0;b<M;b++)if(a||b)mx=fmax(mx,g[a][b]);printf("side %2d: vanish at log(scale) = %.2f beta_M (largest remaining %.1e), transient growth %.1f %%\n",M,s,mx,100*(top-1));}
 return 0;}
