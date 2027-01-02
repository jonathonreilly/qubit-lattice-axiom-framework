/* Migdal-Kadanoff flow on SU(2) class functions: weight -> weight^(L^2) (bond moving), then L^2-fold convolution. */
#include <stdio.h>
#include <math.h>
#include <string.h>
#define M 4000
#define N 160
static double t[M],h[M],chi[N+1][M];
static void init(void){for(int i=0;i<M;i++){t[i]=M_PI*(i+.5)/M;h[i]=2./M*sin(t[i])*sin(t[i]);for(int n=1;n<=N;n++)chi[n][i]=sin(n*t[i])/sin(t[i]);}}
static void ratios(const double*f,double p,double*r){double mx=-1e300;for(int i=0;i<M;i++)if(f[i]>mx)mx=f[i];static double g[M];for(int i=0;i<M;i++)g[i]=exp(p*(f[i]-mx))*h[i];
 for(int n=1;n<=N;n++){double s=0;for(int i=0;i<M;i++)s+=chi[n][i]*g[i];r[n]=s/n;}for(int n=N;n>=1;n--)r[n]/=r[1];}
static void mk(double*f,int L){double r[N+1];ratios(f,L*L,r);for(int i=0;i<M;i++){double s=0;for(int n=1;n<=N;n++)s+=n*pow(r[n]>0?r[n]:0,L*L)*chi[n][i];f[i]=log(s>1e-250?s:1e-250);}}
static void wil(double b,double*f){for(int i=0;i<M;i++)f[i]=b*cos(t[i]);}
static double beff(const double*f){double r[N+1],g[M];ratios(f,1,r);double u=r[2],lo=1e-8,hi=200;for(int k=0;k<60;k++){double m=(lo+hi)/2;wil(m,g);double q[N+1];ratios(g,1,q);if(q[2]<u)lo=m;else hi=m;}return lo;}

static double after(double b,int L,int k){static double f[M];wil(b,f);for(int i=0;i<k;i++)mk(f,L);return beff(f);}
/* sigma_L(b): Wilson coupling b' with MK^k(b') = MK^(k+1)(b) in u_{1/2}; k chosen so the shape has converged */
static double sig(double b,int L,int k){double y=after(b,L,k+1),lo=.3,hi=b;for(int i=0;i<34;i++){double m=(lo+hi)/2;if(after(m,L,k)<y)lo=m;else hi=m;}return lo;}
int main(void){init();double k1=11/(3*M_PI*M_PI);
 struct{int L;double b,c;const char*s;}T[]={{2,2.7395,2.5115,"16->8"},{2,2.6355,2.4265,"12->6"},{2,2.5115,2.2986,"8->4"},{2,2.4265,2.1768,"6->3"},{2,2.2986,1.8800,"4->2"},
 {3,2.6355,2.2986,"12->4"},{3,2.4265,1.8800,"6->2"}};
 for(int i=0;i<7;i++){double a=sig(T[i].b,T[i].L,2),b=sig(T[i].b,T[i].L,3);double tr=T[i].b-T[i].c;
  printf("L=%d %-6s beta=%.4f measured drop %.4f | MK drop %.4f (k=2) %.4f (k=3) | %s\n",T[i].L,T[i].s,T[i].b,tr,T[i].b-a,T[i].b-b,T[i].b-b<tr?"MK slower: consistent":"MK FASTER: candidate violated");}
 double q[]={3,4,6,10};for(int L=2;L<=3;L++)for(int i=0;i<4;i++){double tl=(k1+.0582/q[i])*log(L);printf("L=%d beta=%.0f MK drop %.4f, two-loop %.4f, fraction %.3f\n",L,q[i],q[i]-sig(q[i],L,3),tl,(q[i]-sig(q[i],L,3))/tl);}}
