// Test T1a. GUIDE only (Monte Carlo). Free-energy price per site f0 - fW used in row 2145 (4).
// Wilson SU(2) heat bath on L^4, weight exp(beta sum_p Re tr U_p/2).
// mode 0: all links; mode 1: complementary links frozen at 1 (flat exterior), only selected links updated.
// d f/d beta = 6 <plaquette>.  f0 - fW = 6 int_0^beta (P_frozen - P_full).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double U01(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static void sph(double*v){for(;;){double x=2*U01()-1,y=2*U01()-1,z=2*U01()-1,n=x*x+y*y+z*z;if(n<1&&n>1e-12){n=sqrt(n);v[0]=x/n;v[1]=y/n;v[2]=z/n;return;}}}
static Q hb(Q S,double beta){ // S staple sum so weight exp(beta Re(U S))
  double k=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d),a=beta*k,x;Q V={1,0,0,0};
  if(k>1e-12){V.a=S.a/k;V.b=S.b/k;V.c=S.c/k;V.d=S.d/k;}
  for(;;){double u=U01();x=a>1e-9?1+log(u+(1-u)*exp(-2*a))/a:2*u-1;if(U01()<sqrt(fmax(0,1-x*x)))break;}
  double v[3];sph(v);double t=sqrt(fmax(0,1-x*x));Q w={x,v[0]*t,v[1]*t,v[2]*t};return mul(w,cj(V));}
static int L,V;static Q*U;static int*up,*dn;static int ROT[4]={0,2,3,1};
static int colour(int*c,int ax){int v=ax;for(int o=0;o<4;o++)if(c[o]&1)v^=ROT[ax^o];return v;}
static Q staple(int z,int i){Q S={0,0,0,0};for(int j=0;j<4;j++)if(j!=i){
  Q p=mul(mul(U[4*up[4*z+i]+j],cj(U[4*up[4*z+j]+i])),cj(U[4*z+j]));int m=dn[4*z+j];
  Q q=mul(mul(cj(U[4*up[4*m+i]+j]),cj(U[4*m+i])),U[4*m+j]);
  S.a+=p.a+q.a;S.b+=p.b+q.b;S.c+=p.c+q.c;S.d+=p.d+q.d;}return S;}
int main(int c,char**v){L=atoi(v[1]);int mode=atoi(v[2]);int nth=atoi(v[3]),nms=atoi(v[4]);double bmax=atof(v[5]);int nb=atoi(v[6]);seed(20261223+mode);
  V=L*L*L*L;U=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);char*sel=malloc(4*V);
  int st[4]={1,L,L*L,L*L*L};
  for(int z=0;z<V;z++){int x[4],t=z;for(int i=0;i<4;i++){x[i]=t%L;t/=L;}for(int i=0;i<4;i++){up[4*z+i]=z+((x[i]==L-1)?-(L-1)*st[i]:st[i]);dn[4*z+i]=z+((x[i]==0)?(L-1)*st[i]:-st[i]);sel[4*z+i]=colour(x,i)<2;Q one={1,0,0,0};U[4*z+i]=one;}}
  double prev=0,I=0,bp=0;
  for(int b=1;b<=nb;b++){double beta=bmax*b/nb;double sum=0,sq=0;
    for(int it=0;it<nth+nms;it++){for(int z=0;z<V;z++)for(int i=0;i<4;i++){if(mode&&!sel[4*z+i])continue;U[4*z+i]=hb(staple(z,i),beta);}
      if(it>=nth){double P=0;for(int z=0;z<V;z++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){Q p=mul(mul(U[4*z+i],U[4*up[4*z+i]+j]),mul(cj(U[4*up[4*z+j]+i]),cj(U[4*z+j])));P+=p.a;}
        P/=6.0*V;sum+=P;sq+=P*P;}}
    double m=sum/nms,e=sqrt(fmax(0,sq/nms-m*m)/nms);I+=6*(m+prev)/2*(beta-bp);prev=m;bp=beta;
    printf("mode %d L %d beta %.3f plaq %.6f err %.6f  f %.6f\n",mode,L,beta,m,e,I);fflush(stdout);}
  return 0;}
