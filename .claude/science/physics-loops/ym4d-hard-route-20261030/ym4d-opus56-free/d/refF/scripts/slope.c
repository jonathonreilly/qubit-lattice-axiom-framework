// End-to-end test of the mechanism of Theorem 4 in a solvable analogue with D=2:
// U(1) gauge field in the 12-plane (weight exp((cos F -1)/eps)/z) coupled to one XY sheet (coupling beta) attached to it on one side.
// Exact dual: heights m in Z on plaquettes, weight prod_bonds I_{dm}(beta)/I_0 * prod_sites h_m, h_m=I_m(1/eps)/I_0(1/eps).
// Phi(n,w)=4 log Z(n,w)-log Z(2n,2w);  prediction: Phi->0 for w ~ A log(1/eps), n eps w = tau ~ w ; and logZ(n,w) = n log mu - tau s/2 + small.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int F,Bq,w;static long dim;static double *D,E[31][31];
static double ratI(int m,double y){ // I_m(y)/I_0(y) by downward recurrence
  int N=m+60+(int)(3*sqrt(y)*4);double r=0,p=1;static double R[4000];for(int nu=N;nu>=1;nu--){r=1.0/(2*nu/y+r);if(nu<4000)R[nu]=r;}for(int k=1;k<=m;k++)p*=R[k];return p;}
static void mulT(double*v,double*t){for(long i=0;i<dim;i++)v[i]*=D[i];long st=1;for(int u=0;u<w;u++){memset(t,0,dim*8);long hi=dim/(st*Bq);
   for(long h=0;h<hi;h++)for(int a=0;a<Bq;a++){double*s=v+(h*Bq+a)*st;for(int b=0;b<Bq;b++){double e=E[a][b];double*d=t+(h*Bq+b)*st;for(long l=0;l<st;l++)d[l]+=e*s[l];}}memcpy(v,t,dim*8);st*=Bq;}for(long i=0;i<dim;i++)v[i]*=D[i];}
static void setup(int ww,int f,double beta,double eps){w=ww;F=f;Bq=2*F+1;dim=1;for(int u=0;u<w;u++)dim*=Bq;D=malloc(dim*8);double rb[70];for(int k=0;k<=2*F;k++)rb[k]=ratI(k,beta>0?beta:1e-9);double h[40];for(int k=0;k<=F;k++)h[k]=ratI(k,1/eps);
  for(int a=0;a<Bq;a++)for(int b=0;b<Bq;b++)E[a][b]=rb[abs(a-b)];
  for(long i=0;i<dim;i++){int m[12];long j=i;for(int u=0;u<w;u++){m[u]=j%Bq-F;j/=Bq;}double p=1;for(int u=0;u<w;u++)p*=rb[abs(m[u]-m[(u+1)%w])]*h[abs(m[u])];D[i]=sqrt(p);}}
// top eigenvalues by orthogonal iteration started from constant-height vectors
static int topk(int k,double*lam){double**V=malloc(k*sizeof*V),*t=malloc(dim*8);for(int c=0;c<k;c++){V[c]=calloc(dim,8);int hh=(c%2?1:-1)*((c+1)/2);long id=0,p=1;for(int u=0;u<w;u++){id+=(hh+F)*p;p*=Bq;}V[c][id]=1;}
  double old=0;for(int it=0;it<400;it++){for(int c=0;c<k;c++){mulT(V[c],t);for(int d=0;d<c;d++){double o=0;for(long i=0;i<dim;i++)o+=V[c][i]*V[d][i];for(long i=0;i<dim;i++)V[c][i]-=o*V[d][i];}double n=0;for(long i=0;i<dim;i++)n+=V[c][i]*V[c][i];n=sqrt(n);lam[c]=n;for(long i=0;i<dim;i++)V[c][i]/=n;}
    double s=0;for(int c=0;c<k;c++)s+=lam[c];if(fabs(s-old)<1e-15*s&&it>25)break;old=s;}for(int c=0;c<k;c++)free(V[c]);free(V);free(t);return 0;}
int main(int argc,char**argv){double beta=atof(argv[1]);int w0=atoi(argv[2]),w1=atoi(argv[3]);
 for(int ww=w0;ww<=w1;ww++){printf("beta=%.2f w=%d\n",beta,ww);double e0=0;double EPS[6]={3e-2,1e-2,3e-3,1e-3,3e-4,1e-4};double L[6];
  for(int ie=0;ie<6;ie++){double lam[1];setup(ww,3,beta,EPS[ie]);topk(1,lam);free(D);L[ie]=log(lam[0]);}
  for(int ie=0;ie<5;ie++)printf("  eps %.0e -> %.0e: -2 dlog(lambda_1)/(w d eps) = %.10f\n",EPS[ie],EPS[ie+1],-2*(L[ie]-L[ie+1])/(ww*(EPS[ie]-EPS[ie+1])));}}
