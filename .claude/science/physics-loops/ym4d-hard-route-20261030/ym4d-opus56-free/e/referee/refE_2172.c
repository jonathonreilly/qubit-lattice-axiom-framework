/* Referee E.  Test E: identities (2172) and the one after (2176), on one free massive real scalar (mass 1, improved stress).
   Same variables as refE_scalar.c:  x in (0,1), kappa in R^2, s = kappa^2 + 1/(x(1-x)), measure dx d^2kappa/2.
   (2172):  (4S + (1/2)[S,[S,B_z]]) h = 18 { S^2 Z(g) + 4 S Z(Dg) + Z(D^2 g) + 4M[S I(g) + I(Dg)] - 4 S T(g) },  D = plane Laplacian.
   (2176'): (S A + A S - 2 S B_z S) h = 36 { M[S I(g) + I(Dg)] + S[Z(Dg) - 2T(g)] },   A = M B_I M.
   Everything paired with an output test phi(s).  Test profile g = q^n exp(-a q), q = r^2. */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define PI 3.14159265358979323846
#define NP 12
static void gauleg(int n,double*x,double*w){int i,j;for(i=0;i<n;i++){double z=cos(PI*(i+0.75)/(n+0.5)),z1,pp;do{double p1=1,p2=0;for(j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=-z;w[i]=2/((1-z*z)*pp*pp);}}
static double K0(double x){double h=0.05,s=0.5*exp(-x);int i;for(i=1;i<400;i++){double t=exp(-x*cosh(i*h));s+=t;if(t<1e-18*s)break;}return s*h;}
typedef struct{double c[NP];double a;}P;              /* sum c_k q^k exp(-a q) */
static double val(P*f,double q){double s=0;int k;for(k=NP-1;k>=0;k--)s=s*q+f->c[k];return s*exp(-f->a*q);}
static P dq(P*f){P r;int k;r.a=f->a;for(k=0;k<NP;k++)r.c[k]=(k+1<NP?(k+1)*f->c[k+1]:0)-f->a*f->c[k];return r;}   /* d/dq */
static P lapP(P*f){P d=dq(f),dd=dq(&d),r;int k;r.a=f->a;for(k=0;k<NP;k++)r.c[k]=4*d.c[k]+4*(k?dd.c[k-1]:0);return r;}
#define NT 400
static double tt[NT],tw[NT];
static void initt(){int i;double h=0.027;for(i=0;i<NT;i++){double v=-7.0+i*h;double t=exp(v-exp(-v));tt[i]=t;tw[i]=h*t*(1+exp(-v));}}
static double fact(int n){double f=1;int i;for(i=2;i<=n;i++)f*=i;return f;}
/* h_g(s) = 6 s^2 int r K0(m r) g dr ; for q^n exp(-a q):  (6 n!/4) s^2 int t^n e^-t/(a t+s/4)^(n+1) dt */
static void hg(int n,double a,double s,double*h,double*hp){double I=0,J=0;int i;for(i=0;i<NT;i++){double t=tt[i];if(t>80||t<1e-60)continue;double d=a*t+s/4;double q=tw[i]*exp(-t)*pow(t/d,n)/d;I+=q;J+=-q*(n+1)/(4*d);}double c=6*fact(n)/4;*h=c*s*s*I;*hp=c*(2*s*I+s*s*J);}
int main(){
  int n=4;double a=0.8,pw=2.0,qq=3.0; int i,j,k;
  P g;memset(&g,0,sizeof g);g.a=a;g.c[n]=1; P L1=lapP(&g),L2=lapP(&L1); P g1=dq(&g),L11=dq(&L1); P g2=dq(&g1);
  initt(); int NX=64;double X[64],WX[64];gauleg(NX,X,WX); int NG=24;double Gx[24],Gw[24];gauleg(NG,Gx,Gw);
  int PK=44,NK=PK*NG,PL=30,NL=PL*NG; double *ka=malloc(8*NK),*wk=malloc(8*NK),*la=malloc(8*NL),*wl=malloc(8*NL); double kmax=70,lmax=15;
  for(i=0;i<PK;i++){double A=kmax*pow((double)i/PK,2.2),B=kmax*pow((double)(i+1)/PK,2.2);for(j=0;j<NG;j++){ka[i*NG+j]=0.5*(A+B)+0.5*(B-A)*Gx[j];wk[i*NG+j]=0.5*(B-A)*Gw[j];}}
  for(i=0;i<PL;i++){double A=lmax*pow((double)i/PL,2.0),B=lmax*pow((double)(i+1)/PL,2.0);for(j=0;j<NG;j++){la[i*NG+j]=0.5*(A+B)+0.5*(B-A)*Gx[j];wl[i*NG+j]=0.5*(B-A)*Gw[j];}}
  double *B0=malloc(8L*NK*NL),*B1=malloc(8L*NK*NL),*B2=malloc(8L*NK*NL);
  for(j=0;j<NL;j++)for(k=0;k<NK;k++){double y=la[j]*ka[k];B0[(long)j*NK+k]=j0(y);B1[(long)j*NK+k]=j1(y);B2[(long)j*NK+k]=jn(2,y);}
  double n1=0, bz22=0,bz11=0,bz02=0, a10=0,a01=0;      /* <S phi,h>, <S^2phi,Bz h>, <S phi,Bz S h>, <phi,Bz S^2 h>, <S phi,A h>, <phi,A S h> */
  double Z2g=0,Z1L=0,Z0LL=0,I3g=0,I1L=0,T1g=0;
  double *f0=malloc(8*NK),*f1=malloc(8*NK),*f2=malloc(8*NK),*e1=malloc(8*NK),*e3=malloc(8*NK),*c1=malloc(8*NK);
  for(i=0;i<NX;i++){double x=0.5+0.5*X[i],wx=0.5*WX[i],u=x*(1-x),mx=1/sqrt(u),z0=2*(x-0.5)*(x-0.5)-1.0/6,c23=2.0/3,I0=(2*x-1)*sqrt(u);
    for(k=0;k<NK;k++){double kp=ka[k],w=wk[k],s=kp*kp+mx*mx,z=z0+c23/s,zs=-c23/(s*s),h,hp;hg(n,a,s,&h,&hp);double p=pow(s,pw)*exp(-s/qq),pd=(pw/s-1/qq)*p,ds=2*kp,me=wx*PI*kp*w;
      n1+=1.5*me*s*p*h*z*z;
      double D2=(2*s*p*z+s*s*pd*z+s*s*p*zs)*ds, D1=(p*z+s*pd*z+s*p*zs)*ds, D0=(pd*z+p*zs)*ds;
      double E0=(hp*z+h*zs)*ds, E1=(h*z+s*hp*z+s*h*zs)*ds, E2=(2*s*h*z+s*s*hp*z+s*s*h*zs)*ds;
      bz22+=1.5*me*D2*E0; bz11+=1.5*me*D1*E1; bz02+=1.5*me*D0*E2;
      /* <lam I M a, lam I M b> , column I_i M a = -(2x-1) sqrt(u) kappa_i a */
      {double A=I0*s*p,B=I0*h,dA=I0*(s*p+kp*(p+s*pd)*ds),dB=I0*(h+kp*hp*ds);a10+=me*(dA*dB+A*B);}
      {double A=I0*p,B=I0*s*h,dA=I0*(p+kp*pd*ds),dB=I0*(s*h+kp*(h+s*hp)*ds);a01+=me*(dA*dB+A*B);}
      f2[k]=w*kp*z*s*s*p;f1[k]=w*kp*z*s*p;f0[k]=w*kp*z*p;e1[k]=w*kp*kp*p;e3[k]=w*kp*kp*s*p;c1[k]=w*kp*kp*kp*p;   /* c1: S phi c = u kappa^2 phi */
    }
    for(j=0;j<NL;j++){double S0=0,S1=0,S2=0,P1=0,P3=0,C1=0;double*b0=B0+(long)j*NK,*b1=B1+(long)j*NK,*b2=B2+(long)j*NK;
      for(k=0;k<NK;k++){S0+=f0[k]*b0[k];S1+=f1[k]*b0[k];S2+=f2[k]*b0[k];P1+=e1[k]*b1[k];P3+=e3[k]*b1[k];C1+=c1[k]*b2[k];}
      double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L,q1=r1*r1,q2=r2*r2,dz=c23*K0(mx*L),me=wx*PI*L*wl[j]*dz;
      double og=x*val(&g,q1)+(1-x)*val(&g,q2),oL=x*val(&L1,q1)+(1-x)*val(&L1,q2),oLL=x*val(&L2,q1)+(1-x)*val(&L2,q2);
      double d1g=x*2*r1*val(&g1,q1)-(1-x)*2*r2*val(&g1,q2),d1L=x*2*r1*val(&L11,q1)-(1-x)*2*r2*val(&L11,q2),t2=x*4*q1*val(&g2,q1)+(1-x)*4*q2*val(&g2,q2);
      Z2g+=me*S2*og;Z1L+=me*S1*oL;Z0LL+=me*S0*oLL;I3g+=me*I0*P3*d1g;I1L+=me*I0*P1*d1L;T1g+=me*(-u*C1)*t2;
    }
  }
  double lhs=4*n1+0.5*bz22-bz11+0.5*bz02, rhs=18*(Z2g+4*Z1L+Z0LL+4*(I3g+I1L)-4*T1g), rm=18*(Z2g+4*Z1L+Z0LL-4*(I3g+I1L)-4*T1g);
  printf("Free massive scalar, g=r^%d exp(-%.1f r^2), phi=s^2 exp(-s/3)\n",2*n,a);
  printf("(2172): 4<S phi,h> %.10g  double commutator/2 %.10g\n",4*n1,0.5*bz22-bz11+0.5*bz02);
  printf("(2172): rhs terms 18*: S^2Z(g) %.8g  4SZ(Dg) %.8g  Z(DDg) %.8g  4M[..] %.8g  -4ST %.8g\n",18*Z2g,72*Z1L,18*Z0LL,72*(I3g+I1L),-72*T1g);
  printf("(2172): lhs %.10g   rhs %.10g   (rhs with opposite sign of the first-derivative terms %.10g)\n",lhs,rhs,rm);
  double l2=a10+a01-2*bz11,r2=36*(I3g+I1L+Z1L-2*T1g),r2m=36*(-I3g-I1L+Z1L-2*T1g);
  printf("(2176'): <Sphi,Ah>+<phi,ASh> %.10g  -2<Sphi,Bz Sh> %.10g\n",a10+a01,-2*bz11);
  printf("(2176'): lhs %.10g   rhs %.10g   (opposite sign %.10g)\n",l2,r2,r2m);
  return 0;}
