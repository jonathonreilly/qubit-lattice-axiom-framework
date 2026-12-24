/* torus 2x1 (n_1=1, loops in direction 1), group Q8, d=3: T_2(a,b)=e^{-V(a)/2}K(a,b)e^{-V(b)/2} on 8^4 states.
   (i) kernel (T_2^{M})(a,a)<=(T_2^M)(1,1) for M=2 and for the vacuum Omega(a)<=Omega(1). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int mul[8][8],inv[8];static double re_[8];
static void init(){int q[8][4]={{1,0,0,0},{-1,0,0,0},{0,1,0,0},{0,-1,0,0},{0,0,1,0},{0,0,-1,0},{0,0,0,1},{0,0,0,-1}};
 for(int a=0;a<8;a++)for(int b=0;b<8;b++){int*x=q[a],*y=q[b];int r[4]={x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3],x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2],x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1],x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0]};
  for(int c=0;c<8;c++)if(q[c][0]==r[0]&&q[c][1]==r[1]&&q[c][2]==r[2]&&q[c][3]==r[3])mul[a][b]=c;}
 for(int a=0;a<8;a++){re_[a]=q[a][0];for(int b=0;b<8;b++)if(mul[a][b]==0)inv[a]=b;}}
int main(int argc,char**argv){init();double bM=atof(argv[1]),bL=atof(argv[2]);double w[8],wl[8];for(int c=0;c<8;c++){w[c]=exp(-bM*(1-re_[c]));wl[c]=exp(-bL*(1-re_[c]));}
 int n=4096;float*K=malloc(sizeof(float)*(long)n*n);double*V=malloc(n*8);
 static double E[8][8][8][8];for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int g=0;g<8;g++)for(int h=0;h<8;h++)E[a][b][g][h]=w[mul[mul[mul[a][h]][inv[b]]][inv[g]]];
 for(int a=0;a<n;a++){int x[4]={a>>9,(a>>6)&7,(a>>3)&7,a&7}; /* x0:0->1, x1:1->0, x2 loop at 0, x3 loop at 1 */
  int p=mul[mul[mul[x[0]][x[3]]][inv[x[0]]]][inv[x[2]]],r=mul[mul[mul[x[1]][x[2]]][inv[x[1]]]][inv[x[3]]];V[a]=wl[p]*wl[r];}
 for(int a=0;a<n;a++){int x[4]={a>>9,(a>>6)&7,(a>>3)&7,a&7};double A[64][8][8],B[64][8][8];
  for(int c=0;c<64;c++)for(int g=0;g<8;g++)for(int h=0;h<8;h++){A[c][g][h]=E[x[0]][c/8][g][h]*E[x[1]][c%8][h][g];B[c][g][h]=E[x[2]][c/8][g][g]*E[x[3]][c%8][h][h];}
  for(int b=0;b<n;b++){double s=0;for(int z=0;z<64;z++)s+=A[b>>6][0][z]*B[b&63][0][z];K[(long)a*n+b]=s*sqrt(V[a]*V[b]);}}
 /* M=2 */ double z1=0,m2=0;for(int a=0;a<n;a++){double s=0;for(int b=0;b<n;b++){double k=K[(long)a*n+b];s+=k*k;}if(a==0)z1=s;else if(s/z1>m2)m2=s/z1;}
 double*o=malloc(n*8),*o2=malloc(n*8);for(int a=0;a<n;a++)o[a]=1;
 for(int it=0;it<60;it++){double nr=0;for(int a=0;a<n;a++){double s=0;for(int b=0;b<n;b++)s+=K[(long)a*n+b]*o[b];o2[a]=s;nr+=s*s;}nr=sqrt(nr);for(int a=0;a<n;a++)o[a]=o2[a]/nr;}
 double mo=0;for(int a=1;a<n;a++)if(o[a]/o[0]>mo)mo=o[a]/o[0];
 double mf=9;for(int a=0;a<n;a++)if(fabs(V[a]-1)<1e-12&&o[a]/o[0]<mf)mf=o[a]/o[0];
 printf("bM=%.2f bL=%.2f 2x1: max_{a!=1}Z(a)/Z(1)-1 (M_2=2, factor W(a) included) %.2e ; max Omega(a)/Omega(1)-1 %.2e ; min over flat a %.4f\n",bM,bL,m2-1,mo-1,mf);return 0;}
