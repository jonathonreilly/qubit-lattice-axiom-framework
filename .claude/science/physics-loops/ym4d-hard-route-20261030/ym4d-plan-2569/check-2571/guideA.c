/* Guide A (floating point, a guide only; no proof step rests on it).
   Transform of the curved cutoff (10), p=1, R=1 profile g_1, at (Omega,K)=(R w,R k).
   Path 1: time contour tau = s + i (sig/R) sqrt(1+s^2), ball integral in closed form.
   Path 2: Laplace representation in zeta, contour zeta = 1/2 - b|eta|/R + i eta (own derivation, section N1).
   Preset fail: on k=w+1 the envelope over w in [39,40] is not smaller than the envelope over [10,11]
   by at least the factor exp(-0.1 (sqrt 41 - sqrt 11)) = 0.7345. */
#include <stdio.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
static double hn;
static double h0(double v){ double a=(v-1)*(2-v); return a>0?exp(-1.0/a):0; }
static C S(double K,C r){ C x=K*r; return (-x*x*x*ccos(x)+3*x*x*csin(x)+6*x*ccos(x)-6*csin(x))/(K*K*K*K); }
static C path1(double Om,double K,double R,double sig0){
  int Ns=6000,Nv=160; double L=7.5,ds=2*L/Ns,dv=1.0/Nv; double sg=sig0/R; C tot=0;
  for(int j=1;j<Nv;j++){ double v=1+j*dv,hv=h0(v)/hn; C in=0;
    for(int i=0;i<=Ns;i++){ double s=-L+i*ds,q=sqrt(1+s*s); C t=s+I*sg*q,dt=1+I*sg*s/q; C r=csqrt(t*t+v*v);
      C b = K>0 ? 4*M_PI/K*S(K,r) : 4*M_PI/5*r*r*r*r*r;
      in += cexp(I*Om*t-t*t)*b*dt; }
    tot += hv*in*ds*dv; }
  return -0.5/sqrt(M_PI)*tot; }
static C f2(C z,double Om,double K){ int Nv=160; double dv=1.0/Nv; C th=0;
  for(int j=1;j<Nv;j++){ double v=1+j*dv; th+=h0(v)/hn*cexp(z*v*v)*dv; }
  th/=z; C a=csqrt(M_PI/(1-z)), b=csqrt(M_PI/z); b=b*b*b;
  return th*a*b*(1.5/z-K*K/(4*z*z))*cexp(-Om*Om/(4*(1-z))-K*K/(4*z)); }
static double path2(double Om,double K,double R){ double b=0.25/R; C J=0;
  /* eta = sinh-type map to cover [0, 400 R]; Simpson */
  int N=12000; double U=asinh(400*R/0.2),du=U/N;
  for(int i=0;i<=N;i++){ double u=i*du,eta=0.2*sinh(u),w=0.2*cosh(u); C z=0.5-b*eta+I*eta; double c=(i==0||i==N)?1:(i%2?4:2);
    J+=c*f2(z,Om,K)*(-b+I)*w; }
  J*=du/3; return -0.5/sqrt(M_PI)*cimag(J)/M_PI; }
int main(void){ int M=20000; for(int i=1;i<M;i++) hn+=h0(1+(double)i/M)/M;
  double Rs[4]={1,2,4,8}, ws[7]={0,2,5,10,20,30,40}; double worst=0; int cmp=0;
  printf("R w k path1 im1 path2 reldiff  -ln|g|/E   (E=sqrt((1+w)(1+(w-k)+)))\n");
  for(int a=0;a<4;a++) for(int c=0;c<7;c++) for(int m=0;m<5;m++){ double R=Rs[a],w=ws[c],k=m==0?w+1:m==1?w:m==2?w-1:m==3?w/2:0; if(k<0||(m>=2&&w==0)) continue;
    C p=path1(R*w,R*k,R,0.5); double q=path2(R*w,R*k,R); double E=sqrt((1+w)*(1+(w>k?w-k:0))); double rd=fabs(creal(p)-q)/fmax(fabs(q),1e-300);
    if(fabs(q)>1e-13){ cmp++; if(rd>worst) worst=rd; }
    printf("%g %g %g % .6e % .1e % .6e %.1e %.3f\n",R,w,k,creal(p),cimag(p),q,rd,-log(fabs(q))/E); }
  printf("compared %d points with |g|>1e-13, worst relative difference %.2e\n",cmp,worst);
  for(int a=0;a<4;a++){ double R=Rs[a],e1=0,e2=0; for(int i=0;i<=20;i++){ double w=10+i*0.05; double x=fabs(path2(R*w,R*(w+1),R)); if(x>e1)e1=x; w=39+i*0.05; x=fabs(path2(R*w,R*(w+1),R)); if(x>e2)e2=x; }
    printf("R=%g envelope [10,11] %.4e  [39,40] %.4e ratio %.4e  preset limit 0.7345 -> %s\n",R,e1,e2,e2/e1,e2/e1<=0.7345?"PASS":"FAIL"); }
  return 0; }
