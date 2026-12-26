/* Centre-even test function: products of two winding loops (background angle pi/4 round direction 1).
   Reported: G / max_j E|d_j f|, a lower bound for the column sum of any admissible array. Monte Carlo version of slab.c: SU(2) Wilson slab with both end slices fixed (pins), all links between them free.
   slices t=0..T, space n^3 periodic. weight exp(beta * sum Re q_p).
   mode "cool": relax to a local minimum of sum(1-Re q) from two starts, for a pin z that
   is the vacuum except a rho x rho patch of direction-1 links equal to -1.             */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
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

static uint64_t s4[4]; static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline double rnd(void){uint64_t r=s4[0]+s4[3],t=s4[1]<<17;s4[2]^=s4[0];s4[3]^=s4[1];s4[1]^=s4[2];s4[0]^=s4[3];s4[2]^=t;s4[3]=rotl(s4[3],45);return((r>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedr(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t y=z;y=(y^(y>>30))*0xbf58476d1ce4e5b9ULL;y=(y^(y>>27))*0x94d049bb133111ebULL;s4[i]=y^(y>>31);}}
static void sweep(double beta,int hbath){for(int t=0;t<T;t++)for(int m=0;m<4;m++){if(m&&t==0)continue;for(int s=0;s<V3;s++){Q V=staple(t,s,m);double v=nrm(V);Q w=sc(dag(V),1/v);
  if(!hbath){/* overrelaxation: U -> w U^+ w */ Q nw=mul(mul(w,dag(L(t,s,m))),w);L(t,s,m)=sc(nw,1/nrm(nw));continue;}
  double a=beta*v,l;for(;;){double r1=rnd(),r2=rnd(),r3=rnd(),r4=rnd(),c=cos(2*M_PI*r2);l=-(log(r1)+c*c*log(r3))/a;if(r4*r4<=1-l/2)break;}
  double a0=1-l,q=1-a0*a0;q=q>0?sqrt(q):0;double g[3],r;do{r=0;for(int i=0;i<3;i++){g[i]=2*rnd()-1;r+=g[i]*g[i];}}while(r>1||r<1e-6);r=sqrt(r);
  Q h={{a0,q*g[0]/r,q*g[1]/r,q*g[2]/r}};Q nw=mul(h,w);L(t,s,m)=sc(nw,1/nrm(nw));}}}
int main(int c,char**v){n=atoi(v[1]);T=2*atoi(v[2]);int rho=atoi(v[3]);double beta=atof(v[4]);long sw=atol(v[5]);int nor=atoi(v[6]);seedr(atol(v[7]));setup();
 double al=M_PI/4/n;Q bg={{cos(al),0,0,sin(al)}};
 for(int i=0;i<(T+1)*V3*4;i++)U[i]=one();
 for(int t=0;t<=T;t++)for(int s=0;s<V3;s++)L(t,s,1)=bg;             /* flat background, total angle pi/2 round direction 1 */
 for(int y=0;y<rho;y++)for(int z=0;z<rho;z++){int s=site(0,y,z);L(T,s,1)=sc(bg,-1);}
 static double Dj[64][64];double ND=0;int b=T/2,NB=40;double f1[40]={0},s1[40]={0},fs[40]={0};long bn[40]={0};long th=sw/10;
 for(long k=-th;k<sw;k++){sweep(beta,1);for(int r=0;r<nor;r++)sweep(beta,0);if(k<0)continue;
  double f=0;static double Pw[64][64];for(int y=0;y<n;y++)for(int z=0;z<n;z++){Q p=one();for(int x=0;x<n;x++)p=mul(p,L(b,site(x,y,z),1));Pw[y][z]=p.a[0];}
  for(int y=0;y<n;y++)for(int z=0;z<n;z++){double A=Pw[y][z],Bq=Pw[(y+n/2)%n][z];f-=A*Bq;double q=1-A*A;Dj[y][z]+=2*fabs(Bq)*sqrt(q>0?q:0);}ND++;
  Q e3={{0,0,0,1}};double S=0;int cnt=0;                               /* score of turning a pin link: z -> z exp(i d sigma_3) */
  if(rho==0){for(int s=0;s<V3;s++){Q q=mul(mul(L(T-1,s,0),mul(L(T,s,1),e3)),mul(dag(L(T-1,nbp[s*4+1],0)),dag(L(T-1,s,1))));S+=q.a[0];cnt++;}}
  else for(int y=0;y<rho;y++)for(int z=0;z<rho;z++){int s=site(0,y,z);Q q=mul(mul(L(T-1,s,0),mul(L(T,s,1),e3)),mul(dag(L(T-1,nbp[s*4+1],0)),dag(L(T-1,s,1))));S+=q.a[0];cnt++;}
  S*=beta/cnt;int j=(int)(k*NB/sw);f1[j]+=f;s1[j]+=S;fs[j]+=f*S;bn[j]++;}
 double F=0,SS=0,N=0;for(int j=0;j<NB;j++){F+=f1[j];SS+=s1[j];N+=bn[j];}F/=N;SS/=N;
 double a=0,a2=0;for(int j=0;j<NB;j++){double g=(fs[j]-F*s1[j]-SS*f1[j])/bn[j]+F*SS;a+=g;a2+=g*g;}a/=NB;a2/=NB;
 double mxd=0;for(int y=0;y<n;y++)for(int z=0;z<n;z++)if(Dj[y][z]/ND>mxd)mxd=Dj[y][z]/ND;
 printf("EVEN n=%d b=%d patch=%d beta=%.2f  G=%.4f +- %.4f  max E|d_j f|=%.4f  column sum >= %.4f\n",n,b,rho,beta,a,sqrt((a2-a*a)/(NB-1)),mxd,fabs(a)/mxd);return 0;}
