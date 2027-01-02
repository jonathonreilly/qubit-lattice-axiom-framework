// SU(2), box Ls x Ls x T x T, couplings: plane (01) bL, mixed planes bM, plane (23) bT. Heat bath + overrelaxation, no cluster update.
// S_p = mean of (1/2) tr U_p over the (0,1) plane for every transverse plaquette p (site xperp). Prints the Binder ratio of S_p.
// usage: sheetflip Ls T bL bM bT ntherm nmeas seed nor cold
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rn(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}for(int i=0;i<50;i++)nx();}
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r;r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;r.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;r.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;r.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
int V,ext[4];int *up,*dn;Q *U;double B[4][4];
static void sweep(int nor){
  for(int pass=0;pass<=nor;pass++)
  for(int mu=0;mu<4;mu++)for(int x=0;x<V;x++){
    Q W={0,0,0,0};
    for(int nu=0;nu<4;nu++)if(nu!=mu&&B[mu][nu]!=0){
      double b=B[mu][nu];
      int xm=up[4*x+mu],xn=up[4*x+nu],xd=dn[4*x+nu],xmd=dn[4*xm+nu];
      Q t=mul(mul(U[4*xm+nu],dag(U[4*xn+mu])),dag(U[4*x+nu]));
      Q r=mul(mul(dag(U[4*xmd+nu]),dag(U[4*xd+mu])),U[4*xd+nu]);
      W.a+=b*(t.a+r.a);W.b+=b*(t.b+r.b);W.c+=b*(t.c+r.c);W.d+=b*(t.d+r.d);
    }
    double k=sqrt(W.a*W.a+W.b*W.b+W.c*W.c+W.d*W.d);
    if(k<1e-14)continue;
    Q w={W.a/k,W.b/k,W.c/k,W.d/k};
    if(pass>0){Q wd=dag(w);U[4*x+mu]=mul(mul(wd,dag(U[4*x+mu])),wd);continue;}
    double h0;
    if(k<1.5){do{double r=rn();h0=1+log(r+(1-r)*exp(-2*k))/k;}while(rn()>sqrt(fmax(0,1-h0*h0)));}
    else{double d;for(;;){double r1=rn(),r2=rn(),r3=rn(),r4=rn();double c=cos(2*M_PI*r2);d=-(log(r1)+c*c*log(r3))/k;if(r4*r4<=1-0.5*d)break;}h0=1-d;}
    double st=sqrt(fmax(0,1-h0*h0)),z=2*rn()-1,ph=2*M_PI*rn(),q=sqrt(1-z*z);
    Q h={h0,st*q*cos(ph),st*q*sin(ph),st*z};
    U[4*x+mu]=mul(h,dag(w));
  }
  for(int i=0;i<4*V;i++){Q*q=&U[i];double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}
}
int main(int c,char**v){
  int Ls=atoi(v[1]),T=atoi(v[2]);double bL=atof(v[3]),bM=atof(v[4]),bT=atof(v[5]);long nt=atol(v[6]),nm=atol(v[7]);seed(atoll(v[8]));int nor=atoi(v[9]),cold=atoi(v[10]);
  ext[0]=ext[1]=Ls;ext[2]=ext[3]=T;V=Ls*Ls*T*T;up=malloc(16*V);dn=malloc(16*V);U=malloc(sizeof(Q)*4*V);
  int st[4]={1,Ls,Ls*Ls,Ls*Ls*T};
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){int L=ext[m],xx=(x/st[m])%L;up[4*x+m]=x+(((xx+1)%L)-xx)*st[m];dn[4*x+m]=x+(((xx+L-1)%L)-xx)*st[m];}
  for(int m=0;m<4;m++)for(int n=0;n<4;n++)B[m][n]=bM;B[0][1]=B[1][0]=bL;B[2][3]=B[3][2]=bT;
  for(int i=0;i<4*V;i++){Q q={1,0,0,0};if(!cold){double n;do{q.a=2*rn()-1;q.b=2*rn()-1;q.c=2*rn()-1;q.d=2*rn()-1;n=q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d;}while(n>1||n<1e-3);n=1/sqrt(n);q.a*=n;q.b*=n;q.c*=n;q.d*=n;}U[i]=q;}
  for(long i=0;i<nt;i++)sweep(nor);
  enum{NB=20};double m2[NB]={0},m4[NB]={0},ma[NB]={0};long per=nm/NB;int P=T*T,A=Ls*Ls;
  for(int b=0;b<NB;b++){for(long i=0;i<per;i++){sweep(nor);
      for(int p=0;p<P;p++){double S=0;for(int y=0;y<A;y++){int x=p*A+y,xm=up[4*x+2],xn=up[4*x+3];S+=mul(mul(U[4*x+2],U[4*xm+3]),mul(dag(U[4*xn+2]),dag(U[4*x+3]))).a;}
        S/=A;m2[b]+=S*S;m4[b]+=S*S*S*S;ma[b]+=fabs(S);}}
    double n=(double)per*P;m2[b]/=n;m4[b]/=n;ma[b]/=n;}
  double a2=0,a4=0,aa=0;for(int b=0;b<NB;b++){a2+=m2[b]/NB;a4+=m4[b]/NB;aa+=ma[b]/NB;}
  double G=1-a4/(3*a2*a2),jk=0,ja=0;for(int b=0;b<NB;b++){double x2=(NB*a2-m2[b])/(NB-1),x4=(NB*a4-m4[b])/(NB-1);double g=1-x4/(3*x2*x2);jk+=(g-G)*(g-G);ja+=pow((NB*aa-ma[b])/(NB-1)-aa,2);}
  printf("Ls %d T %d bL %g bM %g bT %g cold %d | Binder %.4f (%.4f)  <|S|> %.4f (%.4f)\n",Ls,T,bL,bM,bT,cold,G,sqrt(jk*(NB-1)/NB),aa,sqrt(ja*(NB-1)/NB));
  return 0;}
