// SU(2) Wilson lattice gauge theory in 4D: ratio of partition functions with / without one electric centre twist.
// Geometry "torus": periodic N0 x N1 x N2 x N3. Geometry "slab": height d=N0, both walls = flat field 1
//   (implemented as the periodic lattice with every spatial link of the slice x0=0 frozen to 1).
// Twist sheet S: the (0,1)-plaquettes based at x0=0, x1=N1-1, all (x2,x3); |S| = N2*N3.
// Z(s) = int exp( beta sum_{p not in S} Re U_p + s beta sum_{p in S} Re U_p ),  Re U = tr U /2.
// log Z(-1)/Z(1) = -beta int_{-1}^{1} G(s) ds,  G(s) = < sum_{p in S} Re U_p >_s   (Gauss-Legendre nodes in s).
// Guide only (Monte Carlo). Heat bath: Kennedy-Pendleton (large alpha) or Creutz (small alpha), plus overrelaxation.
// usage: flux N0 N1 N2 N3 frozen beta nodes sweeps_per_node therm nOR seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef struct { double a,b,c,d; } Q;
static uint64_t S4[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=S4[0]+S4[3],t=S4[1]<<17;S4[2]^=S4[0];S4[3]^=S4[1];S4[1]^=S4[2];S4[0]^=S4[3];S4[2]^=t;S4[3]=rotl(S4[3],45);return r;}
static inline double rnd(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedr(uint64_t s){for(int i=0;i<4;i++){s+=0x9E3779B97F4A7C15ULL;uint64_t z=s;z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;S4[i]=z^(z>>31);}}

static inline Q mul(Q x,Q y){Q r;
 r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;
 r.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;
 r.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;
 r.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q mdag2(Q x,Q y){return mul(x,dag(y));} // x y^+

static int N[4],V; static int *up[4],*dn[4]; static Q *U[4]; static unsigned char *frz[4];
static int *insheet; // plaquette (0,1) at site x in the sheet
static double beta,ss;
static int coord[4];
static int idx(int *c){return c[0]+N[0]*(c[1]+N[1]*(c[2]+N[2]*c[3]));}

static inline double sgnp(int x,int mu,int nu){ // coupling factor of plaquette based at x in plane mu,nu
  if((mu==0&&nu==1)||(mu==1&&nu==0)) return insheet[x]?ss:1.0; return 1.0;}

static inline Q staple(int x,int mu){
  Q A={0,0,0,0};
  int xm=up[mu][x];
  for(int nu=0;nu<4;nu++){ if(nu==mu)continue;
    // forward: U_nu(x+mu) U_mu(x+nu)^+ U_nu(x)^+
    Q s=mul(U[nu][xm],mul(dag(U[mu][up[nu][x]]),dag(U[nu][x])));
    double f=sgnp(x,mu,nu);
    A.a+=f*s.a;A.b+=f*s.b;A.c+=f*s.c;A.d+=f*s.d;
    int y=dn[nu][x];
    // backward: U_nu(x+mu-nu)^+ U_mu(x-nu)^+ U_nu(x-nu)
    s=mul(dag(U[nu][dn[nu][xm]]),mul(dag(U[mu][y]),U[nu][y]));
    f=sgnp(y,mu,nu);
    A.a+=f*s.a;A.b+=f*s.b;A.c+=f*s.c;A.d+=f*s.d;
  }
  return A;
}
static inline double gen_a0(double al){
  if(al>1.6){ for(;;){
      double r1=-log(rnd()),r2=-log(rnd()),c=cos(2*M_PI*rnd());double de=(r2+r1*c*c)/al;
      double r4=rnd(); if(de<2&&r4*r4<=1-0.5*de) return 1-de; } }
  if(al<1e-8){ for(;;){double x=2*rnd()-1;double r=rnd(); if(r*r<=1-x*x) return x;} }
  double e=exp(-2*al); for(;;){ double x=1+log(e+(1-e)*rnd())/al; double r=rnd(); if(r*r<=1-x*x) return x; }
}
static inline void heat(int x,int mu){
  Q A=staple(x,mu); double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);
  double a0=gen_a0(beta*k); double r=sqrt(fabs(1-a0*a0)); double ct=2*rnd()-1,st=sqrt(fabs(1-ct*ct)),ph=2*M_PI*rnd();
  Q w={a0,r*st*cos(ph),r*st*sin(ph),r*ct};
  if(k>1e-14){ Q v={A.a/k,A.b/k,A.c/k,A.d/k}; U[mu][x]=mul(w,dag(v)); } else U[mu][x]=w;
}
static inline void over(int x,int mu){
  Q A=staple(x,mu); double k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d; if(k2<1e-26) return;
  Q t=mul(dag(A),mul(dag(U[mu][x]),dag(A))); double f=1/k2; Q r={t.a*f,t.b*f,t.c*f,t.d*f}; U[mu][x]=r;
}
static void renorm(void){for(int m=0;m<4;m++)for(int x=0;x<V;x++){Q*q=&U[m][x];double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}}
static void sweep(int type){ for(int m=0;m<4;m++) for(int x=0;x<V;x++) if(!frz[m][x]){ if(type) over(x,m); else heat(x,m);} }
static double rep(int x,int mu,int nu){Q s=mul(U[mu][x],mul(U[nu][up[mu][x]],mul(dag(U[mu][up[nu][x]]),dag(U[nu][x]))));return s.a;}
static double Ssheet(void){double t=0;for(int x=0;x<V;x++)if(insheet[x])t+=rep(x,0,1);return t;}

static void gauleg(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp=0;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}

int main(int c,char**v){
  if(c<12){fprintf(stderr,"args\n");return 1;}
  for(int i=0;i<4;i++)N[i]=atoi(v[1+i]);
  int frozen=atoi(v[5]); beta=atof(v[6]); int nodes=atoi(v[7]); long nsw=atol(v[8]); long th=atol(v[9]); int nor=atoi(v[10]); seedr(strtoull(v[11],0,10));
  V=N[0]*N[1]*N[2]*N[3];
  for(int m=0;m<4;m++){up[m]=malloc(V*sizeof(int));dn[m]=malloc(V*sizeof(int));U[m]=malloc(V*sizeof(Q));frz[m]=calloc(V,1);}
  insheet=calloc(V,sizeof(int));
  int q[4];
  for(q[3]=0;q[3]<N[3];q[3]++)for(q[2]=0;q[2]<N[2];q[2]++)for(q[1]=0;q[1]<N[1];q[1]++)for(q[0]=0;q[0]<N[0];q[0]++){
    int x=idx(q);
    for(int m=0;m<4;m++){int s=q[m];q[m]=(s+1)%N[m];up[m][x]=idx(q);q[m]=(s+N[m]-1)%N[m];dn[m][x]=idx(q);q[m]=s;}
    if(q[0]==0&&q[1]==N[1]-1)insheet[x]=1;
    if(frozen&&q[0]==0)for(int m=1;m<4;m++)frz[m][x]=1;
  }
  Q one={1,0,0,0};
  for(int m=0;m<4;m++)for(int x=0;x<V;x++)U[m][x]=one;
  double *xs=malloc(nodes*sizeof(double)),*ws=malloc(nodes*sizeof(double)); gauleg(nodes,xs,ws);
  double L=0,E2=0; clock_t t0=clock();
  printf("# N=%d %d %d %d frozen=%d beta=%g nodes=%d sweeps=%ld therm=%ld nOR=%d\n",N[0],N[1],N[2],N[3],frozen,beta,nodes,nsw,th,nor);
  int NB=50;
  // nodes run from s=+1 side to s=-1 side
  double *Gm=malloc(nodes*sizeof(double));
  for(int i=0;i<nodes;i++){
    ss=xs[i];
    long tt=(i==0)?4*th:th;
    for(long k=0;k<tt;k++){sweep(0);for(int o=0;o<nor;o++)sweep(1);} renorm();
    double sum=0,sb=0,sb2=0; long per=nsw/NB;
    for(int b=0;b<NB;b++){double t=0;for(long k=0;k<per;k++){sweep(0);for(int o=0;o<nor;o++)sweep(1);t+=Ssheet();}t/=per;sb+=t;sb2+=t*t;renorm();}
    sum=sb/NB; double er=sqrt(fabs(sb2/NB-sum*sum)/(NB-1));
    Gm[i]=sum;
    printf("s=%+.5f  G=%.5f +- %.5f\n",ss,sum,er);
    L-=beta*ws[i]*sum; E2+=pow(beta*ws[i]*er,2);
  }
  double R=exp(L),e=sqrt(E2);
  printf("RESULT N=%d,%d,%d,%d frozen=%d beta=%g logR=%.5f +- %.5f  R=%.6f +- %.6f  D=1-R=%.6f  time=%.1fs\n",N[0],N[1],N[2],N[3],frozen,beta,L,e,R,R*e,1-R,(double)(clock()-t0)/CLOCKS_PER_SEC);
  return 0;
}
