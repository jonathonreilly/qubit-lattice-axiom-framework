/* 2D O(4) model (= SU(2) principal chiral model) on a strip t=0..T, x periodic of length Lx.
   Rows t=0 and t=T are pins. weight exp(beta * sum s.s').  Middle row t=b=T/2.
   Response of the middle row to turning ONE pin spin i towards u:
        G_i = d/ddelta E[ sum_x w_x.u ] = beta E[ (sum_x w_x.u)(y_i.u) ],  y_i = interior neighbour of pin i.
   Any array H with |J_ji|<=H_ji at every pair of pins has  sum_j H_ji >= G_i  (gradient of w.u is <=1).
   pins: bottom all e0; top all e0 except ell spins equal to -e0 (ell=0: regular pins).       */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s4[4]; static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline double rnd(void){uint64_t r=s4[0]+s4[3],t=s4[1]<<17;s4[2]^=s4[0];s4[3]^=s4[1];s4[1]^=s4[2];s4[0]^=s4[3];s4[2]^=t;s4[3]=rotl(s4[3],45);return((r>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t y=z;y=(y^(y>>30))*0xbf58476d1ce4e5b9ULL;y=(y^(y>>27))*0x94d049bb133111ebULL;s4[i]=y^(y>>31);}}
static int T,X; static double*S;
#define P(t,x) (S+4*((t)*X+(x)))
static inline void field(int t,int x,double*h){double*a=P(t-1,x),*b=P(t+1,x),*c=P(t,x==0?X-1:x-1),*d=P(t,x==X-1?0:x+1);for(int i=0;i<4;i++)h[i]=a[i]+b[i]+c[i]+d[i];}
static void hb(double beta){for(int p=0;p<2;p++)for(int t=1;t<T;t++)for(int x=(t+p)&1;x<X;x+=2){double h[4];field(t,x,h);double n=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]),a=beta*n;double a0;
  if(n<1e-12){double r;double g[4];do{r=0;for(int i=0;i<4;i++){g[i]=2*rnd()-1;r+=g[i]*g[i];}}while(r>1||r<1e-6);r=sqrt(r);for(int i=0;i<4;i++)P(t,x)[i]=g[i]/r;continue;}
  for(;;){double r1=rnd(),r2=rnd(),r3=rnd(),r4=rnd();double c=cos(2*M_PI*r2);double l=-(log(r1)+c*c*log(r3))/a; if(r4*r4<=1-l/2){a0=1-l;break;}} /* 1-a0 = l, density sqrt(1-a0^2)exp(a a0) */
  double q=1-a0*a0;q=q>0?sqrt(q):0; double g[3],r;do{r=0;for(int i=0;i<3;i++){g[i]=2*rnd()-1;r+=g[i]*g[i];}}while(r>1||r<1e-6);r=sqrt(r);
  /* v = (a0, q*g/r) in frame with e0 -> h/n : multiply as quaternions  v*hhat */
  double v0=a0,v1=q*g[0]/r,v2=q*g[1]/r,v3=q*g[2]/r,H0=h[0]/n,H1=h[1]/n,H2=h[2]/n,H3=h[3]/n;double*o=P(t,x);
  o[0]=v0*H0-v1*H1-v2*H2-v3*H3;o[1]=v0*H1+v1*H0+v2*H3-v3*H2;o[2]=v0*H2+v2*H0+v3*H1-v1*H3;o[3]=v0*H3+v3*H0+v1*H2-v2*H1;}}
static void orx(void){for(int p=0;p<2;p++)for(int t=1;t<T;t++)for(int x=(t+p)&1;x<X;x+=2){double h[4];field(t,x,h);double n2=h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3];if(n2<1e-12)continue;double*o=P(t,x);double k=2*(h[0]*o[0]+h[1]*o[1]+h[2]*o[2]+h[3]*o[3])/n2;for(int i=0;i<4;i++)o[i]=k*h[i]-o[i];}}
static void fixn(void){for(int t=1;t<T;t++)for(int x=0;x<X;x++){double*o=P(t,x);double r=1/sqrt(o[0]*o[0]+o[1]*o[1]+o[2]*o[2]+o[3]*o[3]);for(int i=0;i<4;i++)o[i]*=r;}}
int main(int c,char**v){double beta=atof(v[1]);T=2*atoi(v[2]);X=atoi(v[3]);int ell=atoi(v[4]);long sw=atol(v[5]);int nor=atoi(v[6]);seed(atol(v[7]));
 if(X&1)return 1; S=calloc((size_t)(T+1)*X*4,sizeof(double));for(int t=0;t<=T;t++)for(int x=0;x<X;x++)P(t,x)[0]=1;
 for(int x=0;x<ell;x++)P(T,x)[0]=-1;
 if(beta<0){/* classical: relax, report first-row angle in the window */ for(int t=1;t<T;t++)for(int x=0;x<X;x++){double*o=P(t,x);for(int i=1;i<4;i++)o[i]=0.02*(rnd()-0.5);}fixn();
   for(long k=0;k<sw;k++)for(int p=0;p<2;p++)for(int t=1;t<T;t++)for(int x=(t+p)&1;x<X;x+=2){double h[4];field(t,x,h);double n=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]);if(n<1e-12)continue;double om=k<20?1.0:1.0;double*o=P(t,x);for(int i=0;i<4;i++)o[i]=o[i]*(1-om)+om*h[i]/n;}
   double tot[3]={0,0,0};for(int x=0;x<X;x++)for(int i=0;i<3;i++)tot[i]+=P(T/2,x)[i+1];double*y=P(T-1,ell/2);printf("classical ell=%d: row next to window: s0=%.4f transverse=%.4f ; middle row total transverse = %.4f\n",ell,y[0],sqrt(1-y[0]*y[0]),sqrt(tot[0]*tot[0]+tot[1]*tot[1]+tot[2]*tot[2]));return 0;}
 long th=sw/10;int NB=40;double bG[40]={0},bM[40]={0};long bn[40]={0};
 for(long k=-th;k<sw;k++){hb(beta);for(int r=0;r<nor;r++)orx();if((k&255)==0)fixn();if(k<0)continue;
  double M[3]={0,0,0},m0=0;for(int x=0;x<X;x++){double*o=P(T/2,x);m0+=o[0];for(int i=0;i<3;i++)M[i]+=o[i+1];}
  double g=0;if(ell==0){double A[3]={0,0,0},B[3]={0,0,0};for(int x=0;x<X;x++)for(int i=0;i<3;i++){A[i]+=P(T-1,x)[i+1];B[i]+=P(1,x)[i+1];}for(int i=0;i<3;i++)g+=beta*M[i]*(A[i]+B[i])/2/X/3;}
  else{for(int x=0;x<ell;x++)for(int i=0;i<3;i++)g+=beta*M[i]*P(T-1,x)[i+1]/ell/3;}
  int b=(int)(k*NB/sw);bG[b]+=g;bM[b]+=m0/X;bn[b]++;}
 double a=0,a2=0,m=0;for(int b=0;b<NB;b++){double q=bG[b]/bn[b];a+=q;a2+=q*q;m+=bM[b]/bn[b];}a/=NB;a2/=NB;m/=NB;
 printf("beta=%.2f b=%d X=%d ell=%d  G=%.5f +- %.5f   mid-row <s0>=%.4f\n",beta,T/2,X,ell,a,sqrt((a2-a*a)/(NB-1)),m);return 0;}
