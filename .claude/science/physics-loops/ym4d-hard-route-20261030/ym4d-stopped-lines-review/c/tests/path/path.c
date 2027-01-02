// slope of log Z along the symmetric path: couplings beta e^u on plane 01, beta e^-u on plane 23, beta on the rest
// usage: path group L beta u ntherm nmeas seed nor     group 0 = SU(2), 1 = U(1)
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
int L,V;int *up,*dn;Q *U;double *th;double B[4][4];
static void sweepSU2(int nor){
  for(int pass=0;pass<=nor;pass++)
  for(int mu=0;mu<4;mu++)for(int x=0;x<V;x++){
    Q W={0,0,0,0};
    for(int nu=0;nu<4;nu++)if(nu!=mu){
      double b=B[mu][nu];
      int xm=up[4*x+mu],xn=up[4*x+nu],xd=dn[4*x+nu],xmd=dn[4*xm+nu];
      Q t=mul(mul(U[4*xm+nu],dag(U[4*xn+mu])),dag(U[4*x+nu]));
      Q r=mul(mul(dag(U[4*xmd+nu]),dag(U[4*xd+mu])),U[4*xd+nu]);
      W.a+=b*(t.a+r.a);W.b+=b*(t.b+r.b);W.c+=b*(t.c+r.c);W.d+=b*(t.d+r.d);
    }
    double k=sqrt(W.a*W.a+W.b*W.b+W.c*W.c+W.d*W.d);
    if(k<1e-14)continue;
    Q w={W.a/k,W.b/k,W.c/k,W.d/k};
    if(pass>0){ // overrelaxation: U -> w^+ U^+ w^+
      Q wd=dag(w);U[4*x+mu]=mul(mul(wd,dag(U[4*x+mu])),wd);continue;}
    // heat bath: U w = h, weight exp(k h0) sqrt(1-h0^2)
    double h0;
    if(k<1.5){ // direct rejection
      do{ double r=rn();h0=1+log(r+(1-r)*exp(-2*k))/k;}while(rn()>sqrt(fmax(0,1-h0*h0)));
    } else {
      double d;
      for(;;){double r1=rn(),r2=rn(),r3=rn(),r4=rn();double c=cos(2*M_PI*r2);d=-(log(r1)+c*c*log(r3))/k;if(r4*r4<=1-0.5*d)break;}
      h0=1-d;
    }
    double st=sqrt(fmax(0,1-h0*h0)),z=2*rn()-1,ph=2*M_PI*rn(),q=sqrt(1-z*z);
    Q h={h0,st*q*cos(ph),st*q*sin(ph),st*z};
    U[4*x+mu]=mul(h,dag(w));
  }
  for(int i=0;i<4*V;i++){Q*q=&U[i];double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}
}
static double step=1.0;static long acc=0,tot=0;
static void sweepU1(int nor){
  for(int pass=0;pass<=nor;pass++)
  for(int mu=0;mu<4;mu++)for(int x=0;x<V;x++){
    double c=0,sn=0;
    for(int nu=0;nu<4;nu++)if(nu!=mu){
      double b=B[mu][nu];
      int xm=up[4*x+mu],xn=up[4*x+nu],xd=dn[4*x+nu],xmd=dn[4*xm+nu];
      double t=th[4*xm+nu]-th[4*xn+mu]-th[4*x+nu],r=-th[4*xmd+nu]-th[4*xd+mu]+th[4*xd+nu];
      c+=b*(cos(t)+cos(r));sn+=b*(sin(t)+sin(r));
    }
    // weight exp(c cos th - sn sin th) = exp(k cos(th+al))
    double k=sqrt(c*c+sn*sn),al=atan2(sn,c);
    if(pass>0){double y=-2*al-th[4*x+mu];th[4*x+mu]=y-2*M_PI*floor(y/(2*M_PI)+0.5);continue;}
    for(int hit=0;hit<3;hit++){double y=th[4*x+mu]+step*(2*rn()-1);tot++;
      double dS=k*(cos(y+al)-cos(th[4*x+mu]+al));if(dS>=0||rn()<exp(dS)){th[4*x+mu]=y;acc++;}}
  }
}
static void meas(int g,double*e){ // e[0]=plane01, e[1]=plane23, e[2]=mixed mean
  e[0]=e[1]=e[2]=0;
  for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){
    int xm=up[4*x+m],xn=up[4*x+n];double p;
    if(g==0){Q t=mul(mul(U[4*x+m],U[4*xm+n]),mul(dag(U[4*xn+m]),dag(U[4*x+n])));p=t.a;}
    else p=cos(th[4*x+m]+th[4*xm+n]-th[4*xn+m]-th[4*x+n]);
    if(m==0&&n==1)e[0]+=p;else if(m==2&&n==3)e[1]+=p;else e[2]+=p/4;
  }
  for(int i=0;i<3;i++)e[i]/=V;
}
int main(int c,char**v){
  int g=atoi(v[1]);L=atoi(v[2]);double beta=atof(v[3]),u=atof(v[4]);long nt=atol(v[5]),nm=atol(v[6]);seed(atoll(v[7]));int nor=atoi(v[8]);
  int cold=c>9?atoi(v[9]):1;
  V=L*L*L*L;up=malloc(16*V);dn=malloc(16*V);U=malloc(sizeof(Q)*4*V);th=calloc(4*V,8);
  int st[4]={1,L,L*L,L*L*L};
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){int xx=(x/st[m])%L;up[4*x+m]=x+(((xx+1)%L)-xx)*st[m];dn[4*x+m]=x+(((xx+L-1)%L)-xx)*st[m];}
  for(int m=0;m<4;m++)for(int n=0;n<4;n++){double b=beta;if((m==0&&n==1)||(m==1&&n==0))b=beta*exp(u);if((m==2&&n==3)||(m==3&&n==2))b=beta*exp(-u);B[m][n]=b;}
  for(int i=0;i<4*V;i++){Q q={1,0,0,0};if(!cold){double n;do{q.a=2*rn()-1;q.b=2*rn()-1;q.c=2*rn()-1;q.d=2*rn()-1;n=q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d;}while(n>1||n<1e-3);n=1/sqrt(n);q.a*=n;q.b*=n;q.c*=n;q.d*=n;th[i]=2*M_PI*rn();}U[i]=q;}
  for(long i=0;i<nt;i++){if(g==0)sweepSU2(nor);else{sweepU1(nor);if(i<nt/2&&i%10==9){double r=(double)acc/tot;step*=r>0.5?1.1:0.9;if(step>M_PI)step=M_PI;acc=tot=0;}}}
  // f = beta e^u e01 - beta e^-u e23 ; second moment for the curvature at u=0
  enum{NB=50};double bf[NB]={0},b0[NB]={0},b1[NB]={0},b2[NB]={0},bq[NB]={0};long per=nm/NB;
  for(int b=0;b<NB;b++){for(long i=0;i<per;i++){double e[3];if(g==0)sweepSU2(nor);else sweepU1(nor);meas(g,e);
     double f=beta*exp(u)*e[0]-beta*exp(-u)*e[1];bf[b]+=f;b0[b]+=e[0];b1[b]+=e[1];b2[b]+=e[2];bq[b]+=f*f;}
     bf[b]/=per;b0[b]/=per;b1[b]/=per;b2[b]/=per;bq[b]/=per;}
  double m[5]={0},q[5]={0};double*A[5]={bf,b0,b1,b2,bq};
  for(int k=0;k<5;k++){for(int b=0;b<NB;b++)m[k]+=A[k][b]/NB;for(int b=0;b<NB;b++)q[k]+=pow(A[k][b]-m[k],2);q[k]=sqrt(q[k]/(NB*(NB-1.0)));}
  printf("g %d L %d beta %.4f u %.3f f %.8f %.8f e01 %.7f %.7f e23 %.7f %.7f em %.7f %.7f f2 %.8f %.8f\n",g,L,beta,u,m[0],q[0],m[1],q[1],m[2],q[2],m[3],q[3],m[4],q[4]);
  return 0;}
