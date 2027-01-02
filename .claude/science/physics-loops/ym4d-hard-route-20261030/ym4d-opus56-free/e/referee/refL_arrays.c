/* Referee L: random exactly solvable torus arrays in two dimensions (nearest neighbour spin models with q states, random site weights h(s)>0 and a random
   nonnegative positive semidefinite link weight w(s,s'), the same in both directions), tested against the inequalities of section 3.6 and 4.4:
   (G1a) (b-a)log(1+x) <= h log(1+y);  (G1b) b log(1+x)-a log(1+x^{b/a}) <= h log(1+y);   y=S(a;b), x=S(a;h)
   (967) g(L)/(L-t) nonincreasing in L>t, g(L)=log Tr (T_L/|T_L|)^t
   (i)   S(a;B)<=u and D_h(t;B)<=f_{h/t}(u^{t/a}) where D_b(a;B)=f_{b/a}(u), a<=t<=b<=h
   (ii)  D_b(a;H)<=(h/b)D_h(a;B)
   (0)   log Z/V nonincreasing in each side, and log Z convex in each side.
   Also Lemma P / first inequality:  not needed here. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define LM 9
static uint64_t S0=1234567891234567ull; static double U(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return (S0>>11)*(1.0/9007199254740992.0);}
static int q; static double w[4][4],hh[4];
static int ipow(int a,int n){int r=1;while(n--)r*=a;return r;}
static void applyT(int L,int N,const double*D,double*v,double*u){ /* v <- W^{(x)L} D v (similar to D^{1/2}WD^{1/2}) */
  for(int s=0;s<N;s++) v[s]*=D[s];
  int st=1; for(int j=0;j<L;j++){ for(int s=0;s<N;s++){ int d=(s/st)%q; if(d==0){ double x[4]; for(int c=0;c<q;c++)x[c]=v[s+c*st]; for(int c=0;c<q;c++){double y=0; for(int e=0;e<q;e++)y+=w[c][e]*x[e]; u[s+c*st]=y;} } } memcpy(v,u,N*sizeof(double)); st*=q; } }
static double D[1<<12],v[1<<12],uu[1<<12];
static double lam[LM+1],Z[LM+1][LM+1];
static void build(int Lmax){
  for(int L=1;L<=Lmax;L++){ int N=ipow(q,L); for(int s=0;s<N;s++){ double x=1; int d[16],t=s; for(int j=0;j<L;j++){d[j]=t%q;t/=q;} for(int j=0;j<L;j++) x*=hh[d[j]]*w[d[j]][d[(j+1)%L]]; D[s]=x; }
    /* traces for t = L..Lmax (t>=L enough by symmetry) */
    double tr[LM+1]; for(int t=0;t<=LM;t++)tr[t]=0;
    for(int s=0;s<N;s++){ memset(v,0,N*sizeof(double)); v[s]=1; for(int t=1;t<=Lmax;t++){ applyT(L,N,D,v,uu); if(t>=L) tr[t]+=v[s]; } }
    for(int t=L;t<=Lmax;t++) Z[t][L]=Z[L][t]=log(tr[t]);
    /* top eigenvalue by power iteration */
    for(int s=0;s<N;s++) v[s]=1; double l=0,lo=0; for(int it=0;it<200000;it++){ applyT(L,N,D,v,uu); double m=0; for(int s=0;s<N;s++) if(v[s]>m)m=v[s]; for(int s=0;s<N;s++)v[s]/=m; l=m; if(it>20&&fabs(l-lo)<1e-15*l){ static int c; c++; break;} lo=l; } lam[L]=log(l); } }
static double SS(int t,int L){ return expm1(Z[t][L]-t*lam[L]); }
static double f(double r,double x){ return log1p(x)-log1p(pow(x,r))/r; }
static double finv(double r,double y){ if(y>=f(r,1)) return 2; double lo=0,hi=1; for(int i=0;i<200;i++){double m=0.5*(lo+hi); if(f(r,m)<y)lo=m;else hi=m;} return hi; }
int main(int argc,char**argv){ int n=argc>1?atoi(argv[1]):300; long tests[8]={0},viol[8]={0}; double tight[8]; for(int i=0;i<8;i++)tight[i]=1e9; int used=0;
  for(int c=0;c<n;c++){ q=2+(U()<0.35); int Lmax=q==2?8:5; int k=1+(int)(3*U()); if(k<2)k=2; double B[4][4]; double spread=U()<0.5?1:6; for(int i=0;i<q;i++){ for(int j=0;j<k;j++) B[i][j]=exp(-spread*U()*2)*(U()<0.15?0:1); hh[i]=exp(spread*(U()-0.5)); }
    if(U()<0.4){ /* Potts/Ising like, symmetric: near degenerate vacua */ double K=2.5*U(); for(int i=0;i<q;i++){hh[i]=1;for(int j=0;j<q;j++)w[i][j]=i==j?exp(K):1;} }
    else for(int i=0;i<q;i++)for(int j=0;j<q;j++){double x=0;for(int e=0;e<k;e++)x+=B[i][e]*B[j][e]; w[i][j]=x;}
    int bad=0; for(int i=0;i<q;i++) if(!(w[i][i]>0)) bad=1; if(bad) continue; /* harmless rescaling, avoids underflow */ { double mw=0,mh=0; for(int i=0;i<q;i++){ if(hh[i]>mh)mh=hh[i]; for(int j=0;j<q;j++) if(w[i][j]>mw)mw=w[i][j]; } for(int i=0;i<q;i++){hh[i]/=mh;for(int j=0;j<q;j++)w[i][j]/=mw;} } build(Lmax); int ok=1; for(int L=1;L<=Lmax;L++)for(int t=1;t<=Lmax;t++) if(!isfinite(Z[t][L])||SS(t,L)<-1e-9) ok=0; if(!ok) continue; used++;
    double tol=1e-9;
    for(int a=1;a<=Lmax;a++)for(int b=a+1;b<=Lmax;b++)for(int h=b;h<=Lmax;h++){ double y=SS(a,b),x=SS(a,h); if(y<0)y=0; if(x<0)x=0;
      double r1=h*log1p(y)-(b-a)*log1p(x); tests[0]++; if(r1<-tol)viol[0]++; double sc=h*log1p(y); if(sc>1e-6&&r1/sc<tight[0])tight[0]=r1/sc;
      double r2=h*log1p(y)-(b*log1p(x)-a*log1p(pow(x,(double)b/a))); tests[1]++; if(r2<-tol)viol[1]++; if(sc>1e-6&&r2/sc<tight[1])tight[1]=r2/sc;
      if(h>b){ double g1=log1p(y)/(b-a),g2=log1p(x)/(h-a); tests[2]++; if(g2>g1+tol)viol[2]++; if(g1>1e-6&&(g1-g2)/g1<tight[2])tight[2]=(g1-g2)/g1; }
      /* (ii) one side b->h */ double Dl=Z[a][h]-(double)a/b*Z[b][h], Dr=(double)h/b*(Z[a][b]-(double)a/h*Z[h][b]); tests[3]++; if(Dl>Dr+tol)viol[3]++; if(Dr>1e-6&&(Dr-Dl)/Dr<tight[3]&&h>b)tight[3]=(Dr-Dl)/Dr;
    }
    /* (i) */
    for(int B_=1;B_<=Lmax;B_++)for(int a=1;a<Lmax;a++)for(int b=a+1;b<=Lmax;b++){ double Db=Z[a][B_]-(double)a/b*Z[b][B_]; double r=(double)b/a; if(Db<0)Db=0; double u=finv(r,Db); if(u>1) continue; double s=SS(a,B_); tests[4]++; if(f(r,s<1?s:1)>Db*(1+1e-9)+1e-11||s>1+1e-9)viol[4]++; /* same statement, written without inverting f near x=1 */ if(u>1e-6&&(u-s)/u<tight[4])tight[4]=(u-s)/u;
      for(int t=a;t<=b;t++)for(int h=b;h<=Lmax;h++) if(t<h){ double Dh=Z[t][B_]-(double)t/h*Z[h][B_]; double rhs=f((double)h/t,pow(u,(double)t/a)); tests[5]++; if(Dh>rhs+1e-9)viol[5]++; if(rhs>1e-6&&!(t==a&&h==b)&&(rhs-Dh)/rhs<tight[5])tight[5]=(rhs-Dh)/rhs; } }
    for(int L=1;L<=Lmax;L++)for(int t=1;t<Lmax;t++){ tests[6]++; if(Z[t+1][L]/(t+1)>Z[t][L]/t+tol)viol[6]++; if(t>1){tests[7]++; if(Z[t+1][L]+Z[t-1][L]<2*Z[t][L]-tol)viol[7]++;} }
  }
  const char*nm[8]={"(G1a)","(G1b)","(967)","(ii)","(i) S<=u","(i) D_h(t)","log Z/V monotone","log Z convex"}; printf("models used: %d\n",used); for(int i=0;i<8;i++) printf("%-18s tests %9ld  violations %ld  smallest relative slack %.3e\n",nm[i],tests[i],viol[i],i<6?tight[i]:0.0); return 0; }
