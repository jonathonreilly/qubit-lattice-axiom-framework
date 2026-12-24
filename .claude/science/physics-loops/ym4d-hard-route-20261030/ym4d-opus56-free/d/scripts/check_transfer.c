/* Exact test, on finite chains, of the transfer lemma (Step 1 of the one-cube proof of Theorem 7):
   T >= 0 symmetric with positive entries, sig a permutation commuting with T, top eigenvalue 1,
   A(x,y) in [0,1] a function of the two ends of an arc of length t (s = 2t).
   Claim: E_N^sig[A] <= Z_{2t} / Z_N^sig * (E_{2t}[A])^{1/2}   for all N >= 2t. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MX 12
static double rnd(void){return (rand()+0.5)/(RAND_MAX+1.0);}
static void mul(int n,double a[MX][MX],double b[MX][MX],double c[MX][MX]){double r[MX][MX];for(int i=0;i<n;i++)for(int j=0;j<n;j++){r[i][j]=0;for(int k=0;k<n;k++)r[i][j]+=a[i][k]*b[k][j];}memcpy(c,r,sizeof(r));}
int main(void){
  srand(12345);long tests=0,viol=0;double worst=0;
  for(int rep=0;rep<4000;rep++){
    int h=1+rand()%5,n=2*h;                 /* states x and sig x = x+h mod n */
    double g[MX][MX],T[MX][MX];double conc=exp(4*rnd()-1);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)g[i][j]=exp(-conc*rnd()*4);
    /* symmetrise under sig, then T = g g^T : positive, symmetric, commutes with sig */
    double gs[MX][MX];for(int i=0;i<n;i++)for(int j=0;j<n;j++)gs[i][j]=g[i][j]+g[(i+h)%n][(j+h)%n];
    if(rand()%2)for(int i=0;i<n;i++)gs[i][i]+=20*rnd()*0+5;
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)gs[(i+h)%n][(j+h)%n]=gs[i][j];
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){T[i][j]=0;for(int k=0;k<n;k++)T[i][j]+=gs[i][k]*gs[j][k];}
    double x[MX],lam=1;for(int i=0;i<n;i++)x[i]=1;
    for(int it=0;it<5000;it++){double y[MX],m=0;for(int i=0;i<n;i++){y[i]=0;for(int j=0;j<n;j++)y[i]+=T[i][j]*x[j];if(y[i]>m)m=y[i];}for(int i=0;i<n;i++)x[i]=y[i]/m;lam=m;}
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]/=lam;
    int t=1+rand()%4;double Kt[MX][MX],P[MX][MX];memcpy(Kt,T,sizeof(T));for(int k=1;k<t;k++)mul(n,Kt,T,Kt);
    memcpy(P,Kt,sizeof(T));                 /* T^{N-t}, start N = 2t */
    double Z2=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)Z2+=Kt[i][j]*Kt[j][i];
    for(int N=2*t;N<=2*t+12;N++){
      for(int w=0;w<2;w++){
        double ZN=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)ZN+=Kt[i][j]*P[j][w?(i+h)%n:i];
        for(int a=0;a<6;a++){
          double A[MX][MX],eN=0,e2=0;double thr=pow(rnd(),3);
          for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=(a<3)?(rnd()<thr):((a==3)?rnd():0);
          if(a>=4){ /* the adversarial choice: indicator where the quotient of the densities is largest */
            double best=-1;int bi=0,bj=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){double q=P[j][w?(i+h)%n:i]/Kt[i][j];if(q>best){best=q;bi=i;bj=j;}}
            for(int i=0;i<n;i++)for(int j=0;j<n;j++){double q=P[j][w?(i+h)%n:i]/Kt[i][j];A[i][j]=(a==4)?(i==bi&&j==bj):(q>0.3*best);}}
          for(int i=0;i<n;i++)for(int j=0;j<n;j++){eN+=A[i][j]*Kt[i][j]*P[j][w?(i+h)%n:i]/ZN;e2+=A[i][j]*Kt[i][j]*Kt[j][i]/Z2;}
          double bound=Z2/ZN*sqrt(e2);tests++;if(eN>bound*(1+1e-12)+1e-300)viol++;if(bound>0&&eN/bound>worst)worst=eN/bound;}
      }
      mul(n,P,T,P);}
  }
  printf("tests %ld, violations %ld, largest quotient left/right %.4f\n",tests,viol,worst);return 0;}
