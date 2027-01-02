/* Refutation test of (SIGN) for SU(2) Wilson in 4D (sheet 4).  GUIDE only: it can refute, not prove.
   I_2(b,n) = 6(2n)^4 [u_{2n}(b) - u_n(b)] = <S_{2n}> - 16 <S_n>,  S = sum_p (1 - 1/2 tr U_p) = dPhi_2/db.
   Heat bath (Kennedy-Pendleton, Creutz for small argument) + 2 over-relaxation sweeps per measurement.
   args: seconds_total  n1 b1  n2 b2 ...      (time is shared equally between the pairs, 45% on n, 55% on 2n) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t S[4];
static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(S[0]+S[3],23)+S[0],t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rl(S[3],45);return r;}
static inline double U(void){return((nx()>>11)+0.5)*0x1p-53;}
static void seed(uint64_t s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;uint64_t z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;S[i]=z^(z>>31);}}
static inline Q mul(Q x,Q y){return(Q){x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q cj(Q x){return(Q){x.a,-x.b,-x.c,-x.d};}
static inline Q add(Q x,Q y){return(Q){x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};}
typedef struct{int n,V;Q*u;int*up,*dn;}Lat;
static Lat mk(int n,int hot){Lat L;L.n=n;L.V=n*n*n*n;L.u=malloc(sizeof(Q)*4*L.V);L.up=malloc(sizeof(int)*4*L.V);L.dn=malloc(sizeof(int)*4*L.V);int p[4]={1,n,n*n,n*n*n};
 for(int x=0;x<L.V;x++)for(int m=0;m<4;m++){int c=x/p[m]%n;L.up[4*x+m]=x+((c+1)%n-c)*p[m];L.dn[4*x+m]=x+((c+n-1)%n-c)*p[m];
  if(hot){Q q;double r;do{q.a=2*U()-1;q.b=2*U()-1;q.c=2*U()-1;q.d=2*U()-1;r=q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d;}while(r>1||r<1e-6);r=1/sqrt(r);L.u[4*x+m]=(Q){q.a*r,q.b*r,q.c*r,q.d*r};}else L.u[4*x+m]=(Q){1,0,0,0};}
 return L;}
static inline Q staple(const Lat*L,int x,int m){Q A={0,0,0,0};const Q*u=L->u;int xm=L->up[4*x+m];
 for(int k=0;k<4;k++)if(k!=m){int xk=L->up[4*x+k],y=L->dn[4*x+k],ym=L->up[4*y+m];
  A=add(A,mul(mul(u[4*xm+k],cj(u[4*xk+m])),cj(u[4*x+k])));
  A=add(A,mul(mul(cj(u[4*ym+k]),cj(u[4*y+m])),u[4*y+k]));}
 return A;}
/* a0 with density sqrt(1-a0^2) exp(z a0) */
static inline double draw(double z){double a;
 if(z>1.5){for(;;){double r1=-log(U())/z,r2=-log(U())/z,c=cos(2*M_PI*U());double d=r2+r1*c*c;double r4=U();if(r4*r4<=1-0.5*d){a=1-d;return a;}}}
 else{double e=exp(-2*z);for(;;){double y=e+(1-e)*U();a=z>1e-9?1+log(y)/z:2*U()-1;double w=1-a*a;double r=U();if(r*r<=w)return a;}}}
static void hb(Lat*L,double b){for(int x=0;x<L->V;x++)for(int m=0;m<4;m++){Q A=staple(L,x,m);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);double a=draw(b*k),s=sqrt(1-a*a),c=2*U()-1,f=2*M_PI*U(),t=sqrt(1-c*c);
  Q X={a,s*t*cos(f),s*t*sin(f),s*c};double r=1/k;Q Ah=(Q){A.a*r,-A.b*r,-A.c*r,-A.d*r};Q N=mul(X,Ah);double q=1/sqrt(N.a*N.a+N.b*N.b+N.c*N.c+N.d*N.d);L->u[4*x+m]=(Q){N.a*q,N.b*q,N.c*q,N.d*q};}}
static void orx(Lat*L){for(int x=0;x<L->V;x++)for(int m=0;m<4;m++){Q A=staple(L,x,m);double k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d;Q Ah=(Q){A.a,-A.b,-A.c,-A.d};Q uo=cj(L->u[4*x+m]);Q N=mul(mul(Ah,uo),Ah);double q=1/k2;N.a*=q;N.b*=q;N.c*=q;N.d*=q;q=1/sqrt(N.a*N.a+N.b*N.b+N.c*N.c+N.d*N.d);L->u[4*x+m]=(Q){N.a*q,N.b*q,N.c*q,N.d*q};}}
static double act(const Lat*L){double s=0;for(int x=0;x<L->V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){Q p=mul(mul(L->u[4*x+m],L->u[4*L->up[4*x+m]+n]),cj(mul(L->u[4*x+n],L->u[4*L->up[4*x+n]+m])));s+=1-p.a;}return s;}
static double now(void){return(double)clock()/CLOCKS_PER_SEC;}
/* run for about T cpu seconds; returns mean u and error by 40 bins (after merging) */
static void run(int n,double b,double T,double*mean,double*err,long*ns,double*tau){Lat L=mk(n,0);double t0=now();long th=0;
 while(now()-t0<0.12*T||th<100){hb(&L,b);orx(&L);orx(&L);th++;}
 long cap=1<<22,N=0;double*z=malloc(sizeof(double)*cap);
 while(now()-t0<T&&N<cap){hb(&L,b);orx(&L);orx(&L);z[N++]=act(&L)/(6.0*L.V);}
 double m=0;for(long i=0;i<N;i++)m+=z[i];m/=N;double v=0;for(long i=0;i<N;i++)v+=(z[i]-m)*(z[i]-m);v/=N;
 int B=40;long w=N/B;double q=0,mm=0;for(int j=0;j<B;j++){double s=0;for(long i=0;i<w;i++)s+=z[j*w+i];s/=w;mm+=s;q+=s*s;}mm/=B;double e=sqrt((q/B-mm*mm)/(B-1));
 *mean=m;*err=e;*ns=N;*tau=e*e*N/v;free(z);free(L.u);free(L.up);free(L.dn);}
int main(int c,char**v){double T=atof(v[1]);int np=(c-2)/2;seed(20261223ULL+(uint64_t)(1000*atof(v[3]))+7919*atoi(v[2]));
 printf("# n b  u_n(err)  u_2n(err)  I2=6(2n)^4(u_2n-u_n) +- err  sigma  sweeps_n sweeps_2n  2tau_n 2tau_2n\n");
 for(int i=0;i<np;i++){int n=atoi(v[2+2*i]);double b=atof(v[3+2*i]);double t=T/np,u1,e1,u2,e2,ta,tb;long N1,N2;
  run(n,b,0.45*t,&u1,&e1,&N1,&ta);run(2*n,b,0.55*t,&u2,&e2,&N2,&tb);
  double f=6.0*pow(2*n,4),I=f*(u2-u1),E=f*sqrt(e1*e1+e2*e2);
  printf("%d %.4f  %.6f(%.6f)  %.6f(%.6f)  %.3f +- %.3f  %.1f  %ld %ld  %.2f %.2f\n",n,b,u1,e1,u2,e2,I,E,I/E,N1,N2,ta,tb);fflush(stdout);}
 return 0;}
