/* refG: numerical test of the two-node/walk bound used in CCXC.1 (from (1430)):
     G(A) = sum_n r(n)^2 sum_i |F_ni(A)|^2 = int prod_v dg_v prod_e k2( A_e g_y A_e^-1 g_x^-1 ),  k2 = sum_n d_n r_n(s)^2 chi_n
     claimed:  G(A) <= det(I - y N)^{-2},   y >= max_n ( n! d_n r_n^2 / 2^n )^{1/n},  N = nonbacktracking matrix of the period-3 torus (1984).
   Plain Monte Carlo over Haar g, at A=1 and at one random A, for several s (also far above .85, where the test is sharper). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t s0=88172645463325252ULL,s1=0x9E3779B97F4A7C15ULL;
static inline uint64_t nx(void){uint64_t x=s0,y=s1;s0=y;x^=x<<23;s1=x^y^(x>>17)^(y>>26);return s1+y;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static Q haar(void){double x,y,z,w,s,t;do{x=2*U()-1;y=2*U()-1;s=x*x+y*y;}while(s>=1);do{z=2*U()-1;w=2*U()-1;t=z*z+w*w;}while(t>=1);double r=sqrt((1-s)/t);Q q={x,y,z*r,w*r};return q;}
static double bes(int n,double x){double t=1,su=0;for(int k=1;k<=n;k++)t*=x/2/k;for(int k=0;k<60;k++){su+=t;t*=(x/2)*(x/2)/((k+1.0)*(k+1.0+n));}return su;}
int main(int ac,char**av){ long N=atol(av[1]); double S2[]={0.85,1.2,1.6,2.0,2.3},S3[]={0.85,1.1,1.3,1.5};
  for(int d=2;d<=3;d++)for(int is=0;is<(d==2?5:4);is++){ double s=d==2?S2[is]:S3[is]; int V=d==2?9:27; double r[12],c2[12]; double I1=bes(1,s); for(int n=0;n<12;n++){r[n]=bes(n+1,s)/I1;c2[n]=(n+1)*r[n]*r[n];}
    double y=0,f=1; for(int n=1;n<12;n++){f*=n/2.0; double p=pow(f*(n+1)*r[n]*r[n],1.0/n); if(p>y)y=p;}
    double q=2*d-1,det=pow(1-y*y,(d-1)*V); int bin[4]={1,d,d==2?1:3,1}; for(int j=0;j<=d;j++)det*=pow(1-(2*d-3*j)*y+q*y*y,bin[j]*(1<<j)); double rhs=1/(det*det);
    for(int mode=0;mode<2;mode++){ Q A[81]; for(int e=0;e<d*V;e++){Q one={1,0,0,0};A[e]=mode?haar():one;}
      double m=0,m2=0; for(long t=0;t<N;t++){ Q g[27]; for(int v=0;v<V;v++)g[v]=haar(); double p=1; for(int v=0;v<V;v++){int w=1; for(int i=0;i<d;i++){int c=(v/w)%3; int u=v+(((c+1)%3)-c)*w; Q h=mode?mul(mul(A[d*v+i],g[u]),mul(cj(A[d*v+i]),cj(g[v]))):mul(g[u],cj(g[v])); w*=3;
              double x=2*h.a,a=1,b=x,k=c2[0]+c2[1]*x; for(int n=2;n<9;n++){double z=x*b-a;a=b;b=z;k+=c2[n]*z;} p*=k; } } m+=p;m2+=p*p; }
      m/=N; m2=sqrt((m2/N-m*m)/N); printf("d=%d s=%.2f %s: y=%.5f (qy=%.3f)  G-1 = %.6f +- %.6f   walk bound -1 = %.6f   %s\n",d,s,mode?"random A":"A=1     ",y,q*y,m-1,m2,rhs-1,m-3*m2<=rhs?"ok":"VIOLATED"); fflush(stdout); } }
  return 0; }
