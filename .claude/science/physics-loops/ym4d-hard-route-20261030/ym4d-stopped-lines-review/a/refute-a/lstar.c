/* (1993): sup over A of int prod cosh/Phi off a, |sinh|/Phi on a, tested at trivial A and at random A.
   O(4) spins g_v on 27 sites, x_e = g_x . (R_e g_y); value = Z0(A) * < prod_{e in a} |tanh(b x_e)| >_A, with <> w.r.t. prod cosh(b x_e). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static unsigned long long S0=88172645463325252ULL;
static inline double rn(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return ((S0>>11)+0.5)*(1.0/9007199254740992.0);}
static double gs(){return sqrt(-2*log(rn()))*cos(2*M_PI*rn());}
static Q rq(){Q r={gs(),gs(),gs(),gs()};double n=sqrt(r.a*r.a+r.b*r.b+r.c*r.c+r.d*r.d);r.a/=n;r.b/=n;r.c/=n;r.d/=n;return r;}
static int ea[81],eb[81],ne=0; static Q A[81],g[27]; static int idx(int a,int b){for(int e=0;e<81;e++)if((ea[e]==a&&eb[e]==b)||(ea[e]==b&&eb[e]==a))return e;return -1;}
static double xe(int e){Q t=mul(mul(A[e],g[eb[e]]),mul(cj(A[e]),cj(g[ea[e]])));return t.a;}
int main(){ int pw[3]={1,3,9}; for(int v=0;v<27;v++)for(int d=0;d<3;d++){int t=v/pw[d]%3;for(int j=1;j<3;j++){int x=v+(((t+j)%3)-t)*pw[d];if(x>v){ea[ne]=v;eb[ne]=x;ne++;}}}
  double b=.85,Phi=1.09307257771738,u=.2064; int loops[4][8]={{0,1,2,-1},{0,1,4,3,-1},{0,1,4,5,3,-1},{0}}; int L[4]={3,4,5,7}; double lam[4]={41,78,195,1600};
  int set[4][7]; for(int k=0;k<3;k++)for(int i=0;i<L[k];i++)set[k][i]=idx(loops[k][i],loops[k][(i+1)%L[k]]);
  /* seven: triangle 0-1-2 in x plus square in plane (y,z) at x=0 through 0: 0,3,12,9 */
  set[3][0]=idx(0,1);set[3][1]=idx(1,2);set[3][2]=idx(2,0);set[3][3]=idx(0,3);set[3][4]=idx(3,12);set[3][5]=idx(12,9);set[3][6]=idx(9,0);
  for(int bg=0;bg<4;bg++){ for(int e=0;e<81;e++){ if(bg==0){Q o={1,0,0,0};A[e]=o;} else A[e]=rq(); } for(int v=0;v<27;v++)g[v]=rq();
    /* Z0 by thermodynamic integration of prod cosh(t x_e) in t */
    double lnZ=0,avs[4]={0,0,0,0}; int K=6; long N=20000; double h=b/K,prev=0; double ders[8]={0};
    for(int k=1;k<=K;k++){ double t=h*k,D=0; for(int i=0;i<4;i++)avs[i]=0; for(long it=0;it<N+200;it++){ for(int v=0;v<27;v++){Q o=g[v]; double w0=0; for(int e=0;e<81;e++)if(ea[e]==v||eb[e]==v)w0+=log(cosh(t*xe(e))); g[v]=rq(); double w1=0; for(int e=0;e<81;e++)if(ea[e]==v||eb[e]==v)w1+=log(cosh(t*xe(e))); if(w1<w0&&rn()>exp(w1-w0))g[v]=o; }
        if(it<200)continue; double s=0; for(int e=0;e<81;e++){double x=xe(e);s+=x*tanh(t*x);} D+=s; if(k==K)for(int i=0;i<4;i++){double p=1;for(int j=0;j<L[i];j++)p*=fabs(tanh(b*xe(set[i][j])));avs[i]+=p;} }
      ders[k]=D/N; }
    lnZ=h/3*(ders[0]+4*ders[1]+2*ders[2]+4*ders[3]+2*ders[4]+4*ders[5]+ders[6])-81*log(Phi);
    printf("background %d: Z0=%.4f ",bg,exp(lnZ)); for(int i=0;i<4;i++)printf(" L*_%d: %.1f (cap %.0f)",L[i],exp(lnZ)*avs[i]/N/pow(u,L[i]),lam[i]); printf("\n"); }
  return 0; }
