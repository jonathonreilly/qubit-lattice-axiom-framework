/* Checks for Theorem 6 (c).
   1. The local Ward identity (6.3) and one second iterate, on a small frustrated SU(2) spin system with pins (Monte Carlo).
   2. The geometry of the growing regions: disjoint balls, size bound, count of boundary bonds.
   Build: cc -O2 -o build/cci check_charged_iteration.c -lm ; run: build/cci seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t st[2];
static uint64_t nx(void){uint64_t s1=st[0],s0=st[1];uint64_t r=s0+s1;st[0]=s0;s1^=s1<<23;st[1]=s1^s0^(s1>>18)^(s0>>5);return r;}
static double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static double Ga(void){return sqrt(-2*log(U()))*cos(2*M_PI*U());}
static Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static double dot(Q p,Q q){return p.a*q.a+p.b*q.b+p.c*q.c+p.d*q.d;}
static Q haar(void){Q q={Ga(),Ga(),Ga(),Ga()};double n=1/sqrt(dot(q,q));q.a*=n;q.b*=n;q.c*=n;q.d*=n;return q;}
static Q A[6],pin[3],B;static double beta=1.3;
static double F(Q s){double t=dot(s,B);return 0.7*t+0.5*(t*t*t-0.5*t);}
static double J(Q X,Q sx,Q sy,int k){return beta*dot(mul(X,sx),mul(sy,A[k]));}
static double w(Q sx,Q sy,int k){return beta*dot(sx,mul(sy,A[k]));}
typedef struct {double s,w,s2;} Acc;
static double W1=0;
static void ward(long n){
  for(int i=0;i<6;i++)A[i]=haar(); for(int i=0;i<3;i++)pin[i]=haar(); B=haar();
  double sw=0,sF=0,sF2=0,s1=0,s12=0,sb=0,sb2=0,s2=0,s22=0,wF=0,w1=0,wb=0,w2=0,mx=0; (void)W1;
  for(long i=0;i<n;i++){
    Q s0=haar(),t1=haar(),t2=haar();
    double W=exp(w(s0,t1,0)+w(t1,t2,1)+w(s0,t2,2)+w(s0,pin[0],3)+w(t1,pin[1],4)+w(t2,pin[2],5));
    double f=F(s0);
    Q g=haar();double th=acos(g.a),sn=sin(th),t=U();Q X={0,th*g.b/sn,th*g.c/sn,th*g.d/sn};
    Q R={cos(t*th),sin(t*th)*g.b/sn,sin(t*th)*g.c/sn,sin(t*th)*g.d/sn};
    double fr=F(mul(R,s0));
    double j1=J(X,s0,t1,0); double q=fabs(j1)/(2*th*beta/2); if(q>mx)mx=q;
    double b1=fr*j1, e1=b1+fr*(J(X,s0,t2,2)+J(X,s0,pin[0],3));
    Q g2=haar();double th2=acos(g2.a),sn2=sin(th2),tt=U();Q X2={0,th2*g2.b/sn2,th2*g2.c/sn2,th2*g2.d/sn2};
    Q R2={cos(tt*th2),sin(tt*th2)*g2.b/sn2,sin(tt*th2)*g2.c/sn2,sin(tt*th2)*g2.d/sn2};
    Q s0r=mul(R2,s0),t1r=mul(R2,t1);
    double fb=F(mul(R,s0r))*J(X,s0r,t1r,0);
    double e2=fb*(J(X2,s0,t2,2)+J(X2,s0,pin[0],3)+J(X2,t1,t2,1)+J(X2,t1,pin[1],4));
    sw+=W; wF+=W*f; w1+=W*e1; wb+=W*b1; w2+=W*e2;
    sF2+=W*W*f*f; s12+=W*W*e1*e1; sb2+=W*W*b1*b1; s22+=W*W*e2*e2;
    (void)sF;(void)s1;(void)sb;(void)s2;
  }
  printf("(6.3): E[F]=%+.5f +- %.5f  sum_b E[F_b]=%+.5f +- %.5f | iterate: E[F_b1]=%+.5f +- %.5f  sum_b2 E[F_b1b2]=%+.5f +- %.5f | max|J|/(|X|bh)=%.5f\n",
   wF/sw,sqrt(sF2)/sw,w1/sw,sqrt(s12)/sw,wb/sw,sqrt(sb2)/sw,w2/sw,sqrt(s22)/sw,mx);
}
/* ---- geometry ---- */
#define EXT 460
static unsigned char G[2*EXT+1][2*EXT+1];
static int dst(int ax,int ay,int bx,int by){int u=abs(ax-bx),v=abs(ay-by);return u>v?u:v;}
static int geometry(double rho,int N0,int steps,int mode,double*wr,double*ws){
  int kx[32]={0},ky[32]={0};double D[32];D[0]=16*N0;int ok=1;
  int cap=4*(2*EXT+1)*(2*EXT+1)/4; int*yx=malloc(sizeof(int)*cap),*yy=malloc(sizeof(int)*cap),*yd=malloc(sizeof(int)*cap);
  for(int n=0;n<steps;n++){
    memset(G,0,sizeof G);int ext=0;
    for(int j=0;j<=n;j++){double s=fmax(D[j]/2,rho*(n+1-j));int si=(int)floor(s);
      for(int x=kx[j]-si;x<=kx[j]+si;x++)for(int y=ky[j]-si;y<=ky[j]+si;y++)G[x+EXT][y+EXT]=1;
      int e=dst(kx[j],ky[j],0,0)+si;if(e>ext)ext=e;}
    if(ext>16*N0+(2*rho+2)*(n+1))ok=0;
    int m=0;double S=0;int dmin=1<<30;
    static const int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1};
    for(int x=-ext-1;x<=ext+1;x++)for(int y=-ext-1;y<=ext+1;y++)if(!G[x+EXT][y+EXT])for(int q=0;q<4;q++)
      if(abs(x+dx[q])<=EXT&&abs(y+dy[q])<=EXT&&G[x+dx[q]+EXT][y+dy[q]+EXT]){int d=1<<30;for(int j=0;j<=n;j++){int e=dst(x,y,kx[j],ky[j]);if(e<d)d=e;}
        yx[m]=x;yy[m]=y;yd[m]=d;m++;S+=pow(d/8.0,-4);if(d<dmin)dmin=d;}
    double bound=32.0*4096*2/(rho*rho);if(S/bound>*ws)*ws=S/bound;
    int pick=0,md=mode==3?(int)(U()*3):mode;
    if(md==0)pick=(int)(U()*m);
    else if(md==1){do pick=(int)(U()*m);while(yd[pick]!=dmin);}
    else {int best=-1;for(int i=0;i<m;i++){int v=dst(yx[i],yy[i],0,0)+yd[i];if(v>best){best=v;pick=i;}}}
    kx[n+1]=yx[pick];ky[n+1]=yy[pick];D[n+1]=yd[pick];
  }
  for(int i=1;i<=steps;i++){double r=D[i]/8;int a=dst(kx[i],ky[i],0,0);
    if(a-r<=N0||r<2||a+r>16*N0+(2*rho+2)*i)ok=0;
    for(int j=1;j<i;j++){double q=(r+D[j]/8)/dst(kx[i],ky[i],kx[j],ky[j]);if(q>*wr)*wr=q;}}
  free(yx);free(yy);free(yd);return ok;
}
int main(int c,char**v){st[0]=c>1?strtoull(v[1],0,10)*0x9E3779B97F4A7C15ULL:12345;st[1]=0xD1B54A32D192ED03ULL;for(int i=0;i<50;i++)nx();
  for(int i=0;i<4;i++)ward(30000000L);
  const char*nm[4]={"random","nearest","farthest","mixed"};
  for(int mode=0;mode<4;mode++){double wr=0,ws=0;int ok=1;for(int rep=0;rep<12;rep++)for(int a=0;a<2;a++)for(int b=0;b<2;b++)ok&=geometry(a?21:16,b?5:2,9,mode,&wr,&ws);
    printf("geometry %-8s: conditions hold: %s | max (r_i+r_j)/|k_i-k_j| = %.4f (claimed < 0.375) | boundary sum / claimed bound <= %.4f\n",nm[mode],ok?"yes":"NO",wr,ws);}
  return 0;}
