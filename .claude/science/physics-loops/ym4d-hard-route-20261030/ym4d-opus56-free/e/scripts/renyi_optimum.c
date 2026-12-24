// Best thresholds of the two-measurement (Renyi) comparison of run 2456, (2038)-(2040), sizes treated as real numbers.
// State: aspect r = b/a, cap x with D_b(a;(b)^3) <= f_r(x), f_r(x) = log(1+x) - log(1+x^r)/r.
// Move: three sides b -> q b (f_r(y) = q f_{qr}(x), three times), then time a -> p a, 1 <= p <= r: new aspect q r/p, new cap y^p.
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
static double f(double r,double x){ return log1p(x)-log1p(pow(x,r))/r; }
static double inv(double r,double v){ // least y with f_r(y)>=v, or 2 if none
  if(v>=f(r,1.0)) return 2.0; double lo=0,hi=1; for(int i=0;i<52;i++){double m=(lo+hi)/2; if(f(r,m)<v) lo=m; else hi=m;} return hi; }
static double turn3(double r,double q,double x){ for(int k=0;k<3;k++){ x=inv(r,q*f(q*r,x)); if(x>1) return 2.0;} return x; }
#define N 121
static double grid[N],Y[N];
static double interp(double r){ if(r<=grid[0]) return 0; if(r>=grid[N-1]) return Y[N-1]; double h=grid[1]-grid[0]; int i=(int)((r-grid[0])/h); if(i>N-2)i=N-2; double t=(r-grid[i])/h; return (1-t)*Y[i]+t*Y[i+1]; }
int main(){
  for(int i=0;i<N;i++){ grid[i]=1.05+i*(4.05-1.05)/(N-1); Y[i]=1e-4; }
  // safe start: small caps contract (checked: at every r the move q=1.05.. p=q reduces 1e-4)
  for(int it=0;it<60;it++){
    double ch=0; static double New[N];
    for(int i=0;i<N;i++){
      double r=grid[i],best=Y[i];
      for(double q=1.0;q<=2.6;q+=(q<1.3?0.02:0.1)) for(double p=1.0;p<=r+1e-9;p+=0.025){
        if(q==1.0&&p==1.0) continue;
        double tar=interp(q*r/p); if(tar<=0) continue; double goal=pow(tar,1.0/p);
        double z=turn3(r,q,best*1.0005+1e-9); if(z>goal) continue;
        double lo=best,hi=0.999; for(int k=0;k<26;k++){double m=(lo+hi)/2; if(turn3(r,q,m)<=goal) lo=m; else hi=m;} best=lo;
      }
      New[i]=best; if(best-Y[i]>ch) ch=best-Y[i];
    }
    for(int i=0;i<N;i++) Y[i]=New[i];
    double rr[]={1.25,4/3.,1.5,5/3.,1.75,2,2.5,3,4};
    printf("%d ch %.1e ",it,ch); for(int k=0;k<9;k++) printf(" %.2f:%.4f/%.4f",rr[k],interp(rr[k]),rr[k]*f(rr[k],interp(rr[k]))); printf("\n"); fflush(stdout);
    if(ch<2e-6) break;
  }
}
