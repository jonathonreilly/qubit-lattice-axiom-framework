// Z2 gauge theory d=3 exactly via dual Ising sectors. sector sums S_b, b in {0,1}^3 ; Z=1/2 sum S_b ; O_plane(mu nu)=1/2 sum_{b_lambda=1} S_b
// t[lam] = weight of a domain wall plaquette orthogonal to lam (plane mu nu): t[2]=t01, t[1]=t02, t[0]=t12
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
static double lse(double a,double b){if(a<b){double c=a;a=b;b=c;}return b<-1e299?a:a+log1p(exp(b-a));}
// S_b for box (A,B;nt) weights ta (walls orth. to A-direction), tb, tt. returns log S for F-insertion 0/1. all by eigen-decomposition of symmetric T in F=+1 and F=-1 sectors
#define NTM 12
static void sect(int A,int B,double ta,double tb,double tt,int ba,int bb,const int*nts,int nn,double*L0,double*L1){
  int V=A*B;long M=1L<<(V-1); // fix parity sectors: basis |s>+-|Fs>, s with top bit 0
  double*D=malloc(M*8);double lta=log(ta),ltb=log(tb);
  for(long s=0;s<M;s++){int na=0,nb=0;for(int y=0;y<B;y++)for(int x=0;x<A;x++){int i=x+A*y;int si=(s>>i)&1;int j=(x+1)%A+A*y;int d=si^((s>>j)&1);if(x==A-1)d^=ba;na+=d;j=x+A*((y+1)%B);d=si^((s>>j)&1);if(y==B-1)d^=bb;nb+=d;}D[s]=exp(0.5*(na*lta+nb*ltb));}
  double pw[32];pw[0]=1;for(int i=1;i<=V;i++)pw[i]=pw[i-1]*tt;
  for(int i=0;i<nn;i++){L0[i]=L1[i]=0;}
  double*ev[2];
  for(int f=0;f<2;f++){double*H=malloc(M*M*8);double sg=f?-1:1;
    for(long s=0;s<M;s++)for(long r=0;r<M;r++){int d=__builtin_popcountl(s^r);H[s*M+r]=D[s]*D[r]*(pw[d]+sg*pw[V-d]);}
    ev[f]=malloc(M*8);__LAPACK_int n=M,lw=-1,info;double q;dsyev_("N","U",&n,H,&n,ev[f],&q,&lw,&info);lw=(int)q;double*wk=malloc(lw*8L);dsyev_("N","U",&n,H,&n,ev[f],wk,&lw,&info);free(wk);free(H);}
  for(int i=0;i<nn;i++){double mx=ev[0][M-1];double p=0,m=0;for(long s=M-1;s>=0;s--){double e=ev[0][s]/mx;if(e>0)p+=pow(e,nts[i]);e=ev[1][s]/mx;if(e>0)m+=pow(e,nts[i]);}
    L0[i]=nts[i]*log(mx)+log(p+m);double df=p-m;L1[i]=df>0?nts[i]*log(mx)+log(df):-1e300;}
  free(ev[0]);free(ev[1]);free(D);}
typedef struct{double lZ,o[3];}Box; // o[lam]: odd part for the plane orthogonal to lam
static Box boxt(const int*n,const double*t,int tau);
static Box box(const int*n,const double*t){int tau=2;for(int i=0;i<3;i++)if(n[i]>n[tau])tau=i;return boxt(n,t,tau);}
static Box boxt(const int*n,const double*t,int tau){ int a=(tau+1)%3,b=(tau+2)%3; if(n[a]*n[b]>12){fprintf(stderr,"too big\n");exit(1);}
  double S[2][2][2];for(int x=0;x<2;x++)for(int y=0;y<2;y++)sect(n[a],n[b],t[a],t[b],t[tau],x,y,&n[tau],1,&S[x][y][0],&S[x][y][1]);
  double Z=-1e300,O[3]={-1e300,-1e300,-1e300};for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int f=0;f<2;f++){double s=S[x][y][f];Z=lse(Z,s);if(x)O[a]=lse(O[a],s);if(y)O[b]=lse(O[b],s);if(f)O[tau]=lse(O[tau],s);}
  Box r;r.lZ=Z-log(2);for(int i=0;i<3;i++)r.o[i]=exp(O[i]-Z);return r;}
static double eps(const int*n,const double*t){int m[3]={2*n[0],2*n[1],2*n[2]};double L=box(m,t).lZ,e=-1;for(int i=0;i<3;i++){int k[3]={m[0],m[1],m[2]};k[i]=n[i];double d=2*box(k,t).lZ-L;if(d>e)e=d;}return e;}
static double rnd(){return rand()/(RAND_MAX+1.0);}
int main(int c,char**v){srand(atoi(v[2]));int ntr=atoi(v[3]);
  int bx[][3]={{1,1,1},{1,1,2},{1,2,1},{1,2,2},{1,1,3},{1,1,5},{1,3,3},{1,2,4},{2,1,8},{1,1,20}};int nb=10;
  if(atoi(v[1])==0){ // scan for the test passing in a rigorously deconfined region: 2 sum tanh K <1 with tanh K=(1-t)/(1+t)  (dual Ising disordered)
    for(int b=0;b<nb;b++){if(b==6&&ntr>40)continue;double mn=1e9,mt[3]={0,0,0},iso=0;for(int k=0;k<ntr;k++){double t[3];double s;do{s=0;for(int i=0;i<3;i++){double u=rnd();double th=u*u*0.5;t[i]=(1-th)/(1+th);s+=2*th;}}while(s>=1);double e=eps(bx[b],t);if(e<mn){mn=e;memcpy(mt,t,24);}}
      double lo=0.01,hi=0.99;for(int i=0;i<30;i++){double m=(lo+hi)/2;double t[3]={m,m,m};if(eps(bx[b],t)<=0.01)lo=m;else hi=m;}
      printf("n=(%d,%d,%d): min eps in deconfined region %.3f at t=(%.3f,%.3f,%.3f); isotropic test passes for t<=%.4f (t_c=0.6420)\n",bx[b][0],bx[b][1],bx[b][2],mn,mt[0],mt[1],mt[2],lo);}
  }else{ // check C.4 on actual odd parts, all planes; time direction inside the plane => no cancellation
    double worst=0,floor_=0;int np=0;long nchk=0;char msg[300]="";
    for(int k=0;k<ntr;k++){int b=rand()%6;if(b==4||b==5)b=0;int*n=bx[b];double t[3];for(int i=0;i<3;i++)t[i]=exp(log(1e-3)+rnd()*log(300.0));double e=eps(n,t);if(e>0.01)continue;np++;double q=50*e;
      for(int kk=1;kk<=3;kk++)for(int mm=1;mm<=3;mm++)for(int p=(kk>mm?kk:mm);p<=kk+mm+1;p++)for(int lam=0;lam<3;lam++){int m[3];int x=(lam+1)%3,y=(lam+2)%3;m[x]=n[x]<<kk;m[y]=n[y]<<mm;m[lam]=n[lam]<<p;
        int tau=m[x]>=m[y]?x:y;int o1=(tau+1)%3,o2=(tau+2)%3;if(m[o1]*m[o2]>8)continue;
        double lo=log(boxt(m,t,tau).o[lam]);double lb=log(0.01)+pow(2,kk+mm-1)*log(q);nchk++;double r=exp(lo-lb);if(r>worst){worst=r;sprintf(msg,"n=(%d,%d,%d) lam=%d k=%d m=%d p=%d t=(%.3g,%.3g,%.3g) eps=%.3g o=%.3g bound=%.3g",n[0],n[1],n[2],lam,kk,mm,p,t[0],t[1],t[2],e,exp(lo),exp(lb));}
        }}
    printf("C.4 on exact Z2 theories: test passed %d of %d, %ld boxes checked, worst o/bound = %.3g\n  at %s\n",np,ntr,nchk,worst,msg);}
  return 0;}
