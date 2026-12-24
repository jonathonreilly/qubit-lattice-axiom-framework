/* Is (B.6)/Consequence 1 a formal consequence of the bound of Theorem 4(a)/B(i) at the same s?
   Model: spins in Q8 (left action), w=1+eps*re(s s'^{-1}), ring n_1=2, t=V^{1/2}KV^{1/2} on 64 states.
   r=norm on the complement of the invariants / lambda_0.  With s=log4/log(1/r) (made =1 by the choice of eps):
   compare Tr t^{n0}(1-P)/Tr t^{n0}, n0=2s, with (N/6)4^{-n0/s}, N=(n0/s)(n1/s). */
#include <stdio.h>
#include <math.h>
static int mul[8][8],inv[8];static double re_[8];
static void init(){int q[8][4]={{1,0,0,0},{-1,0,0,0},{0,1,0,0},{0,-1,0,0},{0,0,1,0},{0,0,-1,0},{0,0,0,1},{0,0,0,-1}};
 for(int a=0;a<8;a++)for(int b=0;b<8;b++){int*x=q[a],*y=q[b];int r[4]={x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3],x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2],x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1],x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0]};
  for(int c=0;c<8;c++)if(q[c][0]==r[0]&&q[c][1]==r[1]&&q[c][2]==r[2]&&q[c][3]==r[3])mul[a][b]=c;}
 for(int a=0;a<8;a++){re_[a]=q[a][0];for(int b=0;b<8;b++)if(mul[a][b]==0)inv[a]=b;}}
static double t[64][64],P[64][64];
static double top(int comp){double x[64],y[64];for(int i=0;i<64;i++)x[i]=1+0.37*((i*i*7+3*i)%11);double l=0;
 for(int it=0;it<4000;it++){if(comp){for(int i=0;i<64;i++){y[i]=x[i];for(int j=0;j<64;j++)y[i]-=P[i][j]*x[j];}for(int i=0;i<64;i++)x[i]=y[i];}
  double n=0;for(int i=0;i<64;i++){y[i]=0;for(int j=0;j<64;j++)y[i]+=t[i][j]*x[j];n+=y[i]*y[i];}n=sqrt(n);double m=0;for(int i=0;i<64;i++)m+=x[i]*x[i];l=n/sqrt(m);for(int i=0;i<64;i++)x[i]=y[i]/n;}return l;}
int main(){init();for(double eps=0.70;eps<1.0;eps+=0.02){double w[8][8];for(int a=0;a<8;a++)for(int b=0;b<8;b++)w[a][b]=1+eps*re_[mul[a][inv[b]]];
  for(int i=0;i<64;i++)for(int j=0;j<64;j++){int a=i/8,b=i%8,c=j/8,d=j%8;t[i][j]=w[a][b]*w[a][c]*w[b][d]*w[c][d]/64.;P[i][j]=0;}
  for(int i=0;i<64;i++)for(int g=0;g<8;g++){int j=mul[g][i/8]*8+mul[g][i%8];P[i][j]+=1/8.;}
  double l0=top(0),l1=top(1),r=l1/l0;double T2=0,T2P=0;static double q[64][64];for(int i=0;i<64;i++)for(int j=0;j<64;j++){q[i][j]=0;for(int k=0;k<64;k++)q[i][j]+=t[i][k]*t[k][j];}
  for(int i=0;i<64;i++){T2+=q[i][i];for(int j=0;j<64;j++)T2P+=q[i][j]*P[j][i];}
  if(r<=0.25)printf("eps=%.2f: norm ratio on the complement %.4f <= 1/4 = 4^{-1/s}, s=1; n0=n1=2: charged fraction of Tr t^2 = %.4f, (N/6)4^{-2}=%.4f\n",eps,r,1-T2P/T2,4/6./16);}
 return 0;}
