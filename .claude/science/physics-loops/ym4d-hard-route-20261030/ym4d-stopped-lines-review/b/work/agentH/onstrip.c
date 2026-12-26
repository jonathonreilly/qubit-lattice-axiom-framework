/* agentH: 2D O(N) model (N = 3 or 4), weight exp(beta sum s.s').
   mode "strip": rows t=0..T, T=2b, x periodic with length X. Row 0 pinned to e0, row T pinned to sgn(x) e0.
      pattern 0: all +;  pattern l>0: l spins x=0..l-1 reversed;  pattern -p: x reversed where (x mod p) < p/2  (p even; -2 = alternating)
      Response of the middle row to turning ONE end spin i by a unit angle into a transverse direction u:
          G_i = beta E[(sum_x w_x.u)(y_i.u)],  y_i = neighbour of end spin i.
      Every array has column sum >= G_i, because |grad_x (w_x.u)| <= 1.
      Estimator: Swendsen-Wang clusters of the transverse component along a random u (end spins have none, so they never join),
      G_i = beta |y_i.u| sum_{x in middle row, same cluster} |w_x.u|, which is positive and has small variance.
   mode "xi": torus L x L, second-moment correlation length from the improved two-point function. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t st;
static inline double rn(void) { uint64_t z = (st += 0x9E3779B97F4A7C15ULL); z = (z ^ (z >> 30))*0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27))*0x94D049BB133111EBULL; z ^= z >> 31; return ((z >> 11) + 0.5)/9007199254740992.0; }
static int N, T, X; static double *S, *pr; static int *par;
#define P(t,x) (S + 4*((size_t)(t)*X + (x)))
static int find(int i) { while (par[i] != i) { par[i] = par[par[i]]; i = par[i]; } return i; }
static inline void join(int a, int b) { a = find(a); b = find(b); if (a != b) { if (a < b) par[b] = a; else par[a] = b; } }
static void randdir(double *g, int k) { double r; do { r = 0; for (int i=0;i<k;i++) { g[i] = 2*rn()-1; r += g[i]*g[i]; } } while (r > 1 || r < 1e-8); r = 1/sqrt(r); for (int i=0;i<k;i++) g[i] *= r; }
static void hbsite(double *o, const double *h, double beta) {
  double n = 0; for (int i=0;i<4;i++) n += h[i]*h[i]; n = sqrt(n);
  if (n < 1e-12) { double g[4] = {0}; randdir(g,N); memset(o,0,32); for (int i=0;i<N;i++) o[i]=g[i]; return; }
  double a = beta*n, c;
  if (N == 3) { double r = rn(); c = 1 + log(r + (1-r)*exp(-2*a))/a; }
  else for (;;) { double U = -log(rn())/a, W = -log(rn())/a, q = cos(2*M_PI*rn()), d = U*q*q + W, e = rn(); if (e*e <= 1 - d/2) { c = 1-d; break; } }
  /* random unit vector orthogonal to h: draw, project */
  double e[4], g[4] = {0}, dot, r2; for (int i=0;i<4;i++) e[i] = h[i]/n;
  do { randdir(g,N); dot = 0; for (int i=0;i<N;i++) dot += g[i]*e[i]; r2 = 0; for (int i=0;i<N;i++) { g[i] -= dot*e[i]; r2 += g[i]*g[i]; } } while (r2 < 1e-6);
  double q = 1 - c*c; q = q > 0 ? sqrt(q/r2) : 0; for (int i=0;i<4;i++) o[i] = c*e[i] + q*g[i]; }
static inline void field(int t, int x, int per, double *h) { int tm = t-1, tp = t+1; if (per) { tm = (t+T-1)%T; tp = (t+1)%T; }
  double *a=P(tm,x),*b=P(tp,x),*c=P(t,x==0?X-1:x-1),*d=P(t,x==X-1?0:x+1); for (int i=0;i<4;i++) h[i] = a[i]+b[i]+c[i]+d[i]; }
static void local(double beta, int per, int hb) { int t0 = per ? 0 : 1; for (int t=t0; t<T; t++) for (int x=0; x<X; x++) { double h[4]; field(t,x,per,h); double *o = P(t,x);
    if (hb) hbsite(o,h,beta); else { double n2=0,so=0; for (int i=0;i<4;i++) { n2+=h[i]*h[i]; so+=h[i]*o[i]; } if (n2<1e-12) continue; double k=2*so/n2; for (int i=0;i<4;i++) o[i]=k*h[i]-o[i]; } } }
static void fixn(void) { for (size_t k=0;k<(size_t)(T+1)*X;k++) { double *o=S+4*k,r=0; for (int i=0;i<4;i++) r+=o[i]*o[i]; if (r<=0) continue; r=1/sqrt(r); for (int i=0;i<4;i++) o[i]*=r; } }
int main(int argc, char **v) {
  if (argc < 2) return 1;
  if (!strcmp(v[1],"xi")) { N = atoi(v[2]); double beta = atof(v[3]); T = X = atoi(v[4]); long sw = atol(v[5]); st = atol(v[6])*7919ULL+17; int L = X;
    S = calloc((size_t)(T+1)*X*4,8); pr = malloc(8*(size_t)T*X); par = malloc(4*(size_t)T*X); for (size_t k=0;k<(size_t)T*X;k++) S[4*k] = 1;
    enum {NB=20}; double c0[NB]={0},c1[NB]={0}; long nb[NB]={0}; double *re=malloc(8*(size_t)T*X),*rc=malloc(8*(size_t)T*X),*rs=malloc(8*(size_t)T*X); double *cs=malloc(8*L),*sn=malloc(8*L); for (int i=0;i<L;i++) { cs[i]=cos(2*M_PI*i/L); sn[i]=sin(2*M_PI*i/L); }
    for (long k=-sw/10;k<sw;k++) { local(beta,1,1); local(beta,1,0); if ((k&63)==0) fixn(); double r[4]={0}; randdir(r,N); int V=T*X;
      for (int i=0;i<V;i++) { double *o=S+4*(size_t)i; pr[i]=o[0]*r[0]+o[1]*r[1]+o[2]*r[2]+o[3]*r[3]; par[i]=i; }
      for (int t=0;t<T;t++) for (int x=0;x<X;x++) { int i=t*X+x, a=t*X+(x+1)%X, b=((t+1)%T)*X+x; double q=pr[i]*pr[a]; if (q>0 && rn()<1-exp(-2*beta*q)) join(i,a); q=pr[i]*pr[b]; if (q>0 && rn()<1-exp(-2*beta*q)) join(i,b); }
      memset(re,0,8*V); memset(rc,0,8*V); memset(rs,0,8*V); static signed char *fl=0; if (!fl) fl=malloc(V);
      for (int i=0;i<V;i++) { int c=find(i); double a=fabs(pr[i]); int x=i%X; re[c]+=a; rc[c]+=a*cs[x]; rs[c]+=a*sn[x]; if (c==i) fl[i]= rn()<0.5; }
      double A=0,B=0; for (int i=0;i<V;i++) if (par[i]==i) { A+=re[i]*re[i]; B+=rc[i]*rc[i]+rs[i]*rs[i]; }
      for (int i=0;i<V;i++) if (fl[find(i)]) { double *o=S+4*(size_t)i; for (int j=0;j<4;j++) o[j]-=2*pr[i]*r[j]; }
      if (k<0) continue; int j=(int)((double)k*NB/sw); c0[j]+=A/V; c1[j]+=B/V; nb[j]++; }
    double A=0,B=0,n=0; for (int j=0;j<NB;j++) { A+=c0[j]; B+=c1[j]; n+=nb[j]; } double xi=sqrt(A/B-1)/(2*sin(M_PI/L)), e=0; for (int j=0;j<NB;j++) { double x=sqrt((A-c0[j])/(B-c1[j])-1)/(2*sin(M_PI/L)); e+=(x-xi)*(x-xi); }
    printf("O(%d) beta=%.3f L=%d xi=%.3f +- %.3f  chi(comp)=%.3f  L/xi=%.1f\n",N,beta,L,xi,sqrt(e*(NB-1.)/NB),A/n,L/xi); return 0; }
  /* strip N beta b X pattern sweeps nor seed */
  N = atoi(v[2]); double beta = atof(v[3]); T = 2*atoi(v[4]); X = atoi(v[5]); int pat = atoi(v[6]); long sw = atol(v[7]); int nor = atoi(v[8]); st = atol(v[9])*7919ULL+17;
  size_t V=(size_t)(T+1)*X; S=calloc(V*4,8); pr=malloc(8*V); par=malloc(4*V); double *mid=malloc(8*V); signed char *fl=malloc(V);
  for (int t=0;t<=T;t++) for (int x=0;x<X;x++) P(t,x)[0]=1;
  int nrev=0; for (int x=0;x<X;x++) { int rev = pat>0 ? x<pat : pat<0 ? (x%(-pat)) < (-pat)/2 : 0; if (rev) { P(T,x)[0]=-1; nrev++; } }
  if (pat<0) for (int t=1;t<T;t++) for (int x=0;x<X;x++) { double g[4]={0}; randdir(g,N); memcpy(P(t,x),g,32); }
  enum {NB=40}; double bG[NB]={0},bM[NB]={0},bE[NB]={0}; long bn[NB]={0}; int b=T/2;
  for (long k=-sw/10;k<sw;k++) { local(beta,0,1); for (int r=0;r<nor;r++) local(beta,0,0); if ((k&63)==0) { for (int t=1;t<T;t++) for (int x=0;x<X;x++) { double *o=P(t,x),r=0; for (int i=0;i<4;i++) r+=o[i]*o[i]; r=1/sqrt(r); for (int i=0;i<4;i++) o[i]*=r; } }
    double r[4]={0}; randdir(r+1,N-1);
    for (size_t i=0;i<V;i++) { double *o=S+4*i; pr[i]=o[1]*r[1]+o[2]*r[2]+o[3]*r[3]; par[i]=(int)i; mid[i]=0; }
    for (int t=1;t<T;t++) for (int x=0;x<X;x++) { int i=t*X+x,a=t*X+(x+1)%X,c=(t+1)*X+x; double q=pr[i]*pr[a]; if (q>0 && rn()<1-exp(-2*beta*q)) join(i,a); if (t+1<T) { q=pr[i]*pr[c]; if (q>0 && rn()<1-exp(-2*beta*q)) join(i,c); } }
    for (int t=1;t<T;t++) for (int x=0;x<X;x++) { int i=t*X+x; if (find(i)==i) fl[i]=rn()<0.5; }
    double m0=0; for (int x=0;x<X;x++) { int i=b*X+x; mid[find(i)]+=fabs(pr[i]); m0+=P(b,x)[0]; }
    if (k>=0) { double g=0,gt[1]; (void)gt; int cnt=0;
      if (pat==0) { for (int x=0;x<X;x++) { int i=(T-1)*X+x; g+=fabs(pr[i])*mid[find(i)]; i=X+x; g+=fabs(pr[i])*mid[find(i)]; cnt+=2; } }
      else if (pat>0) { for (int x=0;x<pat;x++) { int i=(T-1)*X+x; g+=fabs(pr[i])*mid[find(i)]; cnt++; } }
      else { for (int x=0;x<X;x++) { int i=(T-1)*X+x; g+=fabs(pr[i])*mid[find(i)]; cnt++; } }
      int j=(int)((double)k*NB/sw); bG[j]+=beta*g/cnt; bM[j]+=m0/X; bn[j]++; }
    for (int t=1;t<T;t++) for (int x=0;x<X;x++) { int i=t*X+x; if (fl[find(i)]) { double *o=S+4*(size_t)i; for (int j=1;j<4;j++) o[j]-=2*pr[i]*r[j]; } } }
  double a=0,a2=0,m=0; for (int j=0;j<NB;j++) { double q=bG[j]/bn[j]; a+=q; a2+=q*q; m+=bM[j]/bn[j]; } a/=NB; a2/=NB; m/=NB;
  printf("O(%d) beta=%.3f b=%d X=%d pattern=%d  G=%.5f +- %.5f   <s0>_mid/2=%.5f\n",N,beta,b,X,pat,a,sqrt((a2-a*a)/(NB-1)),m/2); return 0; }
