/* Guide B (floating point, guide only) for (20): k_E = inverse transform of (1+erf(xi0/H^(1/2)))/2, H=sqrt(E^2+|xi|^2).
   x=(x0,r). Spatial angles done exactly: k_E = (2pi)^-4 (2pi/(i r)) int int k e^{i k r - i xi0 x0} m_E dxi0 dk over R^2,
   on the shifted plane xi0 = u - i s H x0/|x|, k = v + i s H r/|x| with its Jacobian. Contour independence: s=0.30 against s=0.40.
   Preset fail: for some direction the envelope over |x| in {1,1.1,1.2} at E=8 is more than exp(-0.05*4)=0.8187 times that at E=4. */
#include <stdio.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
static C cerf1(C z){ int n=120; double h=1.0/n; C z2=z*z,s=1+cexp(-z2); for(int i=1;i<n;i++){ double t=i*h; s+=(i%2?4:2)*cexp(-z2*t*t);} return 2/sqrt(M_PI)*z*s*h/3; }
static C kE(double E,double x0,double r,double s){ double X=sqrt(x0*x0+r*r),a=s*x0/X,b=s*r/X,L=36/(s*X)+4,h=0.16; int N=(int)(L/h); C tot=0;
  for(int i=-N;i<=N;i++) for(int j=-N;j<=N;j++){ double u=i*h,v=j*h,H=sqrt(E*E+u*u+v*v); if(s*H*X>36) continue; double Hu=u/H,Hv=v/H;
    C x=u-I*a*H,k=v+I*b*H; C jac=(1-I*a*Hu)*(1+I*b*Hv)-(-I*a*Hv)*(I*b*Hu); C HH=csqrt(E*E+x*x+k*k);
    C w=x/csqrt(HH); double ax=cabs(w); C m; if(ax>5.5) m=creal(w)>0?1:0; else m=0.5*(1+cerf1(w));
    tot+=k*cexp(I*k*r-I*x*x0)*m*jac; }
  return tot*h*h*(2*M_PI/(I*r))/pow(2*M_PI,4); }
int main(void){ double Es[4]={1,2,4,8},ang[4]={15,45,75,88}; int bad=0; double worst=0;
  for(int d=0;d<4;d++){ double e[4]; for(int q=0;q<4;q++){ e[q]=0; for(int m=0;m<3;m++){ double X=1+0.1*m,x0=X*cos(ang[d]*M_PI/180),r=X*sin(ang[d]*M_PI/180); C p=kE(Es[q],x0,r,0.40);
        if(m==0){ C p2=kE(Es[q],x0,r,0.30); double rd=cabs(p-p2)/cabs(p); if(rd>worst) worst=rd; printf("angle %g E=%g |x|=1: s=.40 % .6e%+.1ei  s=.30 % .6e  rel.diff %.1e\n",ang[d],Es[q],creal(p),cimag(p),creal(p2),rd); }
        if(cabs(p)>e[q]) e[q]=cabs(p); } }
    printf("angle %g envelopes %.3e %.3e %.3e %.3e ; rate per E*|x| between 4 and 8: %.3f\n",ang[d],e[0],e[1],e[2],e[3],-log(e[3]/e[2])/4); if(e[3]/e[2]>0.8187) bad=1; }
  printf("worst contour disagreement %.1e ; preset test: %s\n",worst,bad?"FAIL":"PASS"); return 0; }
