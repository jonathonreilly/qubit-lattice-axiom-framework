/* (DH.3)-(DH.4) and (DL.2) in the free massive scalar theory.
   Rotated weights: input tensor of weight j about d(s,t), output tensor of weight i about d'(s,t);
   the text claims: zero whenever |i+j| > 2, for arbitrary mass functions w.                       */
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
static double m=0.2;
/* k^T B_j k with B_j built on axes X',Y,Z' where Z'=(dx,0,dz), X'=(dz,0,-dx) */
static cd form(int j,double kx,double ky,double kz,double dx,double dz){
  double X=kx*dz-kz*dx,Z=kx*dx+kz*dz; cd p=X+I*ky; double r2=X*X+ky*ky;
  switch(j){case 2:return p*p/2;case 1:return p*Z;case 0:return (2*Z*Z-r2)/sqrt(6.);case -1:return conj(p)*Z;default:return conj(p)*conj(p)/2;} }
static double bump(double M,int which){ if(which==0) return M*M/(1+M*M*M*M*M*M); if(which==1){ double u=(M-0.7)/0.35; return fabs(u)<1?exp(-1/(1-u*u)):0;} return exp(-M*M)*M; }
static cd Erot(int i,int j,double Q,double y,int which,int np,int rot,double pin,double pout){
  double kk=sqrt(y*y/4-m*m),t=y*y; cd S=0;
  for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; cd s0=0;
    for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np,kx=kk*sn*cos(ph),ky=kk*sn*sin(ph),kz=kk*c;
      for(int leg=0;leg<2;leg++){ double k1x=leg?kx+x*Q:kx-(1-x)*Q,wt=leg?1-x:x;
        double s=(k1x*k1x+ky*ky+m*m)/(x*(1-x)),M=sqrt(s),L=sqrt((Q*Q+t-s)*(Q*Q+t-s)+4*Q*Q*s);
        double dx=0,dz=1,ex=0,ez=1; if(rot){dx=2*Q*M/L;dz=(Q*Q+t-s)/L;ex=-2*Q*y/L;ez=(Q*Q+s-t)/L;}
        s0+=wt*conj(form(i,kx,ky,kz,ex,ez))/(kk*kk)*form(j,k1x,ky,(0.5-x)*M,dx,dz)/s*bump(M,which)*pow(M,pin); } }
    S+=s0/np*gw[a]/2; }
  return 7.5*y*y/(kk*kk)*S*pow(y,pout); }
int main(){ leg(600); int np=1000; 
  printf("rotated weights (out i, in j), |value| for three mass functions, Q=1.3, y=0.9, m=%.1f\n",m);
  for(int i=2;i>=-2;i--) for(int j=2;j>=-2;j--) printf("  (%2d,%2d) |i+j|=%d : %.2e %.2e %.2e   unrotated: %.2e\n",i,j,abs(i+j),cabs(Erot(i,j,1.3,0.9,0,np,1,0,0)),cabs(Erot(i,j,1.3,0.9,2,np,1,0,0)),cabs(Erot(i,j,0.4,0.6,0,np,1,0,0)),cabs(Erot(i,j,1.3,0.9,0,np,0,0,0)));
  printf("(DL.2): E22 against Q^-2[-4 y E11 M + sqrt6 (y^2 E02 + E20 M^2)] on w=exp(-M^2) M, y=0.9\n");
  leg(1500); np=3000;
  for(double Q=5;Q<=45;Q*=1.7){ double y=0.9; double a=creal(Erot(2,2,Q,y,2,np,0,0,0));
    double b=(-4*creal(Erot(1,1,Q,y,2,np,0,1,1))+sqrt(6.)*(creal(Erot(0,2,Q,y,2,np,0,0,2))+creal(Erot(2,0,Q,y,2,np,0,2,0))))/(Q*Q);
    printf("  Q=%6.2f  E22=%.4e  formula=%.4e  (E22-formula)*Q^3=%.3e  E22*Q^2=%.3e\n",Q,a,b,(a-b)*Q*Q*Q,a*Q*Q); }
  return 0; }
