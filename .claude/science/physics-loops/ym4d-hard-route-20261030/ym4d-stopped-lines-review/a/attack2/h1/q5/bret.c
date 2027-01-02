/* Exact numbers R_2j of linear non-backtracking closed walks of length 2j on the infinite selected-link graph (own check of the
   table O_j of result B). p_n = vector of n-step non-backtracking walk counts; |p_n|^2 = R_2n + 4 sum_{k<n} 5^(k-1) R_(2n-2k) + 6 5^(n-1). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static const int J[4]={0,2,3,1};
static int col(int i,const int*v){int c=i;for(int j=0;j<4;j++)if(v[j]&1)c^=J[i^j];return c;}
int main(int c,char**a){int n=atoi(a[1]),B=n+1,W=2*B+1;long V=(long)W*W*W*W,st[4]={1,W,(long)W*W,(long)W*W*W};
 /* vertex (site z, slot s): s-th selected direction at z, link z -> z+e_i */
 int dirs[16][2];for(int t=0;t<16;t++){int v[4]={t&1,(t>>1)&1,(t>>2)&1,(t>>3)&1},q=0;for(int i=0;i<4;i++)if(col(i,v)<2)dirs[t][q++]=i;if(q!=2)return 1;}
 long off[16][2][6];int slot[16][2][6];
 for(int t=0;t<16;t++)for(int s=0;s<2;s++){int v[4]={t&1,(t>>1)&1,(t>>2)&1,(t>>3)&1},i=dirs[t][s],m=0;
  for(int j=0;j<4;j++)if(j!=i)for(int sg=-1;sg<=1;sg+=2){ /* plaquette z, i, sg j : other links: (z+sg e_j,i); (base,j) with base z or z-e_j; same +e_i */
    int cand[3][5];for(int q=0;q<3;q++)for(int r=0;r<4;r++)cand[q][r]=0;cand[0][j]=sg;cand[0][4]=i;cand[1][4]=j;if(sg<0)cand[1][j]=-1;cand[2][4]=j;if(sg<0)cand[2][j]=-1;cand[2][i]=1;
    int f=0;for(int q=0;q<3;q++){int w[4];for(int r=0;r<4;r++)w[r]=((v[r]+cand[q][r])%2+2)%2;int tt=w[0]+2*w[1]+4*w[2]+8*w[3];for(int z=0;z<2;z++)if(dirs[tt][z]==cand[q][4]){f++;long o=0;for(int r=0;r<4;r++)o+=cand[q][r]*st[r];off[t][s][m]=o;slot[t][s][m]=z;}}
    if(f!=1){printf("geometry %d\n",f);return 1;}m++;}}
 double*x=calloc(2*V,8),*y=calloc(2*V,8),*z0=calloc(2*V,8);int base=B+(B&1); /* origin with even coordinates */ (void)base;
 int o[4]={B,B,B,B};long O=0;for(int r=0;r<4;r++)O+=o[r]*st[r];
 double R[200]={0};R[0]=1;double*pm=z0,*p=x,*nx=y;p[2*O]=1; /* start slot 0 */
 for(int k=1;k<=n;k++){double an=k==1?0:(k==2?6:5);double nrm=0;
  for(int d3=-k;d3<=k;d3++)for(int d2=-(k-abs(d3));d2<=k-abs(d3);d2++){int r2=k-abs(d3)-abs(d2);for(int d1=-r2;d1<=r2;d1++){int r1=r2-abs(d1);for(int d0=-r1-0;d0<=r1;d0++){}}}
  for(int z3=B-k-0<0?0:B-k;z3<=B+k&&z3<W;z3++)for(int z2=B-k;z2<=B+k;z2++)for(int z1=B-k;z1<=B+k;z1++){int r=abs(z3-B)+abs(z2-B)+abs(z1-B);if(r>k+1)continue;int w=k+1-r;if(w>k)w=k;
   for(int z=B-w;z<=B+w;z++){long s=z+z1*st[1]+z2*st[2]+z3*st[3];int t=(z&1)+2*(z1&1)+4*(z2&1)+8*(z3&1);
    for(int q=0;q<2;q++){double u=0;for(int e=0;e<6;e++){long ix=2*(s+off[t][q][e])+slot[t][q][e];if(ix>=0&&ix<2*V)u+=p[ix];}u-=an*pm[2*s+q];nx[2*s+q]=u;nrm+=u*u;}}}
  double r=nrm-6*pow(5,k-1);for(int m=1;m<k;m++)r-=4*pow(5,m-1)*R[k-m];R[k]=r;double*tmp=pm;pm=p;p=nx;nx=tmp;
  printf("%d %.12g\n",k,R[k]);fflush(stdout);}
 return 0;}
