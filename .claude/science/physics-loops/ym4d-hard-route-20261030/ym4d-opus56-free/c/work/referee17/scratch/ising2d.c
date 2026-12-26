// 2D Ising on tori, ferromagnetic anisotropic couplings K0 (direction 0), K1 (direction 1), field h.
// Exact test of Lemma C.6 (a),(b), of (Cc) and of u(N00)<=4u. sup over |F|<=1 = L1 distance of marginals.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
#define WMAX 7
#define MMAX 14
static double K[2],h;
static double *pw[2][WMAX+1][MMAX+3]; // powers T^m, transfer in direction dir, slice width w ; index MMAX+1: m=BIG
static double lam[2][WMAX+1]; // normalisation: T scaled by lam (top eigenvalue)
static double tr[2][WMAX+1][MMAX+3];
#define BIG 257
static void build(int dir,int w){
  int n=1<<w; double Kt=K[dir],Ks=K[1-dir];
  double *T=pw[dir][w][1]; double *D=malloc(n*sizeof(double));
  for(int s=0;s<n;s++){ double e=0; for(int x=0;x<w;x++){int a=(s>>x)&1,b=(s>>((x+1)%w))&1; e+=Ks*((a==b)?1:-1); e+=h*(a?1:-1);} D[s]=exp(e/2);}
  for(int s=0;s<n;s++)for(int r=0;r<n;r++){ int k=__builtin_popcount(s^r); T[s*n+r]=D[s]*D[r]*exp(Kt*(w-2*k)); }
  // top eigenvalue by power iteration
  double *v=malloc(n*sizeof(double)),*u=malloc(n*sizeof(double)); for(int i=0;i<n;i++)v[i]=1; double l=0;
  for(int it=0;it<20000;it++){ cblas_dgemv(CblasRowMajor,CblasNoTrans,n,n,1,T,n,v,1,0,u,1); double nn=cblas_dnrm2(n,u,1); double lo=l; l=nn/cblas_dnrm2(n,v,1); for(int i=0;i<n;i++)v[i]=u[i]/nn; if(it>5&&fabs(l-lo)<1e-16*l)break; }
  lam[dir][w]=l; for(int i=0;i<n*n;i++)T[i]/=l;
  for(int m=2;m<=MMAX;m++) cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,n,n,n,1,pw[dir][w][m-1],n,T,n,0,pw[dir][w][m],n);
  // BIG=257 : T^256 * T
  double *A=malloc(n*n*sizeof(double)),*B=malloc(n*n*sizeof(double)); memcpy(A,pw[dir][w][8],n*n*sizeof(double));
  for(int i=0;i<5;i++){ cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,n,n,n,1,A,n,A,n,0,B,n); double*t=A;A=B;B=t; }
  memcpy(pw[dir][w][MMAX+1],A,n*n*sizeof(double)); // T^256 , used as closing power for sides ~256+t
  for(int m=1;m<=MMAX+1;m++){ double t=0; for(int i=0;i<n;i++)t+=pw[dir][w][m][i*n+i]; tr[dir][w][m]=t; }
  free(A);free(B);free(v);free(u);free(D);
}
// S_dir for side m, slice width w : tr -1  (computed from second part) ; use eigen-free but precise enough (1e-13)
static double S(int dir,int m,int w){ return tr[dir][w][m]-1; }
static double dd(int dir,int m,int w){ return 2*log(tr[dir][w][m])-log(tr[dir][w][2*m]); }
static double d_(int i,int N0,int N1){ return i==0? dd(0,N0,N1):dd(1,N1,N0); }
// marginal on (a+1)x(b+1) spins (rows direction 0) for torus N0 x N1. closing index: c = index of power
static int marg(int a,int b,int N0,int N1,double*P){ // returns 0 if not computable
  int dir,w,m,ta,tb; if(N1<=WMAX && (N0<=MMAX||N0>=1000)){dir=0;w=N1;m=N0;ta=a;tb=b;} else if(N0<=WMAX&&(N1<=MMAX||N1>=1000)){dir=1;w=N0;m=N1;ta=b;tb=a;} else return 0;
  int n=1<<w, nb=1<<(tb+1), mask=nb-1; int ncf=1<<((a+1)*(b+1)); memset(P,0,ncf*sizeof(double));
  double *C= m>=1000? pw[dir][w][MMAX+1]: pw[dir][w][m-ta]; double*T=pw[dir][w][1];
  static int mp[1<<16]; // map config (rows of slice spins) -> canonical index (row dir0, col dir1)
  int tot=1<<((ta+1)*(tb+1));
  for(int c=0;c<tot;c++){ int r=0; for(int i=0;i<=ta;i++)for(int j=0;j<=tb;j++){ int bit=(c>>(i*(tb+1)+j))&1; int x0= dir==0?i:j, x1=dir==0?j:i; if(bit) r|=1<<(x0*(b+1)+x1);} mp[c]=r; }
  if(ta==1){ for(int s=0;s<n;s++)for(int r=0;r<n;r++) P[mp[(s&mask)|((r&mask)<<(tb+1))]]+=T[s*n+r]*C[r*n+s]; }
  else if(ta==2){ for(int s=0;s<n;s++)for(int r=0;r<n;r++){ double c=C[r*n+s]; for(int q=0;q<n;q++) P[mp[(s&mask)|((q&mask)<<(tb+1))|((r&mask)<<(2*(tb+1)))]]+=T[s*n+q]*T[q*n+r]*c; } }
  else return 0;
  double z=0; for(int i=0;i<ncf;i++)z+=P[i]; for(int i=0;i<ncf;i++)P[i]/=z; return 1; }
static double rnd(){return rand()/(RAND_MAX+1.0);}
static void rebuild(double s,const double*k0,double h0){ K[0]=s*k0[0];K[1]=s*k0[1];h=h0; for(int d=0;d<2;d++)for(int w=1;w<=WMAX;w++)build(d,w); }
int main(int c,char**v){ int seed=c>1?atoi(v[1]):1, nit=c>2?atoi(v[2]):20; srand(seed);
  for(int d=0;d<2;d++)for(int w=1;w<=WMAX;w++)for(int m=0;m<=MMAX+1;m++)pw[d][w][m]=malloc(sizeof(double)<<(2*w));
  double wa=0,wb2=0,wb1=0,wc=0,wu=0; long na=0,nb2=0,nb1=0,nc=0,nu=0; static double P[1<<9],Q[1<<9];
  for(int it=0;it<nit;it++){
    int a=1+(rnd()<0.5),b=1+(rnd()<0.5); double k0[2]={0.05+rnd(),0.05+rnd()}; if(rnd()<0.3)k0[0]*=0.1; if(rnd()<0.3)k0[1]*=0.1; double h0=rnd()<0.5?0:(rnd()-0.5)*2;
    double lo=0,hi=1.5,tgt=(rnd()<0.7?0.99:rnd())/400; // choose scale so that u(N0)=tgt for f=2
    for(int i=0;i<26;i++){ double mid=(lo+hi)/2; K[0]=mid*k0[0];K[1]=mid*k0[1];h=h0; build(0,2*b);build(1,2*a); double u=fmax(d_(0,a,2*b),d_(1,2*a,b)); if(u>tgt)hi=mid; else lo=mid; }
    rebuild(lo,k0,h0); double u=fmax(d_(0,a,2*b),d_(1,2*a,b)); if(!(u<=1./400&&u>1e-9))continue;
    // (b) f=2 for all N>=2N0
    marg(a,b,2*a,2*b,Q);
    int sides0[64],n0=0; for(int s=2*a;s<=MMAX;s++)sides0[n0++]=s; sides0[n0++]=1000; int sides1[64],n1=0; for(int s=2*b;s<=MMAX;s++)sides1[n1++]=s; sides1[n1++]=1000;
    int ncf=1<<((a+1)*(b+1)); double best=0;int bi=0,bj=0;
    for(int i=0;i<n0;i++)for(int j=0;j<n1;j++) if(marg(a,b,sides0[i],sides1[j],P)){ double t=0; for(int x=0;x<ncf;x++)t+=fabs(P[x]-Q[x]); nb2++; if(t/u>best){best=t/u;bi=sides0[i];bj=sides1[j];} }
    if(best>wb2){wb2=best; printf("  f=2: N0=(%d,%d) K=(%.4f,%.4f) h=%.3f u=%.3e  sup_F|dF|/u=%.4f at N=(%d,%d)\n",a,b,K[0],K[1],h,u,best,bi,bj);}
    // u(N00)<=4u  j=0: N_j in [2a,4a) , remaining direction 1 : d_1(N_0 ; b)
    for(int s=2*a;s<4*a;s++){ double x=d_(1,s,b)/u; nu++; if(x>wu)wu=x; } for(int s=2*b;s<4*b;s++){ double x=d_(0,a,s)/u; nu++; if(x>wu)wu=x; }
    // f=1 statements and (a): all other side w, D={0}: N0=(a,w)
    for(int w=2*b;w<=WMAX;w++){ double u1=d_(0,a,w); if(u1<=0.01&&u1>1e-9&&marg(a,b,2*a,w,Q)) for(int i=0;i<n0;i++) if(marg(a,b,sides0[i],w,P)){ double t=0; for(int x=0;x<ncf;x++)t+=fabs(P[x]-Q[x]); nb1++; if(t/u1>wb1)wb1=t/u1; double r=t/(4*S(0,a,w)); na++; if(r>wa)wa=r; } }
    // (Cc): i=1 (side b or any), j=0: N=(s0,s1)->(s0',s1)
    for(int s0=1;s0<=6;s0++)for(int s1=1;2*s1<=WMAX;s1++)for(int sp=s0;sp<=WMAX;sp++){ // d_1(sp,s1) uses transfer dir1 width sp, side s1,2 s1
       double lhs=d_(1,sp,s1); double rhs=(double)sp/s0*(d_(1,s0,s1)+S(0,s0,2*s1))+2*S(0,s0,s1); nc++; if(rhs>1e-9&&lhs/rhs>wc)wc=lhs/rhs; }
  }
  printf("C.6(b) f=2: %ld boxes, worst sup|dF|/u = %.4f  (claim <= 375)\n",nb2,wb2);
  printf("C.6(b) f=1: %ld boxes, worst sup|dF|/u = %.4f  (claim <= 75, from (a): 2.16)\n",nb1,wb1);
  printf("C.6(a): %ld, worst sup|dF|/(4 S(N-)) = %.4f (claim <=1)\n",na,wa);
  printf("u(N00)/u: %ld, worst %.4f (claim <= 4)\n",nu,wu);
  printf("(Cc): %ld, worst ratio %.4f (claim <=1)\n",nc,wc);
}
