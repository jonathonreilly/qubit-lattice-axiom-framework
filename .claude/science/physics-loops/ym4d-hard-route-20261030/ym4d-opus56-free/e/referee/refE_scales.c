/* Referee E.  Test of (2363)-(2364), the two-scale identity behind (2366), (2376), (2400),
   on one free massive scalar (improved stress) and one free massive Dirac field, mu=1.  X, Y are masses squared.
   beta-space, lambda = sqrt(u) rho, u=x(1-x), rho = distance of the two particles, weights x,1-x at (1-x)rho, -x rho.
   K(X) = 3|H_X|^2 + 2X|V_X|^2 + 36( tau(f_X) - <F_X,Z(f_X)> + 2 D_X ),  claim K(X)-K(Y) = 72 <F_Y-F_X, T(u_X+u_Y)>.  */
#include <stdio.h>
#include <math.h>
#define PI 3.14159265358979323846
static void gl(int n,double*x,double*w){int i,j;for(i=0;i<n;i++){double z=cos(PI*(i+0.75)/(n+0.5)),z1,pp;do{double p1=1,p2=0;for(j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=-z;w[i]=2/((1-z*z)*pp*pp);}}
static double KK(int n,double x){double h=0.04,s=0.5*exp(-x);int i;for(i=1;i<700;i++){double c=cosh(i*h);double t=exp(-x*c)*(n==0?1:n==1?c:2*c*c-1);s+=t;if(t<1e-19*s&&x*c>40)break;}return s*h;}
static double fx(double X,double r){double z=sqrt(X)*r;if(z<1e-2){double q=z*z;return (q/4-q*q/64+q*q*q/2304)/(6*X);}return (1-j0(z))/(6*X);}
static double f1(double X,double r){double q=sqrt(X);return j1(q*r)*q/(6*X);}
static double u2(double X,double r){return jn(2,sqrt(X)*r)/(6*X);}
#define NX 48
#define NP 30
#define NG 20
static double x_[NX],w_[NX],gx[NG],gw[NG],rh[NP*NG],rw[NP*NG];static int NR=NP*NG;
static double k0m[NP*NG],k1m[NP*NG];
/* K(X) */
static void Kval(int dirac,double X,double*K,double*parts){int i,j;double H=0,V=0,tau=0,Zt=0,D=0;for(i=0;i<NX;i++){double x=0.5+0.5*x_[i],wx=0.5*w_[i],u=x*(1-x),t=2*x-1,r=sqrt(u);double n2=1+u*X,n=sqrt(n2);/* nu^2=n2/u */
   double nu2=n2/u;
   if(!dirac){double c0=t*t/2-1.0/6,e=2.0/3-c0*X;H+=wx*PI*e*e/(3*nu2*nu2);V+=wx*PI*t*t*u*(2.0/3)/nu2;}
   else{double e=t*r*X+t/(3*r);H+=wx*2*PI*(2*e*e/(3*nu2*nu2)+2.0/9*(2.0/3)/nu2);double a1=(-4*u+2*x*t)/(4*sqrt(2)),a2=(-4*u-2*(1-x)*t)/(4*sqrt(2)),a3=2*t/r/(4*sqrt(2));V+=2*wx*2*PI*((a1*a1+a2*a2)*(2.0/3)/nu2+a3*a3/(3*nu2*nu2));}
   for(j=0;j<NR;j++){double R=rh[j],me=wx*2*PI*u*R*rw[j];double r1=(1-x)*R,r2=x*R;double F=x*fx(X,r1)+(1-x)*fx(X,r2),G=x*f1(X,r1)-(1-x)*f1(X,r2);double a=KK(0,n*R),b=KK(1,n*R);double k0=k0m[j],k1=k1m[j],nu=sqrt(nu2),mx=1/r;
     if(!dirac){double c0=t*t/2-1.0/6,d=2.0/3*k0,zf=c0*X*a+2.0/3*(k0-a);tau+=0.5*me*d*d*F;Zt+=0.5*me*zf*d*F;D+=0.5*me*t*r*nu*b*d*G;}
     else{double dd=-t/(3*r)*k0,ds=-1.0/3*mx*k1,zd=t*r*X*a-t/(3*r)*(k0-a),zs=-1.0/3*(mx*k1-nu*b);tau+=me*2*(dd*dd+ds*ds)*F;Zt+=me*2*(zd*dd+zs*ds)*F;double a1=(-4*u+2*x*t)/(4*sqrt(2)),a2=(-4*u-2*(1-x)*t)/(4*sqrt(2)),a3=2*t/r/(4*sqrt(2));D+=me*sqrt(2)*(-nu*b*(a1+a2)*dd - a3*a*ds)*G;}
   }}
 *K=3*H+2*X*V+36*(tau-Zt+2*D);parts[0]=3*H;parts[1]=2*X*V;parts[2]=36*tau;parts[3]=-36*Zt;parts[4]=72*D;}
static double Tval(int dirac,double X,double Y){int i,j;double S=0;for(i=0;i<NX;i++){double x=0.5+0.5*x_[i],wx=0.5*w_[i],u=x*(1-x),t=2*x-1,r=sqrt(u);double nX=sqrt(1+u*X),nY=sqrt(1+u*Y);
   for(j=0;j<NR;j++){double R=rh[j],me=wx*2*PI*u*R*rw[j];double r1=(1-x)*R,r2=x*R;double J=x*(u2(X,r1)+u2(Y,r1))+(1-x)*(u2(X,r2)+u2(Y,r2));double k2=(nX*nX*KK(2,nX*R)-nY*nY*KK(2,nY*R))/u,k1=(nX*KK(1,nX*R)-nY*KK(1,nY*R))/r;
     if(!dirac)S+=0.5*me*(-u)*k2*(2.0/3)*k0m[j]*J;else S+=me*(-(t*t/3)*k2*k0m[j]-(1.0/3)/r*k1*k1m[j])*J;}}
 return S;}
int main(){int i,j,f;gl(NX,x_,w_);gl(NG,gx,gw);double rmax=26;for(i=0;i<NP;i++){double a=rmax*pow((double)i/NP,2.6),b=rmax*pow((double)(i+1)/NP,2.6);for(j=0;j<NG;j++){rh[i*NG+j]=0.5*(a+b)+0.5*(b-a)*gx[j];rw[i*NG+j]=0.5*(b-a)*gw[j];}}
 for(j=0;j<NR;j++){k0m[j]=KK(0,rh[j]);k1m[j]=KK(1,rh[j]);}
 double L[5]={0.05,0.5,3,20,150};
 for(f=0;f<2;f++){double K[5],p[5];printf(f?"DIRAC field mu=1 (C0=pi/10=%.8f, 4C0=%.8f, 4(a/c)C0=%.8f)\n":"SCALAR field mu=1 (C0=pi/60=%.8f, 4C0=%.8f, 4(a/c)C0=%.8f)\n",f?PI/10:PI/60,4*(f?PI/10:PI/60),4*(f?PI/10*11/18:PI/180));
  for(i=0;i<5;i++){Kval(f,L[i],&K[i],p);printf(" X=%-6g K=%.9f   3H^2 %.6f 2XV^2 %.6f 36tau %.6f -36Z %.6f 72D %.6f\n",L[i],K[i],p[0],p[1],p[2],p[3],p[4]);}
  for(i=0;i<5;i++)for(j=i+1;j<5;j++){double T=72*Tval(f,L[i],L[j]);printf(" X=%-5g Y=%-5g  K(X)-K(Y) = %.9f    72 T = %.9f   diff %.1e\n",L[i],L[j],K[i]-K[j],T,K[i]-K[j]-T);}
 }
 return 0;}
