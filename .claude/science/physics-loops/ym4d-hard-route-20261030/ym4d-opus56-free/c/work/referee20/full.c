/* full.c -- referee's own program: SU(2) Wilson theory in d=4 with plane dependent couplings, heat bath + overrelaxation. */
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


static size_t V; static Q*u[4]; static int (*nb)[8]; static int*lst[2]; static size_t nl; static float B[4][4];
/* weight exp( sum_p B_p (1/2)tr U_p ), U_mn(x)=U_m(x)U_n(x+m)U_m(x+n)^-1U_n(x)^-1 ;
   A = sum_n B_mn [ U_n(x)U_m(x+n)U_n(x+m)^-1 + U_n(x-n)^-1 U_m(x-n) U_n(x-n+m) ] */
static inline Q staple(int i,int m){ const int*n=nb[i]; Q A=vdupq_n_f32(0); int im=n[m];
  for(int v=0;v<4;v++)if(v!=m){ int p=n[v],q=n[v+4],qm=nb[q][m];
    Q s1=mul(mul(u[v][i],u[m][p]),conjq(u[v][im])); Q s2=mul(mul(conjq(u[v][q]),u[m][q]),u[v][qm]);
    A=vfmaq_n_f32(A,vaddq_f32(s1,s2),B[m][v]); }
  return A; }
static void sweep(int hb){ for(int k=0;k<4;k++)for(int p=0;p<2;p++)for(size_t j=0;j<nl;j++){ int i=lst[p][j]; Q A=staple(i,k); float n2=dotq(A,A);
    if(hb){ float n=sqrtf(n2); double x=hbx0(n); Q X=su2rand_x0(x); Q h=n>1e-12f?vmulq_n_f32(A,1.0f/n):vsetq_lane_f32(1.0f,vdupq_n_f32(0),0); u[k][i]=renorm(mul(X,h)); }
    else if(n2>1e-20f){ Q q=u[k][i]; float t=2*dotq(q,A)/n2; q=vsubq_f32(vmulq_n_f32(A,t),q); float m=dotq(q,q); u[k][i]=vmulq_n_f32(q,0.5f*(3.0f-m)); } } }
static double plq(int i,int m,int n){ return dotq(mul(u[m][i],u[n][nb[i][m]]),mul(u[n][i],u[m][nb[i][n]])); }
static void en(double*L,double*M,double*T){ double a=0,b=0,c=0; for(size_t i=0;i<V;i++){a+=plq(i,0,1);c+=plq(i,2,3);b+=plq(i,0,2)+plq(i,0,3)+plq(i,1,2)+plq(i,1,3);} *L=a/V;*M=b/(4.0*V);*T=c/V; }
int main(int c,char**v){
  if(c<11){fprintf(stderr,"full L bL bM bT start ntherm nmeas nor seed outfile|-\n");return 1;}
  int S=atoi(v[1]); double bL=atof(v[2]),bM=atof(v[3]),bT=atof(v[4]); const char*st=v[5]; long nt=atol(v[6]),nm=atol(v[7]); int nor=atoi(v[8]); uint64_t sd0=strtoull(v[9],0,10); const char*of=v[10];
  for(int m=0;m<4;m++)for(int n=0;n<4;n++)B[m][n]=bM; B[0][1]=B[1][0]=bL; B[2][3]=B[3][2]=bT;
  V=(size_t)S*S*S*S; nb=malloc(sizeof(int[8])*V); for(int k=0;k<4;k++)u[k]=aligned_alloc(64,(V*sizeof(Q)+63)/64*64); nl=V/2; for(int p=0;p<2;p++)lst[p]=malloc(sizeof(int)*nl); size_t cn[2]={0,0};
  int a[4]; for(a[0]=0;a[0]<S;a[0]++)for(a[1]=0;a[1]<S;a[1]++)for(a[2]=0;a[2]<S;a[2]++)for(a[3]=0;a[3]<S;a[3]++){
    #define IDX(w) ((((w)[0]*S+(w)[1])*S+(w)[2])*S+(w)[3])
    int i=IDX(a); for(int m=0;m<4;m++){ int w[4]={a[0],a[1],a[2],a[3]}; w[m]=(a[m]+1)%S; nb[i][m]=IDX(w); w[m]=(a[m]+S-1)%S; nb[i][m+4]=IDX(w); } int p=(a[0]+a[1]+a[2]+a[3])&1; lst[p][cn[p]++]=i; }
  seedrng(sd0); for(size_t i=0;i<V;i++)for(int k=0;k<4;k++){ Q q=vsetq_lane_f32(1.0f,vdupq_n_f32(0),0); if(strcmp(st,"cold")){double x;for(;;){x=2*U01()-1;double t=U01();if(t*t<=1-x*x)break;}q=su2rand_x0(x);} u[k][i]=q; }
  /* "disordered" start for strongly coupled planes: optional ramp of bL,bT is not needed, heat bath orders them quickly */
  FILE*f=strcmp(of,"-")?fopen(of,"w"):NULL; clock_t t0=clock(); double x,y,z,m1=0,m2=0,sL=0,sT=0,blk[20]={0};long bn[20]={0};
  if(f)fprintf(f,"# full L %d bL %.3f bM %.5f bT %.3f %s nor %d seed %llu\n",S,bL,bM,bT,st,nor,(unsigned long long)sd0);
  for(long t=0;t<nt+nm;t++){ sweep(1);for(int k=0;k<nor;k++)sweep(0); en(&x,&y,&z); if(f){ if(t<nt)fprintf(f,"T %ld %.6f %.6f %.6f\n",t,y,x,z); else fprintf(f,"%.6f %.6f %.6f\n",y,x,z); if(t%20==0)fflush(f);} 
    if(t>=nt){ m1+=y;m2+=y*y;sL+=x;sT+=z;int bi=(int)((t-nt)*20/nm);blk[bi]+=y;bn[bi]++; } }
  m1/=nm;m2/=nm;double be=0;for(int i=0;i<20;i++){double d=blk[i]/(bn[i]?bn[i]:1)-m1;be+=d*d;}be=sqrt(be/380.0);
  printf("full L %d bL %.2f bM %.5f bT %.2f %s nt %ld nm %ld nor %d seed %llu  eM %.6f +- %.6f sd %.6f C %.3f eL %.6f eT %.6f sec %.1f\n",S,bL,bM,bT,st,nt,nm,nor,(unsigned long long)sd0,m1,be,sqrt(fmax(0,m2-m1*m1)),4.0*V*(m2-m1*m1),sL/nm,sT/nm,(double)(clock()-t0)/CLOCKS_PER_SEC);
  if(f)fclose(f); return 0; }
