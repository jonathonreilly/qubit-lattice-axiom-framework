/* Guide only (floating point, no proof weight). SU(2) Wilson action on the periodic n^4 torus,
   weight exp(beta * sum_p (1/2) tr U_p). Heat bath + over-relaxation, checkerboard-free sequential order.
   Prints P = <(1/2) tr U_p> with a binned error. usage: signshape n0 n1 n2 n3 beta therm sweeps seed start (all sides even) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;           /* a + i(b s1 + c s2 + d s3) */
static inline Q mul(Q x,Q y){                 /* (a+i v.s)(a'+i v'.s) = aa'-v.v' + i(a v'+a' v - v x v').s */
  Q r; r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;
  r.b=x.a*y.b+y.a*x.b-(x.c*y.d-x.d*y.c);
  r.c=x.a*y.c+y.a*x.c-(x.d*y.b-x.b*y.d);
  r.d=x.a*y.d+y.a*x.d-(x.b*y.c-x.c*y.b); return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline void addto(Q*s,Q x){s->a+=x.a;s->b+=x.b;s->c+=x.c;s->d+=x.d;}
static uint64_t S[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(S[0]+S[3],23)+S[0],t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rotl(S[3],45);return r;}
static inline double U01(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedr(uint64_t s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;uint64_t z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;S[i]=z^(z>>31);}}
static int N4[4],V; static Q *U; static int *up,*dn;
#define L(x,m) U[4*(x)+(m)]
static inline Q staple(int x,int m){Q s={0,0,0,0};
  int xm=up[4*x+m];
  for(int v=0;v<4;v++) if(v!=m){
    int xv=up[4*x+v], xd=dn[4*x+v], xmd=dn[4*xm+v];
    addto(&s,mul(mul(L(xm,v),dag(L(xv,m))),dag(L(x,v))));
    addto(&s,mul(mul(dag(L(xmd,v)),dag(L(xd,m))),L(xd,v)));
  } return s;}
static double heat(double al){                 /* x0 with density sqrt(1-x0^2) exp(al x0) */
  if(al<2.0){ double e=exp(-2*al); for(;;){double x= al>1e-12? 1+log(e+U01()*(1-e))/al : 2*U01()-1; double r=U01(); if(r*r<=1-x*x) return x;}}
  for(;;){double c=cos(6.283185307179586*U01()); double l=-(log(U01())+c*c*log(U01()))/(2*al); double r=U01(); if(r*r<=1-l) return 1-2*l;}
}
static void sweep(double beta,int hb){
  for(int m=0;m<4;m++) for(int par=0;par<2;par++) for(int x=0;x<V;x++){
    int y=x,s=0; for(int k=0;k<4;k++){s+=y%N4[k];y/=N4[k];} if((s&1)!=par) continue;
    Q w=staple(x,m); double k=sqrt(w.a*w.a+w.b*w.b+w.c*w.c+w.d*w.d); if(k<1e-14){continue;}
    double ik=1/k; w.a*=ik;w.b*=ik;w.c*=ik;w.d*=ik; Q wd=dag(w),nu;
    if(hb){ Q X; X.a=heat(beta*k); double r=sqrt(fmax(0,1-X.a*X.a)),ct=2*U01()-1,st=sqrt(fmax(0,1-ct*ct)),ph=6.283185307179586*U01();
      X.b=r*st*cos(ph);X.c=r*st*sin(ph);X.d=r*ct; nu=mul(X,wd);}
    else nu=mul(mul(wd,dag(L(x,m))),wd);
    double nn=1/sqrt(nu.a*nu.a+nu.b*nu.b+nu.c*nu.c+nu.d*nu.d); nu.a*=nn;nu.b*=nn;nu.c*=nn;nu.d*=nn; L(x,m)=nu;
  }}
static double plaq(void){double t=0; for(int x=0;x<V;x++) for(int m=0;m<4;m++) for(int v=m+1;v<4;v++){
    Q p=mul(mul(L(x,m),L(up[4*x+m],v)),dag(mul(L(x,v),L(up[4*x+v],m)))); t+=p.a;} return t/(6.0*V);}
int main(int c,char**a){ for(int k=0;k<4;k++)N4[k]=atoi(a[1+k]); double beta=atof(a[5]); int th=atoi(a[6]),sw=atoi(a[7]); seedr(strtoull(a[8],0,10)); int hot=atoi(a[9]);
  V=N4[0]*N4[1]*N4[2]*N4[3]; U=malloc(sizeof(Q)*4*V); up=malloc(sizeof(int)*4*V); dn=malloc(sizeof(int)*4*V);
  int st[4]={1,N4[0],N4[0]*N4[1],N4[0]*N4[1]*N4[2]}; for(int x=0;x<V;x++){int y=x;for(int k=0;k<4;k++){int n=N4[k];int q=y%n;y/=n;up[4*x+k]=x+((q==n-1)?(1-n):1)*st[k];dn[4*x+k]=x+((q==0)?(n-1):-1)*st[k];}}
  for(int i=0;i<4*V;i++){ Q q={1,0,0,0}; if(hot){double r; do{q.a=2*U01()-1;q.b=2*U01()-1;q.c=2*U01()-1;q.d=2*U01()-1;r=q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d;}while(r>1||r<1e-6); r=1/sqrt(r);q.a*=r;q.b*=r;q.c*=r;q.d*=r;} U[i]=q;}
  for(int i=0;i<th;i++){sweep(beta,1);sweep(beta,0);}
  enum{NB=64}; double b[NB]={0}; int per=sw/NB; if(per<1)per=1;
  for(int j=0;j<NB;j++){for(int i=0;i<per;i++){sweep(beta,1);sweep(beta,0);b[j]+=plaq();} b[j]/=per;}
  double m=0,e=0; for(int j=0;j<NB;j++)m+=b[j]; m/=NB; for(int j=0;j<NB;j++)e+=(b[j]-m)*(b[j]-m); e=sqrt(e/(NB*(NB-1.0)));
  /* error again from 16 coarser bins, to expose autocorrelation */
  double e2=0; for(int j=0;j<16;j++){double z=(b[4*j]+b[4*j+1]+b[4*j+2]+b[4*j+3])/4; e2+=(z-m)*(z-m);} e2=sqrt(e2/(16*15.0));
  printf("shape=%dx%dx%dx%d beta=%.4f P=%.7f err64=%.7f err16=%.7f sweeps=%d hot=%d\n",N4[0],N4[1],N4[2],N4[3],beta,m,e,e2,per*NB,hot); return 0;}
