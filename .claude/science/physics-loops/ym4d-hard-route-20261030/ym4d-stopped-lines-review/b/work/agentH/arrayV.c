/* agentH: arrayV = arrayH with total thickness T = arg 2 (one slab, not two) and, instead of the test function at the middle,
   E0 = sum over all direction-0 links of the smooth bottom end of the score along sigma3.  Cov(E0, mean score of the reversed links)
   = R_far = S_v beta c/3, where S_v = E[E0 | direction u] (the flux that has to cross the reversed patch when it is the middle slice).
   Also printed: 3 <Sm^2>/beta^2 = (c x coherence)^2 of the steering field.
   array version of slabH.c: R x R patches repeated with period sy in y and z and period sx in x (args 11, 12).
   agentH: independent SU(2) Wilson slab with both end slices pinned.
   Written from the definition only (weight exp(beta * sum Re U_p), Re = half trace).
   Fields: spatial links u[t][s][k], k=0..2, t=0..T (t=0,T pinned); temporal links h[t][s], t=0..T-1 (free: this is
   the gauge average at the ends).
   Pins: constant links exp(i*al*sigma3) in direction 0 (total angle Phi round the box), identity in directions 1,2.
   Top pin: a list of direction-0 links at x=0, (y,z) in R x R multiplied by -1, optionally all turned by exp(i*del*sigma3).
   Test functions at the middle slice:
      F1 = - sum_{yz} Re P(y,z)                          (needs Phi = pi/2)
      F2 = - sum_{yz} Re P(y,z) Re P(y+n/2,z)            (centre even, needs Phi = pi/4)
   Response = Cov(F, score of link i), for every patch link separately, and direct mean of F for finite differences. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct { double w, x, y, z; } q4;
static inline q4 qm(q4 a, q4 b) {
  q4 r = { a.w*b.w - a.x*b.x - a.y*b.y - a.z*b.z, a.w*b.x + a.x*b.w + a.y*b.z - a.z*b.y,
           a.w*b.y - a.x*b.z + a.y*b.w + a.z*b.x, a.w*b.z + a.x*b.y - a.y*b.x + a.z*b.w }; return r; }
static inline q4 qc(q4 a) { q4 r = { a.w, -a.x, -a.y, -a.z }; return r; }
static inline q4 qadd(q4 a, q4 b) { q4 r = { a.w+b.w, a.x+b.x, a.y+b.y, a.z+b.z }; return r; }
static inline double qn(q4 a) { return sqrt(a.w*a.w + a.x*a.x + a.y*a.y + a.z*a.z); }
static inline q4 qs(q4 a, double s) { q4 r = { a.w*s, a.x*s, a.y*s, a.z*s }; return r; }
static int n, T, V; static q4 *u, *h; static int *up, *dn;
#define US(t,s,k) u[((t)*V + (s))*3 + (k)]
#define HT(t,s) h[(t)*V + (s)]
static uint64_t st;                                   /* splitmix64 */
static inline double rn(void) { uint64_t z = (st += 0x9E3779B97F4A7C15ULL); z = (z ^ (z >> 30))*0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27))*0x94D049BB133111EBULL; z ^= z >> 31; return ((z >> 11) + 0.5)/9007199254740992.0; }
/* A such that the terms with this link are Re(U A) */
static q4 envS(int t, int s, int k) { q4 a = {0,0,0,0}; int sk = up[s*3+k];
  for (int j = 0; j < 3; j++) if (j != k) { int sj = up[s*3+j], mj = dn[s*3+j], mjk = up[mj*3+k];
    /* U_k(s) U_j(s+k) U_k(s+j)^+ U_j(s)^+ */
    a = qadd(a, qm(US(t,sk,j), qc(qm(US(t,s,j), US(t,sj,k)))));
    /* U_k(s) [U_j(s-j+k)^+ U_k(s-j)^+ U_j(s-j)] */
    a = qadd(a, qm(qc(qm(US(t,mj,k), US(t,mjk,j))), US(t,mj,j))); }
  /* temporal plaquette Re( u_t(s,k) h_t(s+k) u_{t+1}(s,k)^+ h_t(s)^+ ) */
  if (t < T) a = qadd(a, qm(HT(t,sk), qc(qm(HT(t,s), US(t+1,s,k)))));
  if (t > 0) a = qadd(a, qm(qc(HT(t-1,sk)), qm(qc(US(t-1,s,k)), HT(t-1,s))));
  return a; }
static q4 envH(int t, int s) { q4 a = {0,0,0,0};       /* terms Re( h_t(s) A ) */
  for (int k = 0; k < 3; k++) { int sk = up[s*3+k], mk = dn[s*3+k];
    /* h_t(s) u_{t+1}(s,k) h_t(s+k)^+ u_t(s,k)^+ */
    a = qadd(a, qm(US(t+1,s,k), qc(qm(US(t,s,k), HT(t,sk)))));
    /* h_t(s) u_{t+1}(s-k,k)^+ h_t(s-k)^+ u_t(s-k,k) */
    a = qadd(a, qm(qc(qm(HT(t,mk), US(t+1,mk,k))), US(t,mk,k))); }
  return a; }
static q4 heat(q4 A, double beta) {                    /* density exp(beta Re(U A)) : Kennedy-Pendleton */
  double r = qn(A), al = beta*r, d; q4 V0 = qs(qc(A), 1/r);
  for (;;) { double X = -log(rn())/al, Y = -log(rn())/al, c = cos(2*M_PI*rn()); d = X*c*c + Y; double e = rn(); if (e*e <= 1 - d/2) break; }
  double a0 = 1 - d, m = sqrt(fmax(0, 1 - a0*a0)), ct = 2*rn() - 1, ph = 2*M_PI*rn(), stt = sqrt(1 - ct*ct);
  q4 g = { a0, m*stt*cos(ph), m*stt*sin(ph), m*ct }; q4 o = qm(g, V0); return qs(o, 1/qn(o)); }
static q4 refl(q4 U, q4 A) { q4 V0 = qs(qc(A), 1/qn(A)); q4 o = qm(V0, qm(qc(U), V0)); return qs(o, 1/qn(o)); }
static void sweep(double beta, int hb) {
  for (int t = 0; t < T; t++) for (int s = 0; s < V; s++) { q4 A = envH(t,s); HT(t,s) = hb ? heat(A,beta) : refl(HT(t,s),A); }
  for (int t = 1; t < T; t++) for (int k = 0; k < 3; k++) for (int s = 0; s < V; s++) { q4 A = envS(t,s,k);
    US(t,s,k) = hb ? heat(A,beta) : refl(US(t,s,k),A); } }
int main(int argc, char **v) {
  if (argc < 13) { printf("n b R beta Phi/pi del sweeps nor seed even\n"); return 1; }
  n = atoi(v[1]); T = atoi(v[2]); int R = atoi(v[3]); double beta = atof(v[4]), Phi = atof(v[5])*M_PI, del = atof(v[6]);
  long sw = atol(v[7]); int nor = atoi(v[8]); st = strtoull(v[9],0,10)*7919ULL; int even = atoi(v[10]);
  V = n*n*n; u = malloc(sizeof(q4)*(T+1)*V*3); h = malloc(sizeof(q4)*T*V); up = malloc(sizeof(int)*V*3); dn = malloc(sizeof(int)*V*3);
  for (int z=0; z<n; z++) for (int y=0; y<n; y++) for (int x=0; x<n; x++) { int s = x+n*(y+n*z);
    up[s*3] = (x+1)%n+n*(y+n*z); dn[s*3] = (x+n-1)%n+n*(y+n*z); up[s*3+1] = x+n*((y+1)%n+n*z); dn[s*3+1] = x+n*((y+n-1)%n+n*z);
    up[s*3+2] = x+n*(y+n*((z+1)%n)); dn[s*3+2] = x+n*(y+n*((z+n-1)%n)); }
  q4 bg = { cos(Phi/n), 0, 0, sin(Phi/n) }, id = {1,0,0,0};
  for (int t=0; t<=T; t++) for (int s=0; s<V; s++) { US(t,s,0) = bg; US(t,s,1) = id; US(t,s,2) = id; }
  for (int i=0; i<T*V; i++) h[i] = id;
  q4 rot = { cos(del), 0, 0, sin(del) }; int np = 0, c = 0; static int lk[4096];
  int sy = atoi(v[11]), sx = atoi(v[12]); np = 0;
  for (int x=0; x+sx<=n; x+=sx) for (int y=0; y<n; y++) for (int z=0; z<n; z++) if (y%sy < R && z%sy < R) { int s = x+n*(y+n*z); US(T,s,0) = qm(qs(bg,-1), rot); lk[c++] = s; np++; }
  double sq = 0; enum { NB = 50 }; static double sf[NB], ss[NB][65], sfs[NB][65]; static double gj[64][64], ng = 0; long nb[NB] = {0};
  int ns = 1; long th = sw/8;
  for (long it = -th; it < sw; it++) { sweep(beta,1); for (int r=0; r<nor; r++) sweep(beta,0); if (it < 0) continue;
    double f = 0; { q4 i3b = {0,0,0,1}; for (int s=0; s<V; s++) { int sk = up[s*3];
        f += beta*qm(qm(qm(US(0,s,0), i3b), HT(0,sk)), qc(qm(HT(0,s), US(1,s,0)))).w; } }
    ng += 1; int B = (int)((double)it*NB/sw); sf[B] += f; nb[B]++;
    q4 i3 = {0,0,0,1};
    if (np) { double Sm = 0; for (int i=0; i<np; i++) { int s = lk[i], sk = up[s*3];
        /* Re( u_{T-1} h_{T-1}(s+k) (z e3)^+ h_{T-1}(s)^+ ) */
        double S = beta*qm(qm(US(T-1,s,0), HT(T-1,sk)), qc(qm(HT(T-1,s), qm(US(T,s,0), i3)))).w; Sm += S; } Sm /= np; ss[B][0] += Sm; sfs[B][0] += Sm*f; sq += Sm*Sm; }
    else { double S = 0; for (int s=0; s<V; s++) { int sk = up[s*3]; S += beta*qm(qm(US(T-1,s,0), HT(T-1,sk)), qc(qm(HT(T-1,s), qm(US(T,s,0), i3)))).w; }
        S /= V; ss[B][0] += S; sfs[B][0] += S*f; } }
  double N = 0, F = 0; for (int B=0; B<NB; B++) { N += nb[B]; F += sf[B]; } F /= N;
  double ef = 0; for (int B=0; B<NB; B++) { double d = sf[B]/nb[B]-F; ef += d*d; } ef = sqrt(ef/(NB*(NB-1.)));
  double mg = 0; for (int y=0; y<n; y++) for (int z=0; z<n; z++) if (gj[y][z]/ng > mg) mg = gj[y][z]/ng;
  double tot = 0; static double gb[NB];
  for (int i=0; i<ns; i++) { double S = 0; for (int B=0; B<NB; B++) S += ss[B][i]; S /= N;
    double g = 0; for (int B=0; B<NB; B++) { double x = (sfs[B][i] - F*ss[B][i] - S*sf[B])/nb[B] + F*S; g += x/NB; gb[B] += x/ns; } tot += g/ns;
    }
  double e = 0; for (int B=0; B<NB; B++) e += (gb[B]-tot)*(gb[B]-tot); e = sqrt(e/(NB*(NB-1.)));
  printf("links reversed=%d  n=%d T=%d beta=%.3f : R_far = %.3f +- %.3f   S_v = 3R/(beta c) = %.2f (c=0.995)   3<Sm^2>/beta^2 = %.4f   <E0> = %.2f +- %.2f\n",
         np,n,T,beta,tot,e,3*tot/(beta*0.995),np ? 3*sq/N/(beta*beta) : 0.,F,ef);
  return 0; }
