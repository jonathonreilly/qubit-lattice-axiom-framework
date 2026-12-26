/* Referee L: the flow (iii) of "A sharper step that keeps two partition functions" (section 4.4).
   cap at (a(b);b^3): x = exp(-z a(b)/b), a(b) = floor((8b+11)/14).
   one turn: f_{b/a}(y) = ((b+1)/b) f_{(b+1)/a}(x);  three turns; then z' = -((b+1)/a) log y3.
   Own code, double precision with expm1/log1p, Newton + bisection. */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
static double fr(double r,double lx){ /* f_r(x), x=exp(lx) */ return log1p(exp(lx))-log1p(exp(r*lx))/r; }
static double inv(double r,double t){ /* solve f_r(exp(l)) = t, return l ; NAN if t>=f_r(1) */
  double top=log(2.0)*(1-1/r); if(t>=top) return NAN;
  double lo=log(t)-1e-3, hi=0; /* f_r(x)<=x so x>=t */
  lo=log(t)-1.0;
  for(int i=0;i<200;i++){double m=0.5*(lo+hi); if(fr(r,m)>=t) hi=m; else lo=m; if(hi-lo<1e-17*fabs(hi)) break;}
  /* polish by Newton in l */
  double l=0.5*(lo+hi);
  for(int i=0;i<3;i++){ double e=exp(l),er=exp(r*l); double d=e/(1+e)-er/(1+er); l-= (fr(r,l)-t)/d; }
  return l;}
static long aa(long b){return (8*b+11)/14;}
static double step(long b,double z){ /* returns z' */
  double a=aa(b); double lx=-z*a/b; double r=b/a, r1=(b+1)/a;
  for(int k=0;k<3;k++){ double t=((b+1.0)/b)*fr(r1,lx); lx=inv(r,t); if(isnan(lx)) return NAN; }
  return -((b+1)/a)*lx;}
int main(){
  double z0=-2*log(0.0331);
  printf("z0 = -2 log 0.0331 = %.8f ; f_2(0.0331) = %.8f (must exceed 0.032)\n",z0,fr(2,log(0.0331)));
  double mn=1e9; long mb=0,me=0;
  for(long e=24;e<=96;e+=2){ double z=z0; for(long b=e;b<96;b++){ z=step(b,z); if(z<mn){mn=z;mb=b+1;me=e;} } if(e==24||e==94||e==60) printf("enter at b=%ld: z at 96 = %.8f\n",e,z); }
  printf("min z over all even entries 24..96 up to b=96: %.8f at b=%ld (entry %ld)\n",mn,mb,me);
  /* entries at b<24 */
  for(long e=4;e<24;e+=2){ double z=z0,m=z0; for(long b=e;b<96;b++){ z=step(b,z); if(!(z>=0)){break;} if(z<m)m=z; } printf("   entry b=%ld (n=%ld): min z %.6f, z at 96 %.6f\n",e,e/2,m,z);}
  /* step inequality for b>=96, all z>=6.815 */
  double worst=1e9; long wb=0; double wz=0;
  for(long b=96;b<=3000;b++) for(int i=0;i<=400;i++){ double z=6.815*exp(i*0.01); double g=(step(b,z)-6.81-(1+1.0/b)*(z-6.81))*b; if(g<worst){worst=g;wb=b;wz=z;} }
  printf("b in [96,3000], z in [6.815, 372]: min of b*(z' - bound) = %.6f at b=%ld z=%.4f\n",worst,wb,wz);
  double bs[]={3001,5000,9999,1e4,3e4,1e5,1000003,1e7,1e8};
  for(int j=0;j<9;j++) for(int off=0;off<14;off++){ long b=(long)bs[j]+off; double w=1e9,wz2=0; for(int i=0;i<=400;i++){ double z=6.815*exp(i*0.01); double g=(step(b,z)-6.81-(1+1.0/b)*(z-6.81))*b; if(g<w){w=g;wz2=z;} } if(off==0||w<0.0075) printf("b=%ld  min margin*b %.6f at z=%.4f\n",b,w,wz2);}
  return 0;}
