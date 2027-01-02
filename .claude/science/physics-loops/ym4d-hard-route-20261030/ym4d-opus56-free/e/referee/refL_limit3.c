/* Referee L: direct check that the sharper step works above 0.0641 for large n: start with fold 0.0643 at (n,(2n)^3), go b->b+1 with a(b)=floor(b/1.761). */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
static double fr(double r,double u){return log1p(exp(u))-log1p(exp(r*u))/r;}
static double k(double r,double u){double x=exp(u),q=exp(r*u);return x/(1+x)-q/(1+q);}
static double inv(double r,double t,double u0){double u=u0; for(int i=0;i<60;i++){double d=(t-fr(r,u))/k(r,u); u+=d; if(fabs(d)<1e-16*fabs(u)+1e-17) break;}
  double s=1e-15; while(fr(r,u)<t*(1+2e-16)){u+=s; s*=2; if(s>1e-9){printf("inv failed\n");exit(1);} } return u;}
int main(int argc,char**argv){
  double fold=atof(argv[1]); long n=atol(argv[2]);
  double lo=0,hi=0.2; for(int i=0;i<200;i++){double m=0.5*(lo+hi); if(2*fr(2.0,log(m))<fold) lo=m; else hi=m;} double z=-2*log(hi); printf("fold %.5f n %ld: x0=%.7f z0=%.6f\n",fold,n,hi,z);
  long b=2*n; double zmin=z;
  while(z<20 && z>5 && b<2000000000L){ double a=floor(b/1.76108),r=b/a,r1=(b+1)/a,u=-z/r; for(int j=0;j<3;j++){double t=((b+1.0)/b)*fr(r1,u); u=inv(r,t,u);} double a1=floor((b+1)/1.76108); if(!(a1>=a&&a1<=b)) {printf("time step not admissible\n");return 1;}
    z=-((b+1)/a)*u; b++; if(z<zmin)zmin=z; }
  printf("  stopped at b=%ld (b/2n=%.2f) with z=%.4f, smallest z on the way %.6f, S <= %.3e\n",b,b/(2.0*n),z,zmin,exp(-z/1.76108));
  return 0;}
