/* Direct Monte Carlo of the two-sample quantity of (1960) on the 81-link torus:
      Stilde = E Q(A,U)^2 / (E Q(A,U))^2 - 1 ,   A,U independent samples of nu_b,
   Q(A,U) = int prod_e k_s(A_e g_y U_e^-1 g_x^-1) dg.  Q is estimated without bias by annealed importance sampling in s
   (two independent runs per pair).  K_L (short circuits) is used only as a control variate: Q = 1 + K_L + D. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static inline double dot(Q p,Q q){return p.a*q.a+p.b*q.b+p.c*q.c+p.d*q.d;}
static uint64_t s[4]; static inline uint64_t rotl(uint64_t x,int k){return x<<k|x>>(64-k);}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U01(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9E3779B97F4A7C15ull;uint64_t z=x;z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;s[i]=z^z>>31;}}
static Q hb(double k,Q v){ double x; for(;;){ double r=U01(); if(k<1e-6)x=2*r-1; else x=1+log(r+(1-r)*exp(-2*k))/k; double t=U01(); if(t*t<=1-x*x)break; }
  double z=2*U01()-1,ph=2*M_PI*U01(),rr=sqrt(1-x*x),q=sqrt(1-z*z); Q h={x,rr*q*cos(ph),rr*q*sin(ph),rr*z}; return mul(h,v); }
static int NB[27][3][3];
static double b=.85;
typedef Q Conf[27][3];
static void sweep(Conf L){ for(int v=0;v<27;v++)for(int i=0;i<3;i++){ Q W={0,0,0,0}; for(int j=0;j<3;j++)if(j!=i){ int vi=NB[v][i][1],vj=NB[v][j][1],vm=NB[v][j][2],vim=NB[vi][j][2];
      Q a=mul(L[vi][j],mul(cj(L[vj][i]),cj(L[v][j]))); Q c=mul(cj(L[vim][j]),mul(cj(L[vm][i]),L[vm][j]));
      W.a+=a.a+c.a;W.b+=a.b+c.b;W.c+=a.c+c.c;W.d+=a.d+c.d; }
    double n=sqrt(dot(W,W)); Q u={W.a/n,-W.b/n,-W.c/n,-W.d/n}; L[v][i]=hb(b*n,u); } }
/* short loops */
typedef struct{int n; int v[6]; int ax[6];}Loop; static Loop lp[500]; static int nl=0; static uint64_t K1[500],K2[500];
static int lineid(int a,int c,int i){ if(NB[a][i][1]==c) return 3*a+i; return 3*c+i; }
static void rec(int*pv,int*pa,int n,int len){ int cur=pv[n-1];
  if(n==len){ for(int i=0;i<3;i++)for(int q=1;q<3;q++) if(NB[cur][i][q]==pv[0]){ uint64_t lo=0,hi=0; pa[n-1]=i; for(int k=0;k<n;k++){int e=lineid(pv[k],pv[(k+1)%n],pa[k]); if(e<64)lo|=1ull<<e;else hi|=1ull<<(e-64);}
        for(int k=0;k<nl;k++)if(K1[k]==lo&&K2[k]==hi)return; K1[nl]=lo;K2[nl]=hi; lp[nl].n=n; for(int k=0;k<n;k++){lp[nl].v[k]=pv[k];lp[nl].ax[k]=pa[k];} nl++; return;} return; }
  for(int i=0;i<3;i++)for(int q=1;q<3;q++){int w=NB[cur][i][q]; int bad=w<pv[0]; for(int k=0;k<n;k++)if(pv[k]==w)bad=1; if(bad)continue; pv[n]=w;pa[n-1]=i;rec(pv,pa,n+1,len);} }
static void loops(Conf L,double*x){ for(int k=0;k<nl;k++){Q p={1,0,0,0};for(int q=0;q<lp[k].n;q++){int a=lp[k].v[q],c=lp[k].v[(q+1)%lp[k].n],i=lp[k].ax[q]; p=mul(p,NB[a][i][1]==c?L[a][i]:cj(L[c][i]));} x[k]=2*p.a;} }
static double lphi(double t){ double h=t/2,sum=0,f=1; for(int k=0;k<40;k++){ sum+=f; f*=h*h/((k+1.0)*(k+2.0)); } return log(sum); }
static double ais(Conf A,Conf Ub,double sm,int n){ Q g[27]; for(int v=0;v<27;v++){Q one={1,0,0,0};g[v]=hb(0,one);} double lw=0,ds=sm/n;
  for(int t=0;t<n;t++){ double E=0; for(int v=0;v<27;v++)for(int i=0;i<3;i++){int y=NB[v][i][1]; E+=dot(mul(A[v][i],g[y]),mul(g[v],Ub[v][i]));} lw+=ds*E;
    if(t==n-1)break; double k=ds*(t+1);
    for(int v=0;v<27;v++){ Q W={0,0,0,0}; for(int i=0;i<3;i++){ int y=NB[v][i][1],z=NB[v][i][2]; Q a=mul(mul(A[v][i],g[y]),cj(Ub[v][i])); Q c=mul(mul(cj(A[z][i]),g[z]),Ub[z][i]); W.a+=a.a+c.a;W.b+=a.b+c.b;W.c+=a.c+c.c;W.d+=a.d+c.d; }
      double m=sqrt(dot(W,W)); Q u={W.a/m,W.b/m,W.c/m,W.d/m}; g[v]=hb(k*m,u); } }
  return exp(lw-81*lphi(sm)); }
int main(int argc,char**argv){ long N=argc>1?atol(argv[1]):20000; int n=argc>2?atoi(argv[2]):60; seed(argc>3?atol(argv[3]):11); b=argc>4?atof(argv[4]):.85; double sm=b;
  int p3[3]={1,3,9}; for(int v=0;v<27;v++)for(int i=0;i<3;i++)for(int q=0;q<3;q++){int t=(v/p3[i])%3;NB[v][i][q]=v+(((t+q)%3)-t)*p3[i];}
  for(int len=3;len<=5;len++)for(int v=0;v<27;v++){int pv[6],pa[6];pv[0]=v;rec(pv,pa,1,len);}
  double h=b/2,i1=0,i2=0; {double f=1;for(int k=0;k<40;k++){i1+=f;i2+=f/(k+2.0);f*=h*h/((k+1.0)*(k+2.0));}} double u=h*i2/i1; 
  static Conf A,Ub; for(int v=0;v<27;v++)for(int i=0;i<3;i++){Q one={1,0,0,0};A[v][i]=Ub[v][i]=hb(0,one);} for(int k=0;k<200;k++){sweep(A);sweep(Ub);}
  double pw[6]; for(int k=0;k<6;k++)pw[k]=pow(u,k);
  double mK=0,mK2=0,mD=0,mKD=0,mDD=0,mKDs=0,mDDs=0,mDs=0,mQ=0,mQQ=0,mQQs=0; static double xa[500],xu[500];
  int NBL=20; double bS[64]={0}; double bK[64]={0},bKK[64]={0},bD[64]={0},bKD[64]={0},bDD[64]={0}; long bn[64]={0};
  for(long t=0;t<N;t++){ for(int k=0;k<3;k++){sweep(A);sweep(Ub);} loops(A,xa);loops(Ub,xu); double K=0; for(int k=0;k<nl;k++)K+=pw[lp[k].n]*xa[k]*xu[k];
    double q1=ais(A,Ub,sm,n),q2=ais(A,Ub,sm,n); double d1=q1-1-K,d2=q2-1-K,dm=.5*(d1+d2);
    mK+=K;mK2+=K*K;mD+=dm;mDs+=dm*dm;mKD+=K*dm;mKDs+=K*dm*K*dm;mDD+=d1*d2;mDDs+=d1*d2*d1*d2;mQ+=.5*(q1+q2);mQQ+=q1*q2;mQQs+=q1*q2*q1*q2;
    int B=t*NBL/N; bn[B]++;bK[B]+=K;bKK[B]+=K*K;bD[B]+=dm;bKD[B]+=K*dm;bDD[B]+=d1*d2; }
  mK/=N;mK2/=N;mD/=N;mKD/=N;mDD/=N;mQ/=N;mQQ/=N;
  double M=1+mK+mD, var=(mK2-mK*mK)+2*(mKD-mK*mD)+(mDD-mD*mD);
  printf("b=s=%g pairs=%ld anneal steps=%d r1=%.8f\n",b,N,n,u);
  printf("M = E Q = %.6f  (raw %.6f)   Var K_L = %.7f  2Cov(K_L,D) = %.7f  Var D = %.7f   E D = %.6f\n",M,mQ,mK2-mK*mK,2*(mKD-mK*mD),mDD-mD*mD,mD);
  double a=0,a2=0; for(int B=0;B<NBL;B++){double c=bn[B]; double k=bK[B]/c,kk=bKK[B]/c,d=bD[B]/c,kd=bKD[B]/c,dd=bDD[B]/c; double v=(kk-k*k)+2*(kd-k*d)+dd-d*d,m=1+k+d; bS[B]=v/(m*m); a+=bS[B];a2+=bS[B]*bS[B];}
  a/=NBL; double se=sqrt((a2/NBL-a*a)/(NBL-1)); printf("Stilde = Var(Q)/M^2 = %.6f +- %.6f  (blocks mean %.6f);  claimed (2012): < 0.00813\n",var/(M*M),se,a);
  printf("raw estimate E Q^2/(E Q)^2-1 = %.6f, rel. noise per product %.3f, stat. error about %.6f\n",mQQ/(mQ*mQ)-1,sqrt(mQQs/N-mQQ*mQQ)/mQQ,sqrt(mQQs/N-mQQ*mQQ)/mQQ/sqrt(N));
  return 0;}
