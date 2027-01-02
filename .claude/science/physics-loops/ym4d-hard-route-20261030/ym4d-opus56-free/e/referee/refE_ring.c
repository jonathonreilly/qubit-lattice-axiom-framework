/* Referee E. Test of (1883):  pi_+ omega(hh) c_+ G_g = 2 sum_j m_o^{4-j} L_j pi_2 omega((i^j d_-^j g) o E) c_+ K hh
   on ONE free massive scalar (mu=1), g=exp(4 i theta) b(r), b=r^(4+2n) exp(-a r^2), hh=u^(2k) exp(-A u^2).
   Rows from (1614): L_0*=c_-, L_1*=2 sqrt2 I_-, L_2*=3z, L_3*=-2 sqrt2 I_+, L_4*=c_+ .                       */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define PI 3.14159265358979323846
static int NG=24; static double GLx[64],GLw[64];
static void gauleg(int n,double*x,double*w){int i,j;for(i=0;i<n;i++){double z=cos(PI*(i+0.75)/(n+0.5)),z1,pp;do{double p1=1,p2=0;for(j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=-z;w[i]=2/((1-z*z)*pp*pp);}}
#define NT 400
static double tt[NT],tw[NT];
static void initt(){int i;double h=0.027;for(i=0;i<NT;i++){double v=-7.0+i*h;double t=exp(v-exp(-v));tt[i]=t;tw[i]=h*t*(1+exp(-v));}}
static double fact(int n){double f=1;int i;for(i=2;i<=n;i++)f*=i;return f;}
static double JI(int p,int q,double a,double s){ /* int t^p e^-t (a t+s/4)^-q */ double I=0;int i;for(i=0;i<NT;i++){double t=tt[i];if(t>90||t<1e-80)continue;I+=tw[i]*exp(-t)*pow(t,p)*pow(a*t+s/4,-q);}return I;}
/* polynomials times exp(-a r^2) */
#define ND 24
typedef double Pol[ND];
static double ev(Pol p,double a,double r){double s=0;int i;for(i=ND-1;i>=0;i--)s=s*r+p[i];return s*exp(-a*r*r);}
static void step(Pol p,double a,int ang,Pol q){ /* q = p' + ang p/r  for p exp(-a r^2) */int i;memset(q,0,sizeof(Pol));for(i=0;i<ND;i++)if(p[i]!=0){if(i>0)q[i-1]+=(i+ang)*p[i];if(i+1<ND)q[i+1]+=-2*a*p[i];}}
int main(){
  int NX=48,i,j,k; double X[64],WX[64]; gauleg(NX,X,WX); initt(); gauleg(NG,GLx,GLw);
  int PK=40,NK=PK*NG,PL=26,NL=PL*NG; double *ka=malloc(8*NK),*wk=malloc(8*NK),*la=malloc(8*NL),*wl=malloc(8*NL); double kmax=60,lmax=14;
  for(i=0;i<PK;i++){double a=kmax*pow((double)i/PK,2.2),b=kmax*pow((double)(i+1)/PK,2.2);for(j=0;j<NG;j++){ka[i*NG+j]=0.5*(a+b)+0.5*(b-a)*GLx[j];wk[i*NG+j]=0.5*(b-a)*GLw[j];}}
  for(i=0;i<PL;i++){double a=lmax*pow((double)i/PL,2.0),b=lmax*pow((double)(i+1)/PL,2.0);for(j=0;j<NG;j++){la[i*NG+j]=0.5*(a+b)+0.5*(b-a)*GLx[j];wl[i*NG+j]=0.5*(b-a)*GLw[j];}}
  double *B0=malloc(8L*NK*NL),*B1=malloc(8L*NK*NL),*B2=malloc(8L*NK*NL);
  for(j=0;j<NL;j++)for(k=0;k<NK;k++){double y=la[j]*ka[k];B0[(long)j*NK+k]=j0(y);B1[(long)j*NK+k]=j1(y);B2[(long)j*NK+k]=jn(2,y);}
  int n=2,kk=3; double a=0.9,A=0.6; double mu=1;
  Pol b[5]; memset(b,0,sizeof b); b[0][4+2*n]=1; for(j=0;j<4;j++) step(b[j],a,4-j,b[j+1]);
  double L=0,T[5]={0,0,0,0,0};
  for(i=0;i<NX;i++){ double x=0.5+0.5*X[i],wx=0.5*WX[i],u=x*(1-x),mx=mu/sqrt(u),z0=2*(x-0.5)*(x-0.5)-1.0/6,c23=2.0/3; double I0=(2*x-1)*sqrt(u);
    double *f1=malloc(8*NK),*f2=malloc(8*NK),*f3=malloc(8*NK),*f4=malloc(8*NK),*f5=malloc(8*NK),*f6=malloc(8*NK),*f7=malloc(8*NK);
    for(k=0;k<NK;k++){double kp=ka[k],s=kp*kp+mx*mx,z=z0+c23/s,w=wk[k],p=s*s*exp(-s/3);
      double Kh=s*fact(kk)/4*JI(kk,kk+1,A,s), G=pow(s,5)*fact(4+n)/32*JI(n,n+5,a,s); double k3=w*kp*kp*kp,k2=w*kp*kp,k1=w*kp;
      f1[k]=k3*p/s; f2[k]=k3*G/s; f3[k]=k3*Kh/s; f4[k]=k3*p*s; f5[k]=k2*p*s; f6[k]=k1*z*p*s; f7[k]=k2*p; }
    for(j=0;j<NL;j++){double *b0=B0+(long)j*NK,*b1=B1+(long)j*NK,*b2=B2+(long)j*NK; double s1=0,s2=0,s3=0,s4=0,s5=0,s6=0,s7=0;
      for(k=0;k<NK;k++){s1+=f1[k]*b2[k];s2+=f2[k]*b2[k];s3+=f3[k]*b2[k];s4+=f4[k]*b2[k];s5+=f5[k]*b1[k];s6+=f6[k]*b0[k];s7+=f7[k]*b1[k];}
      double lam=la[j],r1=sqrt((1-x)/x)*lam,r2=sqrt(x/(1-x))*lam,me=wx*PI*lam*wl[j]; double BB[5]; int jj;
      for(jj=0;jj<5;jj++)BB[jj]=x*ev(b[jj],a,r1)+(1-x)*(((4-jj)&1)?-1:1)*ev(b[jj],a,r2);
      double hh=x*pow(r1,2*kk)*exp(-A*r1*r1)+(1-x)*pow(r2,2*kk)*exp(-A*r2*r2);
      L+=me*u*u*s1*s2*hh; double ket=-u*s3;
      T[0]+=2*me*ket*(-u*s4)*BB[0]; T[1]+=2*me*ket*(-2*I0*s5)*BB[1]; T[2]+=2*me*ket*(-3*s6)*BB[2]; T[3]+=2*me*ket*(-2*I0*s7)*BB[3]; T[4]+=2*me*ket*(-u*s1)*BB[4];}
    free(f1);free(f2);free(f3);free(f4);free(f5);free(f6);free(f7);}
  printf("(1883), free massive scalar: lhs %.12g\n  rhs %.12g   (j=0..4: %.8g %.8g %.8g %.8g %.8g)\n",L,T[0]+T[1]+T[2]+T[3]+T[4],T[0],T[1],T[2],T[3],T[4]);
  return 0;}
