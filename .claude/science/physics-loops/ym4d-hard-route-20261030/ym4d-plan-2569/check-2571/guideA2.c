/* Guide A2 (floating point, guide only). Uses path 2 of guideA.c on the light cone k=w and at k=w+1, k=w-1.
   Question: smallest rate c with |g| <= C exp(-c E), E = sqrt((1+w)(1+(w-k)+)), and whether it is uniform in R>=1.
   Also the stronger own claim |g(w,w)| <= C exp(-c w^(2/3)). Local slopes of -ln(envelope). */
#include <stdio.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
static double hn; static double h0(double v){ double a=(v-1)*(2-v); return a>0?exp(-1.0/a):0; }
static C f2(C z,double Om,double K){ int Nv=160; double dv=1.0/Nv; C th=0; for(int j=1;j<Nv;j++){ double v=1+j*dv; th+=h0(v)/hn*cexp(z*v*v)*dv; }
  th/=z; C a=csqrt(M_PI/(1-z)), b=csqrt(M_PI/z); b=b*b*b; return th*a*b*(1.5/z-K*K/(4*z*z))*cexp(-Om*Om/(4*(1-z))-K*K/(4*z)); }
static double path2(double Om,double K,double R){ double b=0.25/R; C J=0; int N=8000; double U=asinh(400*R/0.2),du=U/N;
  for(int i=0;i<=N;i++){ double u=i*du,eta=0.2*sinh(u),w=0.2*cosh(u); C z=0.5-b*eta+I*eta; double c=(i==0||i==N)?1:(i%2?4:2); J+=c*f2(z,Om,K)*(-b+I)*w; }
  J*=du/3; return -0.5/sqrt(M_PI)*cimag(J)/M_PI; }
int main(void){ int M=20000; for(int i=1;i<M;i++) hn+=h0(1+(double)i/M)/M; double Rs[4]={1,2,4,8},ws[6]={5,10,20,40,60,80},off[3]={1,0,-1};
  for(int o=0;o<3;o++) for(int a=0;a<4;a++){ double R=Rs[a],pl=0,pE=0,pt=0; printf("k=w%+g R=%g:",off[o],R);
    for(int c=0;c<6;c++){ double e=0,w=ws[c]; for(int i=0;i<=10;i++){ double w1=w+i*0.1/R*3; double x=fabs(path2(R*w1,R*(w1+off[o]),R)); if(x>e) e=x; }
      double l=-log(e),E=sqrt((1+w)*(1+(off[o]<0?-off[o]:0))),t=pow(w,2./3); if(e<1e-14){ printf(" [w=%g below 1e-14]",w); continue; }
      if(c) printf(" w=%g: dln/dE=%.2f dln/dw^(2/3)=%.2f;",w,(l-pl)/(E-pE),(l-pl)/(t-pt)); pl=l;pE=E;pt=t; } printf("\n"); }
  return 0; }
