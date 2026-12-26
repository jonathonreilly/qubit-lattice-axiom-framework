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

static int Lx,Ly,NX,NY; static Q*g;
static int (*nbx)[4],(*nby)[4]; static int *lx[2],*ly[2]; static int nlx,nly;

static inline Q staple(int ix,int iy){
  const int*nx=nbx[ix],*ny=nby[iy];
  Q M[4]={vdupq_n_f32(0),vdupq_n_f32(0),vdupq_n_f32(0),vdupq_n_f32(0)};
  for(int c=0;c<4;c++){
    const Q*row=g+(size_t)nx[c]*NY; Q q=row[iy],a=iq(q),bb=jq(q),cc=kq(q);
    for(int d=0;d<4;d++){ Q p=row[ny[d]]; Q m=M[d];
      m=vfmaq_laneq_f32(m,q,p,0); m=vfmsq_laneq_f32(m,a,p,1); m=vfmsq_laneq_f32(m,bb,p,2); m=vfmsq_laneq_f32(m,cc,p,3);
      M[d]=m; } }                                                   /* M[d]=sum_c g(x',y')^-1 g(x',y) */
  const Q*row=g+(size_t)ix*NY; Q A=vdupq_n_f32(0);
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
    for(int i=0;i<nlx;i++){ int ix=lx[px][i]; Q*row=g+(size_t)ix*NY;
      for(int j=0;j<nly;j++){ int iy=ly[py][j]; Q A=staple(ix,iy); float n=sqrtf(dotq(A,A));
        double x0=hbx0(b*n); Q X=su2rand_x0(x0); Q h=n>1e-12f?vmulq_n_f32(A,1.0f/n):vsetq_lane_f32(1.0f,vdupq_n_f32(0),0);
        row[iy]=renorm(mul(X,h)); } } }
static void sweep_or(void){
  for(int px=0;px<2;px++)for(int py=0;py<2;py++)
    for(int i=0;i<nlx;i++){ int ix=lx[px][i]; Q*row=g+(size_t)ix*NY;
      for(int j=0;j<nly;j++){ int iy=ly[py][j]; Q A=staple(ix,iy); float n2=dotq(A,A); if(n2<1e-20f)continue;
        Q q=row[iy]; float t=2*dotq(q,A)/n2; q=vsubq_f32(vmulq_n_f32(A,t),q); float m=dotq(q,q); row[iy]=vmulq_n_f32(q,0.5f*(3.0f-m)); } } }
/* mean over sites and directions of (1/2)tr of the r x 1 loop: long side r in the x-torus */
static double loopx(int r,int step){ double S=0; long n=0;
  for(int a=0;a<Lx;a++)for(int c=0;c<Lx;c+=step){ int ix=a*Lx+c; const Q*r0=g+(size_t)ix*NY;
    for(int d=0;d<2;d++){ int jx=d?a*Lx+(c+r)%Lx:((a+r)%Lx)*Lx+c; const Q*r1=g+(size_t)jx*NY;
      for(int iy=0;iy<NY;iy++){ Q u=mul(r0[iy],conjq(r1[iy]));
        for(int k=0;k<2;k++){ int jy=nby[iy][k]; Q w=mul(r1[jy],conjq(r0[jy])); S+=dotq(u,conjq(w)); n++; } } } }
  return S/n; }
/* second moment correlation length of the transverse link W(x)=g(x,y')^-1 g(x,y) (a 4-vector field on the x-torus) */
static void chiF(double*chi,double*F){ double c=0,f=0; long n=0; static float*cs=NULL,*sn=NULL; if(!cs){cs=malloc(4*Lx);sn=malloc(4*Lx);for(int a=0;a<Lx;a++){cs[a]=cos(2*M_PI*a/Lx);sn[a]=sin(2*M_PI*a/Lx);}}
  for(int iy=0;iy<NY;iy++)for(int k=0;k<2;k++){ int jy=nby[iy][k]; double M[4]={0},A[4][4]={{0}};
    for(int a=0;a<Lx;a++){ Q R=vdupq_n_f32(0),C=R,S=R; for(int d=0;d<Lx;d++){ const Q*r=g+(size_t)(a*Lx+d)*NY; Q w=mul(conjq(r[jy]),r[iy]); R=vaddq_f32(R,w); C=vmlaq_n_f32(C,w,cs[d]); S=vmlaq_n_f32(S,w,sn[d]); }
      float rr[4],cc[4],ss[4]; vst1q_f32(rr,R);vst1q_f32(cc,C);vst1q_f32(ss,S); for(int m=0;m<4;m++){M[m]+=rr[m];A[0][m]+=rr[m]*cs[a];A[1][m]+=rr[m]*sn[a];A[2][m]+=cc[m];A[3][m]+=ss[m];} }
    for(int m=0;m<4;m++){c+=M[m]*M[m]; for(int q=0;q<4;q++)f+=0.5*A[q][m]*A[q][m];} n++; }
  *chi=c/n/NX; *F=f/n/NX; }
int main(int argc,char**argv){
  if(argc<10){fprintf(stderr,"dfrect Lx Ly b start ntherm nmeas nor seed outfile|- [corr every]\n");return 1;}
  Lx=atoi(argv[1]);Ly=atoi(argv[2]);b=atof(argv[3]);const char*st=argv[4];long nt=atol(argv[5]),nm=atol(argv[6]);int nor=atoi(argv[7]);
  uint64_t sd0=strtoull(argv[8],0,10);const char*of=argv[9];int ce=argc>10?atoi(argv[10]):0;
  NX=Lx*Lx;NY=Ly*Ly;g=aligned_alloc(64,((size_t)NX*NY*sizeof(Q)+63)/64*64);
  for(int w=0;w<2;w++){int L=w?Ly:Lx,N=L*L;int(*nb)[4]=malloc(sizeof(int[4])*N);
    for(int a=0;a<L;a++)for(int c=0;c<L;c++){int i=a*L+c;nb[i][0]=((a+1)%L)*L+c;nb[i][1]=a*L+(c+1)%L;nb[i][2]=((a+L-1)%L)*L+c;nb[i][3]=a*L+(c+L-1)%L;}
    for(int p=0;p<2;p++){int*l=malloc(sizeof(int)*(N/2));int k=0;for(int a=0;a<L;a++)for(int c=0;c<L;c++)if(((a+c)&1)==p)l[k++]=a*L+c;if(w)ly[p]=l;else lx[p]=l;}
    if(w){nby=nb;nly=N/2;}else{nbx=nb;nlx=N/2;}}
  seedrng(sd0);
  for(int ix=0;ix<NX;ix++)for(int iy=0;iy<NY;iy++){Q q=vsetq_lane_f32(1.0f,vdupq_n_f32(0),0);
    if(strcmp(st,"cold")){double x;for(;;){x=2*U01()-1;double t=U01();if(t*t<=1-x*x)break;}q=su2rand_x0(x);}g[(size_t)ix*NY+iy]=q;}
  FILE*f=strcmp(of,"-")?fopen(of,"w"):NULL;clock_t t0=clock();
  for(long t=0;t<nt;t++){sweep_hb();for(int k=0;k<nor;k++)sweep_or();if(f){fprintf(f,"T %ld %.6f\n",t,loopx(1,1));fflush(f);}}
  double X[20]={0},Y[20]={0};long xn=0;double m1=0,m2=0;long n=0;double blk[20]={0};long bn[20]={0};int R=Lx/2;double*G=calloc(R+1,sizeof(double)),*G2=calloc(R+1,sizeof(double));long nc=0;
  for(long t=0;t<nm;t++){sweep_hb();for(int k=0;k<nor;k++)sweep_or();double e=loopx(1,1);if(f){fprintf(f,"%.6f\n",e);fflush(f);}m1+=e;m2+=e*e;n++;int bi=(int)(t*20/nm);blk[bi]+=e;bn[bi]++; if(argc>11&&t%atoi(argv[11])==0){double x,y;chiF(&x,&y);X[bi]+=x;Y[bi]+=y;xn++;}
    if(ce&&t%ce==0){for(int r=1;r<=R;r++){double x=loopx(r,1);G[r]+=x;G2[r]+=x*x;}nc++;}}
  m1/=n;m2/=n;double be=0;for(int i=0;i<20;i++){double d=blk[i]/(bn[i]?bn[i]:1)-m1;be+=d*d;}be=sqrt(be/380.0);
  printf("Lx %d Ly %d b %.5f %s nt %ld nm %ld nor %d seed %llu  e %.6f +- %.6f  sd(e) %.6f  C %.4f sec %.1f\n",Lx,Ly,b,st,nt,nm,nor,(unsigned long long)sd0,m1,be,sqrt(fmax(0,m2-m1*m1)),4.0*NX*NY*(m2-m1*m1),(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(xn){double sx=0,sy=0;for(int i=0;i<20;i++){sx+=X[i];sy+=Y[i];}double xi=sqrt(sx/sy-1)/(2*sin(M_PI/Lx)),er=0;for(int i=0;i<20;i++){double q=sqrt((sx-X[i])/(sy-Y[i])-1)/(2*sin(M_PI/Lx));er+=(q-xi)*(q-xi);}
    printf("  chi %.4f (chi/Lx^2 %.5f)  xi_2nd(L) = %.3f +- %.3f   xi/L = %.4f\n",sx/xn,sx/xn/NX,xi,sqrt(er*0.95),xi/Lx);}
  if(nc){printf("  G(r), r=1..%d:",R);for(int r=1;r<=R;r++)printf(" %.5f",G[r]/nc);printf("\n  sd/sqrt(n):");for(int r=1;r<=R;r++)printf(" %.5f",sqrt(fmax(0,G2[r]/nc-G[r]*G[r]/nc/nc)/nc));printf("\n");}
  if(f)fclose(f);return 0;}
