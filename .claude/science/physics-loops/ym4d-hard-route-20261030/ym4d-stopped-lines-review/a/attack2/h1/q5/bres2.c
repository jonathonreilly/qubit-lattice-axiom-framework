/* Own upper bound for the number of linear non-backtracking closed walks with zero residue mark (table N_j of result B).
   Graph folded to M cells of 2^4 sites by a linear form, K random label bits for the 32 complementary link types, average over all 2^K characters.
   Any choice gives an upper bound for the lattice count; more bits and cells give a tighter one. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static const int J[4]={0,2,3,1};
static int col(int i,const int*v){int c=i;for(int j=0;j<4;j++)if(v[j]&1)c^=J[i^j];return c;}
int main(int c,char**a){int M=atoi(a[1]),K=atoi(a[2]),n=c>8?atoi(a[8]):24;int g[4]={atoi(a[3]),atoi(a[4]),atoi(a[5]),atoi(a[6])};unsigned long long rs=strtoull(a[7],0,10);
 int sel[16][2],cmp[16][4],lab[32];for(int t=0;t<16;t++){int v[4]={t&1,(t>>1)&1,(t>>2)&1,(t>>3)&1},q=0,r=0;for(int i=0;i<4;i++){cmp[t][i]=-1;if(col(i,v)<2)sel[t][q++]=i;else cmp[t][i]=2*t+r++;}}
 for(int i=0;i<32;i++){rs=rs*6364136223846793005ULL+1442695040888963407ULL;lab[i]=(rs>>33)&((1<<K)-1);}
 int nb[32][6],sh[32][6],mk[32][6];
 for(int t=0;t<16;t++)for(int s=0;s<2;s++){int v[4]={t&1,(t>>1)&1,(t>>2)&1,(t>>3)&1},i=sel[t][s],m=0;
  for(int j=0;j<4;j++)if(j!=i)for(int sg=-1;sg<=1;sg+=2){int cand[3][5];memset(cand,0,sizeof cand);cand[0][j]=sg;cand[0][4]=i;cand[1][4]=j;cand[2][4]=j;if(sg<0)cand[1][j]=cand[2][j]=-1;cand[2][i]=1;
   int f=0,x=0;for(int q=0;q<3;q++){int w[4],tt=0,z=0;for(int r=0;r<4;r++){int y=v[r]+cand[q][r];int p=((y%2)+2)%2;w[r]=(y-p)/2;tt|=p<<r;z+=g[r]*w[r];}int k=cand[q][4];
     if(cmp[tt][k]>=0)x^=lab[cmp[tt][k]];else{f++;nb[2*t+s][m]=2*tt+(sel[tt][1]==k);sh[2*t+s][m]=((z%M)+M)%M;}}
   if(f!=1){printf("geometry\n");return 1;}mk[2*t+s][m]=x;m++;}}
 long N=32L*M;double*x=malloc(8*N),*y=malloc(8*N),*z=malloc(8*N);double S[64]={0};long C=1L<<K;
 for(long ch=0;ch<C;ch++){double sg[32][6];for(int u=0;u<32;u++)for(int e=0;e<6;e++)sg[u][e]=__builtin_parity(mk[u][e]&ch)?-1:1;
  double*pm=z,*p=x,*nx=y;memset(pm,0,8*N);memset(p,0,8*N);p[0]=1;double R[64];R[0]=1;
  for(int k=1;k<=n;k++){double an=k==1?0:(k==2?6:5),nrm=0;
   for(int u=0;u<32;u++){double*o=nx+(long)u*M,*pp=pm+(long)u*M;for(int q=0;q<M;q++)o[q]=-an*pp[q];
    for(int e=0;e<6;e++){double*src=p+(long)nb[u][e]*M,w=sg[u][e];int h=sh[u][e];for(int q=0;q<M-h;q++)o[q]+=w*src[q+h];for(int q=M-h;q<M;q++)o[q]+=w*src[q+h-M];}
    for(int q=0;q<M;q++)nrm+=o[q]*o[q];}
   double r=nrm-6*pow(5,k-1);for(int m=1;m<k;m++)r-=4*pow(5,m-1)*R[k-m];R[k]=r;S[k]+=r;double*t=pm;pm=p;p=nx;nx=t;}}
 for(int k=1;k<=n;k++)printf("%d %.12g\n",k,S[k]/C);return 0;}
