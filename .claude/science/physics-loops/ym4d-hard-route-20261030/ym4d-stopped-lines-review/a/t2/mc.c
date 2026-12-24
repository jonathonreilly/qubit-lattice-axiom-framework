/* SU(2) lattice gauge theory on N^4 with a class-function plaquette weight exp(s*l(x)), x = tr U/2.
   Own code for this review. Heat bath proposal for Wilson beta_eff with accept step, plus overrelaxation with accept step. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t S[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline double U(void){uint64_t r=rl(S[0]+S[3],23)+S[0],t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rl(S[3],45);return((r>>11)+0.5)*0x1p-53;}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9E3779B97F4A7C15ull;uint64_t x=z;x=(x^(x>>30))*0xBF58476D1CE4E5B9ull;x=(x^(x>>27))*0x94D049BB133111EBull;S[i]=x^(x>>31);}}
static inline Q mul(Q x,Q y){return(Q){x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q cj(Q x){return(Q){x.a,-x.b,-x.c,-x.d};}
static inline Q add(Q x,Q y){return(Q){x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};}
static int N,V;static Q*u;static int*up,*dn;
#define M 20000
static double tab[M+2];static int wilson=1;static double beff,sc; /* log weight = sc*l; wilson: l = beta x */
static double bet;
static inline double ell(double x){if(wilson)return bet*x;double y=(1-x)*.5;if(y<0)y=0;if(y>1)y=1;y=sqrt(y)*M;int i=(int)y;if(i>=M)i=M-1;double e=y-i;return tab[i]*(1-e)+tab[i+1]*e;}
static void lat(int n){N=n;V=n*n*n*n;u=malloc(sizeof(Q)*4*V);up=malloc(16*V);dn=malloc(16*V);int p[4]={1,n,n*n,n*n*n};
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){int c=x/p[m]%n;up[4*x+m]=x+((c+1)%n-c)*p[m];dn[4*x+m]=x+((c+n-1)%n-c)*p[m];u[4*x+m]=(Q){1,0,0,0};}}
static inline Q plq(int x,int m,int n){return mul(mul(u[4*x+m],u[4*up[4*x+m]+n]),cj(mul(u[4*x+n],u[4*up[4*x+n]+m])));}
static inline int staples(int x,int m,Q*st){int k=0;for(int n=0;n<4;n++)if(n!=m){int xm=up[4*x+m],xn=up[4*x+n],y=dn[4*x+n],ym=up[4*y+m];
  st[k++]=mul(mul(u[4*xm+n],cj(u[4*xn+m])),cj(u[4*x+n]));st[k++]=mul(mul(cj(u[4*ym+n]),cj(u[4*y+m])),u[4*y+n]);}return k;}
static inline double loc(Q v,const Q*st){double e=0;for(int k=0;k<6;k++){Q s=st[k];e+=ell(v.a*s.a-v.b*s.b-v.c*s.c-v.d*s.d);}return e*sc;}
/* sample x0 with density sqrt(1-x^2) exp(k x) (Creutz for small k, Kennedy-Pendleton for large) */
static inline double sx(double k){if(k<1.5){double e=exp(-2*k);for(;;){double z=1+log(e+(1-e)*U())/k;if(U()<sqrt(1-z*z))return z;}}
  for(;;){double r1=-log(U())/k,r2=-log(U())/k,c=cos(2*M_PI*U());double d=r1*c*c+r2;double r=U();if(r*r<=1-d*.5)return 1-d;}}
static long acc,tot;
static void sweep(int or){for(int x=0;x<V;x++)for(int m=0;m<4;m++){Q st[6];staples(x,m,st);Q A={0,0,0,0};for(int k=0;k<6;k++)A=add(A,st[k]);
    double n=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);Q*w=&u[4*x+m],o=*w,v;if(n<1e-12)continue;Q Ai={A.a/n,-A.b/n,-A.c/n,-A.d/n}; /* inverse of A/|A| */
    double b=wilson?bet*sc:beff*sc;
    if(or){v=mul(mul(Ai,cj(o)),Ai);}
    else{double k=b*n;double z;if(k<1e-9){do{z=2*U()-1;}while(U()>sqrt(1-z*z));}else z=sx(k);double r=sqrt(fabs(1-z*z)),ct=2*U()-1,f=2*M_PI*U(),q=sqrt(1-ct*ct);v=mul((Q){z,r*q*cos(f),r*q*sin(f),r*ct},Ai);}
    if(!wilson){double e0=loc(o,st),e1=loc(v,st);double x0=(o.a*A.a-o.b*A.b-o.c*A.c-o.d*A.d),x1=(v.a*A.a-v.b*A.b-v.c*A.c-v.d*A.d);double L=e1-e0-b*(x1-x0);tot++;if(L<0&&U()>exp(L))continue;acc++;}
    double z=1/sqrt(v.a*v.a+v.b*v.b+v.c*v.c+v.d*v.d);w->a=v.a*z;w->b=v.b*z;w->c=v.c*z;w->d=v.d*z;}}
static double meas(void){double s=0;for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){double t=plq(x,m,n).a;s+=wilson?t:ell(t);}return s/(6.*V);}
/* map: weight R_b f for f = beta x: class function sum_n n (I_n(b^2 beta)/I_1)^(b^2) chi_n, n = dimension */
static double bi(int n,double z){ /* I_n(z) e^{-z} by quadrature */int K=4000;double s=0;for(int i=0;i<K;i++){double t=M_PI*(i+.5)/K;s+=exp(z*(cos(t)-1))*cos(n*t);}return s/K;}
static void mkmap(double b,int L){double z=L*L*b,i1=bi(1,z);static double r[200];int n;for(n=1;n<200;n++){double q=bi(n,z)/i1;if(q<1e-14)q=0;r[n]=pow(q,L*L);}
  for(int j=0;j<=M;j++){double y=(double)j/M,th=2*asin(y),s=0;for(n=1;n<200;n++){double c=th<1e-9?n:(M_PI-th<1e-9?(n%2?n:-n):sin(n*th)/sin(th));s+=n*r[n]*c;}tab[j]=log(s);}
  double t0=tab[0];for(int j=0;j<=M;j++)tab[j]-=t0;}
int main(int c,char**v){ /* N mode beta s nsweep seed ; mode 0 Wilson, 2 or 3 = map with that b */
  int n=atoi(v[1]),mode=atoi(v[2]);bet=atof(v[3]);sc=atof(v[4]);long ns=atol(v[5]);seed(atol(v[6]));
  if(mode){wilson=0;mkmap(bet,mode);/* effective Wilson slope from the character ratio of w */
    double h[2]={0,0};for(int i=0;i<20000;i++){double t=M_PI*(i+.5)/20000,g=sin(t)*sin(t)*exp(ell(cos(t)));h[0]+=g;h[1]+=g*cos(t);}double x=h[1]/h[0],lo=1e-6,hi=60;for(int k=0;k<80;k++){double m=(lo+hi)/2;if(bi(2,m)/bi(1,m)<x)lo=m;else hi=m;}beff=lo;}
  lat(n);long th=200+ns/20;for(long i=0;i<th;i++){sweep(0);sweep(1);}
  int B=50;double a=0,q=0;long per=ns/B;for(int b=0;b<B;b++){double z=0;for(long i=0;i<per;i++){sweep(0);sweep(1);sweep(1);z+=meas();}z/=per;a+=z;q+=z*z;}a/=B;double er=sqrt((q/B-a*a)/(B-1));
  printf("N=%d mode=%d beta=%.4f s=%.4f beff=%.5f mean=%.8f err=%.8f acc=%.3f\n",n,mode,bet,sc,mode?beff:bet,a,er,tot?(double)acc/tot:1.);}
