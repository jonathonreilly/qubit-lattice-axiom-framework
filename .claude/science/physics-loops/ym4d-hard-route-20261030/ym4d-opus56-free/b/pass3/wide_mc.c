/* GUIDE only. SU(2) Wilson heat bath on n1 x n2 x X x Y with a 't Hooft twist in the (1,2) plane, unequal thin sides.
   Q(x1,x3,x4) = half trace of the loop winding once around direction 2. It is antiperiodic in x1 because of the twist.
   A(x3) = sum_{x1,x4} exp(i pi x1'/n1) Q, x1' = 1..n1 counted from the twist. Output: effective mass of A in direction 3, and
   m2 = <|mean over x1,x3,x4 of exp(..) Q|^2> (order parameter of an interface; about (2 m/pi)^2 if Q = +-m on the two sides).
   usage: wide_mc n1 n2 X Y beta sweeps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double ru(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){Q r;
 r.a=p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d; r.b=p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c;
 r.c=p.a*q.c+p.c*q.a+p.d*q.b-p.b*q.d; r.d=p.a*q.d+p.d*q.a+p.b*q.c-p.c*q.b; return r;}
static inline Q inv(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
int N[4],V; Q *U; int *up,*dn;
static int ix(int*c){return c[0]+N[0]*(c[1]+N[1]*(c[2]+N[2]*c[3]));}
static void co(int i,int*c){c[0]=i%N[0];i/=N[0];c[1]=i%N[1];i/=N[1];c[2]=i%N[2];i/=N[2];c[3]=i;}
static double sgn(int x,int m,int r){int a=m<r?m:r,b=m<r?r:m; if(!(a==0&&b==1))return 1; int c[4];co(x,c); return (c[0]==0&&c[1]==0)?-1.:1.;}
int main(int ac,char**av){
 int n1=atoi(av[1]),n2=atoi(av[2]),X=atoi(av[3]),Y=atoi(av[4]);double beta=atof(av[5]);long sw=atol(av[6]);uint64_t sd=atol(av[7]);
 for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 N[0]=n1;N[1]=n2;N[2]=X;N[3]=Y;V=n1*n2*X*Y;U=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);
 for(int i=0;i<V;i++)for(int m=0;m<4;m++){int c[4];co(i,c);int k=c[m];c[m]=(k+1)%N[m];up[4*i+m]=ix(c);c[m]=(k+N[m]-1)%N[m];dn[4*i+m]=ix(c);}
 for(int i=0;i<4*V;i++)U[i]=(Q){1,0,0,0};
 for(int i=0;i<V;i++){int c[4];co(i,c);if(c[0]==0)U[4*i]=(Q){0,1,0,0};if(c[1]==0)U[4*i+1]=(Q){0,0,1,0};}
 int nb=25;int L=X/2+1;double *C=calloc(L*nb,sizeof(double));double *M=calloc(nb,sizeof(double));double *Q2=calloc(nb,sizeof(double));long *cnt=calloc(nb,sizeof(long));long therm=sw/5;
 double *cr=malloc(sizeof(double)*n1),*ci=malloc(sizeof(double)*n1);
 for(int x=0;x<n1;x++){int xp=x==0?n1:x;cr[x]=cos(M_PI*xp/n1);ci[x]=sin(M_PI*xp/n1);}
 double *Pr=malloc(sizeof(double)*X),*Pi=malloc(sizeof(double)*X);
 for(long t=0;t<sw+therm;t++){
  for(int i=0;i<V;i++)for(int m=0;m<4;m++){
   Q A={0,0,0,0};
   for(int r=0;r<4;r++)if(r!=m){
    int xm=up[4*i+m],xr=up[4*i+r];double g=sgn(i,m,r);
    Q q=mul(mul(U[4*xm+r],inv(U[4*xr+m])),inv(U[4*i+r])); A.a+=g*q.a;A.b+=g*q.b;A.c+=g*q.c;A.d+=g*q.d;
    int xd=dn[4*i+r],xdm=up[4*xd+m]; g=sgn(xd,m,r);
    q=mul(mul(inv(U[4*xdm+r]),inv(U[4*xd+m])),U[4*xd+r]); A.a+=g*q.a;A.b+=g*q.b;A.c+=g*q.c;A.d+=g*q.d;}
   /* with a side of length 1 a link can occur twice in a plaquette (direction r of length 1): then the plaquette in the plane (m,r) is
      U_m(x) U_r(x+m) U_m(x)^-1 U_r(x)^-1 and the heat bath below is not valid. Handled by Metropolis in that case. */
   if(n2==1&&(m!=1)){ /* links in directions 1,3,4: plaquettes with direction 2 are quadratic in the link */
     Q old=U[4*i+m];double w0,w1;
     for(int hit=0;hit<4;hit++){
      double e=1.6/sqrt(beta);Q R;double b=e*(2*ru()-1),c=e*(2*ru()-1),d=e*(2*ru()-1);double a2=1-b*b-c*c-d*d;if(a2<=0)continue;R=(Q){sqrt(a2),b,c,d};
      /* density correction for the proposal is not needed: b,c,d uniform in a cube is symmetric under inversion; the Haar density 1/a is included */
      Q nw=mul(R,U[4*i+m]);double lj=0; /* proposal measure db dc dd = a * Haar; the factor depends on R only and is the same for R^-1 */
      w0=w1=0;for(int v=0;v<2;v++){Q u=v?nw:U[4*i+m];double S=0;
       for(int r=0;r<4;r++)if(r!=m){
        if(r==1){Q p=mul(mul(u,U[4*up[4*i+m]+1]),mul(inv(u),inv(U[4*i+1])));S+=sgn(i,m,1)*p.a;}
        else{int xm=up[4*i+m],xr=up[4*i+r];Q p=mul(mul(u,U[4*xm+r]),mul(inv(U[4*xr+m]),inv(U[4*i+r])));S+=p.a;
          int xd=dn[4*i+r],xdm=up[4*xd+m];p=mul(mul(U[4*xd+m],U[4*xdm+r]),mul(inv(u),inv(U[4*xd+r])));S+=p.a;}}
       if(v)w1=S;else w0=S;}
      if(log(ru())<beta*(w1-w0)+lj)U[4*i+m]=nw;}
     (void)old;continue;}
   double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);double bk=beta*k,a0;
   if(k<1e-12){a0=2*ru()-1;k=1;A=(Q){1,0,0,0};}
   for(;;){double r1=-log(ru())/bk,r2=-log(ru())/bk,cc=cos(2*M_PI*ru());double del=r1*cc*cc+r2;double r3=ru();if(r3*r3<=1-del/2){a0=1-del;break;}}
   double rr=sqrt(fabs(1-a0*a0)),ct=2*ru()-1,ph=2*M_PI*ru(),st=sqrt(1-ct*ct);
   Q W={a0,rr*ct,rr*st*cos(ph),rr*st*sin(ph)};Q Ai={A.a/k,-A.b/k,-A.c/k,-A.d/k};U[4*i+m]=mul(W,Ai);
  }
  if(t%50==0)for(int i=0;i<4*V;i++){Q*q=&U[i];double z=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=z;q->b*=z;q->c*=z;q->d*=z;}
  if(t>=therm){int b=(int)((t-therm)*nb/sw);double tr=0,ti=0,q2=0;
   for(int x3=0;x3<X;x3++){Pr[x3]=Pi[x3]=0;for(int x4=0;x4<Y;x4++)for(int x1=0;x1<n1;x1++){int c[4]={x1,0,x3,x4};Q q={1,0,0,0};
      for(int k=0;k<n2;k++){c[1]=k;q=mul(q,U[4*ix(c)+1]);}
      Pr[x3]+=cr[x1]*q.a;Pi[x3]+=ci[x1]*q.a;q2+=q.a*q.a;}
     tr+=Pr[x3];ti+=Pi[x3];}
   for(int d=0;d<L;d++){double S=0;for(int x3=0;x3<X;x3++)S+=Pr[x3]*Pr[(x3+d)%X]+Pi[x3]*Pi[(x3+d)%X];C[b*L+d]+=S/X/((double)Y*Y*n1*n1);}
   double nn=(double)n1*X*Y;M[b]+=(tr*tr+ti*ti)/(nn*nn);Q2[b]+=q2/nn;cnt[b]++;}
 }
 double *tot=calloc(L,sizeof(double));long ct=0;double m2=0,q2=0;for(int b=0;b<nb;b++){ct+=cnt[b];m2+=M[b];q2+=Q2[b];for(int d=0;d<L;d++)tot[d]+=C[b*L+d];}
 double em=0;for(int b=0;b<nb;b++){double j=(m2-M[b])/(ct-cnt[b])-m2/ct;em+=j*j;}em=sqrt(em*(nb-1.)/nb);
 printf("n1=%d n2=%d X=%d Y=%d beta=%g sweeps=%ld tree=%.4f  <Q^2>=%.4f  m2=%.5f+-%.5f  meff:",n1,n2,X,Y,beta,sw,2*asinh(sin(M_PI/(2*n1))),q2/ct,m2/ct,em);
 for(int d=0;d<L-1&&d<8;d++){if(d!=1&&d!=3&&d!=5&&d!=7)continue;
  double me[64];double a=0;for(int b=0;b<nb;b++){double c0=(tot[d]-C[b*L+d])/(ct-cnt[b]),c1=(tot[d+1]-C[b*L+d+1])/(ct-cnt[b]);double R=c0/c1,lo=1e-6,hi=20;
   if(!(R>1)){me[b]=0;continue;}for(int it=0;it<80;it++){double m=(lo+hi)/2;double f=cosh(m*(X/2.-d))/cosh(m*(X/2.-d-1));if(f<R)lo=m;else hi=m;}me[b]=(lo+hi)/2;a+=me[b];}
  a/=nb;double e=0;for(int b=0;b<nb;b++)e+=(me[b]-a)*(me[b]-a);e=sqrt(e*(nb-1.)/nb);printf(" [%d] %.4f(%.4f)",d,a,e);}
 printf("\n");return 0;}
