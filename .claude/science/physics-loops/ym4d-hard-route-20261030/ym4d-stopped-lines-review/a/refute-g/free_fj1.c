/* Test of (FJ.1), DH.3, DL in free massless theories, gamma = 1 (d rho_2 = ds).
   Light-front two-particle picture:
     E(q) = x * (shift kappa -> kappa + (1-x) q) + (1-x) * (shift kappa -> kappa - x q)
     A_j(x,phi) = sqrt5 * sgn_j * d^2_{j,lam}(theta) e^{i j phi},  cos(theta) = 1-2x
   basis of the text: B_2 = e e^T/2, B_1 = (e e_z + e_z e)/2, B_0 = (3 e_z e_z - 1)/sqrt6
   lam = 0 scalar, 1 Weyl, 2 Maxwell                                                   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static double d2(int j,int l,double t){
  double c=cos(t),s=sin(t);
  if(j<0 && l<0){ int J=-l,L=-j; return d2(J,L,t);}          /* d_{-j,-l} = d_{l,j} */
  if(j==2&&l==2) return (1+c)*(1+c)/4;
  if(j==2&&l==1) return -s*(1+c)/2;
  if(j==2&&l==0) return sqrt(6.)/4*s*s;
  if(j==2&&l==-1) return -s*(1-c)/2;
  if(j==2&&l==-2) return (1-c)*(1-c)/4;
  if(j==1&&l==1) return (1+c)/2*(2*c-1);
  if(j==1&&l==0) return -sqrt(1.5)*s*c;
  if(j==1&&l==-1) return (1-c)/2*(2*c+1);
  if(j==0&&l==0) return 1.5*c*c-0.5;
  /* symmetry d_{j,l} = (-1)^{j-l} d_{l,j},  d_{j,l} = (-1)^{j-l} d_{-j,-l} */
  if(abs(l)>abs(j)) return (((j-l)%2)?-1:1)*d2(l,j,t);
  return (((j-l)%2)?-1:1)*d2(-j,-l,t);
}
static int sg(int j){return j==1?-1:1;}
static int nx; static double *gx,*gw;
static void leg(int n){ nx=n; gx=malloc(n*sizeof(double)); gw=malloc(n*sizeof(double));
  for(int i=0;i<n;i++){ double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,p1,p2,p3,z1;
    do{p1=1;p2=0;for(int k=0;k<n;k++){p3=p2;p2=p1;p1=((2*k+1)*z*p2-k*p3)/(k+1);} pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);
    gx[i]=z;gw[i]=2/((1-z*z)*pp*pp);} }
static cd ipow(cd u,int n){ cd r=1; if(n<0){u=conj(u);n=-n;} while(n--) r*=u; return r;}
typedef double (*wf)(double,double);
static double fR(double M,double R){return M*M/(M*M+R*R);}
static double one(double M,double R){return 1;}
/* (E_ij(Q) w)(y) */
static cd Eap(int i,int j,int lam,double Q,double y,wf w,double R,int np){
  cd S=0;
  for(int a=0;a<nx;a++){ double t=(gx[a]+1)*M_PI/2,wt=gw[a]*M_PI/2;
    double x=sin(t/2);x*=x; double xb=cos(t/2);xb*=xb; double r=sin(t)/2;
    double di=sg(i)*d2(i,lam,t),dj=sg(j)*d2(j,lam,t); cd s=0;
    for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np; cd u=cexp(I*ph); cd k=y*r*u;
      cd k1=k-xb*Q,k2=k+x*Q; double a1=cabs(k1),a2=cabs(k2);
      s+=ipow(u,-i)*(x*ipow(k1/a1,j)*w(a1/r,R)+xb*ipow(k2/a2,j)*w(a2/r,R)); }
    S+=di*dj*(s/np)*(sin(t)/2)*wt; }
  return 5*S; }
static cd U(int lam,double Q,double R,double y,int np,int s1){
  return Eap(2,2,lam,Q,y,fR,R,np)+s1*y/Q*Eap(1,2,lam,Q,y,fR,R,np)+y*y/(sqrt(6.)*Q*Q)*Eap(0,2,lam,Q,y,fR,R,np);}
int main(){ leg(400); int np=600;
  for(int lam=0;lam<=2;lam++) for(int i=2;i>=0;i--) printf("norm lam=%d i=%d %.12f\n",lam,i,creal(Eap(i,i,lam,1e-9,1,one,0,np)));
  double qr[4][2]={{0.7,1.9},{0.3,2.5},{1.3,4.0},{3.0,8.0}};
  for(int lam=0;lam<=2;lam++){ printf("lambda=%d\n",lam);
    for(int m=0;m<4;m++){ double Q=qr[m][0],R=qr[m][1]; cd a=U(lam,Q,R,1,np,1),b=U(lam,R,Q,1,np,1);
      printf("  Q=%.2f R=%.2f  U_Q f_R=%.10f  U_R f_Q=%.10f  diff=%.3e  imag=%.1e\n",Q,R,creal(a),creal(b),creal(a-b),cimag(a)); }
    cd a=U(lam,0.7,1.9,1,np,-1),b=U(lam,1.9,0.7,1,np,-1); printf("  control, sign of E12 flipped: %.8f %.8f\n",creal(a),creal(b)); }
  return 0; }
