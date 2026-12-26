/* H10: how fast does the topological charge of SU(2) with Wilson action change under a LOCAL reversible dynamics, at fixed physical volume?
   Dynamics: single-link heat bath (same universality as link Langevin; one sweep ~ fixed amount of Langevin time in units 1/beta).
   Charge: clover charge after ncool cooling sweeps on a copy, divided by its lattice deficit and rounded.
   Also: a non-topological long-distance observable, the clover energy after the same cooling is topological itself, so we use
   E_s = mean smeared plaquette after nsm=4 cooling sweeps.  Periodic L^4.
   usage: topo L beta nsweep nmeas ncool seed     output: time series file and tau_int of Q, Q^2, E_s in sweeps */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double w,x,y,z;} Q;
static inline Q qm(Q a,Q b){Q r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,
 a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static inline Q qc(Q a){Q r={a.w,-a.x,-a.y,-a.z};return r;}
static inline Q nrm(Q a){double n=1/sqrt(a.w*a.w+a.x*a.x+a.y*a.y+a.z*a.z);Q r={a.w*n,a.x*n,a.y*n,a.z*n};return r;}
static uint64_t s0=88172645463325252ULL,s1=1234567;
static inline double ur(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
static int L,N,*nb,*pb;
static double gsp;static int gh=0;
static inline double gr(void){if(gh){gh=0;return gsp;}double u,v,s;do{u=2*ur()-1;v=2*ur()-1;s=u*u+v*v;}while(s>=1||s==0);double f=sqrt(-2*log(s)/s);gsp=v*f;gh=1;return u*f;}
static double eps;static double*et;
static inline Q staple(const Q*U,int s,int mu){Q A={0,0,0,0};int xm=nb[4*s+mu];for(int nu=0;nu<4;nu++)if(nu!=mu){Q t=qm(qm(U[4*xm+nu],qc(U[4*nb[4*s+nu]+mu])),qc(U[4*s+nu]));A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;
  int d=pb[4*s+nu],dm=pb[4*xm+nu];t=qm(qm(qc(U[4*dm+nu]),qc(U[4*d+mu])),U[4*d+nu]);A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;}return A;}
static inline Q hb(Q A,double be){double k=sqrt(A.w*A.w+A.x*A.x+A.y*A.y+A.z*A.z),bk=be*k,x0;
 for(;;){double r1=ur(),r2=ur(),r3=ur(),r4=ur();if(r1<1e-300)r1=1e-300;if(r3<1e-300)r3=1e-300;double c=cos(2*M_PI*r2),d=-(log(r1)+c*c*log(r3))/bk;x0=1-d;if(d<2&&r4*r4<=1-0.5*d)break;}
 double r=sqrt(fmax(0,1-x0*x0)),ct=2*ur()-1,ph=2*M_PI*ur(),st=sqrt(1-ct*ct);Q v={x0,r*st*cos(ph),r*st*sin(ph),r*ct};double ik=1/k;Q an={A.w*ik,-A.x*ik,-A.y*ik,-A.z*ik};return qm(v,an);}
static Q leaf(const Q*U,int s,int mu,int nu){int a=nb[4*s+mu],c=nb[4*s+nu],d=pb[4*s+mu],e=pb[4*s+nu];Q r={0,0,0,0},t;
 t=qm(qm(U[4*s+mu],U[4*a+nu]),qc(qm(U[4*s+nu],U[4*c+mu])));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int dc=nb[4*d+nu];t=qm(qm(U[4*s+nu],qc(U[4*dc+mu])),qm(qc(U[4*d+nu]),U[4*d+mu]));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int de=pb[4*d+nu];t=qm(qm(qc(U[4*d+mu]),qc(U[4*de+nu])),qm(U[4*de+mu],U[4*e+nu]));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int ae=pb[4*a+nu];t=qm(qm(qc(U[4*e+nu]),U[4*e+mu]),qm(U[4*ae+nu],qc(U[4*s+mu])));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 r.x/=4;r.y/=4;r.z/=4;return r;}
#define DD(a,b) (a.x*b.x+a.y*b.y+a.z*b.z)
static double charge(const Q*U){double q=0;for(int s=0;s<N;s++){Q F[4][4];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)F[i][j]=leaf(U,s,i,j);
 q+=(DD(F[0][1],F[2][3])-DD(F[0][2],F[1][3])+DD(F[0][3],F[1][2]));}return q/(2*M_PI*M_PI);}
static double plaq(const Q*U){double S=0;for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++)S+=1-qm(qm(U[4*s+mu],U[4*nb[4*s+mu]+nu]),qc(qm(U[4*s+nu],U[4*nb[4*s+nu]+mu]))).w;return S;}
static void tau(const char*nm,const double*x,int n,double step){double mu=0;for(int i=0;i<n;i++)mu+=x[i];mu/=n;double c0=0;for(int i=0;i<n;i++)c0+=(x[i]-mu)*(x[i]-mu);c0/=n;double t=0.5;int W=0;
 for(W=1;W<n/3;W++){double c=0;for(int i=0;i+W<n;i++)c+=(x[i]-mu)*(x[i+W]-mu);c/=(n-W);t+=c/c0;if(W>=5*t)break;}
 double e=t*sqrt(2.0*(2*W+1)/n);printf("  %-5s mean %+.5f var %.5e  tau_int %.1f (%.1f) sweeps, window %d, n/(2tau) %.0f\n",nm,mu,c0,t*step,e*step,W,n/(2*t));}
int main(int c,char**v){L=atoi(v[1]);double be=atof(v[2]);int ns=atoi(v[3]),nm=atoi(v[4]),nc=atoi(v[5]);s0^=(uint64_t)atoi(v[6])*104729;for(int i=0;i<20;i++)ur();
 eps=atof(v[7]);N=L*L*L*L;et=malloc(96*(size_t)N);nb=malloc(16*(size_t)N);pb=malloc(16*(size_t)N);Q*U=malloc(sizeof(Q)*4*(size_t)N),*W=malloc(sizeof(Q)*4*(size_t)N);int pw[4]={1,L,L*L,L*L*L};
 for(int s=0;s<N;s++){int t=s;for(int i=0;i<4;i++){int x=t%L;t/=L;nb[4*s+i]=x==L-1?s-(L-1)*pw[i]:s+pw[i];pb[4*s+i]=x==0?s+(L-1)*pw[i]:s-pw[i];}for(int i=0;i<4;i++){Q u={1,0,0,0};U[4*s+i]=u;}}
 int nth=ns/10<200?200:ns/10;for(int i=0;i<nth;i++)for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)U[4*s+mu]=hb(staple(U,s,mu),be);
 int M=ns/nm;double*qv=malloc(8*M),*q2=malloc(8*M),*es=malloc(8*M),pl=0;char fn[200];snprintf(fn,200,"lang-L%d-b%s-s%s.dat",L,v[2],v[6]);FILE*f=fopen(fn,"w");
 for(int k=0;k<M;k++){for(int i=0;i<nm;i++){double sq=sqrt(2*eps);for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++){int l=4*s+mu;Q t=qm(U[l],staple(U,s,mu));et[3*l]=-eps*be*t.x+sq*gr();et[3*l+1]=-eps*be*t.y+sq*gr();et[3*l+2]=-eps*be*t.z+sq*gr();}
   for(int l=0;l<4*N;l++){double*u=et+3*l,n=sqrt(u[0]*u[0]+u[1]*u[1]+u[2]*u[2]),q=n>1e-12?sin(n)/n:1;Q g={cos(n),q*u[0],q*u[1],q*u[2]};U[l]=qm(g,U[l]);}}
  for(int l=0;l<4*N;l++)U[l]=nrm(U[l]);pl+=1-plaq(U)/(6.0*N);memcpy(W,U,sizeof(Q)*4*(size_t)N);
  for(int i=0;i<nc;i++){for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)W[4*s+mu]=qc(nrm(staple(W,s,mu)));if(i==3)es[k]=plaq(W)/(6.0*N);}
  double q=charge(W),S=plaq(W);double r=rint(q*1.06);qv[k]=r;q2[k]=r*r;fprintf(f,"%d %.4f %.4f %.6e\n",(k+1)*nm,q,S/(2*M_PI*M_PI),es[k]);if(k%50==0)fflush(f);}
 fclose(f);printf("LANGEVIN step %g (times below are in steps) ",eps);printf("L=%d beta=%s sweeps=%d meas every %d, cool %d, <plaq>=%.5f\n",L,v[2],ns,nm,nc,pl/M);tau("Q",qv,M,nm);tau("Q^2",q2,M,nm);tau("E_s",es,M,nm);return 0;}
