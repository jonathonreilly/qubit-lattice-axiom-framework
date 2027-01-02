/* Test of the walk-determinant bound (CCXC.1): with edge prices saturating n! d_n rho_n/2^n = y^n, the diagonal
   K(A,A)=int prod_e phi_y(g_x^{-1} A_e g_y A_e^{-1}) dg, phi_y = sum_n (2y)^n/n! chi_n, must be <= det(I-yN)^{-2}.  3x3 torus and 3x3x3 torus.
   Also the even-label version: d_2 rho_2 2!/4 = z^2, d_4 rho_4 4!/16=z^4. Plain Monte Carlo over independent Haar g. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{double a,b,c,d;} Q; static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;} static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static unsigned long long S0=1234567890123ULL; static inline double rn(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return ((S0>>11)+0.5)*(1.0/9007199254740992.0);} 
static Q rq(){ double a,b,s,c,d,t; do{a=2*rn()-1;b=2*rn()-1;s=a*a+b*b;}while(s>=1); do{c=2*rn()-1;d=2*rn()-1;t=c*c+d*d;}while(t>=1); double f=sqrt((1-s)/t); Q r={a,b,c*f,d*f}; return r;}
static double phi(double y,double x,int even){ double cm=1,c=2*x,s=1,f=1; if(!even){ for(int n=1;n<14;n++){f*=2*y/n; s+=f*c; double cn=2*x*c-cm;cm=c;c=cn;} } else { for(int n=1;n<14;n++){f*=2*y/n; if(n%2==0)s+=f*c; double cn=2*x*c-cm;cm=c;c=cn;} } return s; }
static double det(int d,double x){ double V=pow(3,d),q=2*d-1,p=pow(1-x*x,(d-1)*V); int bin[4][4]={{1},{1,1},{1,2,1},{1,3,3,1}}; for(int j=0;j<=d;j++)p*=pow(1-(2*d-3*j)*x+q*x*x,bin[d][j]*pow(2,j)); return p; }
int main(){ int ds[7]={2,2,2,2,3,3,3}; double ys[7]={.12,.2,.25,.28,.08,.1,.12}; for(int c=0;c<7;c++){ int d=ds[c],V=d==2?9:27,ne=0,ea[81],eb[81],pw[3]={1,3,9}; double y=ys[c]; for(int v=0;v<V;v++)for(int k=0;k<d;k++){int t=v/pw[k]%3;for(int j=1;j<3;j++){int x=v+(((t+j)%3)-t)*pw[k];if(x>v){ea[ne]=v;eb[ne]=x;ne++;}}}
    double bound=pow(det(d,y),-2); for(int bg=0;bg<2;bg++){ Q A[81],g[27]; for(int e=0;e<ne;e++){Q o={1,0,0,0};A[e]=bg?rq():o;} for(int ev=0;ev<2;ev++){ double s=0,s2=0; long N=d==2?3000000:600000; for(long i=0;i<N;i++){ for(int v=0;v<V;v++)g[v]=rq(); double p=1; for(int e=0;e<ne;e++){Q t=mul(mul(A[e],g[eb[e]]),mul(cj(A[e]),cj(g[ea[e]])));p*=phi(y,t.a,ev);} s+=p;s2+=p*p;} s/=N; double er=sqrt((s2/N-s*s)/N); printf("d=%d y=%.2f %s A %s: K(A,A)=%.4f +- %.4f  bound %.4f %s\n",d,y,bg?"random":"trivial",ev?"even labels":"all labels ",s,er,bound,s-3*er>bound?"VIOLATED":"ok"); } } } }
