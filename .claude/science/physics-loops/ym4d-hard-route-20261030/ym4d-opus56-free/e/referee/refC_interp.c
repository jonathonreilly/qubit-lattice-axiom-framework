/* refC: interpolation inequality of Lemma 1 (i), a = 1.
   For the bump w = exp(-1/(1-t^2)) (and power weights (1-t^2)^p as a control) compute
      Lam = sup_y [ int |w^(j)|^2/w |y^(m-j)|^2 - eta^2 int w |y^(m)|^2 ] / int |y|^2
   on a finite-difference grid with N cells, by bisection on the inertia (banded LDL^T).
   The inequality says: Lam stays bounded when N -> infinity, for every eta > 0. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MB 8
typedef long double real;
static int N, m, j; static real eta; static int kind; /* kind=0 bump, kind=p>0 power */
static real *A; /* band storage A[i*(MB+1)+k] = M_{i,i+k} */

static real polyval(const real *p, int n, real t){ real s=0; for(int i=n;i>=0;i--) s=s*t+p[i]; return s; }
/* R_j = w^(j)/w for the bump: P_j(t)/u^{2j}, P_{j+1}=u^2 P' + 4 j t u P - 2 t P */
static void bumpP(int jj, real *P, int *deg){
  real p[64]={1}; int d=0;
  for(int s=0;s<jj;s++){
    real q[64]; memset(q,0,sizeof q);
    /* u=1-t^2, u^2=1-2t^2+t^4 */
    for(int i=1;i<=d;i++){ real c=i*p[i]; q[i-1]+=c; q[i+1]-=2*c; q[i+3]+=c; }
    for(int i=0;i<=d;i++){ real c=4*s*p[i]; q[i+1]+=c; q[i+3]-=c; q[i+1]-=2*p[i]; }
    d+=3; memcpy(p,q,sizeof p);
  }
  memcpy(P,p,sizeof p); *deg=d;
}
static real wfun(real t){ real u=1-t*t; if(u<=0) return 0; return kind==0? expl(-1/u): powl(u,kind); }
static real vfun(real t){ /* |w^(j)|^2/w */
  real u=1-t*t; if(u<=0) return 0;
  if(kind==0){ static real P[64]; static int d=-1, jj=-1; if(jj!=j){ bumpP(j,P,&d); jj=j; }
    real r=polyval(P,d,t); return r*r*expl(-1/u - 4*j*logl(u)); }
  /* power weight: derivative by repeated polynomial differentiation */
  static real Q[64]; static int dq=-1, jk=-1, kk=-1;
  if(jk!=j||kk!=kind){ real q[64]; memset(q,0,sizeof q); q[0]=1; int dd=0;
    for(int s=0;s<kind;s++){ for(int i=dd;i>=0;i--) q[i+2]-=q[i]; dd+=2; }
    for(int s=0;s<j;s++){ for(int i=1;i<=dd;i++) q[i-1]=i*q[i]; q[dd]=0; dd--; }
    memcpy(Q,q,sizeof q); dq=dd; jk=j; kk=kind; }
  real r=polyval(Q,dq,t); return r*r/powl(u,kind);
}
static void addform(int k, real sign, real (*f)(real)){
  /* add sign * sum_h f(t) |D^k y|^2 ; D^k forward difference on k+1 nodes */
  real h=2.0L/N, c[MB+1]; c[0]=1; for(int i=1;i<=k;i++) c[i]=0;
  for(int s=0;s<k;s++) for(int i=s+1;i>=0;i--) c[i]=(i>0?c[i-1]:0)-(i<=s?c[i]:0);
  real sc=powl(h,-2*k)*h;
  for(int i=0;i+k<=N;i++){ real t=-1+h*(i+0.5L*k); real f0=sign*sc*f(t);
    for(int p=0;p<=k;p++) for(int q=p;q<=k;q++) A[(size_t)(i+p)*(MB+1)+(q-p)]+=f0*c[p]*c[q]; }
}
static int npos(real lam){ /* number of positive eigenvalues of M - lam*h*I */
  static real *L=NULL; static size_t cap=0; size_t need=(size_t)(N+1)*(MB+1);
  if(cap<need){ free(L); L=malloc(need*sizeof(real)); cap=need; }
  memcpy(L,A,need*sizeof(real)); real h=2.0L/N; int cnt=0;
  for(int i=0;i<=N;i++){ real *r=L+(size_t)i*(MB+1); r[0]-=lam*h; real d=r[0]; if(d==0) d=-1e-300L; if(d>0) cnt++;
    for(int p=1;p<=m && i+p<=N;p++){ real f=r[p]/d; for(int q=p;q<=m && i+q<=N;q++) L[(size_t)(i+p)*(MB+1)+(q-p)]-=f*r[q]; } }
  return cnt; }
static real lammax(void){
  A=calloc((size_t)(N+1)*(MB+1),sizeof(real)); addform(m-j,1,vfun); addform(m,-eta*eta,wfun);
  real lo=0, hi=1; if(npos(0)==0){ free(A); return 0; }
  while(npos(hi)>0 && hi<1e60L){ lo=hi; hi*=4; }
  for(int it=0;it<60;it++){ real mid=(lo+hi)/2; if(npos(mid)>0) lo=mid; else hi=mid; }
  free(A); return hi; }
int main(void){
  real etas[3]={1.0L,0.3L,0.1L};
  printf("bump weight exp(-1/(1-t^2)); columns N=250,500,1000,2000,4000,8000\n");
  kind=0;
  for(m=1;m<=3;m++) for(j=1;j<=m;j++) for(int e=0;e<3;e++){ eta=etas[e]; printf("m=%d j=%d eta=%.1Lf :",m,j,eta);
    for(N=250;N<=8000;N*=2) printf(" %11.5Lg",lammax()); printf("\n"); fflush(stdout);}
  printf("control, power weight (1-t^2)^p (the inequality should FAIL: growth with N)\n");
  for(kind=1;kind<=3;kind++){ m=2; j=1; eta=0.1L; printf("p=%d m=2 j=1 eta=0.1 :",kind);
    for(N=250;N<=8000;N*=2) printf(" %11.5Lg",lammax()); printf("\n"); }
  return 0; }
