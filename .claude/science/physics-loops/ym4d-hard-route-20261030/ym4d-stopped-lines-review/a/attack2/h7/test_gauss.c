// Test G (task H7): exact abelian (Gaussian) gauge block step in d = 2,3,4, block ratio L = 3, tree gauge (root = block centre).
// Fluctuation form: sum over plaquettes (du)^2 + kappa sum over coarse links (Qu)^2, Q = straight product of L links between block centres.
// Bloch matrix M(p) on the (d-1)L^d + 1 non-tree links; p in (2 pi n + alpha)/R_c, alpha = twist (a flat holonomy seen by a charged
// colour component).  Prints per-cell scalar f_R = average over the mesh of -1/2 log det M(p), its distance from the largest box, and
// the smallest eigenvalue over the mesh.   usage: test_gauss d kappa twist Rmax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
static int d, L = 3, V, nl, na; static int *act;
static int idx(const int *r){int k=0;for(int i=0;i<d;i++)k=k*L+r[i];return k;}
static void addlink(C *row,const int *x,int mu,double sg,const double *p){ // link (x,mu), x may be outside the cell
  int r[4]; C ph=1; for(int i=0;i<d;i++){int q=x[i];int c=0;while(q>=L){q-=L;c++;}while(q<0){q+=L;c--;} r[i]=q; ph*=cexp(I*p[i]*c);}
  int a=act[idx(r)*d+mu]; if(a>=0) row[a]+=sg*ph; }
static void build(C *M,const double *p,double kappa){
  memset(M,0,sizeof(C)*na*na); C *row=malloc(sizeof(C)*na);
  int r[4];
  for(int k=0;k<V;k++){int t=k;for(int i=d-1;i>=0;i--){r[i]=t%L;t/=L;}
    for(int mu=0;mu<d;mu++)for(int nu=mu+1;nu<d;nu++){
      memset(row,0,sizeof(C)*na); int a[4],b[4]; memcpy(a,r,sizeof r);memcpy(b,r,sizeof r);a[mu]++;b[nu]++;
      addlink(row,r,mu,1,p);addlink(row,a,nu,1,p);addlink(row,b,mu,-1,p);addlink(row,r,nu,-1,p);
      for(int i=0;i<na;i++)if(row[i]!=0)for(int j=0;j<na;j++)if(row[j]!=0)M[i*na+j]+=conj(row[i])*row[j]; } }
  int c=(L-1)/2;
  for(int mu=0;mu<d;mu++){memset(row,0,sizeof(C)*na);for(int j=0;j<L;j++){int x[4];for(int i=0;i<d;i++)x[i]=c;x[mu]=c+j;addlink(row,x,mu,1,p);}
      for(int i=0;i<na;i++)if(row[i]!=0)for(int j=0;j<na;j++)if(row[j]!=0)M[i*na+j]+=kappa*conj(row[i])*row[j];}
  free(row);}
static double chol(C *M){ // in place, returns log det
  double ld=0; for(int j=0;j<na;j++){double s=creal(M[j*na+j]);for(int k=0;k<j;k++)s-=creal(M[j*na+k]*conj(M[j*na+k]));
    if(!(s>0)){return -INFINITY;} double q=sqrt(s);M[j*na+j]=q;ld+=log(s);
    for(int i=j+1;i<na;i++){C t=M[i*na+j];for(int k=0;k<j;k++)t-=M[i*na+k]*conj(M[j*na+k]);M[i*na+j]=t/q;}} return ld;}
static double mineig(C *G){ // inverse iteration with the Cholesky factor
  C *x=malloc(sizeof(C)*na);for(int i=0;i<na;i++)x[i]=1+0.3*sin(i*1.7)+I*0.2*cos(2.3*i);double lam=0;
  for(int it=0;it<60;it++){double n=0;for(int i=0;i<na;i++)n+=creal(x[i]*conj(x[i]));n=sqrt(n);for(int i=0;i<na;i++)x[i]/=n;
    for(int i=0;i<na;i++){C t=x[i];for(int k=0;k<i;k++)t-=G[i*na+k]*x[k];x[i]=t/G[i*na+i];}
    for(int i=na-1;i>=0;i--){C t=x[i];for(int k=i+1;k<na;k++)t-=conj(G[k*na+i])*x[k];x[i]=t/G[i*na+i];}
    n=0;for(int i=0;i<na;i++)n+=creal(x[i]*conj(x[i]));lam=1/sqrt(n);} free(x);return lam;}
int main(int ac,char**av){ d=atoi(av[1]);double kappa=atof(av[2]),tw=atof(av[3]);int Rm=atoi(av[4]);
  V=1;for(int i=0;i<d;i++)V*=L; nl=V*d; act=malloc(sizeof(int)*nl);for(int i=0;i<nl;i++)act[i]=0;
  int c=(L-1)/2,r[4];
  for(int k=0;k<V;k++){int t=k;for(int i=d-1;i>=0;i--){r[i]=t%L;t/=L;} int m=-1;for(int i=0;i<d;i++)if(r[i]!=c)m=i; if(m<0)continue;
    int x[4];memcpy(x,r,sizeof r); if(r[m]>c)x[m]--; act[idx(x)*d+m]=-1;}
  na=0;for(int i=0;i<nl;i++)if(act[i]==0)act[i]=na++;
  printf("d=%d L=%d kappa=%g twist=%g active links per cell %d (expected (d-1)L^d+1 = %d)\n",d,L,kappa,tw,na,(d-1)*V+1);
  C *M=malloc(sizeof(C)*na*na); double *f=calloc(Rm+1,sizeof(double)),*g=calloc(Rm+1,sizeof(double));
  for(int R=2;R<=Rm;R+= (R>=8?2:1)){ double sum=0,mn=1e300;long tot=1;for(int i=0;i<d;i++)tot*=R;
    for(long k=0;k<tot;k++){long t=k;int n[4];for(int i=0;i<d;i++){n[i]=t%R;t/=R;} 
      // use hypercubic symmetry: only sorted momenta (all directions carry the same twist)
      int ok=1;for(int i=0;i+1<d;i++)if(n[i]>n[i+1])ok=0;
      double w; if(!ok)continue; { int mult=1,run=1;double fac=1;for(int i=2;i<=d;i++)fac*=i;for(int i=1;i<d;i++){if(n[i]==n[i-1]){run++;}else{for(int j=2;j<=run;j++)mult*=j;run=1;}}for(int j=2;j<=run;j++)mult*=j;w=fac/mult;}
      if(tw==0){int big=0;for(int i=0;i<d;i++)if(2*n[i]>R)big=1; if(big&&0)continue;}
      double p[4];for(int i=0;i<d;i++)p[i]=(2*M_PI*n[i]+tw)/R;
      build(M,p,kappa);double ld=chol(M);sum+=w*(-0.5*ld);double e=mineig(M);if(e<mn)mn=e;}
    f[R]=sum/tot;g[R]=mn;}
  int last=2;for(int R=2;R<=Rm;R++)if(g[R]>0)last=R;
  for(int R=2;R<=Rm;R++)if(g[R]>0)printf("  R_c=%2d  scalar per cell %.15f  minus R_c=%d: %+.3e   smallest eigenvalue %.6f\n",R,f[R],last,f[R]-f[last],g[R]);
  return 0;}
