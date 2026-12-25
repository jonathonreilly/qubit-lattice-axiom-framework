// Mean plaquette of SU(2) (G=2) or U(1) (G=1), Wilson action, periodic box T x L^3.
// heat bath + nor over-relaxation sweeps; estimator = exact conditional mean of each link given its staples.
// usage: mc G T L beta ntherm nmeas nor seed [start: 0 cold 1 hot]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedr(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a-x.c*y.d+x.d*y.c, x.a*y.c+x.c*y.a-x.d*y.b+x.b*y.d, x.a*y.d+x.d*y.a-x.b*y.c+x.c*y.b};return r;}
static inline Q dg(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q add(Q x,Q y){Q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return r;}
static int G,T,L,V,*up,*dn; static Q *U; static double beta;
static double *tab; static int ntab=20000; static double tmax;
static double ratio(double x){ // mean of a0 with weight sqrt(1-a0^2) e^{x a0} (SU2) or of cos (U1)
  int n=400; double z=0,m=0; for(int i=0;i<n;i++){double th=M_PI*(i+.5)/n,c=cos(th),w=exp(x*(c-1)); if(G==2)w*=sin(th)*sin(th); z+=w;m+=w*c;} return m/z;}
static inline double rat(double x){double t=x/tmax*ntab;int i=(int)t;if(i>=ntab)i=ntab-1;return tab[i]+(t-i)*(tab[i+1]-tab[i]);}
static inline Q staple(int x,int mu){Q st={0,0,0,0};int xm=up[4*x+mu];
  for(int nu=0;nu<4;nu++)if(nu!=mu){int xn=up[4*x+nu],xd=dn[4*x+nu],xmd=dn[4*xm+nu];
    st=add(st,mul(mul(U[4*xm+nu],dg(U[4*xn+mu])),dg(U[4*x+nu])));
    st=add(st,mul(mul(dg(U[4*xmd+nu]),dg(U[4*xd+mu])),U[4*xd+nu]));}
  return st;}
static double sweep(int hb){double sum=0;
  for(int x=0;x<V;x++)for(int mu=0;mu<4;mu++){Q A=staple(x,mu);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);
    if(k<1e-12)continue; Q Ah={A.a/k,A.b/k,A.c/k,A.d/k}; double al=beta*k; sum+=k*rat(al);
    if(!hb){U[4*x+mu]=mul(mul(dg(Ah),dg(U[4*x+mu])),dg(Ah));continue;}
    Q g;
    if(G==2){double a0; for(;;){double r1=rnd(),r2=rnd(),r3=rnd(),r4=rnd();double c=cos(2*M_PI*r2);double dl=-(log(r1)+c*c*log(r3))/al; if(r4*r4<=1-0.5*dl){a0=1-dl;break;}}
      double r=sqrt(fmax(0,1-a0*a0)),ct=2*rnd()-1,stt=sqrt(fmax(0,1-ct*ct)),ph=2*M_PI*rnd(); g.a=a0;g.b=r*stt*cos(ph);g.c=r*stt*sin(ph);g.d=r*ct;}
    else{ // von Mises, Best-Fisher
      double t0=1+sqrt(1+4*al*al),rh=(t0-sqrt(2*t0))/(2*al),rr=(1+rh*rh)/(2*rh),f; if(al<1e-6){double ph=2*M_PI*rnd();g.a=cos(ph);g.b=sin(ph);}
      else{for(;;){double z=cos(M_PI*rnd());f=(1+rr*z)/(rr+z);double c=al*(rr-f),u2=rnd();if(c*(2-c)-u2>0||log(c/u2)+1-c>=0)break;} double sg=rnd()<.5?-1:1; g.a=f;g.b=sg*sqrt(fmax(0,1-f*f));} g.c=g.d=0;}
    Q nu=mul(g,dg(Ah)); double n=1/sqrt(nu.a*nu.a+nu.b*nu.b+nu.c*nu.c+nu.d*nu.d); nu.a*=n;nu.b*=n;nu.c*=n;nu.d*=n; U[4*x+mu]=nu;}
  return sum/(24.0*V);}
int main(int c,char**v){G=atoi(v[1]);T=atoi(v[2]);L=atoi(v[3]);beta=atof(v[4]);int nt=atoi(v[5]),nm=atoi(v[6]),nor=atoi(v[7]);seedr(strtoull(v[8],0,10));int hot=c>9?atoi(v[9]):0;
  V=T*L*L*L;U=malloc(sizeof(Q)*4*V);up=malloc(4*4*V);dn=malloc(4*4*V);int D[4]={T,L,L,L};
  for(int x=0;x<V;x++){int y[4],z=x;for(int m=3;m>=0;m--){y[m]=z%D[m];z/=D[m];}
    for(int m=0;m<4;m++){int k=y[m];y[m]=(k+1)%D[m];up[4*x+m]=((y[0]*L+y[1])*L+y[2])*L+y[3];y[m]=(k+D[m]-1)%D[m];dn[4*x+m]=((y[0]*L+y[1])*L+y[2])*L+y[3];y[m]=k;}}
  tmax=6*beta+1e-9;tab=malloc(8*(ntab+2));for(int i=0;i<=ntab+1;i++)tab[i]=ratio(tmax*i/ntab);
  for(int i=0;i<4*V;i++){Q g={1,0,0,0};if(hot){double n;do{g.a=2*rnd()-1;g.b=2*rnd()-1;g.c=G==2?2*rnd()-1:0;g.d=G==2?2*rnd()-1:0;n=g.a*g.a+g.b*g.b+g.c*g.c+g.d*g.d;}while(n>1||n<1e-3);n=1/sqrt(n);g.a*=n;g.b*=n;g.c*=n;g.d*=n;}U[i]=g;}
  for(int i=0;i<nt;i++){sweep(1);for(int j=0;j<nor;j++)sweep(0);}
  int nb=50,per=nm/nb;double m=0,m2=0;for(int b=0;b<nb;b++){double q=0;for(int i=0;i<per;i++){q+=sweep(1);for(int j=0;j<nor;j++)q+=sweep(0);}q/=per*(1.0+nor);m+=q;m2+=q*q;}
  m/=nb;m2=m2/nb-m*m;printf("%.9f %.9f\n",m,sqrt(fmax(0,m2)/(nb-1)));return 0;}
