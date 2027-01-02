/* cheaper DP: only cubes b^3 -> h^3 in three single-side steps, then time; same two rules as dp.c */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int A,N; static double *U; 
static double solvex(int a,int b,int h,double y){ double R=h*log1p(y); double r=(double)b/a; if(b<=a) return 1e9; if(R>=(b-a)*log(2.0)) return 1e9; double lo=0,hi=1; for(int it=0;it<55;it++){double x=0.5*(lo+hi); double f=b*log1p(x)-a*log1p(pow(x,r)); if(f<=R) lo=x; else hi=x;} return hi; }
#define V(a,b) U[(long)(a)*(N+1)+(b)]
static double phi(int D){ /* from cubes: use best b<=... for mixed boxes */
  double s1=V(D,D),s4=V(D,2*D); double s2=1e9,s3=1e9; 
  for(int b=D+1;b<=2*D;b++){ if(V(D,b)>=1)continue; double y=V(D,b); double z=solvex(D,b,2*D,y); if(b==2*D)z=y; if(z<s2)s2=z; if(z<1){double w=solvex(D,b,2*D,z); if(b==2*D)w=y; if(w<s3)s3=w;} }
  if(s1<1&&s2<1&&s3<1&&s4<1) return 16*log1p(s1)+8*log1p(s2)+4*log1p(s3)+2*log1p(s4); return 1e9; }
static int run(int a0,int s0,double x0,int verbose){ for(long i=0;i<(long)(A+1)*(N+1);i++)U[i]=1e9;
  int first=0; for(int a=a0;a<=A;a++){ for(int h=s0;h<=N;h++){ double best=1e9; if(a==a0&&h==s0)best=x0; if(a>a0&&V(a-1,h)<1){double w=pow(V(a-1,h),(double)a/(a-1)); if(w<best)best=w;}
     for(int b=(a+1>s0?a+1:s0);b<h;b++){ double y=V(a,b); if(y>=1)continue; double q=(double)h/b; if(best<1&& q*q*q*log1p(y)>best*1.0000001)continue; double x=y; int k; for(k=0;k<3&&x<1;k++)x=solvex(a,b,h,x); if(k==3&&x<best)best=x; }
     V(a,h)=best; }
     }
  for(int D=a0>s0?a0:s0;D<=A;D++){double p=phi(D); if(p<=0.01&&!first)first=D; if(first&&p>0.01)printf("  FAIL again D=%d %.4g\n",D,p); if(first&&(D%8==0||D==first))printf("  D=%d Phi<=%.4g\n",D,p); }
  return first; }
int main(int c,char**v){ A=atoi(v[1]); N=2*A; U=malloc(sizeof(double)*(A+1)*(N+1)); int a0=atoi(v[2]),s0=atoi(v[3]);
  for(int i=4;i<c;i++){ double x0=atof(v[i]); int f=run(a0,s0,x0,0); printf("start S(%d;%d^3)<=%g : first D (<=%d) = %d ; S(16;32^3)<=%.4g S(32;64^3)<=%.4g\n",a0,s0,x0,A,f, A>=16?V(16,32):0, A>=32?V(32,64):0); fflush(stdout);} }
