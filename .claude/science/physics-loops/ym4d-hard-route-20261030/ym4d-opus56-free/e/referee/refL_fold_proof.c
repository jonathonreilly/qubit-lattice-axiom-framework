/* Referee L: a self-contained check of step (iii) of the sharper step (section 4.4), for ALL b >= 96 and ALL z >= 6.815.
   Notation: r = b/a, a = floor((8b+11)/14), eps = 1/b, u = log x = -z/r, phi(u) = f_r(e^u).
   (A) First-order bound WITHOUT error term. One turn: phi(u1) - phi(u) = eps*log(1+x) + (1/r)[L(ru)-L(ru(1+eps))], L(w)=log(1+e^w) convex,
       so  phi(u1)-phi(u) <= eps*M(u),  M = log(1+x)+|u| x^r/(1+x^r).  k = phi' is increasing for small x, hence u1 <= u + eps*G(u), G = M/k,
       and G is increasing in u for x <= e^{-3}, r >= 1.7 (hand proof in the report).  Three turns: u3 - u <= 3 eps G(u+2 eps G(u3)).
       The step inequality z' >= 6.81+(1+eps)(z-6.81) is the same as (1+eps) r (u3-u) <= 6.81 eps.
       So it holds if  T(eps,r,z) = 3 r (1+eps) G_r(-z/r + 2.7 eps) <= 6.81 (G <= 1.35 there).  T decreases in z and increases in eps.
   (B) For b < B0: z' is a nondecreasing function of z; so from a point z_i with margin m the inequality holds on [z_i, z_i + m/(1+eps)].  March. */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
static long aa(long b){return (8*b+11)/14;}
static double fr(double r,double u){return log1p(exp(u))-log1p(exp(r*u))/r;}
static double k(double r,double u){double x=exp(u),q=exp(r*u);return x/(1+x)-q/(1+q);}
static double G(double r,double u){double x=exp(u),q=exp(r*u);return (log1p(x)-u*q/(1+q))/(x/(1+x)-q/(1+q));}
static double T(double eps,double r,double z){return 3*r*(1+eps)*G(r,-z/r+2.7*eps);}
static double inv(double r,double t,double u0){ /* least u with fr(r,u) >= t, Newton from the left start u0, then pushed up until fr>=t */
  double u=u0; for(int i=0;i<60;i++){double d=(t-fr(r,u))/k(r,u); u+=d; if(fabs(d)<1e-16*fabs(u)+1e-17) break;}
  double s=1e-15; while(fr(r,u)<t*(1+2e-16)){u+=s; s*=2; if(s>1e-9){printf("inv failed\n");exit(1);} }
  return u;}
static double step(long b,double z,double*um){double a=aa(b),r=b/a,r1=(b+1)/a,u=-z/r; for(int j=0;j<3;j++){double t=((b+1.0)/b)*fr(r1,u); u=inv(r,t,u);} if(um)*um=u; return -((b+1)/a)*u;}
int main(int argc,char**argv){
  long B0= argc>1?atol(argv[1]):2000;
  /* (A) tail b>=B0 */
  double e0=1.0/B0, rlo=14/(8+11*e0), rhi=14/(8-2*e0), w=-1, wr=0; int n=200000;
  for(int i=0;i<=n;i++){double r=rlo+(rhi-rlo)*i/n; double t=T(e0,r,6.815); if(t>w){w=t;wr=r;}}
  double lip=0; for(int i=0;i<n;i+=100){double r=rlo+(rhi-rlo)*i/n,h=1e-6; double d=fabs(T(e0,r+h,6.815)-T(e0,r,6.815))/h; if(d>lip)lip=d;}
  printf("(A) b >= %ld: r in [%.6f,%.6f], sup T(eps0,r,6.815) = %.7f at r=%.6f (needs <= 6.81); grid step in r %.1e, |dT/dr| <= %.3f, so error < %.1e\n",B0,rlo,rhi,w,wr,(rhi-rlo)/n,lip,lip*(rhi-rlo)/n);
  printf("    G at the largest u used: %.5f (must be <= 1.35)\n",G(rhi,-6.815/rhi+2.7*e0));
  /* (B) finite b */
  long steps=0; double minm=1e9; long mb=0; double mz=0, zmax=0, Gmax=0, umax=-99;
  for(long b=96;b<B0;b++){
    double eps=1.0/b,a=aa(b),r=b/a; double z=6.815;
    /* z_end: T(eps,r,z)<=6.8099 */
    double lo=6.815,hi=12; if(T(eps,r,hi)>6.8099){printf("tail in z fails b=%ld\n",b);return 1;} for(int i=0;i<60;i++){double m=0.5*(lo+hi); if(T(eps,r,m)>6.8099) lo=m; else hi=m;} double zend=hi; if(zend>zmax)zmax=zend;
    double gg=G(r,-6.815/r+2.7*eps); if(gg>Gmax)Gmax=gg;
    while(z<zend){ double um; double m=step(b,z,&um)-(6.81+(1+eps)*(z-6.81)); if(um>umax)umax=um; if(m<=1e-9){printf("FAIL b=%ld z=%.10f margin %.3e\n",b,z,m);return 1;} if(m*b<minm){minm=m*b;mb=b;mz=z;} z+=0.98*m/(1+eps); steps++; }
  }
  printf("(B) 96 <= b < %ld: marched from z=6.815 to z_end (largest z_end %.4f) in %ld steps, no failure; smallest b*margin %.6f at b=%ld, z=%.5f\n",B0,zmax,steps,minm,mb,mz);
  printf("    largest G in the simple bound %.5f (<=1.35 needed), largest u3 met %.4f (x=%.4f)\n",Gmax,umax,exp(umax));
  /* (C) entries */
  double z0=-2*log(0.0331),mn=1e9; long mbb=0; for(long e=24;e<=96;e+=2){double z=6.8164; for(long b=e;b<96;b++){z=step(b,z,0); if(z<mn){mn=z;mbb=b+1;}}}
  printf("(C) z0=%.7f; entries at even b in [24,96] with z=6.8164: min z up to b=96 is %.7f at b=%ld (needs >= 6.815)\n",z0,mn,mbb);
  return 0;}
