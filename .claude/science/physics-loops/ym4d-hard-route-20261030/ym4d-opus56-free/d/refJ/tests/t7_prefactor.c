/* log Z^0(beta) by thermodynamic integration vs log(2 kappa^N / det L0) ; twisted thin plane, lattice n,n,M3,M4 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct{double a,b,c,d;} Q;
static uint64_t s[4]; static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline double ur(){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return (r>>11)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static int L[4],N; static Q U[64][4]; static int up[64][4],dn[64][4],co[64][4];
static int idx(int*x){return x[0]+L[0]*(x[1]+L[1]*(x[2]+L[2]*x[3]));}
static double eta(int x,int m,int v){return ((m==0&&v==1)||(m==1&&v==0))&&co[x][0]==L[0]-1&&co[x][1]==L[1]-1?-1:1;}
static double act(){double S=0;for(int x=0;x<N;x++)for(int m=0;m<4;m++)for(int v=m+1;v<4;v++){Q p=mul(mul(U[x][m],U[up[x][m]][v]),mul(cj(U[up[x][v]][m]),cj(U[x][v])));S+=1-eta(x,m,v)*p.a;}return S;}
int main(int argc,char**argv){
  L[0]=L[1]=atoi(argv[1]);L[2]=atoi(argv[2]);L[3]=atoi(argv[3]);double bmax=atof(argv[4]);long sw=atol(argv[5]);
  N=L[0]*L[1]*L[2]*L[3]; s[0]=12345;s[1]=987654321;s[2]=5555;s[3]=42424242;for(int i=0;i<50;i++)ur();
  for(int x=0;x<N;x++){int t=x;for(int m=0;m<4;m++){co[x][m]=t%L[m];t/=L[m];}for(int m=0;m<4;m++){int y[4];memcpy(y,co[x],sizeof y);y[m]=(y[m]+1)%L[m];up[x][m]=idx(y);memcpy(y,co[x],sizeof y);y[m]=(y[m]+L[m]-1)%L[m];dn[x][m]=idx(y);}}
  for(int x=0;x<N;x++)for(int m=0;m<4;m++)U[x][m]=(Q){1,0,0,0};
  for(int x=0;x<N;x++){if(co[x][0]==L[0]-1)U[x][0]=(Q){0,1,0,0};if(co[x][1]==L[1]-1)U[x][1]=(Q){0,0,1,0};}
  printf("S(V)=%g\n",act());
  /* det L0 */
  double ld=0; int E[3][2]={{0,1},{1,0},{1,1}};
  for(int c=0;c<3;c++)for(int a=0;a<L[0];a++)for(int b=0;b<L[1];b++)for(int d=0;d<L[2];d++)for(int e=0;e<L[3];e++)
    ld+=log(4*(pow(sin(M_PI*(2*a+E[c][0])/L[0]/2),2)+pow(sin(M_PI*(2*b+E[c][1])/L[1]/2),2)+pow(sin(M_PI*d/L[2]),2)+pow(sin(M_PI*e/L[3]),2)));
  /* Simpson in x=log(1+beta) from large beta down */
  int K=48; double X=log(1+bmax),hh=X/K; double *mean=malloc((K+1)*sizeof(double)),*err=malloc((K+1)*sizeof(double));
  double S=act();
  for(int k=K;k>=0;k--){double be=exp(k*hh)-1; double st=be>1?1.2/sqrt(be):1.5; if(st>1.5)st=1.5;
    double sum=0,sum2=0;long nb=0;double bl=0;long bc=0; S=act();
    for(long t=0;t<sw+sw/10;t++){
      for(int x=0;x<N;x++)for(int m=0;m<4;m++){Q o=U[x][m];Q r={1,st*(2*ur()-1),st*(2*ur()-1),st*(2*ur()-1)};double n=1/sqrt(r.a*r.a+r.b*r.b+r.c*r.c+r.d*r.d);r.a*=n;r.b*=n;r.c*=n;r.d*=n;
        U[x][m]=mul(r,o);double S1=act(); if(ur()<exp(-be*(S1-S)))S=S1;else U[x][m]=o;}
      if(t>=sw/10){bl+=S;bc++;if(bc==sw/40){bl/=bc;sum+=bl;sum2+=bl*bl;nb++;bl=0;bc=0;}}
    }
    mean[k]=sum/nb;err[k]=sqrt((sum2/nb-mean[k]*mean[k])/(nb-1));
    for(int x=0;x<N;x++)for(int m=0;m<4;m++){Q q=U[x][m];double n=1/sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);U[x][m]=(Q){q.a*n,q.b*n,q.c*n,q.d*n};}
  }
  /* cumulative integral at several beta: use Simpson to even k */
  double I=0,e2=0; for(int k=2;k<=K;k+=2){double w0=exp((k-2)*hh),w1=exp((k-1)*hh),w2=exp(k*hh);
    I+=hh/3*(mean[k-2]*w0+4*mean[k-1]*w1+mean[k]*w2); e2+=pow(hh/3*4*err[k-1]*w1,2)+pow(hh/3*2*err[k]*w2,2);
    double be=w2-1; double lk=-3*log(2*M_PI*M_PI)+4.5*log(2*M_PI/be); double pred=log(2)+N*lk-ld;
    if(k>=K-16) printf("beta %8.2f  logZ0 %10.4f +- %.4f   pred %10.4f   diff %8.4f   beta*diff %7.3f\n",be,-I,sqrt(e2),pred,-I-pred,be*(-I-pred));}
  return 0;}
