// Check of (S2),(S4) of Lemma 4.2 in the U(1) analogue: one XY sheet on a ring of w sites, background A (longitudinal links).
// S_A = K^{1/2} m_A^2 K^{1/2}; basis e^{i n.theta}; sigma(h) = || d/dA_u Omega ||^2 with holonomy h at a seam column u0 != u.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
#define NM 3
#define B (2*NM+1)
typedef double complex cd;
static double Il[2*NM+3]; // I_l(beta)
static double bes(int n,double x){double s=0,t=1;int k;for(k=1;k<=n;k++)t*=x/2/k;for(k=0;k<60;k++){s+=t;t*=x*x/4/((k+1.0)*(k+1.0+n));}return s;}
int w;long dim;double sk[200000];long pw[10];
static void bond(cd*v,cd*o,int u,double A){ // multiply by exp(beta cos(theta_u - theta_{u+1} - A))
  int up=(u+1)%w; memset(o,0,dim*sizeof(cd));
  for(int l=-2*NM;l<=2*NM;l++){ double c=bes(abs(l),Il[0]); cd ph=c*cexp(-I*l*A);
    if(fabs(c)<1e-18)continue;
    for(long i=0;i<dim;i++){ int a=(i/pw[u])%B, b=(i/pw[up])%B; 
      if(w==1){o[i]+= (l==0)?0:0;continue;}
      int a2=a+l,b2=b-l; if(a2<0||a2>=B||b2<0||b2>=B)continue; long j=i+(long)l*pw[u]-(long)l*pw[up]; o[j]+=ph*v[i]; } } }
static double beta;
static double solve(double*A,cd*v,cd*t){ // power iteration, returns mu1, second eig ratio not computed
  for(long i=0;i<dim;i++)v[i]=0; long c0=0; for(int k=0;k<w;k++)c0+=NM*pw[k]; v[c0]=1; double mu=0;
  for(int it=0;it<400;it++){ for(long i=0;i<dim;i++)v[i]*=sk[i];
    for(int u=0;u<w;u++){bond(v,t,u,A[u]);memcpy(v,t,dim*sizeof(cd));}
    double n=0; for(long i=0;i<dim;i++){v[i]*=sk[i]; n+=creal(v[i]*conj(v[i]));} n=sqrt(n);
    for(long i=0;i<dim;i++)v[i]/=n; if(fabs(n-mu)<1e-14*n&&it>30){mu=n;break;} mu=n; }
  cd ph=conj(v[c0])/cabs(v[c0]); for(long i=0;i<dim;i++)v[i]*=ph; return mu; }
int main(int argc,char**argv){ beta=atof(argv[1]); int wmax=atoi(argv[2]); Il[0]=beta;
  for(w=2;w<=wmax;w++){ dim=1; for(int k=0;k<w;k++){pw[k]=dim;dim*=B;}
    for(long i=0;i<dim;i++){double s=1;long j=i;for(int k=0;k<w;k++){int n=j%B-NM;j/=B;s*=sqrt(bes(abs(n),beta));}sk[i]=s;}
    cd*v0=malloc(dim*sizeof(cd)),*v1=malloc(dim*sizeof(cd)),*t=malloc(dim*sizeof(cd));
    double A[10]; double s0=0,m0=0; printf("w=%d\n",w);
    for(int ih=0;ih<=4;ih++){ double h=M_PI*ih/4; for(int k=0;k<w;k++)A[k]=0; A[0]=h; double d=1e-3; int u=1%w;
      double mu=solve(A,v1,t); A[u]=d; solve(A,v0,t); A[u]=-d; solve(A,v1,t); double s=0; cd ov=0; for(long i=0;i<dim;i++){cd z=(v0[i]-v1[i])/(2*d); s+=creal(z*conj(z)); ov+=conj(v0[i])*v1[i];}
      if(ih==0){s0=s;m0=mu;} printf("  h=%.3f mu1=%.12f  log(mu1(h)/mu1(0))=% .3e  sigma=%.10f  sigma-sigma(0)=% .3e\n",h,mu,log(mu/m0),s,s-s0); }
    free(v0);free(v1);free(t);} }
