/* Referee K (GUIDE, floating point): the best start cap of the method of 4.4 when the box is so large that the grid does not matter.
   Pairs (a,b)=(q^i,q^j), q=2^(1/n), start (1,rho).  Dynamic programming over a geometric grid; a step may multiply a and b by at most 2.6. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define M 420
static double cap[M][M];
static double f(double X,double a,double b){return b*log1p(X)-a*log1p(pow(X,b/a));}
static double G(double y,double a,double b,double h){double rhs=h*log1p(y);if(rhs>=(b-a)*log(2.0))return 2;double lo=y,hi=1,X=y*h/b*1.05;if(X>=1)X=0.5*(lo+hi);
 for(int it=0;it<80;it++){double v=f(X,a,b)-rhs;if(v>0)hi=X;else lo=X;double d=b*(1-pow(X,b/a-1))/((1+X)*(1+pow(X,b/a)));double Xn=X-v/d;if(!(Xn>lo&&Xn<hi))Xn=0.5*(lo+hi);if(fabs(Xn-X)<1e-13*X){X=Xn;break;}X=Xn;}return X;}
static int reach(int n,int j0,double y0,int L){
  double q=pow(2.0,1.0/n); int K=(int)(log(2.6)/log(q));
  int mi=L*n; if(mi+j0>=M) mi=M-1-j0; int mj=mi+j0;
  for(int i=0;i<=mi;i++)for(int j=0;j<=mj;j++)cap[i][j]=9;
  cap[0][j0]=y0;
  for(int j=j0;j<=mj;j++)for(int i=0;i<=mi&&i<j;i++){
    double y=cap[i][j]; if(y>=0.9)continue; if(y<1e-4)return 1;     /* small enough: the doubling tail or a few more steps finish */
    double a=1,b=pow(q,j-i);                                         /* only ratios matter */
    for(int h=j;h<=mj&&h<=j+K;h++){double X=y;if(h>j){double H=b*pow(q,h-j);for(int k=0;k<3;k++){X=G(X,a,b,H);if(X>=1)break;}if(X>=1)break;}
      for(int t=i;t<h&&t<=i+K&&t<=mi;t++){if(t==i&&h==j)continue;double y2=pow(X,pow(q,t-i));if(y2<cap[t][h])cap[t][h]=y2;}}
  }
  return 0;}
int main(void){
  struct{const char*s;double r;double lo,hi;}R[4]={{"3/2",1.5,0.006,0.02},{"2",2,0.02,0.06},{"3",3,0.06,0.2},{"4",4,0.1,0.4}};
  for(int n=12;n<=24;n+=6)for(int k=0;k<4;k++){int j0=(int)lround(log2(R[k].r)*n);double lo=R[k].lo,hi=R[k].hi;for(int it=0;it<14;it++){double m=0.5*(lo+hi);if(reach(n,j0,m,9))lo=m;else hi=m;}
    double rr=pow(2.0,(double)j0/n); printf("grid 2^(1/%d): ratio %.4f (wanted %s): largest start cap %.5f  -> loss kappa log(1+s)-log(1+s^kappa) %.5f\n",n,rr,R[k].s,lo,rr*log1p(lo)-log1p(pow(lo,rr)));fflush(stdout);}
  return 0;}
