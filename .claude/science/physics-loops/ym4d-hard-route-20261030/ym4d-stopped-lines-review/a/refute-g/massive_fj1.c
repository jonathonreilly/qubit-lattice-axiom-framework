/* (FJ.1) in the free MASSIVE scalar theory: density rho_2(s) ~ (1-4m^2/s)^{5/2}, no scale invariance.
   Two-particle amplitude of the tensor A at total mass^2 s:  psi = k^T A k / s  (k = relative 3-momentum at rest),
   s = (kappa^2+m^2)/(x(1-x)),  k = (kappa, (1/2-x) sqrt s).                                             */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static int nx; static double *gx,*gw;
static void leg(int n){ nx=n; gx=malloc(n*sizeof(double)); gw=malloc(n*sizeof(double));
  for(int i=0;i<n;i++){ double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,p1,p2,p3,z1;
    do{p1=1;p2=0;for(int k=0;k<n;k++){p3=p2;p2=p1;p1=((2*k+1)*z*p2-k*p3)/(k+1);} pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);
    gx[i]=z;gw[i]=2/((1-z*z)*pp*pp);} }
static double m=0.4;
static double fR(double M,double R){return M*M/(M*M+R*R);}
/* k^T B_j k with kappa complex, kz real */
static cd form(int j,cd kp,double kz){ double r2=creal(kp*conj(kp));
  switch(j){case 2: return kp*kp/2; case 1: return kp*kz; case 0: return (2*kz*kz-r2)/sqrt(6.);
            case -1: return conj(kp)*kz; default: return conj(kp)*conj(kp)/2;} }
static cd psi(int j,cd kp,double x,double R,int flat){ double s=(creal(kp*conj(kp))+m*m)/(x*(1-x)); double M=sqrt(s);
  return form(j,kp,(0.5-x)*M)/s*(flat?1:fR(M,R)); }
static cd Eap(int i,int j,double Q,double y,double R,int np,int flat){
  double kk=sqrt(y*y/4-m*m); cd S=0;
  for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; cd s=0;
    for(int b=0;b<np;b++){ cd k=kk*sn*cexp(I*2*M_PI*(b+0.5)/np);
      cd chi=x*psi(j,k-(1-x)*Q,x,R,flat)+(1-x)*psi(j,k+x*Q,x,R,flat);
      s+=conj(form(i,k,kk*c))/(kk*kk)*chi; }
    S+=s/np*gw[a]/2; }
  return 7.5*y*y/(kk*kk)*S; }
static cd U(double Q,double R,double y,int np){
  return Eap(2,2,Q,y,R,np,0)+y/Q*Eap(1,2,Q,y,R,np,0)+y*y/(sqrt(6.)*Q*Q)*Eap(0,2,Q,y,R,np,0);}
int main(){ leg(500); int np=800;
  for(int i=2;i>=0;i--) printf("norm i=%d %.12f\n",i,creal(Eap(i,i,1e-9,1,1,np,1)));
  double ms[4]={0.0,0.1,0.3,0.49};
  double qr[4][2]={{0.7,1.9},{0.3,2.5},{1.3,4.0},{3.0,8.0}};
  for(int t=0;t<4;t++){ m=ms[t]; printf("m=%.2f, output mass y=1\n",m);
    for(int l=0;l<4;l++){ double Q=qr[l][0],R=qr[l][1]; cd a=U(Q,R,1,np),b=U(R,Q,1,np);
      printf("  Q=%.2f R=%.2f  U_Q f_R=%.12f  U_R f_Q=%.12f diff=%.2e\n",Q,R,creal(a),creal(b),creal(a-b)); } }
  return 0; }
