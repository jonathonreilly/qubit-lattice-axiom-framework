/* dface.c -- referee's own program (Part 1).
   Model: g(x,y) in SU(2), x,y in (Z/L)^2 (L even).
   Weight  prod_{<x,x'>,<y,y'>} exp( b * (1/2) tr[ g(x,y) g(x',y)^-1 g(x',y') g(x,y')^-1 ] ).

   Conditional law of one g=g(x,y).  In each of the 16 factors containing g one can bring g to the
   first place by cyclicity and tr V = tr V^-1 (SU(2)):
        tr U = tr[ g  g(x',y)^-1 g(x',y') g(x,y')^-1 ] = tr[ g A_{x'y'}^+ ],
        A_{x'y'} = g(x,y') g(x',y')^-1 g(x',y)
   so A = sum_{x'~x, y'~y} g(x,y') g(x',y')^-1 g(x',y),   16 terms.
   Neighbours used: (x,y'),(x',y'),(x',y): colouring by (parity x, parity y) gives 4 independent sets.

   Quaternion g = q0 + i q1 + j q2 + k q3 ; (1/2) tr(g A^+) = q . a (Euclidean product in R^4).        */
#include <arm_neon.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef float32x4_t Q;

static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){
  uint64_t r=rotl(s[0]+s[3],23)+s[0], t=s[1]<<17;
  s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rotl(s[3],45);
  return r;
}
static inline double U01(void){ return ((double)(nxt()>>11)+0.5)*0x1.0p-53; }
static void seedrng(uint64_t z){
  for(int i=0;i<4;i++){ z+=0x9e3779b97f4a7c15ULL; uint64_t r=z;
    r=(r^(r>>30))*0xbf58476d1ce4e5b9ULL; r=(r^(r>>27))*0x94d049bb133111ebULL; s[i]=r^(r>>31);} 
  for(int i=0;i<100;i++) nxt();
}

static const uint32_t SI[4]={0x80000000u,0,0x80000000u,0};
static const uint32_t SJ[4]={0x80000000u,0,0,0x80000000u};
static const uint32_t SK[4]={0x80000000u,0x80000000u,0,0};
static const uint32_t SC[4]={0,0x80000000u,0x80000000u,0x80000000u};
static inline Q flip(Q a,const uint32_t*m){return vreinterpretq_f32_u32(veorq_u32(vreinterpretq_u32_f32(a),vld1q_u32(m)));}
static inline Q iq(Q q){return flip(vrev64q_f32(q),SI);}               /* i*q */
static inline Q jq(Q q){return flip(vextq_f32(q,q,2),SJ);}             /* j*q */
static inline Q kq(Q q){return flip(vrev64q_f32(vextq_f32(q,q,2)),SK);}/* k*q */
static inline Q conjq(Q q){return flip(q,SC);}
static inline Q mul(Q p,Q q){ /* p*q */
  Q r=vmulq_laneq_f32(q,p,0);
  r=vfmaq_laneq_f32(r,iq(q),p,1); r=vfmaq_laneq_f32(r,jq(q),p,2); r=vfmaq_laneq_f32(r,kq(q),p,3);
  return r; }
static inline float dotq(Q a,Q b){return vaddvq_f32(vmulq_f32(a,b));}

static int L,N2; static Q*g;
static int (*nb)[4];          /* neighbours in the 2-torus */
static int *par; static int *lst[2]; static int nl;

static inline Q staple(int ix,int iy){
  const int*nx=nb[ix],*ny=nb[iy];
  Q M[4]={vdupq_n_f32(0),vdupq_n_f32(0),vdupq_n_f32(0),vdupq_n_f32(0)};
  for(int c=0;c<4;c++){
    const Q*row=g+(size_t)nx[c]*N2; Q q=row[iy],a=iq(q),bb=jq(q),cc=kq(q);
    for(int d=0;d<4;d++){ Q p=row[ny[d]]; Q m=M[d];
      m=vfmaq_laneq_f32(m,q,p,0); m=vfmsq_laneq_f32(m,a,p,1); m=vfmsq_laneq_f32(m,bb,p,2); m=vfmsq_laneq_f32(m,cc,p,3);
      M[d]=m; } }                                                   /* M[d]=sum_c g(x',y')^-1 g(x',y) */
  const Q*row=g+(size_t)ix*N2; Q A=vdupq_n_f32(0);
  for(int d=0;d<4;d++) A=vaddq_f32(A,mul(row[ny[d]],M[d]));         /* sum_d g(x,y') M[d] */
  return A;
}

/* x0 with density sqrt(1-x0^2) exp(k x0) */
static inline double hbx0(double k){
  if(k>1.6){ for(;;){ double c=cos(2*M_PI*U01()); double d2=-(log(U01())+c*c*log(U01()))/k; double r=U01();
      if(r*r<=1-0.5*d2) return 1-d2; } }
  double e2=exp(-2*k);
  for(;;){ double r=U01(); double x=(k<1e-6)?2*r-1:1+log(r+(1-r)*e2)/k; if(x<-1)x=-1; if(x>1)x=1;
    double t=U01(); if(t*t<=1-x*x) return x; }
}
static inline Q su2rand_x0(double x0){
  double r=sqrt(fmax(0,1-x0*x0)), ct=2*U01()-1, st=sqrt(fmax(0,1-ct*ct)), ph=2*M_PI*U01();
  float v[4]={(float)x0,(float)(r*st*cos(ph)),(float)(r*st*sin(ph)),(float)(r*ct)}; return vld1q_f32(v); }
static inline Q renorm(Q q){ float n=dotq(q,q); return vmulq_n_f32(q,1.0f/sqrtf(n)); }

static double b;
static void sweep_hb(void){
  for(int px=0;px<2;px++)for(int py=0;py<2;py++)
    for(int i=0;i<nl;i++){ int ix=lst[px][i]; Q*row=g+(size_t)ix*N2;
      for(int j=0;j<nl;j++){ int iy=lst[py][j]; Q A=staple(ix,iy); float n2=dotq(A,A); float n=sqrtf(n2);
        double x0=hbx0(b*n); Q X=su2rand_x0(x0);
        Q h = n>1e-12f ? vmulq_n_f32(A,1.0f/n) : vsetq_lane_f32(1.0f,vdupq_n_f32(0),0);
        row[iy]=renorm(mul(X,h)); } } }
static void sweep_or(void){
  for(int px=0;px<2;px++)for(int py=0;py<2;py++)
    for(int i=0;i<nl;i++){ int ix=lst[px][i]; Q*row=g+(size_t)ix*N2;
      for(int j=0;j<nl;j++){ int iy=lst[py][j]; Q A=staple(ix,iy); float n2=dotq(A,A); if(n2<1e-20f)continue;
        Q q=row[iy]; float t=2*dotq(q,A)/n2; q=vsubq_f32(vmulq_n_f32(A,t),q);
        float m=dotq(q,q); row[iy]=vmulq_n_f32(q,0.5f*(3.0f-m)); } } }

static double energy(void){ /* direct sum over the 4 L^4 factors, independent of staple() */
  double S=0;
  for(int ix=0;ix<N2;ix++){ const Q*r0=g+(size_t)ix*N2;
    for(int c=0;c<2;c++){ const Q*r1=g+(size_t)nb[ix][c]*N2; double t=0; 
      for(int iy=0;iy<N2;iy++){ Q u=mul(r0[iy],conjq(r1[iy]));
        for(int d=0;d<2;d++){ int jy=nb[iy][d]; Q w=mul(r1[jy],conjq(r0[jy]));  /* (1/2)tr(u w) = u . conj(w) */
          t+=dotq(u,conjq(w)); } }
      S+=t; } }
  return S/(4.0*N2*N2); }

/* extra: (1/2)tr of the r x 1 loop, r=1..L/2, x-displacement r along the axes, y,y' neighbours */
static void corr(double*C){
  for(int r=1;r<=L/2;r++){ double S=0;
    for(int x1=0;x1<L;x1++)for(int x2=0;x2<L;x2++){ int ix=x1*L+x2; const Q*r0=g+(size_t)ix*N2;
      for(int c=0;c<2;c++){ int jx=c?x1*L+(x2+r)%L:((x1+r)%L)*L+x2; const Q*r1=g+(size_t)jx*N2; double t=0;
        for(int iy=0;iy<N2;iy++){ Q u=mul(r0[iy],conjq(r1[iy]));
          for(int d=0;d<2;d++){ int jy=nb[iy][d]; Q w=mul(r1[jy],conjq(r0[jy])); t+=dotq(u,conjq(w)); } }
        S+=t; } }
    C[r]=S/(4.0*N2*N2); } }

/* checks: sum g.a = 4 * sum of factors ; Schwinger-Dyson: 3<g.a> = b < |a|^2-(g.a)^2 > */
static void sd(double*ga,double*den){
  double A1=0,A2=0;
  for(int ix=0;ix<N2;ix++)for(int iy=0;iy<N2;iy++){ Q A=staple(ix,iy); double t=dotq(g[(size_t)ix*N2+iy],A), n=dotq(A,A); A1+=t; A2+=n-t*t; }
  *ga=A1/((double)N2*N2); *den=A2/((double)N2*N2); }

static void init(const char*st){
  for(size_t i=0;i<(size_t)N2*N2;i++) g[i]=vsetq_lane_f32(1.0f,vdupq_n_f32(0),0);
  if(!strcmp(st,"cold")) return;
  for(int ix=0;ix<N2;ix++)for(int iy=0;iy<N2;iy++){
    if(!strcmp(st,"half") && (iy/L)<L/2) continue;   /* mixed start: half the y-torus ordered, half random */
    double x; for(;;){ x=2*U01()-1; double t=U01(); if(t*t<=1-x*x) break; }
    g[(size_t)ix*N2+iy]=su2rand_x0(x); } }

int main(int argc,char**argv){
  if(argc<9){fprintf(stderr,"dface L b start(hot|cold|half) ntherm nmeas nor seed outfile|- [every] [sdcheck]\n");return 1;}
  L=atoi(argv[1]); b=atof(argv[2]); const char*st=argv[3]; long nt=atol(argv[4]),nm=atol(argv[5]); int nor=atoi(argv[6]);
  uint64_t sd0=strtoull(argv[7],0,10); const char*of=argv[8]; int every=argc>9?atoi(argv[9]):1; int dosd=argc>10?atoi(argv[10]):0;
  if(L%2){fprintf(stderr,"L even please\n");return 1;}
  N2=L*L; g=aligned_alloc(64,((size_t)N2*N2*sizeof(Q)+63)/64*64); nb=malloc(sizeof(int[4])*N2);
  for(int a=0;a<L;a++)for(int c=0;c<L;c++){int i=a*L+c; nb[i][0]=((a+1)%L)*L+c; nb[i][1]=a*L+(c+1)%L; nb[i][2]=((a+L-1)%L)*L+c; nb[i][3]=a*L+(c+L-1)%L;}
  nl=N2/2; for(int p=0;p<2;p++){lst[p]=malloc(sizeof(int)*nl); int k=0; for(int a=0;a<L;a++)for(int c=0;c<L;c++) if(((a+c)&1)==p) lst[p][k++]=a*L+c;}
  seedrng(sd0); init(st);
  FILE*f=strcmp(of,"-")?fopen(of,"w"):NULL;
  if(f) fprintf(f,"# L %d b %.6f start %s ntherm %ld nmeas %ld nor %d seed %llu every %d\n",L,b,st,nt,nm,nor,(unsigned long long)sd0,every);
  clock_t t0=clock();
  for(long t=0;t<nt;t++){ sweep_hb(); for(int k=0;k<nor;k++) sweep_or(); if(f&&t%every==0) fprintf(f,"T %ld %.6f\n",t,energy()); }
  double m1=0,m2=0; long n=0; double sga=0,sden=0; double C[64]={0},Cs[64]={0}; long nc=0;
  int nb_=20; double blk[20]={0}; long bn[20]={0};
  for(long t=0;t<nm;t++){ sweep_hb(); for(int k=0;k<nor;k++) sweep_or();
    if(t%every==0){ double e=energy(); if(f) fprintf(f,"%.6f\n",e); m1+=e; m2+=e*e; n++; int bi=(int)((t*nb_)/nm); blk[bi]+=e; bn[bi]++; 
      if(dosd){ double x,y; sd(&x,&y); sga+=x; sden+=y; if(fabs(x-16*e)>1e-3) printf("STAPLE/ENERGY MISMATCH %g %g\n",x,16*e); }
      if(dosd>1 && t%(10*every)==0){ corr(C); for(int r=1;r<=L/2;r++) Cs[r]+=C[r]; nc++; } } }
  m1/=n; m2/=n; double be=0; for(int i=0;i<nb_;i++){ double d=blk[i]/(bn[i]?bn[i]:1)-m1; be+=d*d; } be=sqrt(be/(nb_*(nb_-1.0)));
  double sec=(double)(clock()-t0)/CLOCKS_PER_SEC;
  printf("L %d b %.5f %s nt %ld nm %ld nor %d seed %llu  e %.6f +- %.6f  sd(e) %.6f  C=4L^4var %.4f  sec %.1f",L,b,st,nt,nm,nor,(unsigned long long)sd0,m1,be,sqrt(fmax(0,m2-m1*m1)),4.0*N2*N2*(m2-m1*m1),sec);
  if(dosd) printf("  b_conf %.6f",3*sga/sden);
  printf("\n");
  if(nc){ printf("   loops r x 1:"); for(int r=1;r<=L/2;r++) printf(" %.6f",Cs[r]/nc); printf("\n"); }
  if(f) fclose(f);
  return 0; }
