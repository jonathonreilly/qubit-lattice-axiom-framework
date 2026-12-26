// Test T8: wall stiffness H_b(s) on the slab of height T, spatial torus P^3, flat walls (row 2312, inequality (9)).
// SU(2) Wilson weight exp(b sum_p tr(U_p)/2). H = -d^2 log Z/d alpha^2 at alpha = 0, total top holonomy alpha.
// Lift: U_1(t,x) -> U_1(t,x) exp(t phi T), phi = alpha/(P*Tt). For P = Tt = s this is alpha/s^2.
// Estimator per configuration: K - J^2, averaged over 3 directions and 3 colour axes. <J> = 0 by symmetry.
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
static int D=4,P,T,NS,NT,V; static Q *u; static int *up,*dn; static char *fr; static double beta;
static int idx(int *x){int i=x[0];for(int m=1;m<D;m++)i=i*P+x[m];return i;}
static void crd(int i,int *x){for(int m=D-1;m>=1;m--){x[m]=i%P;i/=P;}x[0]=i;}
static void setup(void){NS=P*P*P;NT=T+1;V=NS*NT;u=malloc(sizeof(Q)*V*D);up=malloc(sizeof(int)*V*D);dn=malloc(sizeof(int)*V*D);fr=calloc(V*D,1);
  int x[4],y[4];for(int i=0;i<V;i++){crd(i,x);for(int m=0;m<D;m++){for(int k=0;k<D;k++)y[k]=x[k];
      y[m]=x[m]+1;if(m==0&&y[0]==NT)up[i*D]=-1;else{if(m)y[m]%=P;up[i*D+m]=idx(y);}
      y[m]=x[m]-1;if(m==0&&y[0]<0)dn[i*D]=-1;else{if(m)y[m]=(y[m]+P)%P;dn[i*D+m]=idx(y);} }
    if(x[0]==NT-1)fr[i*D]=2; if(x[0]==0||x[0]==NT-1)for(int m=1;m<D;m++)fr[i*D+m]=1;}
  for(int i=0;i<V*D;i++)u[i]=(Q){1,0,0,0};}
static inline Q stsum(int i,int m){Q A={0,0,0,0};for(int n=0;n<D;n++)if(n!=m){
    int a=up[i*D+m],b=up[i*D+n];
    if(a>=0&&b>=0){Q w=mul(mul(u[a*D+n],con(u[b*D+m])),con(u[i*D+n]));A.a+=w.a;A.b+=w.b;A.c+=w.c;A.d+=w.d;}
    int j=dn[i*D+n];if(j>=0){int e=up[j*D+m];if(e>=0){Q w=mul(mul(con(u[e*D+n]),con(u[j*D+m])),u[j*D+n]);A.a+=w.a;A.b+=w.b;A.c+=w.c;A.d+=w.d;}}}return A;}
static void hb(int i,int m){Q A=stsum(i,m);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d),bk=beta*k,a0;
  for(;;){double r1=U01(),r2=U01(),r3=U01(),r4=U01();double c=cos(2*M_PI*r2);double de=-(log(r1)+c*c*log(r3))/bk;if(r4*r4<=1-0.5*de){a0=1-de;if(a0>=-1)break;}}
  double r=sqrt(fmax(0,1-a0*a0)),ct=2*U01()-1,st=sqrt(1-ct*ct),ph=2*M_PI*U01();Q g={a0,r*st*cos(ph),r*st*sin(ph),r*ct};double ik=1/k;Q Ad={A.a*ik,-A.b*ik,-A.c*ik,-A.d*ik};u[i*D+m]=mul(g,Ad);}
static void orl(int i,int m){Q A=stsum(i,m);double ik=1/sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);Q Ad={A.a*ik,-A.b*ik,-A.c*ik,-A.d*ik};u[i*D+m]=mul(mul(Ad,con(u[i*D+m])),Ad);}
static void sweep(int nor){for(int i=0;i<V;i++)for(int m=0;m<D;m++)if(!fr[i*D+m])hb(i,m);
  for(int o=0;o<nor;o++)for(int i=0;i<V;i++)for(int m=0;m<D;m++)if(!fr[i*D+m])orl(i,m);}
// temporal frame attached to the top wall: V(t,x)=1 for t=1..T-1, all of the time line sits in V(0,x)
static void gfix(void){for(int j=0;j<NS;j++){Q gn={1,0,0,0};static Q *G=0;if(!G)G=malloc(sizeof(Q)*V);if(j==0){}
    G[T*NS+j]=gn;for(int t=T-1;t>=1;t--){gn=mul(gn,con(u[(t*NS+j)*D]));G[t*NS+j]=gn;}G[j]=(Q){1,0,0,0};
    if(j==NS-1){for(int i=0;i<V;i++){int t=i/NS;if(t<T)u[i*D]=mul(mul(G[i],u[i*D]),con(G[up[i*D]]));if(t>0&&t<T)for(int m=1;m<D;m++)u[i*D+m]=mul(mul(G[i],u[i*D+m]),con(G[up[i*D+m]]));}}}}
static void renorm(void){for(int i=0;i<V*D;i++){Q q=u[i];double n=1/sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);u[i]=(Q){q.a*n,q.b*n,q.c*n,q.d*n};}}
static const Q TT[3]={{0,1,0,0},{0,0,1,0},{0,0,0,1}};
// Re(A T_c B) with X = B A: Re(X T_c) = -(component c of X)
static inline double ret(Q X,int c){return c==0?-X.b:c==1?-X.c:-X.d;}
static void meas(double *K,double *J2){double k=0,j2=0;int x[4];
  for(int m=1;m<D;m++){double J[3]={0,0,0},K1[3]={0,0,0};
    for(int i=0;i<V;i++){int t=i/NS; 
      if(t<T){ // electric plaquette V(i) U(up0) V(i+m)^-1 U(i)^-1
        int a=up[i*D],b=up[i*D+m];Q A=mul(u[i*D],u[a*D+m]),B=mul(con(u[b*D]),con(u[i*D+m])),V1=con(u[b*D]),Ui=con(u[i*D+m]);
        Q BA=mul(B,A),W=mul(mul(Ui,A),V1); // Re(A T B)=ret(BA); Re(A V1 T Ui)=ret(Ui A V1)
        double re=BA.a;
        for(int c=0;c<3;c++){J[c]+=(t+1)*ret(BA,c)-t*ret(W,c);
          Q ATB=mul(mul(mul(A,TT[c]),V1),mul(TT[c],Ui));K1[c]+=-((t+1.0)*(t+1.0)+(double)t*t)*re-2.0*t*(t+1.0)*ATB.a;}
      }
      if(t>0&&t<T)for(int n=1;n<D;n++)if(n!=m){ // U_m(i) E U_n(i+m) E^-1 U_m(i+n)^-1 U_n(i)^-1
        int a=up[i*D+m],b=up[i*D+n];Q A=u[i*D+m],B=u[a*D+n],C=mul(con(u[b*D+m]),con(u[i*D+n]));
        Q X1=mul(mul(B,C),A),X2=mul(C,mul(A,B));double re=X1.a;
        for(int c=0;c<3;c++){J[c]+=t*(ret(X1,c)-ret(X2,c));Q Y=mul(mul(mul(A,TT[c]),mul(B,TT[c])),C);K1[c]+=(double)t*t*(-2*re-2*Y.a);}
      } }
    for(int c=0;c<3;c++){k+=K1[c];j2+=J[c]*J[c];} }
  double nn=(double)P*T; *K=-beta*k/9/(nn*nn); *J2=beta*beta*j2/9/(nn*nn);}
int main(int c,char**v){if(c<7){fprintf(stderr,"P T b ntherm nmeas seed [nor] [gap]\n");return 1;}
  P=atoi(v[1]);T=atoi(v[2]);beta=atof(v[3]);int nth=atoi(v[4]);long nm=atol(v[5]);seed(atoi(v[6]));int nor=c>7?atoi(v[7]):2,gap=c>8?atoi(v[8]):1;setup();
  for(int t=0;t<nth;t++)sweep(nor);
  int NB=40;double hb_[40]={0},kb[40]={0};
  for(long t=0;t<nm;t++){for(int g=0;g<gap;g++)sweep(nor);if((t&127)==0)renorm();double K,J2;gfix();meas(&K,&J2);int b=(int)(t*NB/nm);hb_[b]+=K-J2;kb[b]+=K;}
  double per=(double)nm/NB,m=0,m2=0,k=0,k2=0;for(int b=0;b<NB;b++){double h=hb_[b]/per,q=kb[b]/per;m+=h;m2+=h*h;k+=q;k2+=q*q;}
  m/=NB;m2=m2/NB-m*m;k/=NB;k2=k2/NB-k*k;
  printf("P=%d T=%d b=%.3f n=%ld  H=%.6f +- %.6f  K=%.6f +- %.6f  H-b=%.6f\n",P,T,beta,nm,m,sqrt(m2/(NB-1)),k,sqrt(k2/(NB-1)),m-beta);return 0;}
