/* Monte Carlo of the row-2312 slab (temporal frame from the moving wall): H_b(s) = b<c> - b^2<a^2>, harmonic lift, averaged over the 3 colour axes.
   usage: mc s b sweeps seed      heat bath (Kennedy-Pendleton) on every interior link and every wall frame w_x  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;} Q;
static uint64_t st[4]; static inline uint64_t rl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline double U01(void){uint64_t r=rl(st[1]*5,7)*9,t=st[1]<<17;st[2]^=st[0];st[3]^=st[1];st[1]^=st[2];st[0]^=st[3];st[2]^=t;st[3]=rl(st[3],45);return ((r>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static inline Q add(Q p,Q q){Q r={p.a+q.a,p.b+q.b,p.c+q.c,p.d+q.d};return r;}
static inline double re(Q p,Q q){return p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d;}
static int s,n,V; static double b; static Q *L,*w; static int *up,*dn;   /* L[t][x][i], t=0..s ; t=0 and s derived */
#define LK(t,x,i) L[((t)*V+(x))*3+(i)]
static Q heat(Q A){ /* density exp(b Re(U A)) */
  double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d),al=b*k,x0; Q Ai={A.a/k,-A.b/k,-A.c/k,-A.d/k};
  if(k<1e-14) {Ai=(Q){1,0,0,0};}
  for(;;){ double r1=-log(U01())/al,r2=-log(U01())/al,cs=cos(2*M_PI*U01()),r3=U01(); double de=r2+r1*cs*cs; if(r3*r3<=1-0.5*de){x0=1-de;break;} }
  double z=2*U01()-1,ph=2*M_PI*U01(),r=sqrt(fmax(0,1-x0*x0)),q=sqrt(1-z*z); Q X={x0,r*q*cos(ph),r*q*sin(ph),r*z};
  Q R=mul(X,Ai); double nn=1/sqrt(R.a*R.a+R.b*R.b+R.c*R.c+R.d*R.d); R.a*=nn;R.b*=nn;R.c*=nn;R.d*=nn; return R; }
int main(int argc,char**argv){
  s=atoi(argv[1]);b=atof(argv[2]);long N=atol(argv[3]);uint64_t sd=strtoull(argv[4],0,10); n=s;V=n*n*n;
  for(int i=0;i<4;i++){sd+=0x9E3779B97F4A7C15ULL;uint64_t z=sd;z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;st[i]=z^(z>>31);}
  L=malloc((s+1)*V*3*sizeof(Q));w=malloc(V*sizeof(Q));up=malloc(V*3*sizeof(int));dn=malloc(V*3*sizeof(int));
  for(int x=0;x<V;x++){int c[3]={x/(n*n),(x/n)%n,x%n};for(int i=0;i<3;i++){int d[3]={c[0],c[1],c[2]};d[i]=(c[i]+1)%n;up[x*3+i]=(d[0]*n+d[1])*n+d[2];d[i]=(c[i]+n-1)%n;dn[x*3+i]=(d[0]*n+d[1])*n+d[2];}}
  Q one={1,0,0,0}; for(int i=0;i<(s+1)*V*3;i++)L[i]=one; for(int x=0;x<V;x++)w[x]=one;
  Q T[3]={{0,1,0,0},{0,0,1,0},{0,0,0,1}}; double ss=(double)s*s;
  long th=N/20+200; int nb=50; double *bs=calloc(nb,sizeof(double)); long per=N/nb; double *bc=calloc(nb,sizeof(double));
  for(long it=-th;it<per*nb;it++){
    for(int x=0;x<V;x++){ Q A={0,0,0,0}; /* Re(w_x w_{x+i}^-1 U_i(1,x)^-1), Re(w_{x-i} w_x^-1 U_i(1,x-i)^-1) = Re(w_x w_{x-i}^-1 U_i(1,x-i)) */
      for(int i=0;i<3;i++){int p=up[x*3+i],m=dn[x*3+i]; A=add(A,mul(cj(w[p]),cj(LK(1,x,i)))); A=add(A,mul(cj(w[m]),LK(1,m,i)));} w[x]=heat(A);}
    for(int x=0;x<V;x++)for(int i=0;i<3;i++)LK(0,x,i)=mul(w[x],cj(w[up[x*3+i]]));
    for(int t=1;t<s;t++)for(int x=0;x<V;x++)for(int i=0;i<3;i++){
      Q A=add(cj(LK(t-1,x,i)),cj(LK(t+1,x,i)));
      for(int j=0;j<3;j++)if(j!=i){int xi=up[x*3+i],xj=up[x*3+j],m=dn[x*3+j],mi=up[m*3+i];
        A=add(A,mul(mul(LK(t,xi,j),cj(LK(t,xj,i))),cj(LK(t,x,j))));
        A=add(A,mul(mul(cj(LK(t,mi,j)),cj(LK(t,m,i))),LK(t,m,j)));}
      LK(t,x,i)=heat(A);}
    if(it<0) continue;
    double X=0,C=0;
    for(int ax=0;ax<3;ax++){ Q tt=T[ax]; double a=0,c=0;
      for(int t=0;t<s;t++)for(int x=0;x<V;x++){ /* Re( U(t) e^{-al T/s^2} U(t+1)^-1 ) */
        Q u=LK(t,x,0),v=cj(LK(t+1,x,0)); a+=re(mul(u,tt),v)/ss; c+=re(u,v)/(ss*ss); }
      for(int t=1;t<s;t++)for(int x=0;x<V;x++)for(int j=1;j<3;j++){ int xi=up[x*3],xj=up[x*3+j]; double k=t/ss;
        Q uj=LK(t,xi,j),R=mul(cj(LK(t,xj,0)),cj(LK(t,x,j))),l=LK(t,x,0); Q K1=mul(tt,uj),K2=mul(uj,tt); Q D={K1.a-K2.a,K1.b-K2.b,K1.c-K2.c,K1.d-K2.d};
        Q E1=mul(tt,D),E2=mul(D,tt); Q DD={E1.a-E2.a,E1.b-E2.b,E1.c-E2.c,E1.d-E2.d};
        a-=k*re(mul(l,D),R); c-=k*k*re(mul(l,DD),R); }
      X+=(b*c-b*b*a*a)/3; C+=b*c/3; }
    bs[it/per]+=X/per; bc[it/per]+=C/per; }
  double m=0,v=0,mc=0; for(int i=0;i<nb;i++){m+=bs[i]/nb;mc+=bc[i]/nb;} for(int i=0;i<nb;i++)v+=(bs[i]-m)*(bs[i]-m); v=sqrt(v/nb/(nb-1));
  printf("s=%d b=%g sweeps=%ld  H=%.5f +- %.5f  b<c>=%.5f\n",s,b,per*nb,m,v,mc); return 0; }
