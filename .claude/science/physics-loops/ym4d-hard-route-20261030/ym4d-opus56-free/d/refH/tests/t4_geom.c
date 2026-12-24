// Step 4 geometry: histories of bonds, claims (i) balls, (ii) size, (iii) boundary sum. Own implementation.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{int x,y;}P; static int dist(P a,P b){int u=abs(a.x-b.x),v=abs(a.y-b.y);return u>v?u:v;}
#define KM 400
static P k[KM+1]; static double Dd[KM+1];
int main(int c,char**v){double rho=atof(v[1]);double N0=atof(v[2]);int K=atoi(v[3]);int mode=atoi(v[4]);srand48(atoi(v[5]));
 k[0].x=k[0].y=0;Dd[0]=16*N0;double worstBall=1e18,worstSup=1e18,worstR=1e18,maxS=0,maxSize=0;long totb=0;
 for(int n=0;n<K;n++){ // choose b_{n+1} in dU_n
  double s[KM+1];for(int j=0;j<=n;j++){double a=Dd[j]/2,b=rho*(n+1-j);s[j]=a>b?a:b;}
  // enumerate outer ends: points y not in U_n with a nearest neighbour in U_n
  double sum=0;long nb=0;P best={0,0};double bestv=-1e18;long seen=0;
  for(int j=0;j<=n;j++){int r=(int)floor(s[j])+1; // outer neighbours of ball j: sup distance exactly r, one coordinate = +-r, other |.|<=r-1
   for(int side=0;side<4;side++)for(int t=-(r-1);t<=r-1;t++){P y=k[j];if(side==0){y.x+=r;y.y+=t;}else if(side==1){y.x-=r;y.y+=t;}else if(side==2){y.y+=r;y.x+=t;}else{y.y-=r;y.x+=t;}
     int in=0;double dm=1e18;for(int i=0;i<=n;i++){int d=dist(y,k[i]);if(d<=s[i]){in=1;break;}if(d<dm)dm=d;}if(in)continue;
     // inner end of this bond; the same bond may be counted from several j : gives an upper bound
     nb++;sum+=pow(dm/8,-4);
     // choice of the next point
     double val;if(mode==0){seen++;val=drand48();}else if(mode==1){val=-dm+1e-3*drand48();}/*closest to old points*/else if(mode==2){val=-(abs(y.x)+abs(y.y))+1e-3*drand48();}else if(mode==3){val=y.x+1e-3*drand48();}else {int d0=dist(y,k[n]);val=-d0+0.3*drand48();}
     if(val>bestv){bestv=val;best=y;}}}
  totb+=nb;double sc=sum*rho*rho/(8*8*8*8);if(sc>maxS)maxS=sc;
  int m=n+1;k[m]=best;double dm=1e18;for(int i=0;i<m;i++){double d=dist(best,k[i]);if(d<dm)dm=d;}Dd[m]=dm;
  // checks
  double rm=dm/8;if(rm<worstR)worstR=rm;for(int i=1;i<m;i++){double gap=dist(k[i],k[m])-Dd[i]/8-rm;if(gap<worstBall)worstBall=gap;}
  int a=abs(best.x)>abs(best.y)?abs(best.x):abs(best.y);if(a-rm-7*N0<worstSup)worstSup=a-rm-7*N0;
  double bound=16*N0+(2*rho+2)*m;double sz=a+rm;for(int j=0;j<=n;j++){int q=abs(k[j].x)>abs(k[j].y)?abs(k[j].x):abs(k[j].y);if(q+s[j]>sz)sz=q+s[j];}if(sz/bound>maxSize)maxSize=sz/bound;}
 printf("rho %.0f N0 %.0f K %d mode %d: min r_i %.3f (>2?) min ball gap %.2f (>=%.1f?) min dist to 7N0 box %.2f (>0?) max size/bound %.3f (<=1?) max [sum_{dU} d^-4 rho^2] %.3f (<= 64?) boundary pts %ld\n",rho,N0,K,mode,worstR,worstBall,0.625*rho,worstSup,maxSize,maxS,totb);return 0;}
