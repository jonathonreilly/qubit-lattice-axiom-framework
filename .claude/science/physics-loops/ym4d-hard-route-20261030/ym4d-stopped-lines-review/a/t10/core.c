/* T10: my own check of the deciding steps in work/refute-g.md section 4A.
   Nothing here is taken from the checker's programs. */
#include <stdio.h>
#include <math.h>
static double K(double nu,double z){           /* int_0^inf exp(-z cosh t) cosh(nu t) dt */
  double h=0.005,s=0; int n=4000;
  for(int i=0;i<=n;i++){double t=i*h,e=z*cosh(t); if(e>745)break; s+=(i?1:0.5)*exp(-e)*cosh(nu*t);} return s*h;}
static double g(double z){return z<1e-6?1:2*j1(z)/z;}
static double m(double z){return z<1e-9?1:z*K(1,z);}
static double lW(double l){return lgamma(l)+lgamma((3-l)/2)-l*log(2)-2*lgamma((l+1)/2)-lgamma((3+l)/2);}  /* log int J1^2 z^-l */
static double lK(double mu){return (mu-1)*log(2)+lgamma((2+mu)/2)+lgamma(mu/2);}                          /* log int z^mu K1 */
static double simpson(double(*f)(double),double a,double b,int n){double h=(b-a)/n,s=f(a)+f(b);for(int i=1;i<n;i++)s+=f(a+i*h)*(i&1?4:2);return s*h/3;}
static double fOm(double x){return 2*x*(g(x)*g(x)-m(x));}
static double scal(double x){return pow(x*(1-x),2);}
static double dirac(double x){return x*(1-x)*(x*x+(1-x)*(1-x));}
static double maxw(double x){return pow(x,4)+pow(1-x,4);}
static double (*W)(double);
static double fE(double x){ if(x<=0||x>=1)return 0; return W(x)*(1-2*x)*log((1-x)/x);}
/* tanh-sinh on (0,1), for the logarithmic ends */
static double ts(double(*f)(double)){double h=0.01,s=0;for(int i=-600;i<=600;i++){double t=i*h,u=M_PI/2*sinh(t),x=1/(1+exp(-2*u)),w=M_PI*cosh(t)*x*(1-x);if(x>0&&x<1)s+=f(x)*w;}return s*h;}
static double rG(double x){ /* 1/Gamma */ if(x<=0&&x==floor(x))return 0; return 1/tgamma(x);}
static double G(double a,double B,double C){return (B*(2-a)*(4-a)+C)*rG(2+a/2)*rG(3-a/2)/4;}
int main(void){
  double e=1e-5;
  printf("zeroth moments of 2z g^2 and 2z m : %.12f %.12f\n",8*exp(lW(1)),2*exp(lK(2)));
  printf("log moments of the same           : %.9f %.9f  (4 log 2 + 2 - 4 gamma_E = %.9f)\n",
     -8*exp(lW(1))*(lW(1+e)-lW(1-e))/(2*e), 2*exp(lK(2))*(lK(2+e)-lK(2-e))/(2*e), 4*log(2)+2-4*0.57721566490153286);
  double zs[4]={0.3,2,7,15};
  for(int i=0;i<4;i++){double z=zs[i];printf("Omega(%4.1f): integral %.9f   closed form %.9f\n",z,simpson(fOm,0,z,2000),2*z*z*K(2,z)-4*j0(z)*j0(z)-4*j1(z)*j1(z));}
  double(*L[3])(double)={scal,dirac,maxw};const char*N[3]={"scalar","Dirac","Maxwell"};double V[3]={1./3,11./18,31./18};
  for(int i=0;i<3;i++){W=L[i];printf("E[b log b] %-8s %.10f   a/c = %.10f\n",N[i],ts(fE)/ts(W),V[i]);}
  /* contradiction at b=1: G(a) = G(l-a) would be needed. B = b_3(-D), D = l+1, C free */
  for(double l=-1.5;l<=-0.45;l+=0.5){
    double D=l+1,B=pow(2,-D)*tgamma((3-D)/2)/tgamma((3+D)/2),best=1e9,bc=0;
    for(double C=-60;C<=60;C+=0.05){double d=0,M=0;for(double a=-12;a<=12;a+=0.05){double x=G(a,B,C),y=G(l-a,B,C);if(fabs(x-y)>d)d=fabs(x-y);if(fabs(x)>M)M=fabs(x);}if(d/M<best){best=d/M;bc=C;}}
    /* the same on the strip that is really available, l < a < 0 */
    double bs=1e9,bcs=0;for(double C=-60;C<=60;C+=0.05){double d=0,M=0;for(double a=l;a<=0;a+=0.01){double x=G(a,B,C),y=G(l-a,B,C);if(fabs(x-y)>d)d=fabs(x-y);if(fabs(x)>M)M=fabs(x);}if(d/M<bs){bs=d/M;bcs=C;}}
    printf("l=%.1f  B=%.4f  smallest relative asymmetry: %.3f on -12<a<12 (C=%.2f), %.2e on the strip l<a<0 (C=%.2f)\n",l,B,best,bc,bs,bcs);
  }
  int bad=0;for(int k=0;k<200;k++){int z=6+2*k,w=-4-2*k;int r=-1-z,q=-1-w; if(r%2==0||q%2==0)bad++;}
  printf("l=-1: mirror images of the forced zeros that are forced zeros themselves: %d of 400\n",bad);
  return 0;}
