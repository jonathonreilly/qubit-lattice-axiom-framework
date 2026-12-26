/* own SU(2) lattice program, 16 independent replicas in SIMD lanes.
   box: L[0]=T, L[1..d-1]=spatial. couplings: K[mu][nu] per orientation (exp(K tr U/2)).
   update: Metropolised heat bath (exact detailed balance); estimator: one-link integral.
   usage: ym T Lx Ly Lz bt bs sweeps blocks seed [planted]
     T=0 : three-dimensional box Lx,Ly,Lz with coupling bs (and bt ignored) */
#include <simd/simd.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef simd_float16 V; typedef simd_uint16 W; typedef simd_int16 IM;
typedef struct {V a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r; r.a=p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d; r.b=p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c; r.c=p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b; r.d=p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a; return r;}
static inline Q muld(Q p,Q q){ /* p * q^dagger */ Q r; r.a=p.a*q.a+p.b*q.b+p.c*q.c+p.d*q.d; r.b=-p.a*q.b+p.b*q.a-p.c*q.d+p.d*q.c; r.c=-p.a*q.c+p.b*q.d+p.c*q.a-p.d*q.b; r.d=-p.a*q.d-p.b*q.c+p.c*q.b+p.d*q.a; return r;}
static inline Q dmul(Q p,Q q){ /* p^dagger * q */ Q r; r.a=p.a*q.a+p.b*q.b+p.c*q.c+p.d*q.d; r.b=p.a*q.b-p.b*q.a-p.c*q.d+p.d*q.c; r.c=p.a*q.c+p.b*q.d-p.c*q.a-p.d*q.b; r.d=p.a*q.d-p.b*q.c+p.c*q.b-p.d*q.a; return r;}
static inline Q dg(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static inline Q add(Q p,Q q){Q r={p.a+q.a,p.b+q.b,p.c+q.c,p.d+q.d};return r;}
static inline Q scl(Q p,float k){Q r={p.a*k,p.b*k,p.c*k,p.d*k};return r;}
/* xoshiro128+ */
static W s0,s1,s2,s3;
static inline W rotl(W x,int k){return (x<<k)|(x>>(32-k));}
static inline W rnd(void){W r=s0+s3; W t=s1<<9; s2^=s0; s3^=s1; s1^=s2; s0^=s3; s2^=t; s3=rotl(s3,11); return r;}
static inline V uni(void){ W r=rnd()>>8; return (simd_float(r)+0.5f)*(1.0f/16777216.0f);} 
static unsigned long long sm; static unsigned long long smix(void){unsigned long long z=(sm+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);} 
static int d,L[4],NV; static int up[4][4096],dn[4][4096]; static Q *U; static double KK[4][4];
/* rho(a)/a = I2(a)/(a I1(a)) as Chebyshev series in a^2 on [0,AM^2] */
#define NC 18
static double AM=7.0; static float cc[NC];
static double ratio(double a){ double t=a*a/4,n1=1,s1_=1,n2=0.5,s2_=0.5; for(int k=1;k<80;k++){n1*=t/(k*(k+1.0)); n2*=t/(k*(k+2.0)); s1_+=n1; s2_+=n2;} /* I1=(a/2)s1, I2=(a/2)^2 s2 */ return 0.5*s2_/s1_; }
static void initc(void){ int N=64; for(int j=0;j<NC;j++){double s=0; for(int k=0;k<N;k++){double th=M_PI*(k+0.5)/N; double x=0.5*AM*AM*(1+cos(th)); s+=ratio(sqrt(x))*cos(j*th);} cc[j]=2*s/N;} cc[0]*=0.5; }
static inline V rho1(V a2){ V x=a2*(float)(2/(AM*AM))-1.0f; V x2=2*x; V b1=0,b2=0; for(int j=NC-1;j>=1;j--){V t=x2*b1-b2+cc[j]; b2=b1;b1=t;} return x*b1-b2+cc[0]; }
static inline Q getu(int s,int m){return U[4*s+m];}
static inline Q newlink(Q S,Q Uo,V *acc){ /* target exp(tr(U S)/2 * 1) with S already weighted; keep detailed balance */
  V a=simd::sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d)+1e-20f; V ia=1.0f/a; Q H={simd_select(S.a*ia,(V)1.0f,a<1e-12f),S.b*ia,S.c*ia,S.d*ia}; Q X=mul(Uo,H); V x0=simd_clamp(X.a,-1.0f,1.0f);
  V as=simd_max(a,1e-3f); V e2=simd::exp(-2*as); 
  Q res=X;
  for(int hit=0;hit<2;hit++){ V r=uni(); V y=1.0f+simd::log(e2+r*(1.0f-e2))/as; y=simd_clamp(y,-1.0f,1.0f);
    V w1=simd_max(1.0f-y*y,0.0f), w0=simd_max(1.0f-x0*x0,1e-12f); V q=uni(); IM ok=(q*q*w0<w1);
    V z=2*uni()-1.0f; V ph=6.283185307179586f*uni(); V st=simd::sqrt(simd_max(1.0f-z*z,0.0f)); V rr=simd::sqrt(w1);
    Q Y={y,rr*st*simd::cos(ph),rr*st*simd::sin(ph),rr*z};
    res.a=simd_select(res.a,Y.a,ok); res.b=simd_select(res.b,Y.b,ok); res.c=simd_select(res.c,Y.c,ok); res.d=simd_select(res.d,Y.d,ok); x0=res.a; }
  Q N=muld(res,H); V n=1.0f/simd::sqrt(N.a*N.a+N.b*N.b+N.c*N.c+N.d*N.d); N.a*=n;N.b*=n;N.c*=n;N.d*=n; return N; }
int main(int c,char**v){
  if(c<10){fprintf(stderr,"args\n");return 1;}
  int T=atoi(v[1]); double bt=atof(v[5]),bs=atof(v[6]); long sw=atol(v[7]); int nb=atoi(v[8]); sm=strtoull(v[9],0,10); int planted=c>10?atoi(v[10]):0;
  if(T>0){d=4;L[0]=T;L[1]=atoi(v[2]);L[2]=atoi(v[3]);L[3]=atoi(v[4]);}else{d=3;L[0]=atoi(v[2]);L[1]=atoi(v[3]);L[2]=atoi(v[4]);L[3]=1;}
  NV=1;for(int i=0;i<d;i++)NV*=L[i];
  for(int m=0;m<4;m++)for(int n=0;n<4;n++)KK[m][n]=(d==4&&(m==0||n==0))?bt:bs;
  if(planted==2){ /* only orientation 01 on */ for(int m=0;m<4;m++)for(int n=0;n<4;n++) if(!((m==0&&n==1)||(m==1&&n==0)))KK[m][n]=0; }
  for(int s=0;s<NV;s++){int x[4],q=s;for(int i=0;i<d;i++){x[i]=q%L[i];q/=L[i];} int st=1; for(int i=0;i<d;i++){int xp=(x[i]+1)%L[i],xm=(x[i]+L[i]-1)%L[i]; up[i][s]=s+(xp-x[i])*st; dn[i][s]=s+(xm-x[i])*st; st*=L[i];}}
  if(posix_memalign((void**)&U,64,sizeof(Q)*4*NV))return 1; for(int i=0;i<4*NV;i++){U[i].a=1;U[i].b=0;U[i].c=0;U[i].d=0;}
  for(int i=0;i<16;i++){s0[i]=(unsigned)(smix()>>32);s1[i]=(unsigned)(smix()>>32);s2[i]=(unsigned)(smix()>>32);s3[i]=(unsigned)(smix()>>32);} initc();
  long per=sw/nb; double mt=0,mt2=0,ms=0,ms2=0; long therm=per/5+200; 
  int npt=(d==4)?3*NV:0, nps=(d==4)?3*NV:3*NV;
  for(int b=-1;b<nb;b++){ long n=(b<0)?therm:per; double at=0,as_=0;
    for(long k=0;k<n;k++){ V et=0,es=0;
      for(int s=0;s<NV;s++)for(int m=0;m<d;m++){ Q St={0,0,0,0},Ss={0,0,0,0}; int sm_=up[m][s];
        for(int n_=0;n_<d;n_++){ if(n_==m)continue; double K=KK[m][n_]; if(K==0)continue; int isT=(d==4&&(m==0||n_==0));
          int sn=up[n_][s], sd=dn[n_][s], smd=dn[n_][sm_];
          /* up: U_n(s+m) U_m(s+n)^d U_n(s)^d ; down: U_n(s+m-n)^d U_m(s-n)^d U_n(s-n) */
          Q u1=muld(muld(getu(sm_,n_),getu(sn,m)),getu(s,n_));
          Q u2=mul(dmul(getu(smd,n_),dg(getu(sd,m))),getu(sd,n_));
          float ku=K,kd=K; 
          if(planted==1&&isT){ /* wrong lattice: drop the temporal plaquettes based at t=1 when T=2 */ int t0=s%L[0]; int tb_up,tb_dn; if(m==0){tb_up=t0;tb_dn=t0;} else {tb_up=t0; tb_dn=(t0+L[0]-1)%L[0];} if(tb_up==1)ku=0; if(tb_dn==1)kd=0; }
          Q z=add(scl(u1,ku),scl(u2,kd)); if(isT)St=add(St,z); else Ss=add(Ss,z); }
        Q S=add(St,Ss); V a2=S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d;
        if(b>=0){ V rh=rho1(a2); if(d==4&&m==0) et+=rh*a2; else if(d==4) es+=rh*(S.a*Ss.a+S.b*Ss.b+S.c*Ss.c+S.d*Ss.d); else es+=rh*a2; }
        V dum=0; U[4*s+m]=newlink(S,getu(s,m),&dum); }
      if(b>=0){ at+=simd_reduce_add(et); as_+=simd_reduce_add(es);} }
    if(b>=0){ double x=at/(16.0*per), y=as_/(16.0*per); /* sum over links of coupling*x : temporal links count each temporal plaquette twice; spatial links count each spatial plaquette 4 times */
      x= (d==4&&bt>0)? x/(2*bt*npt):0; y= y/(bs*nps*4.0)*( 1.0); mt+=x;mt2+=x*x;ms+=y;ms2+=y*y; } }
  mt/=nb;mt2/=nb;ms/=nb;ms2/=nb; double et=sqrt((mt2-mt*mt)/(nb-1)),es=sqrt((ms2-ms*ms)/(nb-1));
  printf("T=%d L=%d%d%d bt=%.8f bs=%.8f sweeps=%ldx16 xt=%.9f %.2e xs=%.9f %.2e planted=%d\n",T,atoi(v[2]),atoi(v[3]),atoi(v[4]),bt,bs,per*nb,mt,et,ms,es,planted);
  return 0; }
