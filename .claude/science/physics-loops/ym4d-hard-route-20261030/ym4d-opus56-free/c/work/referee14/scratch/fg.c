// exact d=3 lattice gauge theory with finite gauge group on a box (nt;A,B): transfer matrix on gauge fixed slice configurations
// Compares: Z from different directions, twist, Wilson loops, Polyakov correlators with the inequalities C.1, C.5, 1.2, C.6(a), (Cc)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
typedef double complex cd;
static int g, mul[16][16], inv_[16], dl; static cd rep[16][2][2]; static double rch[16]; // rch = Re tr rep/dl used in the action
static int zc, zN; // central element and its order
static void finish(){for(int a=0;a<g;a++)for(int b=0;b<g;b++)if(mul[a][b]==0)inv_[a]=b;
  for(int a=0;a<g;a++){cd t=0;for(int i=0;i<dl;i++)t+=rep[a][i][i];rch[a]=creal(t)/dl;}}
static void cyc(int n,int q,int z){g=n;dl=1;for(int a=0;a<n;a++)for(int b=0;b<n;b++)mul[a][b]=(a+b)%n;for(int a=0;a<n;a++)rep[a][0][0]=cexp(2*M_PI*I*a*q/n);zc=z;zN=1;int t=z;while(t){t=(t+z)%n;zN++;}finish();}
static void order8(int quat){ // Q8 or D4 from 2x2 matrices
  g=8;dl=2; cd A[2][2],B[2][2]; memset(rep,0,sizeof rep);
  if(quat){A[0][0]=I;A[0][1]=0;A[1][0]=0;A[1][1]=-I;B[0][0]=0;B[0][1]=1;B[1][0]=-1;B[1][1]=0;}
  else{A[0][0]=0;A[0][1]=-1;A[1][0]=1;A[1][1]=0;B[0][0]=1;B[0][1]=0;B[1][0]=0;B[1][1]=-1;}
  cd P[2][2]={{1,0},{0,1}}; for(int k=0;k<4;k++){for(int e=0;e<2;e++){for(int i=0;i<2;i++)for(int j=0;j<2;j++)rep[k+4*e][i][j]=e?P[i][0]*B[0][j]+P[i][1]*B[1][j]:P[i][j];}
    cd Q[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)Q[i][j]=P[i][0]*A[0][j]+P[i][1]*A[1][j];memcpy(P,Q,sizeof P);}
  for(int a=0;a<8;a++)for(int b=0;b<8;b++){cd Q[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)Q[i][j]=rep[a][i][0]*rep[b][0][j]+rep[a][i][1]*rep[b][1][j];
    int f=-1;for(int c=0;c<8;c++){double s=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)s+=cabs(Q[i][j]-rep[c][i][j]);if(s<1e-9)f=c;}mul[a][b]=f;}
  zc=-1;for(int c=0;c<8;c++)if(cabs(rep[c][0][0]+1)+cabs(rep[c][1][1]+1)+cabs(rep[c][0][1])<1e-9)zc=c; zN=2;finish();}
static double wt(double b,int u){return exp(-b*(1-rch[u]));}
// slice with sides A (direction a), B (direction b). link a at (x,y): 2*(x+A*y), link b: +1
typedef struct{int A,B,V,L;long M;int tree[64];int fr[64];int nf;}Sl;
static int S(const Sl*s,int x,int y){return (x%s->A)+s->A*(y%s->B);}
static void mkslice(Sl*s,int A,int B){s->A=A;s->B=B;s->V=A*B;s->L=2*A*B;memset(s->tree,0,sizeof s->tree);
  for(int x=0;x+1<A;x++)s->tree[2*S(s,x,0)]=1; for(int x=0;x<A;x++)for(int y=0;y+1<B;y++)s->tree[2*S(s,x,y)+1]=1;
  s->nf=0;for(int l=0;l<s->L;l++)if(!s->tree[l])s->fr[s->nf++]=l; s->M=1;for(int i=0;i<s->nf;i++)s->M*=g;}
static void conf(const Sl*s,long c,int*u){for(int l=0;l<s->L;l++)u[l]=0;for(int i=0;i<s->nf;i++){u[s->fr[i]]=c%g;c/=g;}}
static int plaq(const Sl*s,const int*u,int x,int y){int p=S(s,x,y);int r=mul[u[2*p]][u[2*S(s,x+1,y)+1]];r=mul[r][inv_[u[2*S(s,x,y+1)]]];return mul[r][inv_[u[2*p+1]]];}
// T (gauge fixed), measure 1/M included. bi in-slice, ba, bb temporal couplings. twl: twist z^twl of the in-slice plaquette at (0,0); ins: C_a^ins inserted (links a at x=0 multiplied by z^ins, all y)
static void buildT(const Sl*s,double bi,double ba,double bb,int twl,int ins,double*T){
  long M=s->M;int V=s->V; double wa[16],wb[16],wi[16];for(int u=0;u<g;u++){wa[u]=wt(ba,u);wb[u]=wt(bb,u);wi[u]=wt(bi,u);}
  int zt=0;for(int i=0;i<twl;i++)zt=mul[zt][zc]; int zi=0;for(int i=0;i<ins;i++)zi=mul[zi][zc];
  double*ev=malloc(M*8); int*UU=malloc(M*s->L*sizeof(int));
  for(long c=0;c<M;c++){int*u=UU+c*s->L;conf(s,c,u);double e=1;for(int x=0;x<s->A;x++)for(int y=0;y<s->B;y++){int p=plaq(s,u,x,y);if(x==0&&y==0)p=mul[p][zt];e*=wi[p];}ev[c]=sqrt(e);}
  long GN=1;for(int i=0;i<V;i++)GN*=g; int ab=(dl==1); if(ab)GN/=g; // abelian: global rotation trivial
  memset(T,0,M*M*8);
  for(long h=0;h<GN;h++){int gg[32];long c=h;for(int i=0;i<V;i++){gg[i]=(ab&&i==V-1)?0:c%g;if(!(ab&&i==V-1))c/=g;}
    for(long c2=0;c2<M;c2++){int r[64];const int*u=UU+c2*s->L;
      for(int x=0;x<s->A;x++)for(int y=0;y<s->B;y++){int p=S(s,x,y);int v=u[2*p];if(x==0)v=mul[v][zi];
        r[2*p]=inv_[mul[mul[gg[p]][v]][inv_[gg[S(s,x+1,y)]]]]; r[2*p+1]=inv_[mul[mul[gg[p]][u[2*p+1]]][inv_[gg[S(s,x,y+1)]]]];}
      double base=1;for(int l=0;l<s->L;l++)if(s->tree[l])base*=(l&1?wb:wa)[r[l]];
      // product structure over free links: iterate all c1 by nested expansion
      static double buf[2][1<<21];double*p=buf[0],*q=buf[1];p[0]=base;long sz=1;
      for(int i=0;i<s->nf;i++){int l=s->fr[i];const double*w=(l&1)?wb:wa;for(int a=0;a<g;a++){double f=w[mul[a][r[l]]];for(long j=0;j<sz;j++)q[j+a*sz]=p[j]*f;}sz*=g;double*t=p;p=q;q=t;}
      double*row=T+c2*M;for(long j=0;j<M;j++)row[j]+=p[j];}}
  double nrm=1.0/((double)GN*M);for(long i=0;i<M;i++)for(long j=0;j<M;j++)T[i*M+j]*=nrm*ev[i]*ev[j];
  free(ev);free(UU);} // T[c2][c1]=T(c1,c2)
static void mm(const double*a,const double*b,double*c,long M){cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,M,M,M,1,a,M,b,M,0,c,M);}
static double tr(const double*a,long M){double s=0;for(long i=0;i<M;i++)s+=a[i*M+i];return s;}
static cd loopW(const Sl*s,const int*u,int T,int R){ // rectangle T in a, R in b at (0,0): normalized trace
  int r=0;for(int i=0;i<T;i++)r=mul[r][u[2*S(s,i,0)]];for(int j=0;j<R;j++)r=mul[r][u[2*S(s,T,j)+1]];for(int i=T-1;i>=0;i--)r=mul[r][inv_[u[2*S(s,i,R)]]];for(int j=R-1;j>=0;j--)r=mul[r][inv_[u[2*S(s,0,j)+1]]];
  cd t=0;for(int i=0;i<dl;i++)t+=rep[r][i][i];return t/dl;}
static cd pol(const Sl*s,const int*u,int y){int r=0;for(int i=0;i<s->A;i++)r=mul[r][u[2*S(s,i,y)]];cd t=0;for(int i=0;i<dl;i++)t+=rep[r][i][i];return t/dl;}
static double drnd(){return rand()/(RAND_MAX+1.0);}
#define MX 8
int main(int argc,char**argv){
  const char*nm=argv[1];int ntr=atoi(argv[2]);srand(12345+atoi(argv[3]));
  if(!strcmp(nm,"Z2"))cyc(2,1,1);else if(!strcmp(nm,"Z3"))cyc(3,1,1);else if(!strcmp(nm,"Z4"))cyc(4,1,1);else if(!strcmp(nm,"Z4b"))cyc(4,1,2);else if(!strcmp(nm,"Q8"))order8(1);else order8(0);
  int A=atoi(argv[4]),B=atoi(argv[5]); // directions 0 and 1 of the twisted plane, direction 2 is time here
  Sl s;mkslice(&s,A,B);long M=s.M;int*u=malloc(s.L*sizeof(int));
  double*T=malloc(M*M*8),*Tt=malloc(M*M*8),*P=malloc(M*M*8),*Q=malloc(M*M*8);
  double w5a=0,w5b=0,w1d=0,w1b=0,wcons=0,wCb=0,wmin=1e9,wcpos=1e9;
  for(int t=0;t<ntr;t++){
    double sc=exp(log(0.05)+drnd()*log(60)); double b01=sc*exp(2*drnd()-1),b02=sc*exp(2*drnd()-1),b12=sc*exp(2*drnd()-1);
    buildT(&s,b01,b02,b12,0,0,T);
    int nl=zN-1; double Z[2*MX+1],Ztw[8][2*MX+1]; cd W[2*MX+1][8][8],C[2*MX+1][8];
    memcpy(P,T,M*M*8);
    for(int n=1;n<=MX;n++){ if(n>1){mm(P,T,Q,M);double*x=P;P=Q;Q=x;} Z[n]=tr(P,M);
      for(int a=1;a<A;a++)for(int r=1;2*r<=B;r++)W[n][a][r]=0; for(int r=1;2*r<=B;r++)C[n][r]=0;
      for(long c=0;c<M;c++){conf(&s,c,u);double p=P[c*M+c]/Z[n];for(int a=1;a<A;a++)for(int r=1;2*r<=B;r++)W[n][a][r]+=p*loopW(&s,u,a,r);for(int r=1;2*r<=B;r++)C[n][r]+=p*pol(&s,u,0)*conj(pol(&s,u,r));}}
    for(int l=1;l<=nl;l++){buildT(&s,b01,b02,b12,l,0,Tt);memcpy(P,Tt,M*M*8);for(int n=1;n<=MX;n++){if(n>1){mm(P,Tt,Q,M);double*x=P;P=Q;Q=x;}Ztw[l][n]=tr(P,M);}}
    double o[MX+1],gg[MX+1];
    for(int n=1;n<=MX;n++){double O=0;gg[n]=0;for(int l=1;l<=nl;l++){O+=(Z[n]-Ztw[l][n])/zN;double x=log(Z[n]/Ztw[l][n]);if(x>gg[n])gg[n]=x;if(Ztw[l][n]/Z[n]<wmin)wmin=Ztw[l][n]/Z[n];if(x<-1e-10)printf("NEG g %g\n",x);}o[n]=O/Z[n];
      if(o[n]>gg[n]+1e-12)printf("o>g\n"); if(o[n]<=0.08&&gg[n]>2.2*o[n]+1e-12)printf("g>2.2o\n");
      double pre=(nl==1)?2:3, pb=(nl==1)?4.0*dl*dl/2:3.0*dl*dl; // SU(2)-type: 8 for dl=2,N=2 ; general 3 dl^2. for N=2: (dl^2*2)
      for(int r=1;2*r<=B;r++){double b=pre*pow(o[n],(double)r/B);double v=creal(C[n][r])/b;if(v>w5a&&o[n]>1e-8)w5a=v;if(creal(C[n][r])<wcpos)wcpos=creal(C[n][r]);
        for(int a=1;a<A;a++){double b2=pow(pb,(double)a/A)*pow(o[n],(double)a*r/(A*B));double v2=cabs(W[n][a][r])/b2;if(v2>w5b&&o[n]>1e-8)w5b=v2;}}}
    for(int n=1;4*n<=MX;n++){double d=2*log(Z[n])-log(Z[2*n]);double r=3*gg[2*n]+d;if(r>1e-13&&gg[4*n]/r>w1d)w1d=gg[4*n]/r; // C.1(d)
       double d2=2*log(Z[2*n])-log(Z[4*n]);if(d2>d+1e-11)printf("Cb fails\n");}
    // consistency: direction 0 as time, slice (1,2): only for small slices
    for(int n2=1;n2<=2;n2++){Sl s2;mkslice(&s2,B,n2);if(s2.M>1200)continue;long M2=s2.M;double*X=malloc(M2*M2*8),*Y=malloc(M2*M2*8),*R=malloc(M2*M2*8),*X0;
       // slice directions a=1 (side B), b=2 (side n2); in-slice b12, temporal: (0,1)->b01 , (0,2)->b02
       buildT(&s2,b12,b01,b02,0,0,X);X0=malloc(M2*M2*8);memcpy(X0,X,M2*M2*8);
       for(int i=1;i<A;i++){mm(X,X0,R,M2);double*q=X;X=R;R=q;} // X=T0^A
       double z=tr(X,M2);double e=fabs(z/Z[n2]-1);if(e>wcons)wcons=e;
       // vacuum eigenvalue of T0 -> S_0
       double lam=0;{double*v=malloc(M2*8),*w=malloc(M2*8);for(long i=0;i<M2;i++)v[i]=1;for(int it=0;it<3000;it++){cblas_dgemv(CblasRowMajor,CblasNoTrans,M2,M2,1,X0,M2,v,1,0,w,1);double nn=cblas_dnrm2(M2,w,1);double old=lam;lam=nn/cblas_dnrm2(M2,v,1);for(long i=0;i<M2;i++)v[i]=w[i]/nn;if(it>20&&fabs(lam-old)<1e-15*lam)break;}free(v);free(w);}
       double S0=z/pow(lam,A)-1; if(S0>1e-9){double v=o[n2]/S0;if(v>w1b)w1b=v;}
       for(int l=1;l<=nl;l++){double*Cm=malloc(M2*M2*8);buildT(&s2,b12,b01,b02,0,l,Cm);
         // Tr T0^(A-1) (T0 C^l)
         double zt; if(A==1)zt=tr(Cm,M2);else{memcpy(Y,X0,M2*M2*8);for(int i=2;i<A;i++){mm(Y,X0,R,M2);double*q=Y;Y=R;R=q;}mm(Y,Cm,R,M2);zt=tr(R,M2);}
         e=fabs(zt/Ztw[l][n2]-1);if(e>wcons)wcons=e;free(Cm);}
       free(X);free(Y);free(R);free(X0);}
  }
  printf("%s slice %dx%d (M=%ld) trials %d: consistency of Z,Z^tw between directions %.1e | max ratios: C5a %.3f (min c_R %.2e) C5b %.3f C1d %.3f C1b %.3f | min Z^tw/Z %.3g\n",nm,A,B,M,ntr,wcons,w5a,wcpos,w5b,w1d,w1b,wmin);
  return 0;}
