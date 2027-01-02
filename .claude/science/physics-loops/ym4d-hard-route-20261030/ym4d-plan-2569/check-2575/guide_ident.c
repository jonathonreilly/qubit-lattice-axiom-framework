// Guide only. usage: guide_ident part ; part 1: (2) Tonelli value vs quadrature, 2: (4), 3: (14) first line, 4: (14) second line
// Each identity is evaluated with n and 4n panels so that quadrature error is visible. Fail line: refined error > 1e-9.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef double D;
static const D X[5]={0,0.5384693101056831,-0.5384693101056831,0.9061798459386640,-0.9061798459386640};
static const D W[5]={0.5688888888888889,0.4786286704993665,0.4786286704993665,0.2369268850561891,0.2369268850561891};
static void K01(D z,D*k0,D*k1){ // trapezoid in t: spectrally accurate for this integrand
  D tm=acosh(1+45.0/z)+0.5,h=tm/160,s0=0.5*exp(0*z),s1=0.5; // scaled by e^{z}
  for(int i=1;i<=160;i++){D t=i*h,e=exp(-z*(cosh(t)-1)); s0+=e; s1+=e*cosh(t);} *k0=s0*h; *k1=s1*h; }
// returns e^{2a} times I1,I3,I5 at u=a*a
static void I(D u,D*i1,D*i3,D*i5){ D a=sqrt(u),z=2*a,k0,k1; K01(z,&k0,&k1); D k2=k0+2/z*k1,k3=k1+4/z*k2;
  D e=exp(-z); *i1=M_PI*a*k1*e; *i3=1.5*M_PI*a*a*k2*e; *i5=15*M_PI/4*a*a*a*k3*e; }
static D Phi(D x){ D a=sqrt(x),z=2*a,k0,k1; K01(z,&k0,&k1); D k2=k0+2/z*k1,k3=k1+4/z*k2,k4=k2+6/z*k3; return 15*M_PI/4*x*x*k4*exp(-z);}
static int n; static D m[8],w[8];
static D Z(D t){D r=0,a,b,c;for(int i=0;i<n;i++){I(t*t*m[i],&a,&b,&c);r+=w[i]*t*t*m[i]*c;}return r/3;}
static D V(D t){D r=0,a,b,c;for(int i=0;i<n;i++){I(t*t*m[i],&a,&b,&c);r+=w[i]*t*t*m[i]*b;}return 5*r;}
static D LZ(D t){D r=0,a,b,c;for(int i=0;i<n;i++){D u=t*t*m[i];I(u,&a,&b,&c);r+=w[i]*(2*u*c-5*u*u*b);}return r/3;}
static D LLZ(D t){D r=0,a,b,c;for(int i=0;i<n;i++){D u=t*t*m[i];I(u,&a,&b,&c);r+=w[i]*(2*(2*u*c-5*u*u*b)-5*(4*u*u*b-3*u*u*u*a));}return r/3;}
static D IT(D T){D r=0;for(int i=0;i<n;i++)r+=w[i]*Phi(T*T*m[i]);return r/6;}
static int part;
static D g(D y){D t=exp(y); if(part==1)return Z(t); if(part==2)return V(t);
  D z=Z(t),l=LZ(t),ll=LLZ(t),Lf=l-8*z,LLf=ll-16*l+64*z; if(part==3)return (LLf-Lf)/4;
  return 25*z+5*Lf+(LLf-Lf)/4; }
static D quad(D a,D b,int p){D h=(b-a)/p,s=0;for(int i=0;i<p;i++){D c=a+(i+0.5)*h;for(int k=0;k<5;k++)s+=W[k]*g(c+0.5*h*X[k]);}return s*h/2;}
static D U(void){return rand()/(D)RAND_MAX;}
int main(int c,char**v){ part=atoi(v[1]); srand(2575); D e1=0,e2=0; int cases=0;
 for(int tr=0;tr<40;tr++){ n=1+rand()%6; D mn=1e9; for(int i=0;i<n;i++){m[i]=pow(10,-6+7.2*U());w[i]=pow(10,-3+4*U());if(m[i]<mn)mn=m[i];}
  D Ts[3]={0.7,3,40}; for(int q=0;q<3;q++){ D T=Ts[q]; if(T*sqrt(mn)>12)continue; // reading below 1e-10 of scale: skip
   D end=log(40/sqrt(mn)); if(end<log(T)+0.5)end=log(T)+0.5; D ex;
   if(part==1)ex=IT(T); else if(part==2)ex=2*(IT(T)-V(T)/12); else if(part==3)ex=(72*IT(T)+9*Z(T)+(8*Z(T)-LZ(T)))/4;
   else ex=3*IT(T)+((8*Z(T)-LZ(T))-11*Z(T))/4;
   D a=fabs(quad(log(T),end,60)/ex-1),b=fabs(quad(log(T),end,240)/ex-1); if(a>e1)e1=a; if(b>e2)e2=b; cases++; } }
 printf("part %d cases %d  max relative error: 60 panels %.2e, 240 panels %.2e  %s\n",part,cases,e1,e2,e2<1e-9?"PASS":"FAIL"); return 0; }
