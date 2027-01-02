// Test T2: (FU-B) of rows 2257/2277/2292. SU(2) Wilson weight exp(beta sum_p s_p X_p), X_p = tr(U_p)/2.
// geom 0: torus, time extent T periodic, space P^(D-1). geom 1: slab of T time layers, slices t=0 and t=T frozen at 1.
// Twist: s_p=-1 on the (time,x1) plaquettes in layer t=0 at x1=P-1 (all other coordinates): P^(D-2) plaquettes.
// log R = log Z(all flipped)/Z(none) by flipping them one at a time; each step is estimated with one link integrated
// analytically, forward in ensemble k and backward in ensemble k+1.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=s[0]+s[3],t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U01(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
static inline Q mul(Q p,Q q){Q r;r.a=p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d;r.b=p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c;r.c=p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b;r.d=p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a;return r;}
static inline Q con(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static int D,P,T,geom,NS,NT,V; // NT=number of time slices stored
static Q *u; // u[site*D+mu], mu=0 time
static int8_t *sg; // sign of plaquette (site,mu<nu) only for (0,1)
static int *up,*dn; static char *fr; // frozen link
static double beta;
static int idx(int *x){int i=x[0];for(int m=1;m<D;m++)i=i*P+x[m];return i;}
static void crd(int i,int *x){for(int m=D-1;m>=1;m--){x[m]=i%P;i/=P;}x[0]=i;}
static void setup(void){
  NS=1;for(int m=1;m<D;m++)NS*=P; NT=geom?T+1:T; V=NS*NT;
  u=malloc(sizeof(Q)*V*D);sg=malloc(V);up=malloc(sizeof(int)*V*D);dn=malloc(sizeof(int)*V*D);fr=calloc(V*D,1);
  int x[4],y[4];
  for(int i=0;i<V;i++){crd(i,x);sg[i]=1;
    for(int m=0;m<D;m++){int L=m?P:NT;for(int k=0;k<D;k++)y[k]=x[k];
      y[m]=x[m]+1; if(m==0&&geom&&y[m]==NT){up[i*D+m]=-1;}else{y[m]%=L;up[i*D+m]=idx(y);}
      y[m]=x[m]-1; if(m==0&&geom&&y[m]<0){dn[i*D+m]=-1;}else{y[m]=(y[m]+L)%L;dn[i*D+m]=idx(y);} }
    if(geom){ if(x[0]==NT-1)fr[i*D]=2; /* no link */ if(x[0]==0||x[0]==NT-1)for(int m=1;m<D;m++)fr[i*D+m]=1; } }
  for(int i=0;i<V*D;i++){u[i].a=1;u[i].b=u[i].c=u[i].d=0;}
}
static inline double psign(int i,int m,int n){return ((m==0&&n==1)||(m==1&&n==0))?sg[i]:1.0;}
// staple for link (i,m) in plaquette plane (m,n), forward (f=1) or backward (f=0); returns quaternion W with X_p = Re(U W); ok=0 if absent
static inline int stap(int i,int m,int n,int f,Q*W){
  if(f){ int a=up[i*D+m],b=up[i*D+n]; if(a<0||b<0)return 0;
    if(geom&&m!=0&&n!=0){} 
    // U_m(i) U_n(i+m) U_m(i+n)^-1 U_n(i)^-1
    Q w=mul(mul(u[a*D+n],con(u[b*D+m])),con(u[i*D+n])); double g=psign(i,m,n); w.a*=g;w.b*=g;w.c*=g;w.d*=g;*W=w;return 1;
  } else { int j=dn[i*D+n]; if(j<0)return 0; int a=up[j*D+m]; if(a<0)return 0;
    // plaquette at j: U_m(j) U_n(j+m) U_m(i)^-1 U_n(j)^-1 ; Re = Re( U_m(i) U_n(j+m)^-1 U_m(j)^-1 U_n(j) )
    Q w=mul(mul(con(u[a*D+n]),con(u[j*D+m])),u[j*D+n]); double g=psign(j,m,n); w.a*=g;w.b*=g;w.c*=g;w.d*=g;*W=w;return 1; }
}
static inline Q stsum(int i,int m){Q A={0,0,0,0},w;for(int n=0;n<D;n++)if(n!=m)for(int f=0;f<2;f++)if(stap(i,m,n,f,&w)){A.a+=w.a;A.b+=w.b;A.c+=w.c;A.d+=w.d;}return A;}
static void hb(int i,int m){Q A=stsum(i,m);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);double bk=beta*k,a0;
  if(bk<1e-9){double g[4],n=0;for(;;){n=0;for(int j=0;j<4;j++){g[j]=2*U01()-1;n+=g[j]*g[j];}if(n<1&&n>1e-6)break;}n=1/sqrt(n);u[i*D+m]=(Q){g[0]*n,g[1]*n,g[2]*n,g[3]*n};return;}
  if(bk<1.5){for(;;){double x=log(U01()*(exp(2*bk)-1)+1)/bk-1; if(U01()*U01()<=0){} double r=U01(); if(r*r<=1-x*x){a0=x;break;}}}
  else {for(;;){double r1=U01(),r2=U01(),r3=U01(),r4=U01();double c=cos(2*M_PI*r2);double l=-(log(r1)+c*c*log(r3))/(2*bk)*1.0; // 1-a0 = 2 l' form
      // Kennedy-Pendleton for weight exp(bk a0) sqrt(1-a0^2): delta = -(log r1 + cos^2 log r3)/bk, a0=1-delta, accept r4^2<=1-delta/2
      double de=2*l; if(r4*r4<=1-0.5*de){a0=1-de; if(a0>=-1)break;}}}
  double r=sqrt(fmax(0,1-a0*a0)),ct=2*U01()-1,st=sqrt(1-ct*ct),ph=2*M_PI*U01();
  Q g={a0,r*st*cos(ph),r*st*sin(ph),r*ct}; double ik=1/k; Q Ad={A.a*ik,-A.b*ik,-A.c*ik,-A.d*ik}; u[i*D+m]=mul(g,Ad);}
static void orl(int i,int m){Q A=stsum(i,m);double k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d;if(k2<1e-18)return;
  // reflect: U -> Ad U^-1 Ad with Ad=conj(A)/|A| keeps Re(U A)
  double ik=1/sqrt(k2);Q Ad={A.a*ik,-A.b*ik,-A.c*ik,-A.d*ik};u[i*D+m]=mul(mul(Ad,con(u[i*D+m])),Ad);}
static void sweep(int nor){for(int i=0;i<V;i++)for(int m=0;m<D;m++)if(!fr[i*D+m])hb(i,m);
  for(int o=0;o<nor;o++)for(int i=0;i<V;i++)for(int m=0;m<D;m++)if(!fr[i*D+m])orl(i,m);
  }
static void renorm(void){for(int i=0;i<V*D;i++){Q q=u[i];double n=1/sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);u[i]=(Q){q.a*n,q.b*n,q.c*n,q.d*n};}}
static double lw(double x){ // log( 2 I_1(x)/x )
  if(x<30){double t=1,sum=1,y=x*x/4;for(int k=1;k<200;k++){t*=y/(k*(k+1.0));sum+=t;if(t<1e-17*sum)break;}return log(sum);}
  double e=1-3/(8*x)-15/(128*x*x)-315/(3072*x*x*x)*1.0;return x+log(2/x)-0.5*log(2*M_PI*x)+log(e);}
// ratio estimator for flipping plaquette (site p, plane 01) using link l: returns w(A')/w(A)
static double est(int p,int which){int i,m,n,f;
  if(which==0){i=p;m=0;n=1;f=1;} else if(which==1){i=up[p*D+1];m=0;n=1;f=0;} else {i=up[p*D+0];m=1;n=0;f=0;}
  Q A=stsum(i,m),w;stap(i,m,n,f,&w);Q B={A.a-2*w.a,A.b-2*w.b,A.c-2*w.c,A.d-2*w.d};
  double k=beta*sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d),k2=beta*sqrt(B.a*B.a+B.b*B.b+B.c*B.c+B.d*B.d);return exp(lw(k2)-lw(k));}
int main(int c,char**v){
  if(c<9){fprintf(stderr,"D P T geom beta ntherm nmeas seed [nor]\n");return 1;}
  D=atoi(v[1]);P=atoi(v[2]);T=atoi(v[3]);geom=atoi(v[4]);beta=atof(v[5]);int nth=atoi(v[6]),nm=atoi(v[7]);seed(atoi(v[8]));int nor=c>9?atoi(v[9]):1;
  setup();
  int *sh=malloc(sizeof(int)*V),ns=0,x[4];for(int i=0;i<V;i++){crd(i,x);if(x[0]==0&&x[1]==P-1)sh[ns++]=i;}
  int NB=20; // blocks
  double *F=calloc((ns+1)*NB,8),*B=calloc((ns+1)*NB,8);
  for(int k=0;k<=ns;k++){ if(k>0)sg[sh[k-1]]=-1;
    for(int t=0;t<(k==0?3*nth:nth);t++)sweep(nor);
    int nw=geom?3:3;
    for(int t=0;t<nm;t++){sweep(nor);if((t&255)==0)renorm();int b=(int)((long long)t*NB/nm);
      if(k<ns){double e=0;for(int q=0;q<nw;q++)e+=est(sh[k],q);F[k*NB+b]+=e/nw;}
      if(k>0){double e=0;for(int q=0;q<nw;q++)e+=est(sh[k-1],q);B[(k-1)*NB+b]+=e/nw;} } }
  double tot=0,var=0,totb=0,varb=0;double per=(double)nm/NB;
  for(int k=0;k<ns;k++){double m=0,m2=0,q=0,q2=0;for(int b=0;b<NB;b++){double f=F[k*NB+b]/per,g=B[k*NB+b]/per;m+=f;m2+=f*f;q+=g;q2+=g*g;}
    m/=NB;q/=NB;m2=m2/NB-m*m;q2=q2/NB-q*q;tot+=log(m);var+=m2/(NB-1)/(m*m);totb-=log(q);varb+=q2/(NB-1)/(q*q);}
  printf("D=%d P=%d T=%d %s beta=%.3f  logR fwd %.5f +- %.5f  bwd %.5f +- %.5f  R=%.6f  deficit=%.6f\n",D,P,T,geom?"slab ":"torus",beta,tot,sqrt(var),totb,sqrt(varb),exp(0.5*(tot+totb)),1-exp(0.5*(tot+totb)));
  return 0;}
