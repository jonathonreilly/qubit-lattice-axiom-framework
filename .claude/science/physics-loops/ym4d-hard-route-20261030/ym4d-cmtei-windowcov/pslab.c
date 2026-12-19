// FINISH row 2269 GUIDE sampler (Claude Opus 5.5). A Monte Carlo estimate is a guide, never a proof step.
// 4D SU(2) Wilson slab {0..m} x (Z/n)^3. Lower wall (level 0) spatial links = 1 (theta = 0).
// Far wall (level m) spatial links = pin z (type F,H,Z,C,T). Free: temporal U0(t,x), 0<=t<m; spatial at 1<=t<=m-1.
// Weight: exp(beta*sum_{time-space p} Re U_p + lambda*beta*sum_{spatial p, levels 1..m-1} Re U_p), Re = tr/2.
// Estimator (mixed two-seam identity): q = -(beta^2/3) E[ |sum_a I_a|^2 - sum_a |I_a|^2 ] / (n(n-1)),
// I_a = sum_{x_s = a} Im P_x, P_x = U0(0,x+s) U_s(1,x)^dag U0(0,x)^dag (lower wall), twist direction s.
// For pin F (homogeneous) the upper wall and s = 1,2,3 are averaged as well; otherwise lower wall, s = 1 only.
// usage: pslab n m beta lambda pin pinseed ntherm nmeas seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

typedef struct { double a[4]; } q4;
static uint64_t s[4];
static inline uint64_t rotl(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t next(void) {
  const uint64_t result = rotl(s[1] * 5, 7) * 9; const uint64_t t = s[1] << 17;
  s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45); return result; }
static inline double urand(void) { return ((next() >> 11) + 0.5) * (1.0 / 9007199254740992.0); }
static uint64_t splitmix(uint64_t *x) { uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static inline q4 qmul(q4 x, q4 y) { q4 r;
  r.a[0] = x.a[0]*y.a[0] - x.a[1]*y.a[1] - x.a[2]*y.a[2] - x.a[3]*y.a[3];
  r.a[1] = x.a[0]*y.a[1] + y.a[0]*x.a[1] - (x.a[2]*y.a[3] - x.a[3]*y.a[2]);
  r.a[2] = x.a[0]*y.a[2] + y.a[0]*x.a[2] - (x.a[3]*y.a[1] - x.a[1]*y.a[3]);
  r.a[3] = x.a[0]*y.a[3] + y.a[0]*x.a[3] - (x.a[1]*y.a[2] - x.a[2]*y.a[1]); return r; }
static inline q4 qconj(q4 x) { q4 r = {{x.a[0], -x.a[1], -x.a[2], -x.a[3]}}; return r; }
static inline q4 qadd(q4 x, q4 y) { q4 r; for (int i=0;i<4;i++) r.a[i]=x.a[i]+y.a[i]; return r; }
static inline q4 qscale(q4 x, double c) { q4 r; for (int i=0;i<4;i++) r.a[i]=c*x.a[i]; return r; }

static int n, d, n3; static double lam = 1.0;
static q4 *U;
#define LNK(t,x,mu) U[(((size_t)(t))*n3 + (x))*4 + (mu)]
static int *nbp, *nbm;
static inline int isfree(int t, int mu) { return mu == 0 ? (t >= 0 && t < d) : (t >= 1 && t <= d-1); }

static q4 staple(int t, int x, int mu) {
  q4 S = {{0,0,0,0}};
  if (mu == 0) {
    for (int nu = 1; nu <= 3; nu++) { int xp = nbp[x*3+nu-1], xm = nbm[x*3+nu-1];
      S = qadd(S, qmul(qmul(LNK(t+1,x,nu), qconj(LNK(t,xp,0))), qconj(LNK(t,x,nu))));
      S = qadd(S, qmul(qmul(qconj(LNK(t+1,xm,nu)), qconj(LNK(t,xm,0))), LNK(t,xm,nu))); }
  } else {
    int xpm = nbp[x*3+mu-1];
    S = qadd(S, qmul(qmul(LNK(t,xpm,0), qconj(LNK(t+1,x,mu))), qconj(LNK(t,x,0))));
    S = qadd(S, qmul(qmul(qconj(LNK(t-1,xpm,0)), qconj(LNK(t-1,x,mu))), LNK(t-1,x,0)));
    q4 Sp = {{0,0,0,0}};
    for (int nu = 1; nu <= 3; nu++) { if (nu == mu) continue;
      int xp = nbp[x*3+nu-1], xm = nbm[x*3+nu-1]; int xpm_m = nbm[xpm*3+nu-1];
      Sp = qadd(Sp, qmul(qmul(LNK(t,xpm,nu), qconj(LNK(t,xp,mu))), qconj(LNK(t,x,nu))));
      Sp = qadd(Sp, qmul(qmul(qconj(LNK(t,xpm_m,nu)), qconj(LNK(t,xm,mu))), LNK(t,xm,nu))); }
    S = qadd(S, qscale(Sp, lam));
  }
  return S;
}
static q4 haar(void) { double g[4], nn = 0; q4 W;
  for (int i=0;i<4;i+=2){ double u1=urand(),u2=urand(); double r=sqrt(-2*log(u1)); g[i]=r*cos(2*M_PI*u2); g[i+1]=r*sin(2*M_PI*u2);}
  for (int i=0;i<4;i++) nn+=g[i]*g[i]; nn=sqrt(nn); for (int i=0;i<4;i++) W.a[i]=g[i]/nn; return W; }
static void heatbath(double beta, int t, int x, int mu) {
  q4 S = staple(t, x, mu);
  double k = sqrt(S.a[0]*S.a[0]+S.a[1]*S.a[1]+S.a[2]*S.a[2]+S.a[3]*S.a[3]);
  if (k < 1e-12) { LNK(t,x,mu) = haar(); return; }
  double a = beta * k, a0;
  if (a > 1.7) { for (;;) { double r1 = urand(), r2 = urand(), r3 = urand(), r4 = urand(); double c = cos(2*M_PI*r2);
      double lam2 = -(log(r1) + c*c*log(r3)) / (2*a); if (r4*r4 <= 1 - lam2) { a0 = 1 - 2*lam2; break; } } }
  else { double em = exp(-2*a); for (;;) { double xx = em + (1-em)*urand(); a0 = 1 + log(xx)/a;
      double w = 1 - a0*a0; if (w < 0) w = 0; if (urand() <= sqrt(w)) break; } }
  double r = sqrt(fmax(0.0, 1 - a0*a0)); double ct = 2*urand()-1, ph = 2*M_PI*urand(), st = sqrt(fmax(0.0,1-ct*ct));
  q4 W; W.a[0]=a0; W.a[1]=r*st*cos(ph); W.a[2]=r*st*sin(ph); W.a[3]=r*ct;
  q4 Vd; for (int i=0;i<4;i++) Vd.a[i]=S.a[i]/k; Vd = qconj(Vd);
  LNK(t,x,mu) = qmul(W, Vd);
}
static void overrelax(int t, int x, int mu) {
  q4 S = staple(t, x, mu); double k = sqrt(S.a[0]*S.a[0]+S.a[1]*S.a[1]+S.a[2]*S.a[2]+S.a[3]*S.a[3]);
  if (k < 1e-12) return; q4 Vd; for (int i=0;i<4;i++) Vd.a[i]=S.a[i]/k; Vd = qconj(Vd);
  LNK(t,x,mu) = qmul(qmul(Vd, qconj(LNK(t,x,mu))), Vd);
}
static void renorm(void) {
  for (int t=0;t<=d;t++) for (int x=0;x<n3;x++) for (int mu=0;mu<4;mu++) if (isfree(t,mu)) {
    q4 *u=&LNK(t,x,mu); double nn=0; for(int i=0;i<4;i++) nn+=u->a[i]*u->a[i]; nn=sqrt(nn); for(int i=0;i<4;i++) u->a[i]/=nn; }
}
static void sweep(double beta) {
  for (int t=0;t<=d;t++) for (int mu=0;mu<4;mu++) if (isfree(t,mu)) for (int x=0;x<n3;x++) heatbath(beta,t,x,mu);
  for (int t=0;t<=d;t++) for (int mu=0;mu<4;mu++) if (isfree(t,mu)) for (int x=0;x<n3;x++) overrelax(t,x,mu);
}
static int coord(int x, int sdir) { int x1 = x/(n*n), x2 = (x/n)%n, x3 = x%n; return sdir==1?x1:(sdir==2?x2:x3); }

// mixed estimator for one wall and direction; wall 0 lower, wall 1 upper
static double *Ia;
static double qmixed(double beta, int wall, int sdir) {
  for (int i=0;i<3*n;i++) Ia[i]=0;
  for (int x=0;x<n3;x++) { int xp = nbp[x*3+sdir-1]; q4 P;
    if (wall == 0) P = qmul(qmul(LNK(0,xp,0), qconj(LNK(1,x,sdir))), qconj(LNK(0,x,0)));
    else P = qmul(qmul(qconj(LNK(d-1,x,0)), LNK(d-1,x,sdir)), LNK(d-1,xp,0));
    int a = coord(x, sdir); Ia[3*a]+=P.a[1]; Ia[3*a+1]+=P.a[2]; Ia[3*a+2]+=P.a[3]; }
  double T[3]={0,0,0}, diag=0;
  for (int a=0;a<n;a++) { for (int c=0;c<3;c++){ T[c]+=Ia[3*a+c]; diag+=Ia[3*a+c]*Ia[3*a+c]; } }
  double tot = T[0]*T[0]+T[1]*T[1]+T[2]*T[2];
  return -(beta*beta/3.0)*(tot - diag)/((double)n*(n-1));
}

int main(int argc, char **argv) {
  if (argc < 10) { fprintf(stderr, "usage: pslab n m beta lambda pin pinseed ntherm nmeas seed\n"); return 1; }
  n = atoi(argv[1]); int m = atoi(argv[2]); double beta = atof(argv[3]); lam = atof(argv[4]);
  char pin = argv[5][0]; uint64_t pinseed = strtoull(argv[6],0,10);
  long ntherm = atol(argv[7]), nmeas = atol(argv[8]); uint64_t seed = strtoull(argv[9], 0, 10);
  n3 = n*n*n;
  nbp = malloc(sizeof(int)*n3*3); nbm = malloc(sizeof(int)*n3*3); Ia = malloc(sizeof(double)*3*n);
  for (int x1=0;x1<n;x1++) for (int x2=0;x2<n;x2++) for (int x3=0;x3<n;x3++) { int x = (x1*n + x2)*n + x3;
    nbp[x*3+0] = (((x1+1)%n)*n + x2)*n + x3; nbm[x*3+0] = (((x1+n-1)%n)*n + x2)*n + x3;
    nbp[x*3+1] = (x1*n + (x2+1)%n)*n + x3;   nbm[x*3+1] = (x1*n + (x2+n-1)%n)*n + x3;
    nbp[x*3+2] = (x1*n + x2)*n + (x3+1)%n;   nbm[x*3+2] = (x1*n + x2)*n + (x3+n-1)%n; }
  q4 one = {{1,0,0,0}};
  q4 *pinz = malloc(sizeof(q4)*n3*4);
  for (int x=0;x<n3;x++) for (int mu=0;mu<4;mu++) pinz[x*4+mu] = one;
  if (pin == 'H') { for (int i=0;i<4;i++) s[i] = splitmix(&pinseed);
    for (int x=0;x<n3;x++) for (int mu=1;mu<4;mu++) pinz[x*4+mu] = haar(); }
  else if (pin == 'Z') { if (n % 2) { fprintf(stderr, "Z pin needs even n\n"); return 1; }
    for (int x=0;x<n3;x++) { int x1 = x/(n*n), x2 = (x/n)%n;
      pinz[x*4+2].a[0] = (x1%2)? -1 : 1; pinz[x*4+3].a[0] = ((x1+x2)%2)? -1 : 1; } }
  else if (pin == 'T') { for (int x=0;x<n3;x++) { pinz[x*4+1].a[0] = cos(M_PI/n); pinz[x*4+1].a[1] = sin(M_PI/n); } }
  else if (pin == 'C') { // equilibrium cut: level-m slice of a thermalized homogeneous slab of height 2m
    for (int i=0;i<4;i++) s[i] = splitmix(&pinseed);
    d = 2*m; double lsave = lam; lam = 1.0;
    U = malloc(sizeof(q4) * (size_t)(d+1) * n3 * 4);
    for (int t=0;t<=d;t++) for (int x=0;x<n3;x++) for (int mu=0;mu<4;mu++) LNK(t,x,mu) = one;
    for (long it=0; it<ntherm; it++) { sweep(beta); if ((it & 1023) == 0) renorm(); }
    for (int x=0;x<n3;x++) for (int mu=1;mu<4;mu++) pinz[x*4+mu] = LNK(m,x,mu);
    free(U); lam = lsave;
  } else if (pin != 'F') { fprintf(stderr, "unknown pin\n"); return 1; }
  for (int i=0;i<4;i++) s[i] = splitmix(&seed);
  d = m;
  U = malloc(sizeof(q4) * (size_t)(d+1) * n3 * 4);
  for (int t=0;t<=d;t++) for (int x=0;x<n3;x++) for (int mu=0;mu<4;mu++) LNK(t,x,mu) = one;
  for (int x=0;x<n3;x++) for (int mu=1;mu<4;mu++) LNK(d,x,mu) = pinz[x*4+mu];
  const int NB = 50; long bl = nmeas / NB; if (bl < 1) bl = 1;
  double bsum[NB]; for (int i=0;i<NB;i++) bsum[i]=0;
  int full = (pin == 'F');
  for (long it = -ntherm; it < nmeas; it++) {
    sweep(beta);
    if ((it & 1023) == 0) renorm();
    if (it < 0) continue;
    double est = 0; int cnt = 0;
    for (int sd = 1; sd <= (full?3:1); sd++) for (int w = 0; w <= (full?1:0); w++) { est += qmixed(beta, w, sd); cnt++; }
    est /= cnt;
    long b = it / bl; if (b < NB) bsum[b] += est;
  }
  double mm = 0, v = 0; for (int i=0;i<NB;i++) { bsum[i] /= bl; mm += bsum[i]; } mm /= NB;
  for (int i=0;i<NB;i++) v += (bsum[i]-mm)*(bsum[i]-mm);
  double err = sqrt(v / (NB*(NB-1.0)));
  printf("{\"n\":%d,\"m\":%d,\"beta\":%.4f,\"lambda\":%.4f,\"pin\":\"%c\",\"ntherm\":%ld,\"nmeas\":%ld,\"seed\":%s,\"q\":%.8f,\"err\":%.8f}\n",
         n, m, beta, lam, pin, ntherm, (long)(bl*NB), argv[9], mm, err);
  return 0;
}
