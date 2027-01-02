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
int main(int argc,char**argv){double beta=atof(argv[1]);printf("beta=%.2f\n  eps      w   n     tau     Phi_upper    4logZ(n,w)-2n log l1(2w): flux part   vacuum part\n",beta);
  double EPS[4]={3e-2,1e-2,3e-3,1e-3};for(int ie=0;ie<4;ie++)for(int ww=atoi(argv[2]);ww<=atoi(argv[3]);ww++){double eps=EPS[ie];double lam[5],l2[1];setup(ww,3,beta,eps);topk(5,lam);free(D);setup(2*ww,ww>=4?2:3,beta,eps);topk(1,l2);free(D);
    for(int mult=1;mult<=2;mult++){double tau=mult*2.9*log(1/eps);int n=(int)ceil(tau/(eps*ww));double z=0;for(int c=1;c<5;c++)z+=exp(n*log(lam[c]/lam[0]));double vac=4*n*log(lam[0])-2*n*log(l2[0]);printf("%.0e   %d  %6d  %6.1f  %.3e     %.3e  % .3e\n",eps,ww,n,tau,4*log1p(z)+vac,4*log1p(z),vac);fflush(stdout);}}}
