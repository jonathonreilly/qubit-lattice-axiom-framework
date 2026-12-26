/* Independent test of steps 2,3,5,6 of the sketch (work/refute-g.md 4A) in the free massive scalar and Dirac field.
   Light-front two-particle states: fraction x, relative transverse distance r, mass 1.
   weight scalar: (30/pi) X K2^2 dx d^2r ; Dirac: (60/pi)[(1-2X)K2^2+K1^2] dx d^2r, X=x(1-x) (derived by hand, c=1 and c=6). */
#include <stdio.h>
#include <math.h>
static double Knu(double nu,double z){ /* int_0^inf exp(-z cosh t) cosh(nu t) dt, trapezoid */
  double h=0.02,s=0.5*exp(-z); for(int i=1;i<4000;i++){double t=i*h; double e=-z*cosh(t); if(e<-745&&t>1)break; double a=exp(e)*cosh(nu*t); s+=a; if(e<-60&&a<1e-22*s)break;} return s*h;}
static double g(double z){return z<1e-4?1-z*z/8: 2*j1(z)/z;}
static double m1(double z){return z<1e-12?1: z*Knu(1,z);}
static double Om(double z){ if(z<0.05){ /* series via integral of 2x(g^2-m) */ double s=0;int n=200;for(int i=0;i<n;i++){double x=(i+0.5)*z/n; double G=g(x); s+=2*x*(G*G-m1(x));} return s*z/n;}
  return 2*z*z*Knu(2,z)-4*j0(z)*j0(z)-4*j1(z)*j1(z);}
/* Gauss-Legendre 64 on demand */
static double GX[64],GW[64];
static void gl(void){int n=64;for(int i=0;i<n;i++){double x=cos(M_PI*(i+0.75)/(n+0.5)),pp=0;for(int it=0;it<60;it++){double p0=1,p1=x;for(int k=2;k<=n;k++){double p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;}pp=n*(x*p1-p0)/(x*x-1);double dx=p1/pp;x-=dx;if(fabs(dx)<1e-15)break;}GX[i]=x;GW[i]=2/((1-x*x)*pp*pp);}}
#define NT 6000
/* tables of tail integrals on log grid: G2(a)=int_a^inf K2^2 r dr, G1 same K1; H2(a)=int_a K2^2 r^3 dr ... */
static double lr0=-16,lr1=4.2,dl; static double T2[NT+1],T1[NT+1],Q2[NT+1],Q1[NT+1]; /* T: tail of r dr ; Q: tail of r^3 dr */
static void tab(void){dl=(lr1-lr0)/NT;T2[NT]=T1[NT]=Q2[NT]=Q1[NT]=0;double gx[4]={-0.861136311594053,-0.339981043584856,0.339981043584856,0.861136311594053},gw[4]={0.347854845137454,0.652145154862546,0.652145154862546,0.347854845137454};
 for(int i=NT-1;i>=0;i--){double a=0,b=0,c=0,d=0;for(int k=0;k<4;k++){double r=exp(lr0+(i+0.5+0.5*gx[k])*dl);double k2=Knu(2,r),k1=Knu(1,r);double w=gw[k]*0.5*dl*r*r;a+=w*k2*k2;b+=w*k1*k1;c+=w*r*r*k2*k2;d+=w*r*r*k1*k1;}T2[i]=T2[i+1]+a;T1[i]=T1[i+1]+b;Q2[i]=Q2[i+1]+c;Q1[i]=Q1[i+1]+d;}}
static double itp(double*T,double a){double u=(log(a)-lr0)/dl;if(u>=NT)return 0;if(u<0)u=0;int i=(int)u;double f=u-i; /* log-linear interpolation refined by cubic in log */
 if(i<1||i>NT-3||T[i+2]<=0)return T[i]*(1-f)+T[i+1]*f; double y0=log(T[i-1]),y1=log(T[i]),y2=log(T[i+1]),y3=log(T[i+2]);
 double c=y1+0.5*f*(y2-y0+f*(2*y0-5*y1+4*y2-y3+f*(3*(y1-y2)+y3-y0)));return exp(c);}
static double PI2=2*M_PI;
/* spectral densities */
static double rho(int th,double s){double r=1/s;if(r>=0.25)return 0;double v=1-4*r;return th==0?pow(v,2.5):6*pow(v,1.5)*(1+8*r/3);}
static double sint(int th,int what,double t){ /* int F(t sqrt s) rho ds ; what 0:m 1:g^2 2:Omega/s */
 /* s=4+q^2 ... use M=sqrt s, dM grid, oscillatory: composite GL with step <= min(0.05,1/(2t)) up to cutoff */
 double sum=0; double M=2; double st=0.002; while(1){ double step=st; if(step>1.0/t)step=1.0/t; double ps=0; for(int i=0;i<64;i++){double y=M+0.5*step*(1+GX[i]);double z=t*y;double F= what==0?m1(z): what==1? g(z)*g(z): Om(z)/(y*y); ps+=0.5*step*GW[i]*F*2*y*rho(th,y*y);} sum+=ps; M+=step; st*=1.3; if(what==0&&t*M>45)break; if(what!=0&&t*M>4000)break; }
 return sum; }
/* tails in s for g^2 and Omega at large z: averages. g^2 ~ (4/z^2)(2/(pi z))cos^2 -> avg 4/(pi z^3); Omega ~ -8/(pi z) - ... leading average */
static double wt(int th,double x,double*A2,double*A1){double X=x*(1-x);if(th==0){*A2=30/M_PI*X*PI2;*A1=0;}else{*A2=60/M_PI*(1-2*X)*PI2;*A1=60/M_PI*PI2;}return X;}
int main(void){gl();tab(); /* moments of Omega */
 {double s=0;double a=-14,b=log(3000.),h=0.0005;int n=(int)((b-a)/h);for(int i=0;i<n;i++){double z=exp(a+(i+0.5)*h);s+=Om(z)*h;} /* tail: Omega ~ -(8/(pi z))(1+...) */ printf("int_0^inf Omega dz/z up to 3000 = %.6e ; tail est %.3e\n",s,-8/(M_PI*3000.));}
 double ts[]={0.01,0.03,0.1,0.3,1,2,4};
 for(int th=0;th<2;th++){printf(th?"Dirac (expect 4a=44/3=14.6667)\n":"scalar (expect 4a=4/3)\n");
 for(int it=0;it<7;it++){double t=ts[it];double N=0,P=0,J=0;
  /* x integral: substitution x=0.5(1+tanh(q))? use GL panels on (0,1/2) with log spacing and symmetry */
  double lo=1e-7;int np=60;double ld=(log(0.5)-log(lo))/np;for(int p=0;p<np;p++)for(int i=0;i<64;i++){double lx=log(lo)+(p+0.5*(1+GX[i]))*ld;double x=exp(lx);double w=0.5*ld*GW[i]*x*2;/*sym*/double a2,a1;double X=wt(th,x,&a2,&a1);double sX=sqrt(X);
   double aN=t/sX,b1=t/(1-x),b2=t/x; /* particle 1 (fraction x) at (1-x) r ; particle 2 (fraction 1-x) at x r */
   #define TT(a) (a2*itp(T2,a)+a1*itp(T1,a))
   #define QQ(a) (a2*itp(Q2,a)+a1*itp(Q1,a))
   N+=w*TT(aN); P+=w*(x*TT(b1)+(1-x)*TT(b2));
   /* J=int min(X r^2,t^2)-x min((1-x)^2r^2,t^2)-(1-x)min(x^2r^2,t^2). min(c r^2,t^2)= c r^2 - (c r^2-t^2)_+ ; the c r^2 terms cancel */
   double jj= -(X*QQ(aN)-t*t*TT(aN)) + x*((1-x)*(1-x)*QQ(b1)-t*t*TT(b1)) + (1-x)*(x*x*QQ(b2)-t*t*TT(b2)); J+=w*jj;}
  double Pm=sint(th,0,t),G2=sint(th,1,t),O=sint(th,2,t);
  /* tail corrections beyond z=4000: c_uv * int 2M dM F ; g^2 avg 4/(pi z^3): int 2M dM 4/(pi t^3 M^3)=8/(pi t^3 Mc)=8/(pi t^2 zc); Omega/s avg -8/(pi z)/s: int 2 dM/M *(-8/(pi z)) = -16/(pi zc) */
  double c=th?6:1; G2+=c*8/(M_PI*t*t*4000.); O+=c*(-16/(M_PI*4000.));
  printf("t=%.2f P=%.8g intm=%.8g rel=%.1e | t^2 e=%.6g | J=%.6g 4A=%.6f\n",t,P,Pm,P/Pm-1,t*t*(G2-N),J,J-O);}}
 return 0;}
