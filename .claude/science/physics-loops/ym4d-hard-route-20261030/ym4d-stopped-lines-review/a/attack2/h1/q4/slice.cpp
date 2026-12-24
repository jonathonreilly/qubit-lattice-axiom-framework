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

/* slice program: 3^3 torus. mode 0: exp(b sum x_p(A)); 1: one copy A and Z2 links e: exp(b sum x_p(1+e_p)); 2: two copies and e;
   mode 3: like 0 and measure the 432 short circuit characters. usage: slice mode b sweeps blocks seed */
static int V3(int*x){return (x[0]%3)+3*(x[1]%3)+9*(x[2]%3);}
static Q *U2; static V eps[27*4];
static inline Q G(Q*F,int s,int m){return F[4*s+m];}
static inline V reb(Q p,Q q){return p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d;}
int main(int c,char**v){
  if(c<6){fprintf(stderr,"args\n");return 1;}
  int mode=atoi(v[1]); double b=atof(v[2]); long sw=atol(v[3]); int nb=atoi(v[4]); sm=strtoull(v[5],0,10); d=3;NV=27;L[0]=L[1]=L[2]=3;
  for(int s=0;s<NV;s++){int x[3]={s%3,(s/3)%3,s/9},st=1;for(int i=0;i<3;i++){up[i][s]=s+((x[i]+1)%3-x[i])*st;dn[i][s]=s+((x[i]+2)%3-x[i])*st;st*=3;}}
  Q*F[2]; for(int k=0;k<2;k++){ if(posix_memalign((void**)&F[k],64,sizeof(Q)*4*NV))return 1; for(int i=0;i<4*NV;i++){F[k][i].a=1;F[k][i].b=0;F[k][i].c=0;F[k][i].d=0;} }
  for(int i=0;i<108;i++)eps[i]=1.0f;
  for(int i=0;i<16;i++){s0[i]=(unsigned)(smix()>>32);s1[i]=(unsigned)(smix()>>32);s2[i]=(unsigned)(smix()>>32);s3[i]=(unsigned)(smix()>>32);} initc();
  int nc=(mode==2)?2:1, ze=(mode==1||mode==2); float B=b;
  /* circuits */
  static int cl[432],cs[432][5],cm[432][5],cd[432][5]; int nC=0; /* length, site, dir, sign */
  if(mode==3){ for(int i=0;i<3;i++)for(int s=0;s<27;s++){int x[3]={s%3,(s/3)%3,s/9}; if(x[i])continue; cl[nC]=3; int t=s; for(int k=0;k<3;k++){cs[nC][k]=t;cm[nC][k]=i;cd[nC][k]=1;t=up[i][t];} nC++;}
    for(int s=0;s<27;s++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){cl[nC]=4; cs[nC][0]=s;cm[nC][0]=i;cd[nC][0]=1; cs[nC][1]=up[i][s];cm[nC][1]=j;cd[nC][1]=1; cs[nC][2]=up[j][s];cm[nC][2]=i;cd[nC][2]=-1; cs[nC][3]=s;cm[nC][3]=j;cd[nC][3]=-1; nC++;}
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){if(j==i)continue; int k=3-i-j; for(int z=0;z<3;z++)for(int r=0;r<3;r++)for(int w=1;w<7;w++){ int r1=(r+1)%3; int row[3]; for(int t=0;t<3;t++)row[t]=((w>>t)&1)?r1:r; int n=0; for(int t=0;t<3;t++){ int x[3]; x[i]=t;x[j]=row[t];x[k]=z; cs[nC][n]=V3(x);cm[nC][n]=i;cd[nC][n]=1;n++; int nr=row[(t+1)%3]; if(nr!=row[t]){ x[i]=(t+1)%3; if(nr==(row[t]+1)%3){x[j]=row[t];cs[nC][n]=V3(x);cm[nC][n]=j;cd[nC][n]=1;} else {x[j]=nr;cs[nC][n]=V3(x);cm[nC][n]=j;cd[nC][n]=-1;} n++; } } cl[nC]=n; if(n!=5){printf("bad\n");return 1;} nC++; } }
    if(nC!=432){printf("count %d\n",nC);return 1;} }
  static double M2[432][432],M1[432]; static V m2[432][432]; static V ch[432]; long ns=0;
  long per=sw/nb,therm=per/5+500; double m=0,mm=0;
  for(int bl=-1;bl<nb;bl++){ long n=bl<0?therm:per; double acc=0;
    for(long k=0;k<n;k++){ V et=0;
      for(int f=0;f<nc;f++)for(int s=0;s<NV;s++)for(int mu=0;mu<3;mu++){ Q S={0,0,0,0}; int sp=up[mu][s];
        for(int nu=0;nu<3;nu++){ if(nu==mu)continue; int sn=up[nu][s],sd=dn[nu][s],spd=dn[nu][sp];
          Q u1=muld(muld(G(F[f],sp,nu),G(F[f],sn,mu)),G(F[f],s,nu)); Q u2=mul(dmul(G(F[f],spd,nu),dg(G(F[f],sd,mu))),G(F[f],sd,nu));
          if(ze){ V e1=eps[4*s+mu]*eps[4*sp+nu]*eps[4*sn+mu]*eps[4*s+nu]+1.0f, e2=eps[4*s+mu]*eps[4*spd+nu]*eps[4*sd+mu]*eps[4*sd+nu]+1.0f; u1.a*=e1;u1.b*=e1;u1.c*=e1;u1.d*=e1;u2.a*=e2;u2.b*=e2;u2.c*=e2;u2.d*=e2; }
          S=add(S,add(u1,u2)); }
        S=scl(S,B); V a2=S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d; if(bl>=0)et+=rho1(a2)*a2; V dum=0; F[f][4*s+mu]=newlink(S,G(F[f],s,mu),&dum); }
      if(ze) for(int s=0;s<NV;s++)for(int mu=0;mu<3;mu++){ V h=0; int sp=up[mu][s];
        for(int nu=0;nu<3;nu++){ if(nu==mu)continue; int sn=up[nu][s],sd=dn[nu][s],spd=dn[nu][sp]; V x1=0,x2=0;
          for(int f=0;f<nc;f++){ Q u1=muld(muld(G(F[f],sp,nu),G(F[f],sn,mu)),G(F[f],s,nu)); Q u2=mul(dmul(G(F[f],spd,nu),dg(G(F[f],sd,mu))),G(F[f],sd,nu)); Q w=G(F[f],s,mu); x1+=reb(w,u1); x2+=reb(w,u2); }
          h+=x1*eps[4*sp+nu]*eps[4*sn+mu]*eps[4*s+nu]+x2*eps[4*spd+nu]*eps[4*sd+mu]*eps[4*sd+nu]; }
        V p=1.0f/(1.0f+simd::exp(-2*B*h)); V r=uni(); eps[4*s+mu]=simd_select((V)-1.0f,(V)1.0f,r<p); }
      if(bl>=0)acc+=simd_reduce_add(et);
      if(mode==3&&bl>=0){ for(int q=0;q<432;q++){ Q w=cd[q][0]>0?G(F[0],cs[q][0],cm[q][0]):dg(G(F[0],cs[q][0],cm[q][0])); for(int t=1;t<cl[q];t++){Q z=G(F[0],cs[q][t],cm[q][t]); w=cd[q][t]>0?mul(w,z):muld(w,z);} ch[q]=2*w.a; M1[q]+=simd_reduce_add(ch[q]); }
        for(int q=0;q<432;q++){V z=ch[q]; for(int r=q;r<432;r++)m2[q][r]+=z*ch[r];} ns++; if(ns%512==0){ for(int q=0;q<432;q++)for(int r=q;r<432;r++){M2[q][r]+=simd_reduce_add(m2[q][r]);m2[q][r]=0;} } } }
    if(bl>=0){double x=acc/(16.0*per)/(4*b); m+=x;mm+=x*x;} }
  m/=nb;mm/=nb; printf("mode=%d b=%.10f sweeps=%ldx16 E=%.8f %.2e\n",mode,b,per*nb,m,sqrt((mm-m*m)/(nb-1)));
  if(mode==3){ for(int q=0;q<432;q++)for(int r=q;r<432;r++)M2[q][r]+=simd_reduce_add(m2[q][r]); double N=16.0*ns; double u=0.20637847008241; 
    double pw[6]; pw[0]=1; for(int i=1;i<6;i++)pw[i]=pw[i-1]*u; double EK=0,EK2=0,noise=0; double mp=0,mp2=0,mw=0,mw2=0,m5=0,m52=0; double mxpq=0,mxww=0,mxwp=0; double lo=9,hi=-9;
    for(int q=0;q<432;q++){ double a=M1[q]/N; EK+=pw[cl[q]]*(a*a); if(cl[q]==3){mw+=a/27;mw2+=M2[q][q]/N/27;} if(cl[q]==4){mp+=a/81;mp2+=M2[q][q]/N/81; if(a<lo)lo=a; if(a>hi)hi=a;} if(cl[q]==5){m5+=a/324;m52+=M2[q][q]/N/324;}
      for(int r=q;r<432;r++){ double g=M2[q][r]/N; EK2+=(r==q?1:2)*pw[cl[q]+cl[r]>5?5:cl[q]+cl[r]]*(cl[q]+cl[r]>5?pow(u,cl[q]+cl[r]-5):1)*g*g; if(r!=q){ if(cl[q]==4&&cl[r]==4&&fabs(g)>mxpq)mxpq=fabs(g); if(cl[q]==3&&cl[r]==3&&cm[q][0]==cm[r][0]&&fabs(g)>mxww)mxww=fabs(g); if(cl[q]==3&&cl[r]==5&&fabs(g)>mxwp)mxwp=fabs(g);} } }
    printf("N=%.0f <chi_p>=%.5f (single: %.5f..%.5f) <chi_p^2>=%.5f <chi_W>=%.5f <chi_W^2>=%.5f <chi_5>=%.5f <chi_5^2>=%.5f\n",N,mp,lo,hi,mp2,mw,mw2,m5,m52);
    printf("max|<chi_p chi_q>|=%.5f max|<chi_W chi_W'>| parallel=%.5f max|<chi_W chi_5>|=%.5f (noise of one entry about %.5f)\n",mxpq,mxww,mxwp,1.1/sqrt(N));
    printf("E K_L=%.6f E K_L^2=%.7f Var(K_L)=%.7f\n",EK,EK2,EK2-EK*EK); }
  return 0; }
