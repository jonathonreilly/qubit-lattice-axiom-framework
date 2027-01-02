// Sanity check of Theorem 12 (a) for N = 0 (u = U, W = 1): SU(2) Wilson theory at large beta on two volumes.
// F_p = min(1, beta |1-U_p|^2), |1-u|^2 = 2(1 - Re u). Compare E F and Cov(F_p, F_{p+R e_nu}), nu orthogonal to p,
// with the Gaussian values phi_1, ga(R) for G(R) = (1/V) sum_k (q1^2+q2^2)/q^2 cos(k_3 R).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t S[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(S[1]*5,7)*9,t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rotl(S[3],45);return r;}
static inline double U01(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q add(Q x,Q y){Q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return r;}
int L[4],V;Q*u;int*up,*dn;
static Q staple(int x,int m){Q s={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){int xm=up[4*x+m],xn=up[4*x+n],xd=dn[4*x+n],xdm=up[4*xd+m];
 s=add(s,mul(mul(u[4*xm+n],cj(u[4*xn+m])),cj(u[4*x+n])));
 s=add(s,mul(mul(cj(u[4*xdm+n]),cj(u[4*xd+m])),u[4*xd+n]));}return s;}
static void hb(int x,int m,double beta){Q A=staple(x,m);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);double bk=beta*k;double x0;
 for(;;){double r1=-log(U01())/bk,r2=-log(U01())/bk,c=cos(2*M_PI*U01());double dl=r1*c*c+r2;double r4=U01();if(r4*r4<=1-dl/2){x0=1-dl;break;}}
 double r=sqrt(1-x0*x0),ct=2*U01()-1,st=sqrt(1-ct*ct),ph=2*M_PI*U01();Q g={x0,r*st*cos(ph),r*st*sin(ph),r*ct};Q Ai=cj(A);Ai.a/=k;Ai.b/=k;Ai.c/=k;Ai.d/=k;u[4*x+m]=mul(g,Ai);}
static void orx(int x,int m){Q A=staple(x,m);double k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d;Q Ai=cj(A);Q r=mul(mul(Ai,cj(u[4*x+m])),Ai);r.a/=k2;r.b/=k2;r.c/=k2;r.d/=k2;u[4*x+m]=r;}
static double gauss(void){return sqrt(-2*log(U01()))*cos(2*M_PI*U01());}
int main(int c,char**v){double beta=atof(v[1]);for(int i=0;i<4;i++)L[i]=atoi(v[2+i]);int sw=atoi(v[6]);V=L[0]*L[1]*L[2]*L[3];
 S[0]=12345+V;S[1]=6789;S[2]=424242;S[3]=99;for(int i=0;i<50;i++)nx();
 u=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);
 for(int x=0;x<V;x++){int y[4],t=x;for(int i=0;i<4;i++){y[i]=t%L[i];t/=L[i];}for(int i=0;i<4;i++){int st=1;for(int j=0;j<i;j++)st*=L[j];up[4*x+i]=x+((y[i]+1)%L[i]-y[i])*st;dn[4*x+i]=x+((y[i]+L[i]-1)%L[i]-y[i])*st;Q o={1,0,0,0};u[4*x+i]=o;}}
 double*F=malloc(sizeof(double)*6*V);const int RM=4;double sF=0,sFF[5]={0};long nm=0;double b2[5]={0};int nb=0;double bF=0,bFF[5]={0};int bl=0;double mF2=0,mC[5]={0},mC2[5]={0},mF=0;
 for(int s=-sw/10;s<sw;s++){for(int m=0;m<4;m++)for(int x=0;x<V;x++)hb(x,m,beta);for(int o=0;o<3;o++)for(int m=0;m<4;m++)for(int x=0;x<V;x++)orx(x,m);
  if(s<0)continue;int p=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++,p++)for(int x=0;x<V;x++){Q P=mul(mul(u[4*x+m],u[4*up[4*x+m]+n]),mul(cj(u[4*up[4*x+n]+m]),cj(u[4*x+n])));double q=2*beta*(1-P.a);F[6*x+p]=q<1?q:1;}
  double f=0,ff[5]={0};p=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++,p++)for(int x=0;x<V;x++){f+=F[6*x+p];for(int k=0;k<4;k++)if(k!=m&&k!=n){int y=x;for(int R=1;R<=RM;R++){y=up[4*y+k];ff[R]+=F[6*x+p]*F[6*y+p];}}}
  f/=6.0*V;bF+=f;for(int R=1;R<=RM;R++)bFF[R]+=ff[R]/(12.0*V);bl++;
  if(bl==sw/20){double mu=bF/bl;mF+=mu;mF2+=mu*mu;for(int R=1;R<=RM;R++){double co=bFF[R]/bl-mu*mu;mC[R]+=co;mC2[R]+=co*co;}nb++;bl=0;bF=0;memset(bFF,0,sizeof bFF);}}
 // Gaussian prediction
 double G[5]={0};for(int a=0;a<L[0];a++)for(int b=0;b<L[1];b++)for(int e=0;e<L[2];e++)for(int d=0;d<L[3];d++){double q[4]={4*pow(sin(M_PI*a/L[0]),2),4*pow(sin(M_PI*b/L[1]),2),4*pow(sin(M_PI*e/L[2]),2),4*pow(sin(M_PI*d/L[3]),2)};double t=q[0]+q[1]+q[2]+q[3];if(t<1e-12)continue;for(int R=0;R<=RM;R++)G[R]+=(q[0]+q[1])/t*cos(2*M_PI*e*R/L[2])/V;}
 // phi_1 and Hermite (Laguerre) coefficients of f(x)=min(1,|x|^2) for x ~ N(0,G0 1_3): f as function of r^2/(2G0)=z, weight z^{1/2}e^{-z}/Gamma(3/2)
 double G0=G[0];int M=400000;double h=40.0/M,phi=0,l1=0,l2=0;for(int i=0;i<M;i++){double z=(i+0.5)*h,w=sqrt(z)*exp(-z)/(sqrt(M_PI)/2)*h;double f=2*G0*z<1?2*G0*z:1;phi+=w*f;l1+=w*f*(1.5-z);l2+=w*f*(z*z/2-2.5*z+15.0/8);}
 double n1=1.5,n2=15.0/8;
 printf("beta=%g L=%d %d %d %d: E F = %.6f +- %.6f, Gaussian phi_1 = %.6f\n",beta,L[0],L[1],L[2],L[3],mF/nb,sqrt((mF2/nb-mF/nb*mF/nb)/(nb-1)),phi);
 for(int R=1;R<=RM;R++){double rho=G[R]/G0;double ga=rho*rho*l1*l1/n1+pow(rho,4)*l2*l2/n2;printf("  R=%d: Cov = %.7f +- %.7f, Gaussian ga(R) = %.7f (rho=%.5f)\n",R,mC[R]/nb,sqrt((mC2[R]/nb-mC[R]/nb*mC[R]/nb)/(nb-1)),ga,rho);}
 return 0;}
