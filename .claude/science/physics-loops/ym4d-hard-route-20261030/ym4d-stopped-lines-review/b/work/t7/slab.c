/* SU(2) Wilson slab with both end slices fixed (pins), all links between them free.
   slices t=0..T, space n^3 periodic. weight exp(beta * sum Re q_p).
   mode "cool": relax to a local minimum of sum(1-Re q) from two starts, for a pin z that
   is the vacuum except a rho x rho patch of direction-1 links equal to -1.             */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a[4];} Q;
static int n,T,V3; static Q*U; static int *nbp,*nbm;
static inline Q mul(Q x,Q y){Q r; const double*a=x.a,*b=y.a;
 r.a[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];
 r.a[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];
 r.a[2]=a[0]*b[2]+a[2]*b[0]+a[3]*b[1]-a[1]*b[3];
 r.a[3]=a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1]; return r;}
static inline Q dag(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static inline Q one(void){Q r={{1,0,0,0}};return r;}
static inline double nrm(Q x){return sqrt(x.a[0]*x.a[0]+x.a[1]*x.a[1]+x.a[2]*x.a[2]+x.a[3]*x.a[3]);}
static inline Q sc(Q x,double s){for(int i=0;i<4;i++)x.a[i]*=s;return x;}
#define L(t,s,m) U[((t)*V3+(s))*4+(m)]
static int site(int x,int y,int z){return ((x+n)%n)+n*(((y+n)%n)+n*((z+n)%n));}
static void setup(void){V3=n*n*n;U=malloc(sizeof(Q)*(T+1)*V3*4);nbp=malloc(sizeof(int)*V3*4);nbm=malloc(sizeof(int)*V3*4);
 for(int z=0;z<n;z++)for(int y=0;y<n;y++)for(int x=0;x<n;x++){int s=site(x,y,z);
  nbp[s*4+1]=site(x+1,y,z);nbm[s*4+1]=site(x-1,y,z);nbp[s*4+2]=site(x,y+1,z);nbm[s*4+2]=site(x,y-1,z);nbp[s*4+3]=site(x,y,z+1);nbm[s*4+3]=site(x,y,z-1);}}
static inline void add(Q*r,Q x){for(int i=0;i<4;i++)r->a[i]+=x.a[i];}
/* sum over plaquettes of (rest) with S = -Re(U*staple) */
static Q staple(int t,int s,int m){Q r={{0,0,0,0}};
 if(m==0){ for(int k=1;k<4;k++){int sp=nbp[s*4+k],sm=nbm[s*4+k];
   /* U0(t,s) Uk(t+1,s) U0(t,sp)^+ Uk(t,s)^+ */
   add(&r,mul(mul(L(t+1,s,k),dag(L(t,sp,0))),dag(L(t,s,k))));
   /* U0(t,s) Uk(t+1,sm)^+ U0(t,sm)^+ Uk(t,sm) */
   add(&r,mul(mul(dag(L(t+1,sm,k)),dag(L(t,sm,0))),L(t,sm,k)));}
 } else { int sm1=nbp[s*4+m];
  for(int k=1;k<4;k++) if(k!=m){int sp=nbp[s*4+k],sm=nbm[s*4+k];
   add(&r,mul(mul(L(t,sm1,k),dag(L(t,sp,m))),dag(L(t,s,k))));
   int smm=nbp[sm*4+m];
   add(&r,mul(mul(dag(L(t,smm,k)),dag(L(t,sm,m))),L(t,sm,k)));}
  /* time up: Um(t,s) U0(t,sm1) Um(t+1,s)^+ U0(t,s)^+ */
  add(&r,mul(mul(L(t,sm1,0),dag(L(t+1,s,m))),dag(L(t,s,0))));
  /* time down: Um(t,s) U0(t-1,sm1)^+ Um(t-1,s)^+ U0(t-1,s) */
  add(&r,mul(mul(dag(L(t-1,sm1,0)),dag(L(t-1,s,m))),L(t-1,s,0)));
 } return r;}
static double action(void){ /* plaquettes touching a free link: spatial at 1..T-1, temporal at all layers */
 double S=0; for(int t=1;t<T;t++)for(int s=0;s<V3;s++)for(int m=1;m<4;m++)for(int k=m+1;k<4;k++){
   Q p=mul(mul(L(t,s,m),L(t,nbp[s*4+m],k)),mul(dag(L(t,nbp[s*4+k],m)),dag(L(t,s,k)))); S+=1-p.a[0];}
 for(int t=0;t<T;t++)for(int s=0;s<V3;s++)for(int k=1;k<4;k++){
   Q p=mul(mul(L(t,s,0),L(t+1,s,k)),mul(dag(L(t,nbp[s*4+k],0)),dag(L(t,s,k)))); S+=1-p.a[0];}
 return S;}
static double relax(double om){double mx=0;
 for(int t=0;t<T;t++)for(int m=0;m<4;m++){ if(m&&t==0)continue;
  for(int s=0;s<V3;s++){Q V=staple(t,s,m);double v=nrm(V); if(v<1e-12)continue;
   Q w=sc(dag(V),1/v); /* target */ Q d=mul(w,dag(L(t,s,m))); double c=d.a[0]; if(c>1)c=1; if(c<-1)c=-1;
   double sn=sqrt(d.a[1]*d.a[1]+d.a[2]*d.a[2]+d.a[3]*d.a[3]); double th=atan2(sn,c); if(th>mx)mx=th;
   double t2=om*th; Q g; g.a[0]=cos(t2); double f=sn>1e-300?sin(t2)/sn:0; g.a[1]=d.a[1]*f;g.a[2]=d.a[2]*f;g.a[3]=d.a[3]*f;
   Q nw=mul(g,L(t,s,m)); L(t,s,m)=sc(nw,1/nrm(nw));}}
 return mx;}
int main(int c,char**v){ n=atoi(v[1]);T=atoi(v[2]);int rho=atoi(v[3]);int start=atoi(v[4]);double om=atof(v[5]);int its=atoi(v[6]);
 setup(); srand48(1234);
 for(int i=0;i<(T+1)*V3*4;i++)U[i]=one();
 double u[3]={0.36,0.48,0.8};
 for(int y=0;y<rho;y++)for(int z=0;z<rho;z++){int s=site(0,y,z); L(T,s,1)=sc(one(),-1);
   if(start==1) for(int t=1;t<T;t++){double th=M_PI*t/(double)T; Q g={{cos(th),sin(th)*u[0],sin(th)*u[1],sin(th)*u[2]}}; L(t,s,1)=g;}}
 /* small noise on all free links so that a symmetric saddle is left */
 for(int t=0;t<T;t++)for(int s=0;s<V3;s++)for(int m=0;m<4;m++){ if(m&&t==0)continue; Q g; g.a[0]=1;for(int i=1;i<4;i++)g.a[i]=0.02*(drand48()-0.5); g=sc(g,1/nrm(g)); L(t,s,m)=mul(g,L(t,s,m));}
 double mx=0;int k; double S=0; for(k=0;k<its;k++){mx=relax(k<30?1.0:om); if(mx<1e-9)break;}
 S=action();
 /* gauge invariant size of the first step at the patch centre: Im of z^+ (transported next slice link) */
 int s0=site(0,rho/2,rho/2),s1=nbp[s0*4+1];
 Q y=mul(mul(L(T-1,s0,0),L(T,s0,1)),dag(L(T-1,s1,0))); Q d=mul(dag(L(T-1,s0,1)),y);
 printf("n=%d T=%d rho=%d start=%s  S=%.6f  its=%d maxstep=%.1e  first-step: Re=%.4f |Im|=%.4f\n",n,T,rho,start?"rotating":"jump",S,k,mx,d.a[0],sqrt(1-d.a[0]*d.a[0]>0?1-d.a[0]*d.a[0]:0));
 /* temporal layers at the patch centre */
 printf("   angle of each hop at patch centre (from pin):");
 for(int t=T-1;t>=0;t--){Q yy=mul(mul(L(t,s0,0),L(t+1,s0,1)),dag(L(t,s1,0)));Q dd=mul(dag(L(t,s0,1)),yy);double cc=dd.a[0];if(cc>1)cc=1;if(cc<-1)cc=-1;printf(" %.3f",acos(cc));} printf("\n");
 return 0;}
