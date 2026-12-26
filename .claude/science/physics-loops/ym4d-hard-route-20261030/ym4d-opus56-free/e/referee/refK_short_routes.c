/* Referee K: shortest routes (fewest pairs) that prove a printed line (threshold, rate) of the table; floating point search, exact check afterwards */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 170
#define SM 26
static double cap[SM][NM+1][NM+1]; static short pa[SM][NM+1][NM+1],pb[SM][NM+1][NM+1];
static double f(double X,double a,double b){return b*log1p(X)-a*log1p(pow(X,b/a));}
static double G(double y,double a,double b,double h){double rhs=h*log1p(y);if(rhs>=(b-a)*log(2.0))return 2;double lo=y,hi=1,X=y*h/b*1.05;if(X>=1)X=0.5*(lo+hi);
 for(int it=0;it<80;it++){double v=f(X,a,b)-rhs;if(v>0)hi=X;else lo=X;double d=b*(1-pow(X,b/a-1))/((1+X)*(1+pow(X,b/a)));double Xn=X-v/d;if(!(Xn>lo&&Xn<hi))Xn=0.5*(lo+hi);if(fabs(Xn-X)<1e-14*X){X=Xn;break;}X=Xn;}return X*(1+1e-12);}
static double step3(double y,int a,int b,int h){if(h==b)return y;double X=y;for(int i=0;i<3;i++){X=G(X,a,b,h);if(X>=1)return 2;}return X;}
static double tailrate(double y,int a,int b){double X=9.261*y;if(X>=1)return -1;if(2.1*(1-X/2-pow(X,(double)b/a-1))<=2)return -1;return(-log(y)-6*log(2.1))/a;}
int main(int c,char**v){int a0=atoi(v[1]),b0=atoi(v[2]);double y0=atof(v[3]),r=atof(v[4]);int N=atoi(v[5]);if(N>NM)N=NM;
 for(int s=0;s<SM;s++)for(int a=0;a<=N;a++)for(int b=0;b<=N;b++)cap[s][a][b]=9;
 cap[0][a0][b0]=y0;
 for(int s=0;s<SM;s++){
  double best=-1;int ba=0,bb=0;
  for(int b=b0;b<=N;b++)for(int a=a0;a<b;a++){double y=cap[s][a][b];if(y>=1)continue;double t=tailrate(y,a,b);if(t>best){best=t;ba=a;bb=b;}}
  if(best>=r){int ra[SM+1],rb[SM+1],a=ba,b=bb;for(int k=s;k>=0;k--){ra[k]=a;rb[k]=b;int x=pa[k][a][b],z=pb[k][a][b];a=x;b=z;}
   printf("(%d,%d) y0=%g r=%g: %d pairs, limit rate %.4f\n  ROUTE",a0,b0,y0,r,s+1,best);for(int k=0;k<=s;k++)printf(" %d,%d",ra[k],rb[k]);printf("\n");return 0;}
  if(s+1<SM)for(int b=b0;b<=N;b++)for(int a=a0;a<b;a++){double y=cap[s][a][b];if(y>=1)continue;
   for(int h=b;h<=N&&h<=2*b+2;h++){double X=step3(y,a,b,h);if(X>=1)break;for(int t=a;t<h&&t<=3*a+2;t++){if(t==a&&h==b)continue;if(-log(X)/a<r)continue;double y2=pow(X,(double)t/a);if(y2<cap[s+1][t][h]){cap[s+1][t][h]=y2;pa[s+1][t][h]=a;pb[s+1][t][h]=b;}}}}
 }
 printf("none with %d pairs\n",SM);return 0;}
