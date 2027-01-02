/* Referee E.  Exact identities tested on ONE free massive real scalar (mass mu=1, improved stress tensor, xi=1/6).
   Internal variables: x in (0,1), kappa in R^2, m^2 = kappa^2 + mu_x^2, mu_x^2 = mu^2/(x(1-x)); measure dx d^2kappa/2.
   beta conjugate to kappa, lambda=|beta|; momentum fractions x,1-x sit at  sqrt((1-x)/x) beta, -sqrt(x/(1-x)) beta (relative to X).
   Columns: z = 2(x-1/2)^2-1/6+(2/3)mu^2/m^2,  I_i = -(2x-1) sqrt(x(1-x)) kappa_i/m,  c_pm = x(1-x) kappa_pm^2/m^2, l=-2mu^2/m^2.
   Exterior datum d_z(beta) = 2 pi (2/3) mu^2 K_0(mu_x lambda).
   Tests: (2158), (2154), (1646), (2185) radial, (2185) mixed, (2171).                                        */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#define PI 3.14159265358979323846
static double *GLx,*GLw; static int NG=24;
static void gauleg(int n,double*x,double*w){int i,j;for(i=0;i<n;i++){double z=cos(PI*(i+0.75)/(n+0.5)),z1,pp;do{double p1=1,p2=0;for(j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=-z;w[i]=2/((1-z*z)*pp*pp);}}
static double K0(double x){ /* trapezoid, integral of exp(-x cosh v) */ double h=0.05,s=0.5*exp(-x);int i;for(i=1;i<400;i++){double t=exp(-x*cosh(i*h));s+=t;if(t<1e-18*s)break;}return s*h;}
/* test functions g_n,a(r)= r^(2n) exp(-a r^2) */
typedef struct{int n;double a;}G;
static double g0(G g,double r){return pow(r,2*g.n)*exp(-g.a*r*r);}
static double g1(G g,double r){return (2*g.n/r-2*g.a*r)*g0(g,r);}
static double g2(G g,double r){double L=2*g.n/r-2*g.a*r;return (L*L-2*g.n/(r*r)-2*g.a)*g0(g,r);}
static double lap(G g,double r){return g2(g,r)+g1(g,r)/r;}
static double T2(G g,double r){return g2(g,r)-g1(g,r)/r;}
/* h_g(s)= (6 n!/4) s^2 int t^n e^-t/(a t+s/4)^(n+1) dt , and derivative in s */
static double fact(int n){double f=1;int i;for(i=2;i<=n;i++)f*=i;return f;}
#define NT 400
static double tt[NT],tw[NT];
static void initt(){int i;double h=0.03;for(i=0;i<NT;i++){double v=-7.0+ i*h*0.9;/* t=exp(v - exp(-v)) */double t=exp(v-exp(-v));tt[i]=t;tw[i]=h*0.9*t*(1+exp(-v));}}
static void hg(G g,double s,double*h,double*hp){double I=0,J=0;int i;for(i=0;i<NT;i++){double t=tt[i];if(t>80||t<1e-60)continue;double d=g.a*t+s/4;double q=tw[i]*exp(-t)*pow(t/d,g.n)/d;I+=q;J+=-q*(g.n+1)/(4*d);}double c=6*fact(g.n)/4;*h=c*s*s*I;*hp=c*(2*s*I+s*s*J);}
/* output test phi(m)= s^p exp(-s/q) */
static double pp_=2,qq_=3.0;
static double ph(double s){return pow(s,pp_)*exp(-s/qq_);} static double phd(double s){return (pp_/s-1/qq_)*ph(s);}
int main(){
  int NX=48,i,j,k; double X[64],WX[64]; gauleg(NX,X,WX); initt();
  /* kappa grid */ int PK=40; int NK=PK*NG; double *ka=malloc(8*NK),*wk=malloc(8*NK); GLx=malloc(8*NG);GLw=malloc(8*NG);gauleg(NG,GLx,GLw);
  double kmax=60; for(i=0;i<PK;i++){double a=kmax*pow((double)i/PK,2.2),b=kmax*pow((double)(i+1)/PK,2.2);for(j=0;j<NG;j++){ka[i*NG+j]=0.5*(a+b)+0.5*(b-a)*GLx[j];wk[i*NG+j]=0.5*(b-a)*GLw[j];}}
  int PL=26,NL=PL*NG; double *la=malloc(8*NL),*wl=malloc(8*NL); double lmax=14;
  for(i=0;i<PL;i++){double a=lmax*pow((double)i/PL,2.0),b=lmax*pow((double)(i+1)/PL,2.0);for(j=0;j<NG;j++){la[i*NG+j]=0.5*(a+b)+0.5*(b-a)*GLx[j];wl[i*NG+j]=0.5*(b-a)*GLw[j];}}
  /* Bessel tables */ double *B0=malloc(8L*NK*NL),*B1=malloc(8L*NK*NL),*B2=malloc(8L*NK*NL);
  for(j=0;j<NL;j++)for(k=0;k<NK;k++){double y=la[j]*ka[k];double a0=j0(y),a1=j1(y);B0[(long)j*NK+k]=a0;B1[(long)j*NK+k]=a1;B2[(long)j*NK+k]=jn(2,y);}
  G g={3,1.0},f={4,0.7};
  double mu=1;
  double A1=0,A2=0,A3=0,A4=0,A5=0,A6=0, R1=0,R2=0,R3=0,R4=0;
  double tauf=0,taug=0,rf=0,rg=0,Qfg=0,Qgf=0; double n2=0,Dl=0;
  double *hz=malloc(8*NK);
  double *Z1=malloc(8*NL),*P1=malloc(8*NL),*P2=malloc(8*NL),*P0=malloc(8*NL),*Hf=malloc(8*NL),*Hg=malloc(8*NL);
  for(i=0;i<NX;i++){ double x=0.5+0.5*X[i],wx=0.5*WX[i]; double u=x*(1-x),mx=mu/sqrt(u); double z0=2*(x-0.5)*(x-0.5)-1.0/6,c23=2.0/3*mu*mu; double I0=(2*x-1)*sqrt(u);
    double *vS=malloc(8*NK),*v0=malloc(8*NK),*v2=malloc(8*NK),*vf=malloc(8*NK),*vg=malloc(8*NK);
    for(k=0;k<NK;k++){ double kp=ka[k],s=kp*kp+mx*mx,z=z0+c23/s,zs=-c23/(s*s); double h,hp;hg(g,s,&h,&hp);double hf,hfp;hg(f,s,&hf,&hfp); double p=ph(s),pd=phd(s); double w=wk[k];
      double ds=2*kp; /* ds/dkappa */
      /* pairing measure: dx * (1/2)*2pi kappa dkappa = pi kappa dkappa */
      double me=wx*PI*kp*w;
      A1+=me*z*p*h*z;                                            /* <z phi, h z> */
      double d_zSp=(zs*s*p+z*p+z*s*pd)*ds, d_hz=(hp*z+h*zs)*ds;   A2+=me*d_zSp*d_hz;   /* <z S phi, lam^2 h z> */
      double d_zp=(zs*p+z*pd)*ds, d_shz=(h*z+s*hp*z+s*h*zs)*ds;   A3+=me*d_zp*d_shz;    /* <z phi, lam^2 S h z> */
      double a=I0*p,b=I0*h,da=I0*(p+kp*pd*ds),db=I0*(h+kp*hp*ds); A4+=me*(da*db+a*b);   /* sum_i <I_i M phi, lam^2 M h I_i> */
      /* c: C= u kp^2 phi/s,  D= u kp^2 h  ( = s h c ) */
      double C=u*kp*kp*p/s, dC=u*(2*kp*p/s+kp*kp*(pd/s-p/(s*s))*ds), D=u*kp*kp*h, dD=u*(2*kp*h+kp*kp*hp*ds); A5+=me*(dC*dD+4*C*D/(kp*kp));
      vS[k]=w*kp*z*s*p; v0[k]=w*kp*z*p; v2[k]=w*kp*kp*kp*p/s; vf[k]=w*kp*hf*z; vg[k]=w*kp*h*z; hz[k]=w*kp*kp*p;
    }
    for(j=0;j<NL;j++){ double s1=0,s0=0,s2=0,p1=0,q=0,qg=0; double*b0=B0+(long)j*NK,*b1=B1+(long)j*NK,*b2=B2+(long)j*NK; for(k=0;k<NK;k++){s1+=vS[k]*b0[k];s0+=v0[k]*b0[k];p1+=hz[k]*b1[k];s2+=v2[k]*b2[k];q+=vf[k]*b0[k];qg+=vg[k]*b0[k];}
      double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L; double dz=c23*K0(mx*L); double me=wx*PI*L*wl[j]*dz;
      double og=x*g0(g,r1)+(1-x)*g0(g,r2), ol=x*lap(g,r1)+(1-x)*lap(g,r2), o1=x*g1(g,r1)-(1-x)*g1(g,r2), o2=x*T2(g,r1)+(1-x)*T2(g,r2); double of=x*g0(f,r1)+(1-x)*g0(f,r2);
      R1+=me*s1*og; R2+=me*s0*ol; R3+=me*I0*p1*o1;  /* = i sum_i <I_i M phi, omega(d_i g) d_z>  (this sign of the Fourier convention) */
      R4+=me*(-u*s2)*o2;
      tauf+=me*dz*of; taug+=me*dz*og; rf+=me*q*L*L; rg+=me*qg*L*L; Qfg+=me*q*og; Qgf+=me*qg*of;
    }
    free(vS);free(v0);free(v2);free(vf);free(vg);
  }
  printf("Free massive scalar, g=r^6 exp(-r^2), f=r^8 exp(-0.7 r^2), phi=s^2 exp(-s/3)\n");
  double lhs=4*A1+A2+A3-4.0/3*A4, rhs=24*(R1+R2+2*R3), rhsm=24*(R1+R2-2*R3);
  printf("(2158): terms 4<hz> %.10g  S lam2 %.10g  lam2 S %.10g  mixed %.10g\n",4*A1,A2,A3,-4.0/3*A4);
  printf("(2158): rhs terms %.10g %.10g %.10g\n",24*R1,24*R2,48*R3);
  printf("(2158): lhs %.12g   rhs(+) %.12g   rhs(-) %.12g\n",lhs,rhs,rhsm);
  double lhs2=A2-4.0/3*A4+2.0/3*A5, rh2=24*(R1+2*R3-2*R4), rh2m=24*(R1-2*R3-2*R4);
  printf("(2154): lhs %.12g   rhs(+) %.12g   rhs(-) %.12g\n",lhs2,rh2,rh2m);
  printf("(1646): 24 tau(f) %.12g  <d,lam^2 Phi(f)> %.12g\n",24*tauf,rf);
  printf("(1646): 24 tau(g) %.12g  <d,lam^2 Phi(g)> %.12g\n",24*taug,rg);
  printf("(2185): Q(f,g) %.12g   Q(g,f) %.12g\n",Qfg,Qgf);
  return 0;}
