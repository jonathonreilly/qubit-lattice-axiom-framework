/* (FH.2) and (FI.1) in the free massive scalar theory, full 3x3 matrices, arbitrary directions of q and r.
   G(q,r) = P_y(q+r) [E(q)F(r)](y) - [E(r)F(q)](y) P_y(q+r).
   Claim FH.2: G = (polynomial in q, any coefficients in r) + (polynomial in r, any coefficients in q).
   Claim FI.1: e^T G ebar and ebar^T G e are polynomial in r for each fixed q (including q = 0).
   Test: high order finite differences of G in r at fixed q, and mixed differences.                       */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static int nx,np; static double *gx,*gw;
static void leg(int n){ nx=n; gx=malloc(n*sizeof(double)); gw=malloc(n*sizeof(double));
  for(int i=0;i<n;i++){ double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,p1,p2,p3,z1;
    do{p1=1;p2=0;for(int k=0;k<n;k++){p3=p2;p2=p1;p1=((2*k+1)*z*p2-k*p3)/(k+1);} pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);
    gx[i]=z;gw[i]=2/((1-z*z)*pp*pp);} }
static double m=0.3;
typedef struct{double a[3][3];} M3;
/* psi_F(kappa,x) = k^T F_M(r) k / s,  F = 4 M^2 ( l l^T/D - ez ez^T ), l=(r,M) */
static double psiF(double kx,double ky,double x,double rx,double ry){
  double s=(kx*kx+ky*ky+m*m)/(x*(1-x)),M=sqrt(s),kz=(0.5-x)*M,D=s+rx*rx+ry*ry;
  double kl=kx*rx+ky*ry+kz*M; return 4*(kl*kl/D-kz*kz); }
static M3 EF(double y,double qx,double qy,double rx,double ry){
  double kk=sqrt(y*y/4-m*m); M3 A; memset(&A,0,sizeof A);
  for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; 
    for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np,n[3]={sn*cos(ph),sn*sin(ph),c};
      double kx=kk*n[0],ky=kk*n[1];
      double chi=x*psiF(kx-(1-x)*qx,ky-(1-x)*qy,x,rx,ry)+(1-x)*psiF(kx+x*qx,ky+x*qy,x,rx,ry);
      double w=gw[a]/2/np*7.5*y*y/(kk*kk)*chi;
      for(int i=0;i<3;i++)for(int j=0;j<3;j++) A.a[i][j]+=w*(n[i]*n[j]-(i==j)/3.); } }
  return A; }
static M3 mul(M3 A,M3 B){M3 C;for(int i=0;i<3;i++)for(int j=0;j<3;j++){C.a[i][j]=0;for(int k=0;k<3;k++)C.a[i][j]+=A.a[i][k]*B.a[k][j];}return C;}
static void G(double y,double qx,double qy,double rx,double ry,M3*L,M3*R){
  double l[3]={qx+rx,qy+ry,y},D=l[0]*l[0]+l[1]*l[1]+y*y; M3 P;
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)P.a[i][j]=D*(i==j)-2*l[i]*l[j];
  *L=mul(P,EF(y,qx,qy,rx,ry)); *R=mul(EF(y,rx,ry,qx,qy),P); }
static cd con(M3 A,int s){ cd e[3]={1,s*I,0},eb[3]={1,-s*I,0},v=0; for(int i=0;i<3;i++)for(int j=0;j<3;j++)v+=e[i]*A.a[i][j]*eb[j]; return v;}
static double binom(int n,int k){double b=1;for(int i=1;i<=k;i++)b=b*(n-k+i)/i;return b;}
int main(){ leg(90); np=128; double y=1.0;
  double qs[4][2]={{0,0},{0.4,0.3},{1.1,-0.5},{2.0,1.0}};
  double r0[2]={0.35,-0.8},u[2]={0.6,0.35}; 
  printf("m=%.2f y=%.1f; differences of order n in r at fixed q (step |u|=%.2f). columns: LHS alone, RHS alone, LHS-RHS\n",m,y,hypot(u[0],u[1]));
  for(int iq=0;iq<4;iq++){ int N=9; cd lc[12],rc[12]; double le[12][3][3],re[12][3][3];
    for(int t=0;t<=N;t++){ M3 L,R; G(y,qs[iq][0],qs[iq][1],r0[0]+(t-N/2.)*u[0],r0[1]+(t-N/2.)*u[1],&L,&R); lc[t]=con(L,1); rc[t]=con(R,1); memcpy(le[t],L.a,sizeof L.a); memcpy(re[t],R.a,sizeof R.a);}    
    printf("q=(%.1f,%.1f)\n",qs[iq][0],qs[iq][1]);
    for(int n=0;n<=N;n++){ cd a=0,b=0; for(int k=0;k<=n;k++){double s=((n-k)&1?-1:1)*binom(n,k);a+=s*lc[k];b+=s*rc[k];}
      double fl=0,fr=0,fd=0; for(int i=0;i<3;i++)for(int j=0;j<3;j++){double c=0,d=0;for(int k=0;k<=n;k++){double s=((n-k)&1?-1:1)*binom(n,k);c+=s*le[k][i][j];d+=s*re[k][i][j];} fl+=c*c;fr+=d*d;fd+=(c-d)*(c-d);} 
      printf("  n=%d  e..ebar: %.3e %.3e diff %.3e   |  full matrix: %.3e %.3e diff %.3e\n",n,cabs(a),cabs(b),cabs(a-b),sqrt(fl),sqrt(fr),sqrt(fd)); } }
  return 0; }
