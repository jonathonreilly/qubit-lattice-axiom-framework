// fixed background V (all 8 links), spins sigma_x=(a_x,b_x) summed: Z(u;V)/Z(1;V), 2x2 torus, d=3, M_2=2
#include "group.h"
static double w[MAXG];
#define M(a,b) mul_[a][b]
#define I(a) inv_[a]
static double Z(const int*u,const int*V){ // edges index: 2*x+mu, x=2*x0+x1
  double s1=0,s2=0; int n4=nG*nG*nG*nG;
  for(int s=0;s<n4;s++){int c[4],q=s;for(int i=0;i<4;i++){c[i]=q%nG;q/=nG;} double p=1,r=1;
    for(int x=0;x<4;x++)for(int m=0;m<2;m++){int x0=x/2,x1=x%2; int y=m==0?2*((x0+1)%2)+x1:2*x0+(x1+1)%2; int e=2*x+m;
      p*=w[M(M(u[e],c[y]),M(I(V[e]),I(c[x])))]; r*=w[M(M(V[e],c[y]),M(I(u[e]),I(c[x])))]; }
    s1+=p;s2+=r;} return s1*s2/((double)n4*n4); }
int main(void){ int one[8]={0};
  for(int gi=0;gi<3;gi++){ if(gi==0)mkZ(3); else if(gi==1)mkS3(); else mkQ8();
    double bM=2; for(int a=0;a<nG;a++)w[a]=exp(-bM*(1-ch_[a]));
    double mx=0; for(int t=0;t<300;t++){int V[8],u[8];for(int e=0;e<8;e++)V[e]=(int)(rnd()*nG); 
      for(int k=0;k<12;k++){ if(k==0)for(int e=0;e<8;e++)u[e]=V[e]; else for(int e=0;e<8;e++)u[e]=(int)(rnd()*nG);
      double r=Z(u,V)/Z(one,V); if(r>mx)mx=r;} }
    printf("|G|=%d: max over random fixed backgrounds V and twists u of Z(u;V)/Z(1;V) = %.4g\n",nG,mx); } }
