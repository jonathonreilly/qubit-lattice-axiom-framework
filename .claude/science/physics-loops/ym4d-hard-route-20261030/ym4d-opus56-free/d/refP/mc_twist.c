/* Referee P. SU(2) Wilson theory on (Z/n)^2 x Z/M3 x Z/M4 with centre twist in the (1,2) plane (N = 0 case).
   A(y3) = sum_{y4} sum_{x2} sin(pi(x2+1/2)/n) Re Gamma_1(x2,y).  Compare <A(0)A(t)> with the free one-gluon prediction
   (n^2/2)(M4/beta) [e^{-w t}+e^{-w(M3-t)}]/((1-e^{-w M3}) 2 sinh w), w = 2 arcsinh sin(pi/(2n)).
   Also the same with the momentum-0 weight (all om_2 = 1), which is what a U(1)-like (unshifted) mode would need. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[4]={1234567ULL,891011ULL,121314ULL,151617ULL};
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U01(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q inv(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
int n,M3,M4,V; Q *U; int *up,*dn; double beta;
static inline int idx(int x1,int x2,int x3,int x4){return x1+n*(x2+n*(x3+M3*x4));}
static double eta(int x,int mu,int nu){ /* plaquette with lowest corner x */
  if(mu>nu){int t=mu;mu=nu;nu=t;}
  if(mu==0&&nu==1){int x1=x%n,x2=(x/n)%n; if(x1==n-1&&x2==n-1) return -1;}
  return 1;}
static Q staple(int x,int mu){Q A={0,0,0,0};
  for(int nu=0;nu<4;nu++){ if(nu==mu)continue;
    int xm=up[4*x+mu],xn=up[4*x+nu],xd=dn[4*x+nu],xmd=dn[4*xm+nu];
    Q t=mul(mul(U[4*xm+nu],inv(U[4*xn+mu])),inv(U[4*x+nu])); double e=eta(x,mu,nu);
    A.a+=e*t.a;A.b+=e*t.b;A.c+=e*t.c;A.d+=e*t.d;
    t=mul(mul(inv(U[4*xmd+nu]),inv(U[4*xd+mu])),U[4*xd+nu]); e=eta(xd,mu,nu);
    A.a+=e*t.a;A.b+=e*t.b;A.c+=e*t.c;A.d+=e*t.d; }
  return A;}
static void heat(int x,int mu){Q A=staple(x,mu);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);double al=beta*k,x0;
  for(;;){double r1=-log(U01())/al,r2=-log(U01())/al,c=cos(2*M_PI*U01());double d=r1*c*c+r2;double r=U01();if(r*r<=1-0.5*d){x0=1-d;break;}}
  double rr=sqrt(fabs(1-x0*x0)),ct=2*U01()-1,st=sqrt(1-ct*ct),ph=2*M_PI*U01();
  Q X={x0,rr*st*cos(ph),rr*st*sin(ph),rr*ct}; Q Ai={A.a/k,-A.b/k,-A.c/k,-A.d/k}; U[4*x+mu]=mul(X,Ai);}
static void over(int x,int mu){Q A=staple(x,mu);double k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d;Q Ai=inv(A);Q t=mul(mul(Ai,inv(U[4*x+mu])),Ai);
  t.a/=k2;t.b/=k2;t.c/=k2;t.d/=k2; double z=1/sqrt(t.a*t.a+t.b*t.b+t.c*t.c+t.d*t.d); t.a*=z;t.b*=z;t.c*=z;t.d*=z; U[4*x+mu]=t;}
int main(int ac,char**av){ n=atoi(av[1]);M3=atoi(av[2]);M4=atoi(av[3]);beta=atof(av[4]);int sweeps=atoi(av[5]);
  V=n*n*M3*M4;U=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);
  for(int x4=0;x4<M4;x4++)for(int x3=0;x3<M3;x3++)for(int x2=0;x2<n;x2++)for(int x1=0;x1<n;x1++){int i=idx(x1,x2,x3,x4);
    up[4*i]=idx((x1+1)%n,x2,x3,x4);dn[4*i]=idx((x1+n-1)%n,x2,x3,x4);up[4*i+1]=idx(x1,(x2+1)%n,x3,x4);dn[4*i+1]=idx(x1,(x2+n-1)%n,x3,x4);
    up[4*i+2]=idx(x1,x2,(x3+1)%M3,x4);dn[4*i+2]=idx(x1,x2,(x3+M3-1)%M3,x4);up[4*i+3]=idx(x1,x2,x3,(x4+1)%M4);dn[4*i+3]=idx(x1,x2,x3,(x4+M4-1)%M4);
    Q one={1,0,0,0},qi={0,1,0,0},qj={0,0,1,0}; for(int m=0;m<4;m++)U[4*i+m]=one; if(x1==n-1)U[4*i]=qi; if(x2==n-1)U[4*i+1]=qj; }
  double S0=0; for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int k=m+1;k<4;k++){Q p=mul(mul(U[4*x+m],U[4*up[4*x+m]+k]),mul(inv(U[4*up[4*x+k]+m]),inv(U[4*x+k])));S0+=1-eta(x,m,k)*p.a;}
  printf("action of the flat twisted vacuum: %g\n",S0);
  int T=M3/2+1; double *c=calloc(T,8),*c2=calloc(T,8),*z=calloc(T,8),*bl=calloc(T,8),*A=malloc(8*M3),*B=malloc(8*M3); int nb=0,nin=0,bs=sweeps/40; double mean=0; long nm=0;
  for(int it=-sweeps/10;it<sweeps;it++){
    for(int m=0;m<4;m++)for(int x=0;x<V;x++)heat(x,m);
    for(int r=0;r<3;r++)for(int m=0;m<4;m++)for(int x=0;x<V;x++)over(x,m);
    if(it<0)continue;
    for(int x3=0;x3<M3;x3++){A[x3]=B[x3]=0;for(int x4=0;x4<M4;x4++)for(int x2=0;x2<n;x2++){Q g={1,0,0,0};for(int x1=0;x1<n;x1++)g=mul(g,U[4*idx(x1,x2,x3,x4)]);
        A[x3]+=sin(M_PI*(x2+0.5)/n)*g.a;B[x3]+=g.a;}}
    for(int t=0;t<T;t++){double q=0,w=0;for(int y=0;y<M3;y++){q+=A[y]*A[(y+t)%M3];w+=B[y]*B[(y+t)%M3];}bl[t]+=q/M3;z[t]+=w/M3;}
    for(int y=0;y<M3;y++)mean+=A[y]; nm+=M3; nin++;
    if(nin==bs){for(int t=0;t<T;t++){double v=bl[t]/bs;c[t]+=v;c2[t]+=v*v;bl[t]=0;}nb++;nin=0;}
  }
  double w=2*asinh(sin(M_PI/(2*n))); printf("n=%d M3=%d M4=%d beta=%g  omega_n=%.5f  <A>=%.4g\n",n,M3,M4,beta,w,mean/nm);
  double prev=0;
  for(int t=0;t<T;t++){double m=c[t]/nb,e=sqrt(fabs(c2[t]/nb-m*m)/(nb-1));double pr=(n*n/2.0)*(M4/beta)*(exp(-w*t)+exp(-w*(M3-t)))/((1-exp(-w*M3))*2*sinh(w));
    printf("t=%2d  C=%.5g +- %.2g   free one-gluon=%.5g  ratio=%.3f +- %.3f   eff.mass=%.4f\n",t,m,e,pr,m/pr,e/pr,t?log(prev/m):0.0);prev=m;}
  return 0;}
