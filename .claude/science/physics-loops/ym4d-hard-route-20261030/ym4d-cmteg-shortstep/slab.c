// FINISH row 2235, F0 guide: one-wall stiffness H(d,n;beta) of the 4D SU(2) Wilson slab.
// Slab {0..d} x (Z/n)^3, both walls flat (theta = 0). Free links: temporal U0(t,x), t=0..d-1;
// spatial U_mu(t,x), mu=1..3, t=1..d-1. Weight exp(beta * sum_p Re U_p), Re = (1/2) tr.
// Estimator: H = (d/n^3) * E[ beta*sum_x Re P_x - (beta^2/3) |sum_x Im P_x|^2 ], averaged over the
// three spatial directions s and the two walls.
// A Monte Carlo estimate is a guide and never a proof step.
// usage: slab n d beta ntherm nmeas seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

typedef struct { double a[4]; } q4;

static uint64_t s[4];
static inline uint64_t rotl(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t next(void) {
  const uint64_t result = rotl(s[1] * 5, 7) * 9;
  const uint64_t t = s[1] << 17;
  s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
  return result;
}
static inline double urand(void) { return ((next() >> 11) + 0.5) * (1.0 / 9007199254740992.0); }
static uint64_t splitmix(uint64_t *x) {
  uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31);
}

static inline q4 qmul(q4 x, q4 y) {
  q4 r;
  r.a[0] = x.a[0]*y.a[0] - x.a[1]*y.a[1] - x.a[2]*y.a[2] - x.a[3]*y.a[3];
  r.a[1] = x.a[0]*y.a[1] + y.a[0]*x.a[1] - (x.a[2]*y.a[3] - x.a[3]*y.a[2]);
  r.a[2] = x.a[0]*y.a[2] + y.a[0]*x.a[2] - (x.a[3]*y.a[1] - x.a[1]*y.a[3]);
  r.a[3] = x.a[0]*y.a[3] + y.a[0]*x.a[3] - (x.a[1]*y.a[2] - x.a[2]*y.a[1]);
  return r;
}
static inline q4 qconj(q4 x) { q4 r = {{x.a[0], -x.a[1], -x.a[2], -x.a[3]}}; return r; }
static inline q4 qadd(q4 x, q4 y) { q4 r; for (int i=0;i<4;i++) r.a[i]=x.a[i]+y.a[i]; return r; }

static int n, d, n3;
static q4 *U; // U[((t*n3)+x)*4 + mu]
#define LNK(t,x,mu) U[(((size_t)(t))*n3 + (x))*4 + (mu)]
static int *nbp, *nbm; // neighbours: nbp[x*3+(mu-1)]

static inline int isfree(int t, int mu) { return mu == 0 ? (t >= 0 && t < d) : (t >= 1 && t <= d-1); }

static q4 staple(int t, int x, int mu) {
  q4 S = {{0,0,0,0}};
  if (mu == 0) {
    for (int nu = 1; nu <= 3; nu++) {
      int xp = nbp[x*3+nu-1], xm = nbm[x*3+nu-1];
      // forward: U_nu(t+1,x) U_0(t,x+nu)^dag U_nu(t,x)^dag
      S = qadd(S, qmul(qmul(LNK(t+1,x,nu), qconj(LNK(t,xp,0))), qconj(LNK(t,x,nu))));
      // backward: U_nu(t+1,x-nu)^dag U_0(t,x-nu)^dag U_nu(t,x-nu)
      S = qadd(S, qmul(qmul(qconj(LNK(t+1,xm,nu)), qconj(LNK(t,xm,0))), LNK(t,xm,nu)));
    }
  } else {
    int xpm = nbp[x*3+mu-1];
    // time direction forward: U_0(t,x+mu) U_mu(t+1,x)^dag U_0(t,x)^dag
    S = qadd(S, qmul(qmul(LNK(t,xpm,0), qconj(LNK(t+1,x,mu))), qconj(LNK(t,x,0))));
    // time backward: U_0(t-1,x+mu)^dag U_mu(t-1,x)^dag U_0(t-1,x)
    S = qadd(S, qmul(qmul(qconj(LNK(t-1,xpm,0)), qconj(LNK(t-1,x,mu))), LNK(t-1,x,0)));
    for (int nu = 1; nu <= 3; nu++) {
      if (nu == mu) continue;
      int xp = nbp[x*3+nu-1], xm = nbm[x*3+nu-1];
      int xpm_m = nbm[xpm*3+nu-1];
      // forward: U_nu(t,x+mu) U_mu(t,x+nu)^dag U_nu(t,x)^dag
      S = qadd(S, qmul(qmul(LNK(t,xpm,nu), qconj(LNK(t,xp,mu))), qconj(LNK(t,x,nu))));
      // backward: U_nu(t,x+mu-nu)^dag U_mu(t,x-nu)^dag U_nu(t,x-nu)
      S = qadd(S, qmul(qmul(qconj(LNK(t,xpm_m,nu)), qconj(LNK(t,xm,mu))), LNK(t,xm,nu)));
    }
  }
  return S;
}

static void heatbath(double beta, int t, int x, int mu) {
  q4 S = staple(t, x, mu);
  double k = sqrt(S.a[0]*S.a[0]+S.a[1]*S.a[1]+S.a[2]*S.a[2]+S.a[3]*S.a[3]);
  q4 W;
  if (k < 1e-12) { // Haar
    double g[4], nn = 0;
    for (int i=0;i<4;i+=2){ double u1=urand(),u2=urand(); double r=sqrt(-2*log(u1)); g[i]=r*cos(2*M_PI*u2); g[i+1]=r*sin(2*M_PI*u2);}
    for (int i=0;i<4;i++) nn+=g[i]*g[i]; nn=sqrt(nn); for (int i=0;i<4;i++) W.a[i]=g[i]/nn;
    LNK(t,x,mu) = W; return;
  }
  double a = beta * k, a0;
  if (a > 1.7) { // Kennedy-Pendleton
    for (;;) {
      double r1 = urand(), r2 = urand(), r3 = urand(), r4 = urand();
      double c = cos(2*M_PI*r2);
      double lam2 = -(log(r1) + c*c*log(r3)) / (2*a);
      if (r4*r4 <= 1 - lam2) { a0 = 1 - 2*lam2; break; }
    }
  } else { // Creutz
    double em = exp(-2*a);
    for (;;) {
      double xx = em + (1-em)*urand();
      a0 = 1 + log(xx)/a;
      double w = 1 - a0*a0; if (w < 0) w = 0;
      if (urand() <= sqrt(w)) break;
    }
  }
  double r = sqrt(fmax(0.0, 1 - a0*a0));
  double ct = 2*urand()-1, ph = 2*M_PI*urand(), st = sqrt(fmax(0.0,1-ct*ct));
  W.a[0]=a0; W.a[1]=r*st*cos(ph); W.a[2]=r*st*sin(ph); W.a[3]=r*ct;
  q4 Vd; for (int i=0;i<4;i++) Vd.a[i]=S.a[i]/k; Vd = qconj(Vd); // V^dag, S = k V
  LNK(t,x,mu) = qmul(W, Vd);
}

static void overrelax(int t, int x, int mu) {
  q4 S = staple(t, x, mu);
  double k = sqrt(S.a[0]*S.a[0]+S.a[1]*S.a[1]+S.a[2]*S.a[2]+S.a[3]*S.a[3]);
  if (k < 1e-12) return;
  q4 Vd; for (int i=0;i<4;i++) Vd.a[i]=S.a[i]/k; Vd = qconj(Vd);
  // U -> V^dag U^dag V^dag
  LNK(t,x,mu) = qmul(qmul(Vd, qconj(LNK(t,x,mu))), Vd);
}

static void renorm(void) {
  for (int t=0;t<=d;t++) for (int x=0;x<n3;x++) for (int mu=0;mu<4;mu++) if (isfree(t,mu)) {
    q4 *u=&LNK(t,x,mu); double nn=0; for(int i=0;i<4;i++) nn+=u->a[i]*u->a[i]; nn=sqrt(nn); for(int i=0;i<4;i++) u->a[i]/=nn; }
}

int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage: slab n d beta ntherm nmeas seed\n"); return 1; }
  n = atoi(argv[1]); d = atoi(argv[2]); double beta = atof(argv[3]);
  long ntherm = atol(argv[4]), nmeas = atol(argv[5]); uint64_t seed = strtoull(argv[6], 0, 10);
  for (int i=0;i<4;i++) s[i] = splitmix(&seed);
  n3 = n*n*n;
  U = malloc(sizeof(q4) * (size_t)(d+1) * n3 * 4);
  nbp = malloc(sizeof(int)*n3*3); nbm = malloc(sizeof(int)*n3*3);
  for (int x1=0;x1<n;x1++) for (int x2=0;x2<n;x2++) for (int x3=0;x3<n;x3++) {
    int x = (x1*n + x2)*n + x3;
    nbp[x*3+0] = (((x1+1)%n)*n + x2)*n + x3; nbm[x*3+0] = (((x1+n-1)%n)*n + x2)*n + x3;
    nbp[x*3+1] = (x1*n + (x2+1)%n)*n + x3;   nbm[x*3+1] = (x1*n + (x2+n-1)%n)*n + x3;
    nbp[x*3+2] = (x1*n + x2)*n + (x3+1)%n;   nbm[x*3+2] = (x1*n + x2)*n + (x3+n-1)%n;
  }
  q4 one = {{1,0,0,0}};
  for (int t=0;t<=d;t++) for (int x=0;x<n3;x++) for (int mu=0;mu<4;mu++) LNK(t,x,mu) = one;
  const int NB = 50; long bl = nmeas / NB; if (bl < 1) bl = 1;
  double bsum[NB]; for (int i=0;i<NB;i++) bsum[i]=0;
  double plaqsum = 0;
  for (long it = -ntherm; it < nmeas; it++) {
    for (int t=0;t<=d;t++) for (int mu=0;mu<4;mu++) if (isfree(t,mu)) for (int x=0;x<n3;x++) heatbath(beta,t,x,mu);
    for (int t=0;t<=d;t++) for (int mu=0;mu<4;mu++) if (isfree(t,mu)) for (int x=0;x<n3;x++) overrelax(t,x,mu);
    if ((it & 1023) == 0) renorm();
    if (it < 0) continue;
    double est = 0, pl = 0;
    for (int sdir = 1; sdir <= 3; sdir++) {
      // wall 0: P_x = U_0(0,x+s) U_s(1,x)^dag U_0(0,x)^dag
      double C = 0, J[3] = {0,0,0};
      for (int x=0;x<n3;x++) {
        int xp = nbp[x*3+sdir-1];
        q4 P = qmul(qmul(LNK(0,xp,0), qconj(LNK(1,x,sdir))), qconj(LNK(0,x,0)));
        C += P.a[0]; J[0]+=P.a[1]; J[1]+=P.a[2]; J[2]+=P.a[3];
      }
      est += beta*C - beta*beta*(J[0]*J[0]+J[1]*J[1]+J[2]*J[2])/3.0; pl += C;
      // wall d: P'_x = U_0(d-1,x)^dag U_s(d-1,x) U_0(d-1,x+s)
      C = 0; J[0]=J[1]=J[2]=0;
      for (int x=0;x<n3;x++) {
        int xp = nbp[x*3+sdir-1];
        q4 P = qmul(qmul(qconj(LNK(d-1,x,0)), LNK(d-1,x,sdir)), LNK(d-1,xp,0));
        C += P.a[0]; J[0]+=P.a[1]; J[1]+=P.a[2]; J[2]+=P.a[3];
      }
      est += beta*C - beta*beta*(J[0]*J[0]+J[1]*J[1]+J[2]*J[2])/3.0; pl += C;
    }
    est /= 6.0; pl /= 6.0 * n3;
    long b = it / bl; if (b < NB) bsum[b] += est * (double)d / n3;
    plaqsum += pl;
  }
  double m = 0, v = 0;
  for (int i=0;i<NB;i++) { bsum[i] /= bl; m += bsum[i]; }
  m /= NB;
  for (int i=0;i<NB;i++) v += (bsum[i]-m)*(bsum[i]-m);
  double err = sqrt(v / (NB*(NB-1.0)));
  printf("{\"n\":%d,\"d\":%d,\"beta\":%.4f,\"ntherm\":%ld,\"nmeas\":%ld,\"H\":%.6f,\"err\":%.6f,\"wallplaq\":%.6f}\n", n, d, beta, ntherm, (long)(bl*NB), m, err, plaqsum/nmeas);
  return 0;
}
