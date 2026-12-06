// FINISH row 2269 GUIDE control T1 (Claude Opus 5.5): compact U(1) Wilson slab {0..d} x (Z/n)^3, both walls flat.
// Weight exp(beta sum_p cos theta_p) over plaquettes with a free link. Metropolis, 4 hits per link.
// Estimator: q = -beta^2 E[(sum_a S_a)^2 - sum_a S_a^2]/(n(n-1)), S_a = sum_{x_s=a} sin(theta of wall plaquette); H = (d/n) q.
// Averaged over both walls and three directions. A Monte Carlo estimate is a guide, never a proof step.
// usage: uslab n d beta ntherm nmeas seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t next(void) { const uint64_t result = rotl(s[1] * 5, 7) * 9; const uint64_t t = s[1] << 17;
  s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45); return result; }
static inline double urand(void) { return ((next() >> 11) + 0.5) * (1.0 / 9007199254740992.0); }
static uint64_t splitmix(uint64_t *x) { uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static int n, d, n3; static double *A; static int *nbp, *nbm;
#define L(t,x,mu) A[(((size_t)(t))*n3 + (x))*4 + (mu)]
static inline int isfree(int t, int mu) { return mu == 0 ? (t < d) : (t >= 1 && t <= d-1); }
// staple as complex number sum: action contribution beta*Re(e^{i theta} * conj(Sum))... use direct: sum cos(theta + c_k)
static int nst; static double cst[16];
static void staples(int t, int x, int mu) { nst = 0;
  if (mu == 0) { for (int nu=1;nu<=3;nu++){ int xp=nbp[x*3+nu-1], xm=nbm[x*3+nu-1];
      // plaquette (0,nu) at x: U0(t,x) Unu(t+1,x) U0(t,x+nu)^-1 Unu(t,x)^-1
      cst[nst++] = L(t+1,x,nu) - L(t,xp,0) - L(t,x,nu);
      // plaquette at x-nu: U0(t,x-nu) Unu(t+1,x-nu) U0(t,x)^-1 Unu(t,x-nu)^-1 -> contains -U0(t,x)
      cst[nst++] = -(L(t,xm,0) + L(t+1,xm,nu) - L(t,xm,nu)); } }
  else { int xpm = nbp[x*3+mu-1];
    // (mu,0) plaquettes: Umu(t,x) U0(t,x+mu) Umu(t+1,x)^-1 U0(t,x)^-1
    cst[nst++] = L(t,xpm,0) - L(t+1,x,mu) - L(t,x,0);
    // below: U0(t-1,x) Umu(t,x) U0(t-1,x+mu)^-1 Umu(t-1,x)^-1 -> +Umu(t,x)
    cst[nst++] = L(t-1,x,0) - L(t-1,xpm,0) - L(t-1,x,mu);
    for (int nu=1;nu<=3;nu++){ if(nu==mu) continue; int xp=nbp[x*3+nu-1], xm=nbm[x*3+nu-1], xpmm=nbm[xpm*3+nu-1];
      cst[nst++] = L(t,xpm,nu) - L(t,xp,mu) - L(t,x,nu);
      // plaquette at x-nu: Umu(t,x-nu) Unu(t,x+mu-nu) Umu(t,x)^-1 Unu(t,x-nu)^-1 -> -Umu(t,x)
      cst[nst++] = -(L(t,xm,mu) + L(t,xpmm,nu) - L(t,xm,nu)); } }
}
static double sign_[16];
static void metro(double beta, int t, int x, int mu, double step, long *acc) {
  staples(t,x,mu);
  // sign: entries where the link enters with minus sign are stored as negated sums; energy = sum cos(sgn*theta + c)
  double th = L(t,x,mu);
  for (int h=0;h<4;h++){ double nt = th + step*(2*urand()-1); double dE = 0;
    for (int k=0;k<nst;k++){ double sg = sign_[k]; dE += cos(sg*nt + cst[k]) - cos(sg*th + cst[k]); }
    if (dE >= 0 || urand() < exp(beta*dE)) { th = nt; (*acc)++; } }
  L(t,x,mu) = fmod(th, 2*M_PI);
}
int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr,"usage\n"); return 1; }
  n=atoi(argv[1]); d=atoi(argv[2]); double beta=atof(argv[3]); long nth=atol(argv[4]), nme=atol(argv[5]); uint64_t seed=strtoull(argv[6],0,10);
  for(int i=0;i<4;i++) s[i]=splitmix(&seed); n3=n*n*n;
  A=calloc((size_t)(d+1)*n3*4,sizeof(double)); nbp=malloc(sizeof(int)*n3*3); nbm=malloc(sizeof(int)*n3*3);
  for (int x1=0;x1<n;x1++) for (int x2=0;x2<n;x2++) for (int x3=0;x3<n;x3++) { int x=(x1*n+x2)*n+x3;
    nbp[x*3+0]=(((x1+1)%n)*n+x2)*n+x3; nbm[x*3+0]=(((x1+n-1)%n)*n+x2)*n+x3;
    nbp[x*3+1]=(x1*n+(x2+1)%n)*n+x3; nbm[x*3+1]=(x1*n+(x2+n-1)%n)*n+x3;
    nbp[x*3+2]=(x1*n+x2)*n+(x3+1)%n; nbm[x*3+2]=(x1*n+x2)*n+(x3+n-1)%n; }
  double step = 1.0; const int NB=50; long bl=nme/NB; if(bl<1) bl=1; double bsum[50]={0};
  double *Sa = malloc(sizeof(double)*n);
  for (long it=-nth; it<nme; it++) { long acc=0, tries=0;
    for (int t=0;t<=d;t++) for(int mu=0;mu<4;mu++) if(isfree(t,mu)) for(int x=0;x<n3;x++){
      // set signs per staple ordering
      for(int k=0;k<6;k++) sign_[k] = 1; // minus-oriented plaquettes are stored as cos(theta - c'), see derivation
      metro(beta,t,x,mu,step,&acc); tries+=4; }
    if (it < -nth + 300) { double r=(double)acc/tries; step *= (r>0.5)? 1.05 : 0.95; if(step>M_PI) step=M_PI; }
    if (it<0) continue;
    double est=0; int cnt=0;
    for (int sd=1; sd<=3; sd++) for (int w=0; w<=1; w++) { for(int a=0;a<n;a++) Sa[a]=0;
      for (int x=0;x<n3;x++){ int xp=nbp[x*3+sd-1]; double th;
        // lower wall plaquette (s,0) at level 0 with wall link 0: U_s(0,x)=0, U0(0,x+s) - Us(1,x) - U0(0,x)
        if (w==0) th = L(0,xp,0) - L(1,x,sd) - L(0,x,0);
        else th = -L(d-1,x,0) + L(d-1,x,sd) + L(d-1,xp,0);
        int c = sd==1? x/(n*n) : (sd==2? (x/n)%n : x%n); Sa[c] += sin(th); }
      double T=0, D2=0; for(int a=0;a<n;a++){T+=Sa[a]; D2+=Sa[a]*Sa[a];}
      est += -beta*beta*(T*T-D2)/((double)n*(n-1)); cnt++; }
    est/=cnt; long b=it/bl; if(b<NB) bsum[b]+=est; }
  double m=0,v=0; for(int i=0;i<NB;i++){bsum[i]/=bl; m+=bsum[i];} m/=NB; for(int i=0;i<NB;i++) v+=(bsum[i]-m)*(bsum[i]-m);
  double err=sqrt(v/(NB*(NB-1.0)));
  printf("{\"group\":\"U1\",\"n\":%d,\"d\":%d,\"beta\":%.4f,\"nmeas\":%ld,\"seed\":%s,\"q\":%.8f,\"err\":%.8f,\"H\":%.8f,\"Herr\":%.8f}\n",
    n,d,beta,bl*NB,argv[6],m,err,m*d/n,err*d/n);
  return 0; }
