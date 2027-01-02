/* Referee 3: least Wilson action with 't Hooft twist in (1,2) and (3,4), by cooling from hot starts.
   S = sum_p (1 - s_p (1/2) tr U_p).   usage: r3_cool n x y sweeps nstart seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a[4];}Q;static uint64_t s[4];
static uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double rnd(void){return((nxt()>>11)+0.5)/9007199254740992.0;}
static Q mul(Q x,Q y){Q z;z.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];z.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]-(x.a[2]*y.a[3]-x.a[3]*y.a[2]);
 z.a[2]=x.a[0]*y.a[2]+x.a[2]*y.a[0]-(x.a[3]*y.a[1]-x.a[1]*y.a[3]);z.a[3]=x.a[0]*y.a[3]+x.a[3]*y.a[0]-(x.a[1]*y.a[2]-x.a[2]*y.a[1]);return z;}
static Q dag(Q x){Q z={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}};return z;}
int n[4],V,*up[4],*dn[4];Q*U[4];double*g12,*g34;
static double sg(int x,int m,int r){int a=m<r?m:r,b=m<r?r:m;if(a==0&&b==1)return g12[x];if(a==2&&b==3)return g34[x];return 1;}
int main(int c,char**v){n[0]=n[1]=atoi(v[1]);n[2]=atoi(v[2]);n[3]=atoi(v[3]);long ns=atol(v[4]);int st=atoi(v[5]);uint64_t z=atol(v[6]);
 for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}
 V=n[0]*n[1]*n[2]*n[3];g12=malloc(8*V);g34=malloc(8*V);for(int m=0;m<4;m++){up[m]=malloc(4*V);dn[m]=malloc(4*V);U[m]=malloc(V*sizeof(Q));}
 for(int i=0;i<V;i++){int k[4],j=i;for(int m=0;m<4;m++){k[m]=j%n[m];j/=n[m];}g12[i]=(k[0]==0&&k[1]==0)?-1:1;g34[i]=(k[2]==0&&k[3]==0)?-1:1;
  int st0=1;for(int m=0;m<4;m++){up[m][i]=i+(((k[m]+1)%n[m])-k[m])*st0;dn[m][i]=i+(((k[m]+n[m]-1)%n[m])-k[m])*st0;st0*=n[m];}}
 double best=1e9;for(int t=0;t<st;t++){for(int m=0;m<4;m++)for(int i=0;i<V;i++){Q g;double r;do{r=0;for(int q=0;q<4;q++){g.a[q]=2*rnd()-1;r+=g.a[q]*g.a[q];}}while(r>1||r<1e-6);r=sqrt(r);for(int q=0;q<4;q++)g.a[q]/=r;U[m][i]=g;}
  double S=0;for(long w=0;w<ns;w++){for(int m=0;m<4;m++)for(int i=0;i<V;i++){Q A={{0,0,0,0}};for(int r=0;r<4;r++)if(r!=m){int xm=up[m][i],xr=up[r][i],y=dn[r][i],ym=up[m][y];
     Q f=mul(mul(U[r][xm],dag(U[m][xr])),dag(U[r][i])),b=mul(mul(dag(U[r][ym]),dag(U[m][y])),U[r][y]);double sf=sg(i,m,r),sb=sg(y,m,r);for(int q=0;q<4;q++)A.a[q]+=sf*f.a[q]+sb*b.a[q];}
    double k=0;for(int q=0;q<4;q++)k+=A.a[q]*A.a[q];k=sqrt(k);if(k>1e-12){for(int q=0;q<4;q++)A.a[q]/=k;U[m][i]=dag(A);}}}
  for(int i=0;i<V;i++)for(int m=0;m<4;m++)for(int r=m+1;r<4;r++){Q p=mul(mul(U[m][i],U[r][up[m][i]]),mul(dag(U[m][up[r][i]]),dag(U[r][i])));S+=1-sg(i,m,r)*p.a[0];}
  printf("%.6f ",S);if(S<best)best=S;}
 printf("\nn %d base %d x %d: least action found %.6f  (2 n^2 = %d, pi^2 = %.4f)\n",n[0],n[2],n[3],best,2*n[0]*n[0],M_PI*M_PI);return 0;}
