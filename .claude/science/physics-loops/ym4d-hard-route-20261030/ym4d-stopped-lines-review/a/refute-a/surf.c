/* exact area distribution of closed mod-2 surfaces on the 3^3 torus = weight list of twisted spin differences */
#include <stdio.h>
#include <stdlib.h>
static int hh[4][512];
int main(){
  for(int t=0;t<4;t++)for(int s=0;s<512;s++){int c=0;
    for(int y=0;y<3;y++)for(int x=0;x<3;x++){int a=s>>(3*y+x)&1,r=s>>(3*y+(x+1)%3)&1,u=s>>(3*((y+1)%3)+x)&1; c+=(a^r^(t&1)); c+=(a^u^(t>>1&1));}
    hh[t][s]=c;}
  static long long A[82]; for(int i=0;i<82;i++)A[i]=0;
  for(int t=0;t<4;t++){ static long long H[64][10]; /* joint histogram of horizontals sum and nonconst count */
    for(int i=0;i<64;i++)for(int j=0;j<10;j++)H[i][j]=0;
    for(int a=0;a<512;a++)for(int b=0;b<512;b++){int hab=hh[t][a]+hh[t][b],x=a^b; for(int c=0;c<512;c++){int nc=__builtin_popcount(x|(a^c)); H[hab+hh[t][c]][nc]++;}}
    for(int i=0;i<64;i++)for(int j=0;j<10;j++) if(H[i][j]){A[i+2*j]+=H[i][j]; A[i+27-2*j]+=H[i][j];}
  }
  long long tot=0; for(int i=0;i<82;i++){ if(A[i]&1){printf("odd!\n");} A[i]/=2; tot+=A[i]; }
  printf("total %lld 2^29=%lld\n",tot,1LL<<29);
  for(int i=0;i<82;i++) if(A[i]) printf("%d:%lld ",i,A[i]); printf("\n");
  double zs[]={0.415,0.388,0.26,0.234,0.161,0};
  for(int k=0;zs[k]>0;k++){double T=0,p=1; for(int i=0;i<82;i++){T+=A[i]*p;p*=zs[k];} printf("T_%.3f(0)=%.6f\n",zs[k],T);}
  /* MacWilliams: N_m */
  for(int m=0;m<=14;m++){ __int128 S=0; for(int d=0;d<82;d++) if(A[d]){ /* K_m(d) */
      __int128 k0=1,k1=81-2*d,k; if(m==0)k=1; else if(m==1)k=k1; else {for(int l=1;l<m;l++){k=((81-2*d)*k1-(82-l)*k0)/(l+1);k0=k1;k1=k;} k=k1;}
      S+=k*A[d];}
    printf("N_%d=%lld%s ",m,(long long)(S>>29),(S&((1LL<<29)-1))?"(NOT INTEGER)":""); }
  printf("\n");
}
