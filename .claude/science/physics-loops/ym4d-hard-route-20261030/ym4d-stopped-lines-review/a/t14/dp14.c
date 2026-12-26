/* T14: my own check of the smallest D with Phi(D) <= 1/100 that follows from S(2;3^3) < 0.00813.
   Rules (derived by hand, see notes.md):
   (T) S(t;B) <= S(a;B)^(t/a) for t >= a;
   (X) for a < b <= h and one side b -> h:  b log(1+x) - a log(1+x^(b/a)) <= h log(1+y), y = S(a;..b..), x = S(a;..h..), x<1.
   I store l = log S.  Forward relaxation: process times in increasing order; inside one time process boxes by increasing volume order. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int TM,SM; static float *V;
static size_t ix(int a,int p,int q,int r){ int t; if(p>q){t=p;p=q;q=t;} if(q>r){t=q;q=r;r=t;} if(p>q){t=p;p=q;q=t;}
  return ((((size_t)a*(SM+1)+p)*(SM+1)+q)*(SM+1)+r); }
/* smallest upper bound for x: largest root of f(x)=b log1p(x)-a log1p(x^(b/a)) = R on [0,1) ; returns 2 when no information */
static double root(double a,double b,double R){
  if(R >= (b-a)*M_LN2) return 2;
  /* Newton from the right with bisection safeguard */
  double lo=0,hi=1,x=R/b*1.05; if(x>=1)x=0.5; double r=b/a;
  for(int i=0;i<80;i++){ double p=pow(x,r); double f=b*log1p(x)-a*log1p(p)-R; if(f>0)hi=x; else lo=x;
    double d=b/(1+x)-b*p/(x*(1+p)); double y=x-f/d; if(!(y>lo&&y<hi)) y=0.5*(lo+hi); if(fabs(y-x)<1e-15*x){x=y;break;} x=y; }
  /* certify: move up from the converged point until f >= R */
  double z=x*(1+1e-13); for(int i=0;i<60;i++){ double p=pow(z,r); if(b*log1p(z)-a*log1p(p)>=R*(1+1e-14)) return z*(1+1e-12); z*=(1+1e-12*pow(2,i)); }
  return hi*(1+1e-12); }
int main(int c,char**v){ TM=atoi(v[1]); SM=2*TM; double x0=atof(v[2]);
  size_t n=(size_t)(TM+1)*(SM+1)*(SM+1)*(SM+1); V=malloc(n*sizeof(float)); for(size_t i=0;i<n;i++)V[i]=2;
  for(int a=2;a<=TM;a++){
    for(int p=3;p<=SM;p++)for(int q=p;q<=SM;q++)for(int r=q;r<=SM;r++){
      double best=2; if(a==2&&p==3&&q==3&&r==3)best=x0;
      if(a>2){ double u=V[ix(a-1,p,q,r)]; if(u<1){double w=pow(u,(double)a/(a-1))*(1+1e-6); if(w<best)best=w;} }
      int s[3]={p,q,r};
      for(int k=0;k<3;k++){ if(k&&s[k]==s[k-1])continue; int o=s[(k+1)%3],m=s[(k+2)%3];
        for(int b=(a+1>3?a+1:3);b<s[k];b++){ double y=V[ix(a,b,o,m)]; if(y>=1)continue; double R=s[k]*log1p(y);
          if(best<1 && R > b*log1p(best)) continue; /* f(best) <= b log(1+best) < R : no gain */
          double x=root(a,b,R); if(x<best)best=x; } }
      V[ix(a,p,q,r)]=(best<1)?(float)(best*(1+2e-7)):2; }
    if(a>=4){ double z=0,w[4]={16,8,4,2}; int bad=0; double e[4];
      for(int k=0;k<4;k++){ int S1=a*(k>=1?2:1),S2=a*(k>=2?2:1),S3=a*(k>=3?2:1); e[k]=V[ix(a,S1,S2,S3)]; if(e[k]>=1)bad=1; z+=w[k]*log1p(e[k]); }
      if(!bad) printf("D=%d  Phi<=%.6g  (%.3g %.3g %.3g %.3g)%s\n",a,z,e[0],e[1],e[2],e[3],z<=0.01?"  <= 1/100":""); fflush(stdout);} }
  return 0; }
