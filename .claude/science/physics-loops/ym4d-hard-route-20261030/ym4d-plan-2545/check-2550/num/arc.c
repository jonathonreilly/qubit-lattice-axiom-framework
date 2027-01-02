/* G2(b): SU(2) Wilson arc in 3+1 dimensions with both end rows frozen, display (K2) of the source,
   in temporal gauge: interior rows Y_1..Y_{m-1} and one free site variable g(s) at the far row,
   Y_m(s,i) = g(s) R(s,i) g(s+i)^{-1}.  Own implementation. Heat bath, quaternions.
   Row data x and R: (e) two rows of an equilibrated full torus at the same beta, (h) Haar random, (c) cold.
   Reported per arc: reserve = min over links and unit directions e of  (1-q) + beta Var(e.Y_1)   [bound 1/6],
   and ratios Var(F_v)/(beta |v|^2) for several directions v.                                             */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t S[4];
static uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nx(void){uint64_t r=rotl(S[1]*5,7)*9,t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rotl(S[3],45);return r;}
static double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;S[i]=x^(x>>31);}}
static Q mul(Q x,Q y){Q z={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return z;}
static Q inv(Q x){Q z={x.a,-x.b,-x.c,-x.d};return z;}
static Q add(Q x,Q y){Q z={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return z;}
static double dot(Q x,Q y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
static double nrm(Q x){return sqrt(dot(x,x));}
static Q scal(double t,Q x){Q z={t*x.a,t*x.b,t*x.c,t*x.d};return z;}
static double gauss(void){return sqrt(-2*log(U()))*cos(2*M_PI*U());}
static Q haar(void){Q z={gauss(),gauss(),gauss(),gauss()};return scal(1/nrm(z),z);}
/* sample unit Y with density exp(k h.Y), h unit */
static Q tilt(Q h,double k){
  double u; if(k<1e-12) return haar();
  for(;;){ double x1=-log(U())/k,x2=-log(U())/k,c=cos(2*M_PI*U()); double del=x1*c*c+x2; double r=U(); if(r*r<=1-del/2){u=1-del;break;} }
  double s=sqrt(fmax(0,1-u*u)); double z=2*U()-1,ph=2*M_PI*U(),w=sqrt(1-z*z);
  Q v={u,s*w*cos(ph),s*w*sin(ph),s*z}; /* aligned with 1; rotate 1 to h by left multiplication */
  return mul(v,h);
}
static int Ls,Vs,m; static double beta;
static int *up,*dn; /* up[3*s+i] */
static Q *Y; /* rows 0..m : Y[(k*Vs+s)*3+i] ; row m is recomputed from g,R */
static Q *Rr,*G;
#define L(k,s,i) Y[((k)*Vs+(s))*3+(i)]
static void rowm(int s){for(int i=0;i<3;i++){int sp=up[3*s+i],sm=dn[3*s+i];L(m,s,i)=mul(mul(G[s],Rr[3*s+i]),inv(G[sp]));L(m,sm,i)=mul(mul(G[sm],Rr[3*sm+i]),inv(G[s]));}}
static Q staple(int k,int s,int i){ /* sum over spatial plaquettes: Re(U_i(s) St) , returned as vector dotted with U */
  Q t={0,0,0,0};
  for(int j=0;j<3;j++) if(j!=i){
    int si=up[3*s+i],sj=up[3*s+j],smj=dn[3*s+j],simj=dn[3*si+j];
    /* U_i(s) U_j(s+i) U_i(s+j)^-1 U_j(s)^-1  : vector = inv( U_j(s+i) U_i(s+j)^-1 U_j(s)^-1 ) */
    t=add(t,inv(mul(mul(L(k,si,j),inv(L(k,sj,i))),inv(L(k,s,j)))));
    t=add(t,inv(mul(mul(inv(L(k,simj,j)),inv(L(k,smj,i))),L(k,smj,j))));
  }
  return t;}
static void sweep(void){
  for(int k=1;k<m;k++)for(int s=0;s<Vs;s++)for(int i=0;i<3;i++){
    Q h=add(staple(k,s,i),add(L(k-1,s,i),L(k+1,s,i))); double n=nrm(h); L(k,s,i)= n>1e-14? tilt(scal(1/n,h),beta*n):haar(); }
  for(int s=0;s<Vs;s++){ Q h={0,0,0,0};
    for(int i=0;i<3;i++){int sp=up[3*s+i],sm=dn[3*s+i];
      /* Y_{m-1}(s,i) . g R g'^-1 = g . ( Y g' R^-1 ) */
      h=add(h,mul(mul(L(m-1,s,i),G[sp]),inv(Rr[3*s+i])));
      /* Y_{m-1}(sm,i) . g(sm) R(sm) g^-1 = g . ( Y^-1 g(sm) R(sm) ) */
      h=add(h,mul(mul(inv(L(m-1,sm,i)),G[sm]),Rr[3*sm+i])); }
    double n=nrm(h); G[s]= n>1e-14? tilt(scal(1/n,h),beta*n):haar(); rowm(s);} }
/* full torus to obtain equilibrium rows */
static void equil(int Lt,int sweeps,Q*x,Q*R,int gap){
  int V=Vs*Lt; Q*W=malloc(sizeof(Q)*V*4); for(int l=0;l<4*V;l++){Q o={1,0,0,0};W[l]=o;}
  #define ST(t,s) ((((t)%Lt+Lt)%Lt)*Vs+(s))
  #define NB(t,s,mu,dir) ((mu)<3?((dir)>0?ST(t,up[3*(s)+(mu)]):ST(t,dn[3*(s)+(mu)])):ST((t)+(dir),s))
  for(int sw=0;sw<sweeps;sw++) for(int t=0;t<Lt;t++)for(int s=0;s<Vs;s++)for(int mu=0;mu<4;mu++){
    Q h={0,0,0,0}; int e=ST(t,s);
    for(int nu=0;nu<4;nu++) if(nu!=mu){
      int emu=NB(t,s,mu,1),enu=NB(t,s,nu,1),emn=NB(t,s,nu,-1); int tn=emn/Vs,sn=emn%Vs; int emumn=NB(tn,sn,mu,1);
      h=add(h,inv(mul(mul(W[4*emu+nu],inv(W[4*enu+mu])),inv(W[4*e+nu]))));
      h=add(h,inv(mul(mul(inv(W[4*emumn+nu]),inv(W[4*emn+mu])),W[4*emn+nu]))); }
    double n=nrm(h); W[4*e+mu]= n>1e-14? tilt(scal(1/n,h),beta*n):haar(); }
  double pl=0; long np=0;
  for(int t=0;t<Lt;t++)for(int s=0;s<Vs;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int e=ST(t,s),a=NB(t,s,mu,1),b=NB(t,s,nu,1);Q p=mul(mul(W[4*e+mu],W[4*a+nu]),mul(inv(W[4*b+mu]),inv(W[4*e+nu])));pl+=p.a;np++;}
  printf("  torus %d^3x%d plaquette %.5f\n",Ls,Lt,pl/np);
  for(int s=0;s<Vs;s++)for(int i=0;i<3;i++){x[3*s+i]=W[4*ST(0,s)+i];R[3*s+i]=W[4*ST(gap,s)+i];} free(W);}
static double eigmin3(double A[3][3]){ /* symmetric 3x3 */
  double p1=A[0][1]*A[0][1]+A[0][2]*A[0][2]+A[1][2]*A[1][2],q=(A[0][0]+A[1][1]+A[2][2])/3;
  double p2=(A[0][0]-q)*(A[0][0]-q)+(A[1][1]-q)*(A[1][1]-q)+(A[2][2]-q)*(A[2][2]-q)+2*p1; if(p2<1e-300)return q; double p=sqrt(p2/6);
  double B[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)B[i][j]=(A[i][j]-(i==j?q:0))/p;
  double r=(B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1])-B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])+B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]))/2; if(r<-1)r=-1; if(r>1)r=1;
  double ph=acos(r)/3; return q+2*p*cos(ph+2*M_PI/3);}
int main(int c,char**v){
  Ls=atoi(v[1]);m=atoi(v[2]);beta=atof(v[3]);char mode=v[4][0];int nm=atoi(v[5]);seed(atoi(v[6]));
  Vs=Ls*Ls*Ls;up=malloc(sizeof(int)*3*Vs);dn=malloc(sizeof(int)*3*Vs);
  for(int s=0;s<Vs;s++){int x[3]={s%Ls,(s/Ls)%Ls,s/Ls/Ls};for(int i=0;i<3;i++){int y[3]={x[0],x[1],x[2]};y[i]=(x[i]+1)%Ls;up[3*s+i]=y[0]+Ls*(y[1]+Ls*y[2]);y[i]=(x[i]+Ls-1)%Ls;dn[3*s+i]=y[0]+Ls*(y[1]+Ls*y[2]);}}
  Y=malloc(sizeof(Q)*(m+1)*Vs*3);Rr=malloc(sizeof(Q)*3*Vs);G=malloc(sizeof(Q)*Vs);
  Q one={1,0,0,0};
  if(mode=='e') equil(2*m<4?4:2*m,600,&Y[0],Rr,m);
  else for(int l=0;l<3*Vs;l++){Y[l]= mode=='h'?haar():one;Rr[l]= mode=='h'?haar():one;}
  for(int s=0;s<Vs;s++)G[s]=one; for(int k=1;k<m;k++)for(int l=0;l<3*Vs;l++)Y[k*Vs*3+l]=Y[l]; for(int s=0;s<Vs;s++)rowm(s);
  int NL=3*Vs; for(int t=0;t<nm/10+200;t++)sweep();
  /* tangent frames at x: e_a = x * i_a */
  Q I[3]={{0,1,0,0},{0,0,1,0},{0,0,0,1}}; Q*E=malloc(sizeof(Q)*NL*3); for(int l=0;l<NL;l++)for(int a=0;a<3;a++)E[3*l+a]=mul(I[a],Y[l]);
  /* test directions: 0 uniform colour 1 in direction 0; 1 plane wave k=(1,0,0) polarised along 1 ; 2 random; 3 gauge direction ; 4 random sign one colour */
  enum{ND=5}; double*W[ND]; for(int d=0;d<ND;d++)W[d]=calloc(NL*3,sizeof(double));
  double*om=malloc(sizeof(double)*3*Vs);for(int s=0;s<3*Vs;s++)om[s]=gauss();
  for(int s=0;s<Vs;s++){int x=s%Ls;W[0][3*(3*s+0)+0]=1;W[1][3*(3*s+1)+0]=cos(2*M_PI*x/Ls);for(int i=0;i<3;i++){int l=3*s+i;for(int a=0;a<3;a++)W[2][3*l+a]=gauss();W[4][3*l+0]=U()<.5?-1:1;
     /* gauge: delta x = w(s) x - x w(s+i) */
     Q ws={0,om[3*s],om[3*s+1],om[3*s+2]};int sp=up[3*s+i];Q wp={0,om[3*sp],om[3*sp+1],om[3*sp+2]};Q dl=add(mul(ws,Y[l]),scal(-1,mul(Y[l],wp)));for(int a=0;a<3;a++)W[3][3*l+a]=dot(dl,E[3*l+a]);}}
  double nv[ND];for(int d=0;d<ND;d++){nv[d]=0;for(int j=0;j<3*NL;j++)nv[d]+=W[d][j]*W[d][j];}
  int NB2=20;double*mq=calloc(NL,sizeof(double)),*m1=calloc(3*NL,sizeof(double)),*m2=calloc(9*NL,sizeof(double));
  double fs[ND][20]={{0}},fs2[ND][20]={{0}};int per=nm/NB2;double umax=0,imean=0;long cnt=0;
  for(int b=0;b<NB2;b++)for(int t=0;t<per;t++){sweep();sweep();
    double F[ND]={0};
    for(int l=0;l<NL;l++){Q y=Y[3*Vs+l];mq[l]+=dot(y,Y[l]);double z[3];for(int a=0;a<3;a++){z[a]=dot(y,E[3*l+a]);m1[3*l+a]+=z[a];for(int d=0;d<ND;d++)F[d]+=beta*W[d][3*l+a]*z[a];}
      for(int a=0;a<3;a++)for(int bb=0;bb<3;bb++)m2[9*l+3*a+bb]+=z[a]*z[bb];}
    for(int d=0;d<ND;d++){fs[d][b]+=F[d];fs2[d][b]+=F[d]*F[d];}
    if(t%50==0)for(int s=0;s<Vs;s++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){Q p=mul(mul(L(1,s,i),L(1,up[3*s+i],j)),mul(inv(L(1,up[3*s+j],i)),inv(L(1,s,j))));double im=sqrt(p.b*p.b+p.c*p.c+p.d*p.d);if(im>umax)umax=im;imean+=im;cnt++;}}
  double N=(double)per*NB2,rmin=1e9,rav=0,qav=0;for(int l=0;l<NL;l++){double A[3][3];for(int a=0;a<3;a++)for(int b=0;b<3;b++)A[a][b]=beta*(m2[9*l+3*a+b]/N-m1[3*l+a]/N*m1[3*l+b]/N);double q=mq[l]/N;double e=eigmin3(A);double r=1-q+e;if(r<rmin)rmin=r;rav+=r/NL;qav+=q/NL;}
  printf("  %c beta=%5.1f Ls=%d m=%d: mean q=%.4f  reserve min=%.4f mean=%.4f (bound %.4f)  mean|ImP|=%.3f\n",mode,beta,Ls,m,qav,rmin,rav,1/6.,imean/cnt);
  const char*nm2[ND]={"uniform","wave","random","gauge","signs"};printf("    Var F_v/(beta|v|^2):");
  for(int d=0;d<ND;d++){double mm=0;for(int b=0;b<NB2;b++)mm+=fs[d][b]/N;double e[20],av=0,er=0;for(int b=0;b<NB2;b++){e[b]=(fs2[d][b]/per-2*mm*fs[d][b]/per+mm*mm)/(beta*nv[d]);av+=e[b]/NB2;}for(int b=0;b<NB2;b++)er+=(e[b]-av)*(e[b]-av);er=sqrt(er/NB2/(NB2-1));printf(" %s %.3f(%.3f)",nm2[d],av,er);}
  printf("\n");return 0;}
