/* face.c -- referee's own program for the face model: links U_2,U_3 at (x,y), mixed coupling bM, transverse coupling bT. Heat bath + overrelaxation. */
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


static int Lx,Ly; static size_t V; static Q*u[2]; static int (*nb)[8]; /* +0 +1 +2 +3 -0 -1 -2 -3 */
static int*lst[2]; static size_t nl; static float bM,bT;
/* U_2 = u[0], U_3 = u[1] at site i.  (1/2)tr U_23 = (1/2)tr U_2(y)U_3(y+2)U_2(y+3)^-1 U_3(y)^-1.
   For a link U in direction d (other direction o):
     A = bM sum_{4 neighbours in x} U_d(x') + bT [ U_o(y) U_d(y+o) U_o(y+d)^-1 + U_o(y-o)^-1 U_d(y-o) U_o(y-o+d) ],  weight exp( (1/2) tr U A^+ ) */
static inline Q staple(int i,int k){ const int*n=nb[i]; const Q*U=u[k],*W=u[1-k]; int d=2+k,o=3-k;
  Q A=vmulq_n_f32(vaddq_f32(vaddq_f32(U[n[0]],U[n[1]]),vaddq_f32(U[n[4]],U[n[5]])),bM);
  if(bT!=0){ int po=n[o],pd=n[d],mo=n[o+4]; int mopd=nb[mo][d];
    Q s1=mul(mul(W[i],U[po]),conjq(W[pd])); Q s2=mul(mul(conjq(W[mo]),U[mo]),W[mopd]);
    A=vaddq_f32(A,vmulq_n_f32(vaddq_f32(s1,s2),bT)); }
  return A; }
static void sweep(int hb){ for(int k=0;k<2;k++)for(int p=0;p<2;p++)for(size_t j=0;j<nl;j++){ int i=lst[p][j]; Q A=staple(i,k); float n2=dotq(A,A);
    if(hb){ float n=sqrtf(n2); double x=hbx0(n); Q X=su2rand_x0(x); Q h=n>1e-12f?vmulq_n_f32(A,1.0f/n):vsetq_lane_f32(1.0f,vdupq_n_f32(0),0); u[k][i]=renorm(mul(X,h)); }
    else if(n2>1e-20f){ Q q=u[k][i]; float t=2*dotq(q,A)/n2; q=vsubq_f32(vmulq_n_f32(A,t),q); float m=dotq(q,q); u[k][i]=vmulq_n_f32(q,0.5f*(3.0f-m)); } } }
static void en(double*eM,double*eT){ double a=0,t=0; for(size_t i=0;i<V;i++){ const int*n=nb[i]; for(int k=0;k<2;k++)for(int m=0;m<2;m++) a+=dotq(u[k][i],u[k][n[m]]);
    Q l=mul(u[0][i],u[1][n[2]]),r=mul(u[1][i],u[0][n[3]]); t+=dotq(l,r); } *eM=a/(4.0*V); *eT=t/V; }
int main(int c,char**v){
  if(c<11){fprintf(stderr,"face Lx Ly bM bT start(hot|cold|half) ntherm nmeas nor seed outfile|- [sd]\n");return 1;}
  Lx=atoi(v[1]);Ly=atoi(v[2]);bM=atof(v[3]);bT=atof(v[4]);const char*st=v[5];long nt=atol(v[6]),nm=atol(v[7]);int nor=atoi(v[8]);uint64_t sd0=strtoull(v[9],0,10);const char*of=v[10];int dosd=c>11;
  int S[4]={Lx,Lx,Ly,Ly}; V=(size_t)Lx*Lx*Ly*Ly; nb=malloc(sizeof(int[8])*V); for(int k=0;k<2;k++)u[k]=aligned_alloc(64,(V*sizeof(Q)+63)/64*64);
  nl=V/2; for(int p=0;p<2;p++)lst[p]=malloc(sizeof(int)*nl); size_t cn[2]={0,0};
  int a[4]; for(a[0]=0;a[0]<S[0];a[0]++)for(a[1]=0;a[1]<S[1];a[1]++)for(a[2]=0;a[2]<S[2];a[2]++)for(a[3]=0;a[3]<S[3];a[3]++){
    #define IDX(w) ((((w)[0]*S[1]+(w)[1])*S[2]+(w)[2])*S[3]+(w)[3])
    int i=IDX(a); for(int m=0;m<4;m++){ int w[4]={a[0],a[1],a[2],a[3]}; w[m]=(a[m]+1)%S[m]; nb[i][m]=IDX(w); w[m]=(a[m]+S[m]-1)%S[m]; nb[i][m+4]=IDX(w); }
    int p=(a[0]+a[1]+a[2]+a[3])&1; lst[p][cn[p]++]=i; }
  seedrng(sd0);
  for(size_t i=0;i<V;i++)for(int k=0;k<2;k++){ Q q=vsetq_lane_f32(1.0f,vdupq_n_f32(0),0); int ran=!strcmp(st,"hot")||(!strcmp(st,"half")&&(int)(i/(V/Lx))>=Lx/2);
    if(ran){double x;for(;;){x=2*U01()-1;double t=U01();if(t*t<=1-x*x)break;}q=su2rand_x0(x);} u[k][i]=q; }
  FILE*f=strcmp(of,"-")?fopen(of,"w"):NULL; clock_t t0=clock(); double x,y;
  if(f)fprintf(f,"# Lx %d Ly %d bM %.5f bT %.4f %s nor %d seed %llu\n",Lx,Ly,bM,bT,st,nor,(unsigned long long)sd0);
  for(long t=0;t<nt;t++){ sweep(1);for(int k=0;k<nor;k++)sweep(0); if(f){en(&x,&y);fprintf(f,"T %ld %.6f %.6f\n",t,x,y);if(t%50==0)fflush(f);} }
  double m1=0,m2=0,mt=0,blk[20]={0};long bn[20]={0}; double A1=0,A2=0;
  for(long t=0;t<nm;t++){ sweep(1);for(int k=0;k<nor;k++)sweep(0); en(&x,&y); if(f){fprintf(f,"%.6f %.6f\n",x,y);if(t%50==0)fflush(f);} m1+=x;m2+=x*x;mt+=y;int bi=(int)(t*20/nm);blk[bi]+=x;bn[bi]++;
    if(dosd){ double ga=0,de=0; for(size_t i=0;i<V;i++)for(int k=0;k<2;k++){Q A=staple(i,k);double t1=dotq(u[k][i],A),n=dotq(A,A);ga+=t1;de+=n-t1*t1;} A1+=ga;A2+=de; double chk=2*bM*x*4.0*V+4*bT*y*V; if(fabs(ga/chk-1)>1e-4)printf("MISMATCH %g %g\n",ga,chk); } }
  m1/=nm;m2/=nm;mt/=nm;double be=0;for(int i=0;i<20;i++){double d=blk[i]/(bn[i]?bn[i]:1)-m1;be+=d*d;}be=sqrt(be/380.0);
  printf("face Lx %d Ly %d bM %.5f bT %.3f %s nt %ld nm %ld nor %d seed %llu  eM %.6f +- %.6f sd %.6f C %.3f eT %.6f sec %.1f",Lx,Ly,bM,bT,st,nt,nm,nor,(unsigned long long)sd0,m1,be,sqrt(fmax(0,m2-m1*m1)),4.0*V*(m2-m1*m1),mt,(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(dosd)printf("  3<ga>/<..> %.5f (should be 1)",3*A1/A2); printf("\n"); if(f)fclose(f); return 0; }
