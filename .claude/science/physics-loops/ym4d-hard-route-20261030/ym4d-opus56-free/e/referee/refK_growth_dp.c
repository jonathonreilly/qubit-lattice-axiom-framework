/* Referee K. My own search for routes for Proposition G (written before opening growth_certificate.py).
   State: a pair (a,b), a<b, integers, with an upper cap y for S(a d; B clipped at b d).
   Step (a,b)->(a2,b2), a<=a2, b<=b2, a2<b2:
      three times: X = smallest solution in (0,1) of  b log(1+X) - a log(1+X^(b/a)) = b2 log(1+y)   (only if b2>b)
      then y2 = X^(a2/a).
   All maps are increasing in y, so the least cap at (a2,b2) over all routes is found by dynamic programming.
   Final: doubling tail from (a,b,y): X=2.1^3 y, need 2.1(1-X/2-X^(b/a-1))>2, limit rate = (-log y - 6 log 2.1)/a.
   Floating point only: a guide; the certificate is refK_growth_exact.py. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 260
static double cap[NM+1][NM+1];
static int pa[NM+1][NM+1], pb[NM+1][NM+1];
static double f(double X,double a,double b){ return b*log1p(X)-a*log1p(pow(X,b/a)); }
/* returns >1 if impossible */
static double G(double y,double a,double b,double h){
  double rhs=h*log1p(y);
  if(rhs>=(b-a)*log(2.0)) return 2.0;
  /* Newton from the left: f is increasing; find root by bracketing + Newton */
  double lo=y, hi=1.0, X=y*h/b*1.05; if(X>=1) X=0.5*(lo+hi);
  for(int it=0;it<100;it++){
    double v=f(X,a,b)-rhs;
    if(v>0) hi=X; else lo=X;
    double d=b*(1-pow(X,b/a-1))/((1+X)*(1+pow(X,b/a)));
    double Xn=X-v/d;
    if(!(Xn>lo&&Xn<hi)) Xn=0.5*(lo+hi);
    if(fabs(Xn-X)<1e-15*X){X=Xn;break;}
    X=Xn;
  }
  return X*(1+1e-13);
}
static double step3(double y,int a,int b,int h){
  if(h==b) return y;
  double X=y;
  for(int i=0;i<3;i++){ X=G(X,a,b,h); if(X>=1) return 2.0; }
  return X;
}
static double tailrate(double y,int a,int b){
  double X=2.1*2.1*2.1*y;
  if(X>=1) return -1;
  if(2.1*(1-X/2-pow(X,(double)b/a-1))<=2) return -1;
  return (-log(y)-6*log(2.1))/a;
}
int main(int argc,char**argv){
  int a0=atoi(argv[1]), b0=atoi(argv[2]); double y0=atof(argv[3]); int N=atoi(argv[4]); int verbose=argc>5?atoi(argv[5]):1;
  if(N>NM) N=NM;
  for(int a=0;a<=N;a++)for(int b=0;b<=N;b++){cap[a][b]=9;}
  cap[a0][b0]=y0; pa[a0][b0]=pb[a0][b0]=0;
  /* forward DP: process pairs in the order b, then a (every predecessor has b<=b2, a<=a2) */
  double best=-1; int ba=0,bb=0;
  for(int b=b0;b<=N;b++)for(int a=a0;a<b;a++){
    double y=cap[a][b]; if(y>=1) continue;
    double tr=tailrate(y,a,b); if(tr>best){best=tr;ba=a;bb=b;}
    for(int h=b;h<=N&&h<=2*b+2;h++){
      double X=step3(y,a,b,h); if(X>=1) break;
      for(int t=a;t<h&&t<=2*a+2;t++){
        if(t==a&&h==b) continue;
        double y2=pow(X,(double)t/a);
        if(y2<cap[t][h]*(1-1e-12)){cap[t][h]=y2;pa[t][h]=a;pb[t][h]=b;}
      }
    }
  }
  printf("start (%d,%d) y0=%.6g N=%d: best limit rate %.5f at end (%d,%d) cap %.4e\n",a0,b0,y0,N,best,ba,bb,ba?cap[ba][bb]:0.0);
  if(verbose&&best>0){
    int ra[400],rb[400],n=0,a=ba,b=bb;
    while(a){ra[n]=a;rb[n]=b;n++;int x=pa[a][b],z=pb[a][b];a=x;b=z;}
    double mn=9; for(int i=n-1;i>=0;i--){double y=cap[ra[i]][rb[i]];double r=-log(y)/ra[i]; if(r<mn)mn=r; if(verbose>1)printf("  (%d,%d) %.4e rate %.4f\n",ra[i],rb[i],y,r);}
    printf("  route length %d, least stage rate %.5f, so min over all stages and doublings %.5f\n  ROUTE",n,mn,mn<best?mn:best);
    for(int i=n-1;i>=0;i--)printf(" %d,%d",ra[i],rb[i]);
    printf("\n");
  }
  return 0;
}
