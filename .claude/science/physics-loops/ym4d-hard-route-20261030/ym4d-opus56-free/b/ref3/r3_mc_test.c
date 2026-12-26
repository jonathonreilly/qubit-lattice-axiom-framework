/* Referee 3, own Monte Carlo. SU(2) Wilson action on (Z/n1)x(Z/n2)x(Z/T)x(Z/W) with sign -1 on the
   (1,2)-plaquettes at x1=x2=0 (option twist=0 switches it off).
   Weight exp(beta * sum_p s_p (1/2) tr U_p).
   Heat bath (Kennedy-Pendleton) for links that enter linearly. For n2=1 the links in directions 1,3,4 enter the
   (mu,2) plaquette twice: propose from the heat bath of the linear part, accept/reject with the quadratic part.
   Observable: Q = (1/2) tr of the loop around direction 2, extended antiperiodically in x1, lowest mode p1=pi/n1,
   zero momentum along W; correlator along T.  If n1==n2 also the loop around direction 1 (sym average).
   Optional APE smearing of the links 1,2,4 (never 3 = time) for the loops.
   usage: r3_mc n1 n2 T W beta ntherm nmeas nskip nor seed twist nsmear alpha nblock outfile */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct { double a[4]; } Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seedr(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
static inline Q mul(Q x,Q y){Q z;
 z.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 z.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]-(x.a[2]*y.a[3]-x.a[3]*y.a[2]);
 z.a[2]=x.a[0]*y.a[2]+x.a[2]*y.a[0]-(x.a[3]*y.a[1]-x.a[1]*y.a[3]);
 z.a[3]=x.a[0]*y.a[3]+x.a[3]*y.a[0]-(x.a[1]*y.a[2]-x.a[2]*y.a[1]);
 return z;}
static inline Q dag(Q x){Q z={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}};return z;}
static inline Q add(Q x,Q y){Q z;for(int i=0;i<4;i++)z.a[i]=x.a[i]+y.a[i];return z;}
static inline Q scl(Q x,double c){Q z;for(int i=0;i<4;i++)z.a[i]=c*x.a[i];return z;}
static inline double nrm(Q x){return sqrt(x.a[0]*x.a[0]+x.a[1]*x.a[1]+x.a[2]*x.a[2]+x.a[3]*x.a[3]);}
static int n[4],V,*up[4],*dn[4],twist;static Q *U[4],*S[4],*R[4];static double *sg;static double beta;
static int idx(int a,int b,int c,int d){return a+n[0]*(b+n[1]*(c+n[2]*d));}
static inline double psign(int x,int mu,int nu){ if((mu==0&&nu==1)||(mu==1&&nu==0)) return sg[x]; return 1.0;}
static Q staple(Q **L,int x,int mu,int skipnu,int nutime){ /* sum over nu!=mu; (1/2)tr(U_mu(x)*staple) = sum of plaquettes */
 Q A={{0,0,0,0}};
 for(int nu=0;nu<4;nu++){ if(nu==mu||nu==skipnu||nu==nutime) continue;
  int xm=up[mu][x],xn=up[nu][x],y=dn[nu][x],ym=up[mu][y];
  Q f=mul(mul(L[nu][xm],dag(L[mu][xn])),dag(L[nu][x]));
  Q b=mul(mul(dag(L[nu][ym]),dag(L[mu][y])),L[nu][y]);
  double sf=psign(x,mu,nu),sb=psign(y,mu,nu);
  for(int i=0;i<4;i++)A.a[i]+=sf*f.a[i]+sb*b.a[i];
 } return A;}
static Q hb(double bk){ /* density exp(bk*w0) sqrt(1-w0^2), uniform direction */
 double w0;
 if(bk<1e-10){ /* Haar */ Q g;double r;do{for(int i=0;i<4;i++)g.a[i]=2*rnd()-1;r=nrm(g);}while(r>1||r<1e-3);return scl(g,1/r);}
 if(bk>1.0){ for(;;){double r1=rnd(),r2=rnd(),r3=rnd(),r4=rnd();double c=cos(2*M_PI*r3);
   double d=-(log(r1)+log(r2)*c*c)/bk; if(r4*r4<=1-0.5*d&&d<=2){w0=1-d;break;}}}
 else for(;;){ w0=1+log(rnd()*(1-exp(-2*bk))+exp(-2*bk))/bk; if(rnd()<=sqrt(fabs(1-w0*w0)))break;}
 double r=sqrt(fabs(1-w0*w0)),ct=2*rnd()-1,st=sqrt(fabs(1-ct*ct)),ph=2*M_PI*rnd();
 Q g={{w0,r*st*cos(ph),r*st*sin(ph),r*ct}};return g;}
static double nacc=0,ntry=0;
static inline double adj(Q g,int x,int mu){ /* the (mu,2) plaquette for n2=1: tr(U P U^+ Q^+)/2 */
 Q z=mul(mul(g,U[1][up[mu][x]]),mul(dag(g),dag(U[1][x])));return psign(x,mu,1)*z.a[0];}
static void sweep(int over){
 for(int mu=0;mu<4;mu++) for(int x=0;x<V;x++){
  int quad=(n[1]==1&&mu!=1);
  Q A=staple(U,x,mu,quad?1:-1,-1);double k=nrm(A);Q v=k>0?scl(A,1/k):(Q){{1,0,0,0}};Q w;
  if(over) w=mul(mul(dag(v),dag(U[mu][x])),dag(v)); else w=mul(hb(beta*k),dag(v));
  if(quad){double d=beta*(adj(w,x,mu)-adj(U[mu][x],x,mu));ntry++;if(d<0&&rnd()>exp(d))continue;nacc++;}
  U[mu][x]=w;
 }
 for(int mu=0;mu<4;mu++)for(int x=0;x<V;x++){double r=nrm(U[mu][x]);U[mu][x]=scl(U[mu][x],1/r);}
}

static int metro=0;
static double locact(int x,int mu){ /* sum of s_p tr/2 over all DISTINCT plaquettes containing link (x,mu) */
 double t=0;for(int nu=0;nu<4;nu++){if(nu==mu)continue;int lo=mu<nu?mu:nu,hi=mu<nu?nu:mu;int ys[2]={x,dn[nu][x]};int m=(ys[1]==ys[0])?1:2;
  for(int i=0;i<m;i++){int y=ys[i];Q z=mul(mul(U[lo][y],U[hi][up[lo][y]]),mul(dag(U[lo][up[hi][y]]),dag(U[hi][y])));t+=psign(y,lo,hi)*z.a[0];}}
 return t;}
static void sweepM(double eps){for(int mu=0;mu<4;mu++)for(int x=0;x<V;x++)for(int h=0;h<3;h++){Q o=U[mu][x];double a=locact(x,mu);
  Q g={{1,eps*(2*rnd()-1),eps*(2*rnd()-1),eps*(2*rnd()-1)}};g=scl(g,1/nrm(g));U[mu][x]=mul(g,o);double d=beta*(locact(x,mu)-a);
  if(d<0&&rnd()>exp(d))U[mu][x]=o;}}
static double plaq(double *p12){double t=0,u=0;for(int x=0;x<V;x++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){
  Q z=mul(mul(U[mu][x],U[nu][up[mu][x]]),mul(dag(U[mu][up[nu][x]]),dag(U[nu][x])));double c=psign(x,mu,nu)*z.a[0];t+=c;if(mu==0&&nu==1)u+=c;}
 *p12=u/V;return t/(6.0*V);}
static void smear(int ns,double al){ /* APE, directions 0,1,3; staples not in time direction 2 */
 for(int mu=0;mu<4;mu++)memcpy(S[mu],U[mu],V*sizeof(Q));
 for(int it=0;it<ns;it++){
  for(int mu=0;mu<4;mu++){if(mu==2)continue;for(int x=0;x<V;x++){Q A=dag(staple(S,x,mu,-1,2));Q z=add(S[mu][x],scl(A,al));R[mu][x]=scl(z,1/nrm(z));}}
  for(int mu=0;mu<4;mu++)if(mu!=2)memcpy(S[mu],R[mu],V*sizeof(Q));
 }}
int main(int c,char**v){
 if(c<16){fprintf(stderr,"args\n");return 1;}
 n[0]=atoi(v[1]);n[1]=atoi(v[2]);n[2]=atoi(v[3]);n[3]=atoi(v[4]);beta=atof(v[5]);long nth=atol(v[6]),nm=atol(v[7]);int sk=atoi(v[8]),nor=atoi(v[9]);
 seedr(strtoull(v[10],0,10));twist=atoi(v[11]);int ns=atoi(v[12]);double al=atof(v[13]);int nb=atoi(v[14]);FILE*fo=fopen(v[15],"w");
 int cold=(c>16)?atoi(v[16]):0;metro=(c>17)?atoi(v[17]):0;
 V=n[0]*n[1]*n[2]*n[3];sg=malloc(V*sizeof(double));
 for(int m=0;m<4;m++){up[m]=malloc(V*sizeof(int));dn[m]=malloc(V*sizeof(int));U[m]=malloc(V*sizeof(Q));S[m]=malloc(V*sizeof(Q));R[m]=malloc(V*sizeof(Q));}
 for(int d=0;d<n[3];d++)for(int e=0;e<n[2];e++)for(int b=0;b<n[1];b++)for(int a=0;a<n[0];a++){int x=idx(a,b,e,d);
  sg[x]=(twist&&a==0&&b==0)?-1:1;
  up[0][x]=idx((a+1)%n[0],b,e,d);dn[0][x]=idx((a+n[0]-1)%n[0],b,e,d);up[1][x]=idx(a,(b+1)%n[1],e,d);dn[1][x]=idx(a,(b+n[1]-1)%n[1],e,d);
  up[2][x]=idx(a,b,(e+1)%n[2],d);dn[2][x]=idx(a,b,(e+n[2]-1)%n[2],d);up[3][x]=idx(a,b,e,(d+1)%n[3]);dn[3][x]=idx(a,b,e,(d+n[3]-1)%n[3]);}
 for(int m=0;m<4;m++)for(int x=0;x<V;x++){ if(cold){U[m][x]=(Q){{1,0,0,0}};} else U[m][x]=hb(0);}
 if(cold==2){ /* the flat twisted vacuum: U1=i s1 on x1=0, U2=i s2 on x2=0 */
  for(int d=0;d<n[3];d++)for(int e=0;e<n[2];e++)for(int b=0;b<n[1];b++)for(int a=0;a<n[0];a++){int x=idx(a,b,e,d);
   if(a==0)U[0][x]=(Q){{0,1,0,0}}; if(b==0)U[1][x]=(Q){{0,0,1,0}};}}
 for(long i=0;i<nth;i++){sweep(0);for(int o=0;o<nor;o++)sweep(1);}
 nacc=ntry=0;
 int T=n[2],W=n[3],sym=(n[0]==n[1]&&n[0]>1);int nt=T/2+1;
 double *C=calloc(nt,sizeof(double)),*fr=malloc(2*T*sizeof(double));double m2=0,pl=0,p12=0,aq=0;long cnt=0,per=nm/nb;int blk=0;
 fprintf(fo,"# n1 %d n2 %d T %d W %d beta %g nth %ld nm %ld sk %d nor %d seed %s twist %d ns %d al %g cold %d\n",n[0],n[1],T,W,beta,nth,nm,sk,nor,v[10],twist,ns,al,cold);
 fprintf(fo,"# cols: block plaq plaq12 <Q^2> m2 C(0..T/2)\n");
 for(long i=0;i<nm;i++){
  for(int q=0;q<sk;q++){if(metro)sweepM(0.7);else{sweep(0);for(int o=0;o<nor;o++)sweep(1);}}
  double u;pl+=plaq(&u);p12+=u;smear(ns,al);
  for(int o=0;o<(sym?2:1);o++){ /* o=0: loop around 2, mode along 1; o=1 exchanged */
   int along=o?1:0,wind=o?0:1;
   memset(fr,0,2*T*sizeof(double));double q2=0;
   for(int d=0;d<W;d++)for(int e=0;e<T;e++)for(int a=0;a<n[along];a++){
     int x=o?idx(0,a,e,d):idx(a,0,e,d);Q g=S[wind][x];int y=x;for(int b=1;b<n[wind];b++){y=up[wind][y];g=mul(g,S[wind][y]);}
     double j=(a==0)?n[along]:a,ph=M_PI*j/n[along];if(!twist)ph=0;
     fr[2*e]+=cos(ph)*g.a[0];fr[2*e+1]+=sin(ph)*g.a[0];q2+=g.a[0]*g.a[0];}
   double nn=(double)n[along]*W;double sr=0,si=0;for(int e=0;e<T;e++){fr[2*e]/=nn;fr[2*e+1]/=nn;sr+=fr[2*e];si+=fr[2*e+1];}
   sr/=T;si/=T;double f=sym?0.5:1.0;m2+=f*(sr*sr+si*si);aq+=f*q2/(nn*T);
   for(int t=0;t<nt;t++){double z=0;for(int e=0;e<T;e++){int g=(e+t)%T;z+=fr[2*e]*fr[2*g]+fr[2*e+1]*fr[2*g+1];}C[t]+=f*z/T;}
  }
  cnt++;
  if(cnt==per){fprintf(fo,"%d %.8f %.8f %.8e %.8e",blk++,pl/cnt,p12/cnt,aq/cnt,m2/cnt);for(int t=0;t<nt;t++){fprintf(fo," %.8e",C[t]/cnt);C[t]=0;}fprintf(fo,"\n");fflush(fo);m2=pl=p12=aq=0;cnt=0;}
 }
 if(ntry>0)fprintf(fo,"# acceptance of quadratic links %.4f\n",nacc/ntry);
 fclose(fo);return 0;}
