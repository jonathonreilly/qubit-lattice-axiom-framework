#include "z2.h"
static double eps(const int*n){ double e=0; for(int i=0;i<3;i++){int N[3]; for(int j=0;j<3;j++)N[j]=(j==i)?n[j]:2*n[j]; double d=d_i(i,N); if(d>e)e=d;} return e; }
static int can(const int*n){ for(int i=0;i<3;i++){int N[3]; for(int j=0;j<3;j++)N[j]=(j==i)?n[j]:2*n[j]; if(!dposs(i,N))return 0;} return 1; }
static double r_of(const int*n){ return 0; }
int main(int argc,char**argv){ NPM=atoi(argv[1]); double betas[]={0.45,0.60,0.6561,0.68,0.70,0.73,0.7614,0.78,0.85,1.0,1.3,2.0}; 
  printf("isotropic Z2, d=3. min over n of eps(n): first for boxes with n_0=1, then all boxes.  r(8)=lnZ - linear part not shown\n");
  for(int b=0;b<12;b++){ for(int i=0;i<3;i++)for(int j=0;j<3;j++)tt[i][j]=tanh(betas[b]); reset_cache(); double m1=1e9,m2=1e9; int a1[3]={0},a2[3]={0}; int c1=0,c2=0; double big=0; for(int x=1;x<=4;x++)for(int y=1;y<=4;y++)for(int z=1;z<=24;z++){ int n[3]={x,y,z}; if(z>4&&z%4)continue; if(!can(n))continue; double e=eps(n); c2++; if(e<m2){m2=e;memcpy(a2,n,sizeof n);} if(x==1){c1++; if(e<m1){m1=e;memcpy(a1,n,sizeof n);} } }
     int cub[3]={2,2,2}; if(can(cub))big=eps(cub);
     printf(" beta=%.4f  n0=1: %3d boxes min eps=%.5f at (%d,%d,%d) ; all: %3d boxes min eps=%.5f at (%d,%d,%d) ; eps(2,2,2)=%.5f (2 ln 2=%.5f)\n",betas[b],c1,m1,a1[0],a1[1],a1[2],c2,m2,a2[0],a2[1],a2[2],big,2*log(2)); fflush(stdout);} 
  return 0; }
