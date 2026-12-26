/* Referee L: best caps y(a,b) for S(a; clipped b-cube) reachable from a start (a0,b0;y0) by the moves of (G4).
   usage: refL_dp a0 b0 y0 amax bmax [a b ...targets]  -- prints caps at targets, or the best rate if none. double precision. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double f(double r,double lx){ return log1p(exp(lx))-log1p(exp(r*lx))/r; }
static double inv(double r,double t){ double top=log(2.0)*(1-1/r); if(!(t<top)) return 1; double l=log(t)+t; /* start */
  if(l>-1e-12) l=-1e-12;
  for(int i=0;i<60;i++){ double e=exp(l),er=exp(r*l); double d=e/(1+e)-er/(1+er); double g=f(r,l)-t; double n=l-g/d; if(n>=0) n=l/2; if(fabs(n-l)<1e-15*fabs(l)){l=n;break;} l=n;} return l; }
/* one side b->h at time a: b log(1+x)-a log(1+x^{b/a}) = h log(1+y)  i.e. f_{b/a}(x) = (h/b) log(1+y) */
static double turn(double a,double b,double h,double ly){ return inv(b/a,(h/b)*log1p(exp(ly))); }
int main(int c,char**v){ int a0=atoi(v[1]),b0=atoi(v[2]); double y0=atof(v[3]); int A=atoi(v[4]),B=atoi(v[5]);
  double *Y=malloc(sizeof(double)*(A+1)*(B+1)); int *Pa=calloc((A+1)*(B+1),sizeof(int)),*Pb=calloc((A+1)*(B+1),sizeof(int));
  for(int i=0;i<(A+1)*(B+1);i++) Y[i]=1; 
#define y(a,b) Y[(a)*(B+1)+(b)]
  y(a0,b0)=log(y0);
  for(int a=a0;a<=A;a++) for(int b=b0;b<=B;b++){ if(a>=b||y(a,b)>0) continue; double l0=y(a,b);
    for(int h=b;h<=B && h<=2.2*b+2;h++){ double l=l0; if(h>b){ for(int k=0;k<3&&l<=0;k++) l=turn(a,b,h,l); if(l>0) break; }
      for(int t=a;t<h&&t<=A&&t<=2.2*a+2;t++){ if(t==a&&h==b) continue; double z=l*t/a; if(z<y(t,h)-1e-15){ y(t,h)=z; Pa[t*(B+1)+h]=a; Pb[t*(B+1)+h]=b; } } } }
  if(c>6){ for(int i=6;i+1<c;i+=2){ int a=atoi(v[i]),b=atoi(v[i+1]); printf("cap S(%d;%d^3) <= %.6e  route:",a,b,y(a,b)>0?NAN:exp(y(a,b))); int aa=a,bb=b; while(!(aa==a0&&bb==b0)&&aa>0){ printf(" (%d,%d)",aa,bb); int na=Pa[aa*(B+1)+bb],nb=Pb[aa*(B+1)+bb]; aa=na;bb=nb;} printf("\n"); } }
  else { /* can it reach a tiny cap ? */ double best=0;int ba=0,bb=0; for(int a=a0;a<=A;a++)for(int b=a+1;b<=B;b++) if(y(a,b)<=0){ double s=(double)b/a-1; double X=9.261*exp(y(a,b)); if(2.1*(1-X/2-pow(X,s))>2){ double q=-y(a,b)/a-6*log(2.1)/a; if(q>best){best=q;ba=a;bb=b;} } } printf("terminal condition reached: %s at (%d,%d) cap %.3e ; best rate (doubling loss included) %.4f\n",ba?"YES":"NO",ba,bb,ba?exp(y(ba,bb)):NAN,best); }
  return 0; }
