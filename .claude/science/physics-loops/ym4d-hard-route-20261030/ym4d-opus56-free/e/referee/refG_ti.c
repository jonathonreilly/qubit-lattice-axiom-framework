/* refG: thermodynamic integration on the 3^3 spatial torus, 81 links, 81 plaquettes.
   Tests of the auxiliary bounds of transfer.md:
     Y_3  = int prod_p k_{2b}(A_p) dA            claimed < 5.2 (1974), < 2.9 (1989)
     H_0  = E_eps R, R=int f(A) f(eps A) dA      claimed < 2.62, < 2.31
     sum_c H_c^2 = E_eps R^2                     claimed <= 110 (1972), used <= 71.7 for U_1
     H_{dp} = E_eps[ R s_p ]                     claimed < 0.45
   weight per plaquette k_b(x)=exp(b x)/Phi(b), x = Re tr/2.
   modes: 0: prod k_b(x_p) ;  1: prod k_b(x_p)k_b(s_p x_p), eps summed ; 2: the same with two SU(2) copies on one eps.
   d/db log G = E[ sum of coefficients of b ] - (#k) r_1(b).                                              */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s0,s1;
static inline uint64_t nx(void){uint64_t x=s0,y=s1;s0=y;x^=x<<23;s1=x^y^(x>>17)^(y>>26);return s1+y;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static int nb[27][3],pb[27][3];
static int pl[81][4]; /* links of plaquette: x,i ; x+i,j ; x+j,i ; x,j */
static int lp[81][4]; /* plaquettes at a link */
static void geom(void){
  for(int x=0;x<27;x++){int c[3]={x%3,(x/3)%3,x/9};
    for(int i=0;i<3;i++){int d[3]={c[0],c[1],c[2]};d[i]=(c[i]+1)%3;nb[x][i]=d[0]+3*d[1]+9*d[2];d[i]=(c[i]+2)%3;pb[x][i]=d[0]+3*d[1]+9*d[2];}}
  int n=0;int cnt[81];memset(cnt,0,sizeof cnt);
  for(int x=0;x<27;x++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
    pl[n][0]=3*x+i;pl[n][1]=3*nb[x][i]+j;pl[n][2]=3*nb[x][j]+i;pl[n][3]=3*x+j;
    for(int k=0;k<4;k++)lp[pl[n][k]][cnt[pl[n][k]]++]=n;n++;}
  for(int l=0;l<81;l++)if(cnt[l]!=4){printf("bad\n");exit(1);} }
static Q A[2][81];static int ep[81];static int cop;
static inline double xp(int c,int p){Q w=mul(mul(A[c][pl[p][0]],A[c][pl[p][1]]),mul(cj(A[c][pl[p][2]]),cj(A[c][pl[p][3]])));return w.a;}
static inline int sp(int p){return ep[pl[p][0]]*ep[pl[p][1]]*ep[pl[p][2]]*ep[pl[p][3]];}
/* staple: x_p = Re( A_l * S_p ) */
static inline Q staple(int c,int p,int l){
  Q a=A[c][pl[p][0]],b=A[c][pl[p][1]],d=A[c][pl[p][2]],e=A[c][pl[p][3]];
  if(l==pl[p][0])return mul(b,mul(cj(d),cj(e)));
  if(l==pl[p][1])return mul(mul(cj(d),cj(e)),a);
  if(l==pl[p][2])/* Re(a b d* e*) = Re( (a b d* e*)^* )=Re(e d b* a*) = Re(d b* a* e) */ return mul(mul(cj(b),cj(a)),e);
  return mul(mul(d,cj(b)),cj(a)); /* e: Re(e d b* a*) */ }
static inline Q heat(double k){ /* density ~ sqrt(1-t^2) exp(k t) on (-1,1), uniform direction */
  double t;
  if(k<1e-9){do{t=2*U()-1;}while(U()*U()>1-t*t);
     /* U^2<=1-t^2 gives acceptance prob sqrt(1-t^2) with one uniform: use a single uniform */ }
  else {double e=exp(-2*k);do{t=1+log(e+(1-e)*U())/k; double v=U(); if(v*v<=1-t*t)break;}while(1);}
  double z=2*U()-1,ph=6.283185307179586*U(),r=sqrt(1-t*t),s=sqrt(1-z*z);
  Q q={t,r*s*cos(ph),r*s*sin(ph),r*z};return q;}
static Q haar(void){double t;do{t=2*U()-1;double v=U();if(v*v<=1-t*t)break;}while(1);
  double z=2*U()-1,ph=6.283185307179586*U(),r=sqrt(1-t*t),s=sqrt(1-z*z);Q q={t,r*s*cos(ph),r*s*sin(ph),r*z};return q;}
static void sweep(double b,int mode){
  for(int c=0;c<cop;c++)for(int l=0;l<81;l++){
    Q S={0,0,0,0};
    for(int k=0;k<4;k++){int p=lp[l][k];double w=mode?b*(1+sp(p)):b;if(w==0)continue;Q s=staple(c,p,l);S.a+=w*s.a;S.b+=w*s.b;S.c+=w*s.c;S.d+=w*s.d;}
    double n=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);
    if(n<1e-9){A[c][l]=haar();continue;}
    Q v={S.a/n,S.b/n,S.c/n,S.d/n};
    /* Re(A S)=n Re(A v): A v = h => A = h v^* */
    A[c][l]=mul(heat(n),cj(v)); }
  if(mode)for(int l=0;l<81;l++){double f=0;for(int k=0;k<4;k++){int p=lp[l][k];double s=0;for(int c=0;c<cop;c++)s+=xp(c,p);f+=b*s*sp(p);}
    /* f is with the current sign */ double e=f*ep[l]; double pr=1/(1+exp(-2*e)); ep[l]=U()<pr?1:-1; } }
static double r1(double s){double t=1,n=0,d=0;/* I2/I1 */ t=1;for(int j=0;j<60;j++){d+=t;n+=t/(j+2);t*=(s/2)*(s/2)/((j+1.0)*(j+2.0));}
  return (s/2)*n/d;}
int main(int ac,char**av){
  int N=atoi(av[1]);int sw=atoi(av[2]);s0=0x9E3779B97F4A7C15ULL^(uint64_t)atoi(av[3]);s1=0xD1B54A32D192ED03ULL;for(int i=0;i<20;i++)nx();
  geom();
  double res[3],er[3],resY=0,erY=0;double sPl=0,sPle=0;
  for(int run=0;run<4;run++){
    int mode=run<1?0:(run==1?1:(run==2?1:0)); double bmax=0.85; int mult=1; cop=1;
    if(run==0){mode=0;bmax=.85;mult=1;cop=1;}
    if(run==1){mode=1;bmax=.85;mult=2;cop=1;}
    if(run==2){mode=1;bmax=.85;mult=4;cop=2;}
    if(run==3){mode=0;bmax=1.7;mult=1;cop=1;}
    int n=run==3?2*N:N; double h=bmax/n,I=0,E2=0;
    for(int c=0;c<2;c++)for(int l=0;l<81;l++)A[c][l]=haar();for(int l=0;l<81;l++)ep[l]=U()<.5?1:-1;
    for(int g=0;g<=n;g++){double b=g*h;double w=(g==0||g==n)?1.0/3:((g&1)?4.0/3:2.0/3);w*=h;
      double m=0,v=0;int nbk=50;double sm=0,sv=0;
      if(g>0){for(int i=0;i<200;i++)sweep(b,mode);
        for(int k=0;k<nbk;k++){double a=0,as=0;for(int i=0;i<sw/nbk;i++){sweep(b,mode);double t=0,ts=0;for(int p=0;p<81;p++){double x=0;for(int c=0;c<cop;c++)x+=xp(c,p);int s=mode?sp(p):0;t+=x*(1+s);ts+=s;}a+=t;as+=ts;}
          a/=(sw/nbk);as/=(sw/nbk);m+=a;v+=a*a;sm+=as;sv+=as*as;}
        m/=nbk;v=(v/nbk-m*m)/(nbk-1);sm/=nbk;sv=(sv/nbk-sm*sm)/(nbk-1);}
      double d=m-81.0*mult*r1(b);I+=w*d;E2+=w*w*v;
      if(run==1&&g==n){sPl=sm/81;sPle=sqrt(sv)/81;} 
      if(run==3&&(g==n/2))printf("  check at b=.85: E chi_p = %.5f +- %.5f\n",2*m/81,2*sqrt(v)/81);
    }
    if(run<3){res[run]=I;er[run]=sqrt(E2);}else{resY=I;erY=sqrt(E2);}
    printf("run %d done: log G = %.5f +- %.5f\n",run,I,sqrt(E2));fflush(stdout);
  }
  double lH0=res[1]-2*res[0],eH0=sqrt(er[1]*er[1]+4*er[0]*er[0]);
  double lS=res[2]-4*res[0],eS=sqrt(er[2]*er[2]+16*er[0]*er[0]);
  printf("Z_*       = %.5f (rel.err %.4f)\n",exp(res[0]),er[0]);
  printf("H_0       = %.5f (rel.err %.4f)   claimed < 2.31\n",exp(lH0),eH0);
  printf("E s_p in the joint law = %.5f +- %.5f ; H_dp = %.5f   claimed < 0.45\n",sPl,sPle,exp(lH0)*sPl);
  printf("sum H_c^2 = %.4f (rel.err %.4f)   claimed <= 110, majorant 71.7\n",exp(lS),eS);
  double H0=exp(lH0),Hp=H0*sPl; printf("norm of (H_c) off 0 and the squares = %.4f   claimed <= 7.9\n",sqrt(exp(lS)-H0*H0-81*Hp*Hp));
  printf("Y_3       = %.5f (rel.err %.4f)   claimed < 2.9\n",exp(resY),erY);
  return 0;}
