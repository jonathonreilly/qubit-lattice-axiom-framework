/* GUIDE only. SU(2) Wilson heat bath on n x n x X x Y with a 't Hooft twist in the (1,2) plane.
   Measures the correlator in direction 3 of the fibre-winding loops P_1 (lightest gluon, colour 1) at zero base momentum p_4,
   and of a non-winding operator is not needed for the check. usage: thin_mc n X Y beta sweeps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double ru(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){Q r; /* quaternion algebra, orientation convention irrelevant */
 r.a=p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d; r.b=p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c;
 r.c=p.a*q.c+p.c*q.a+p.d*q.b-p.b*q.d; r.d=p.a*q.d+p.d*q.a+p.b*q.c-p.c*q.b; return r;}
static inline Q inv(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
int N[4],V; Q *U; int *up,*dn;
static int ix(int*c){return c[0]+N[0]*(c[1]+N[1]*(c[2]+N[2]*c[3]));}
static void co(int i,int*c){c[0]=i%N[0];i/=N[0];c[1]=i%N[1];i/=N[1];c[2]=i%N[2];i/=N[2];c[3]=i;}
static double sgn(int x,int m,int r){ /* sign of plaquette at x in plane m,r */
 int a=m<r?m:r,b=m<r?r:m; if(!(a==0&&b==1))return 1; int c[4];co(x,c); return (c[0]==0&&c[1]==0)?-1.:1.;}
int main(int ac,char**av){
 int n=atoi(av[1]),X=atoi(av[2]),Y=atoi(av[3]);double beta=atof(av[4]);long sw=atol(av[5]);uint64_t sd=atol(av[6]);
 for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 N[0]=N[1]=n;N[2]=X;N[3]=Y;V=n*n*X*Y;U=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);
 for(int i=0;i<V;i++)for(int m=0;m<4;m++){int c[4];co(i,c);int k=c[m];c[m]=(k+1)%N[m];up[4*i+m]=ix(c);c[m]=(k+N[m]-1)%N[m];dn[4*i+m]=ix(c);}
 for(int i=0;i<4*V;i++){U[i]=(Q){1,0,0,0};}
 for(int i=0;i<V;i++){int c[4];co(i,c);if(c[0]==0)U[4*i]=(Q){0,1,0,0};if(c[1]==0)U[4*i+1]=(Q){0,0,1,0};}
 int nb=50;double *C=calloc((X/2+1)*nb,sizeof(double));long *cnt=calloc(nb,sizeof(long));double act=0;long na=0;
 long therm=sw/10;
 for(long t=0;t<sw+therm;t++){
  for(int i=0;i<V;i++)for(int m=0;m<4;m++){
   Q A={0,0,0,0};
   for(int r=0;r<4;r++)if(r!=m){
    int xm=up[4*i+m],xr=up[4*i+r];double g=sgn(i,m,r);
    Q q=mul(mul(U[4*xm+r],inv(U[4*xr+m])),inv(U[4*i+r])); A.a+=g*q.a;A.b+=g*q.b;A.c+=g*q.c;A.d+=g*q.d;
    int xd=dn[4*i+r],xdm=up[4*xd+m]; g=sgn(xd,m,r);
    q=mul(mul(inv(U[4*xdm+r]),inv(U[4*xd+m])),U[4*xd+r]); A.a+=g*q.a;A.b+=g*q.b;A.c+=g*q.c;A.d+=g*q.d;
   }
   double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d); Q W; double bk=beta*k;
   /* Kennedy-Pendleton for density sqrt(1-a^2) exp(bk*a) */
   double a0; for(;;){double r1=-log(ru())/bk,r2=-log(ru())/bk,cc=cos(2*M_PI*ru());double del=r1*cc*cc+r2;double r3=ru();if(r3*r3<=1-del/2){a0=1-del;break;}}
   double rr=sqrt(fabs(1-a0*a0)),ct=2*ru()-1,ph=2*M_PI*ru(),st=sqrt(1-ct*ct);
   W=(Q){a0,rr*ct,rr*st*cos(ph),rr*st*sin(ph)};
   Q Ai={A.a/k,-A.b/k,-A.c/k,-A.d/k}; U[4*i+m]=mul(W,Ai);
  }
  if(t%50==0)for(int i=0;i<4*V;i++){Q*q=&U[i];double z=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=z;q->b*=z;q->c*=z;q->d*=z;}
  if(t>=therm && t%2==0){
   int b=(int)((t-therm)*nb/sw);
   /* P_1(x2,x3) summed over x4, and P_2(x1,x3) likewise */
   for(int typ=0;typ<2;typ++)for(int z=0;z<n;z++){
    static double P[4096];
    for(int x3=0;x3<X;x3++){double S=0;for(int x4=0;x4<Y;x4++){int c[4]={0,0,x3,x4};c[1-typ]=z;Q q={1,0,0,0};
      for(int k=0;k<n;k++){c[typ]=k;q=mul(q,U[4*ix(c)+typ]);}
      S+=q.a;}P[x3]=S;}
    for(int d=0;d<=X/2;d++){double S=0;for(int x3=0;x3<X;x3++)S+=P[x3]*P[(x3+d)%X];C[b*(X/2+1)+d]+=S/X/Y;}
    cnt[b]++;}
  }
 }
 /* jackknife effective mass from cosh */
 int L=X/2+1;double *tot=calloc(L,sizeof(double));long ct=0;for(int b=0;b<nb;b++){ct+=cnt[b];for(int d=0;d<L;d++)tot[d]+=C[b*L+d];}
 printf("n=%d X=%d Y=%d beta=%g sweeps=%ld  tree omega_n=%.4f\n",n,X,Y,beta,sw,2*asinh(sin(M_PI/(2*n))));
 for(int d=0;d<L-1&&d<6;d++){
  double me[64];double av_=0;for(int b=0;b<nb;b++){double c0=(tot[d]-C[b*L+d])/(ct-cnt[b]),c1=(tot[d+1]-C[b*L+d+1])/(ct-cnt[b]);
   /* solve cosh(m(X/2-d))/cosh(m(X/2-d-1))=c0/c1 */
   double R=c0/c1,lo=1e-6,hi=20;if(!(R>1)){me[b]=NAN;continue;}for(int it=0;it<80;it++){double m=(lo+hi)/2;double f=cosh(m*(X/2.-d))/cosh(m*(X/2.-d-1));if(f<R)lo=m;else hi=m;}me[b]=(lo+hi)/2;av_+=me[b];}
  av_/=nb;double e=0;for(int b=0;b<nb;b++)e+=(me[b]-av_)*(me[b]-av_);e=sqrt(e*(nb-1.)/nb);
  printf("  d=%d  C=%.6e  m_eff=%.4f +- %.4f\n",d,tot[d]/ct,av_,e);}
 return 0;}
