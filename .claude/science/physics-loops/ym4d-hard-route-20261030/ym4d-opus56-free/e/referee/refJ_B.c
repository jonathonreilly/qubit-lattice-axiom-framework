// refJ_B.c (referee J): direct free-field test of (1576), second line; C version of refJ_B.py, larger Z.
// kinds: 0 scalar T_12, 1 trace-type (amplitude ~ s), 2 Dirac T_ij (m=2) pair helicity (+-),(-+): |amp|^2 = 4x(1-x)*[x^2+(1-x)^2]... , 3 Maxwell T_ij (m=2)
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#define PI 3.14159265358979323846
static double a=1,b=1,w=0.1,gam;
static double g(double r){ if(r<=1||r>=2) return 0; double u=r-1; return exp(4-1/(u*(1-u))); }
static int NG=48; static double X[64],W[64];
static void gl(int n){ for(int i=1;i<=n;i++){ double x=cos(PI*(i-0.25)/(n+0.5)),dp=1; for(int it=0;it<100;it++){ double p0=1,p1=x; for(int k=2;k<=n;k++){ double t=((2*k-1)*x*p1-(k-1)*p0)/k; p0=p1;p1=t;} dp=n*(x*p1-p0)/(x*x-1); double dx=p1/dp; x-=dx; if(fabs(dx)<1e-15) break;} X[i-1]=x; W[i-1]=2/((1-x*x)*dp*dp);} }
static double dens(int kind,double l1,double l2,double r2){
  double a1=l1/(4*a),a2=l2/(4*a),S=a1+a2+gam;
  double A=2*a2*(S-a2)/S,Cp=2*a1*gam/(a1+gam),sig2=1/(2*A),cu=gam/(a1+gam),dv=(a1+gam)/S,tu2=(a2/S)*(a2/S)*sig2;
  if(Cp*r2>700) return 0;
  double pref=(a1*a2/(PI*S))*(a1*a2/(PI*S))*(PI/A)*exp(-Cp*r2), m2=cu*cu*r2, poly=0;
  double A1=l1*l2/(4*a*a),A2=(l1+l2)/a,E2=m2+2*sig2,E4=m2*m2+8*sig2*m2+8*sig2*sig2;
  double E4u=m2*m2+8*tu2*m2+8*tu2*tu2,E4v=pow(dv,4)*8*sig2*sig2;
  if(kind==0) poly=16*a1*a1*a2*a2*dv*dv*(m2*sig2+4*(a2/S)*(a2/S)*sig2*sig2);
  else if(kind==1) poly=A1*A1*E4-2*A1*A2*E2+A2*A2;
  else if(kind==2){ // Dirac: good x bad component: amplitude (+-): sqrt(l1/l2)*k2+ *(l1 k2 - l2 k1)_+ /(...) -> at leading soft order; use covariant weight 4x(1-x) times Maxwell-type
     poly=((l2/l1)*(l2/l1)*16*pow(a1,4)*E4u)*(l1/l2)+((l1/l2)*(l1/l2)*16*pow(a2,4)*E4v)*(l2/l1);
  } else poly=(l2/l1)*(l2/l1)*16*pow(a1,4)*E4u+(l1/l2)*(l1/l2)*16*pow(a2,4)*E4v;
  return pref*poly; }
int main(){ gam=1/(2*w*w); gl(NG); const char*nm[4]={"scalar T12","trace part","Dirac-type","Maxwell Tij"};
 for(int kind=0;kind<4;kind++){ double prev=0;
  for(int e=3;e<=9;e++){ double Z=pow(10,e); double lo=log(1e-6),hi=log(45*Z); int n=900; double h=(hi-lo)/n,ext=0,tot=0;
   for(int i=0;i<=n;i++){ double l1=exp(lo+i*h),a1=l1/(4*a),Cp=2*a1*gam/(a1+gam);
    for(int j=0;j<=n;j++){ double l2=exp(lo+j*h),ex=2*b*(l1+l2)/Z; if(ex>90) continue; double wt=h*h*exp(-ex);
      if(Cp<700){ double s=0; for(int q=0;q<NG;q++){ double r=1.5+0.5*X[q]; s+=0.5*W[q]*g(r)*2*PI*r*dens(kind,l1,l2,r*r);} ext+=2*wt*l1*s; }
      double s=0,R=6.5/sqrt(Cp); for(int q=0;q<NG;q++){ double r=R*(X[q]+1)/2; s+=W[q]*R/2*2*PI*r*dens(kind,l1,l2,r*r);} tot+=wt*s; } }
   double v=ext/tot; printf("%-12s Z=1e%d  <A'(g)>/norm = %.6e",nm[kind],e,v); if(prev>0) printf("   local exponent c1 = %.4f",-log10(v/prev)); printf("\n"); fflush(stdout); prev=v; } }
 return 0; }
