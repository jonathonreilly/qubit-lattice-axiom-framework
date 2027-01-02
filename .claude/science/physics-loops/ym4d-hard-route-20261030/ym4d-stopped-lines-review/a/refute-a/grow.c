/* exact test of (1957)-(1958) and of the two-fold (1959) in a model with the same hypotheses: 2D Ising torus, Z(t;b)=Tr T_b^t symmetric in (t,b),
   period two keeps two parallel bonds. x=S(a;h), y=S(a;b): b log(1+x)-a log(1+x^{b/a}) <= h log(1+y), and stronger form (b-a)log(1+x)<=h log(1+y) */
#include <stdio.h>
#include <math.h>
#include <string.h>
#define L 7
static double T[128][128],P[128][128],W[128][128]; static double Z[L+1][L+1],lam[L+1];
int main(){ double worst=0,worst2=0,sym=0,fold=1e9; int n=0,bad=0; for(int it=1;it<=22;it++){ double K=0.02*it; for(int b=2;b<=L;b++){ int N=1<<b; double e[128]; for(int s=0;s<N;s++){int m=0; for(int i=0;i<b;i++)m+=((s>>i&1)==(s>>((i+1)%b)&1))?1:-1; e[s]=exp(K*m/2);} for(int s=0;s<N;s++)for(int r=0;r<N;r++)T[s][r]=e[s]*e[r]*exp(K*(b-2*__builtin_popcount(s^r)));
      double v[128],u[128],l=0; for(int s=0;s<N;s++)v[s]=1; for(int k=0;k<4000;k++){l=0; for(int s=0;s<N;s++){u[s]=0; for(int r=0;r<N;r++)u[s]+=T[s][r]*v[r]; if(u[s]>l)l=u[s];} for(int s=0;s<N;s++)v[s]=u[s]/l;} lam[b]=l; memcpy(P,T,sizeof T); for(int t=2;t<=L;t++){ for(int s=0;s<N;s++)for(int r=0;r<N;r++){double z=0; for(int k=0;k<N;k++)z+=P[s][k]*T[k][r]; W[s][r]=z;} memcpy(P,W,sizeof W); double tr=0; for(int s=0;s<N;s++)tr+=P[s][s]; Z[t][b]=tr; } }
    for(int a=2;a<=L;a++)for(int b=2;b<=L;b++)sym=fmax(sym,fabs(Z[a][b]/Z[b][a]-1));
    for(int a=2;a<L;a++)for(int b=a+1;b<=L;b++)for(int h=b;h<=L;h++){ double y=Z[a][b]/pow(lam[b],a)-1,x=Z[a][h]/pow(lam[h],a)-1; double lhs=b*log1p(x)-a*log1p(pow(x,(double)b/a)),rhs=h*log1p(y); n++; if(lhs>rhs*(1+1e-9))bad++; worst=fmax(worst,lhs/rhs); worst2=fmax(worst2,(b-a)*log1p(x)/rhs);} 
    fold=fmin(fold,2*log(Z[3][6])-log(Z[6][6])); }
  printf("%d cases, violations %d, worst ratio %.6f, stronger form worst %.6f, symmetry defect %.1e, min fold %.4f\n",n,bad,worst,worst2,sym,fold); }
