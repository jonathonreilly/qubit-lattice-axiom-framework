/* Referee L: (a) exact area polynomial T_z(0) of all 2^29 closed surfaces of the 3^3 torus, at the values used in run 2456;
   (b) pentagons on the 3x3 torus: smallest filling area of the difference of two pentagons with the same winding. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static int id(int a,int b,int c){return a+3*b+9*c;}
int main(){ uint32_t mA[3],mB[3]; int st[3]={1,3,9}; for(int m=0;m<3;m++){mA[m]=mB[m]=0;for(int c=0;c<3;c++)for(int b=0;b<3;b++)for(int a=0;a<3;a++){int z[3]={a,b,c};if(z[m]<2)mA[m]|=1u<<id(a,b,c);else mB[m]|=1u<<id(a,b,c);}}
  static uint64_t W[82]; const uint32_t F=(1u<<27)-1;
  for(int t=0;t<8;t++) for(uint32_t s=0;s<(1u<<26);s++){ int d=0; for(int m=0;m<3;m++){ uint32_t r=((s&mA[m])<<st[m])|((s&mB[m])>>(2*st[m])); uint32_t e=(s^r)^((t>>m)&1?F:0); d+=__builtin_popcount(e);} W[d]++; }
  printf("closed surfaces by area:"); for(int d=0;d<=20;d++) if(W[d]) printf(" %d:%llu",d,(unsigned long long)W[d]); printf(" ...\n");
  double zz[4]={0.415,0.26,0.388,0.234},cap[4]={1.188,1.012,1+0.188*pow(0.388/0.415,6),1+0.188*pow(0.234/0.415,6)}; for(int i=0;i<4;i++){ long double s=0; for(int d=0;d<=81;d++) s+=W[d]*powl(zz[i],d); printf("T_z(0) at z=%.3f: %.6Lf (cap used %.6f)\n",zz[i],s,cap[i]); }
  /* pentagons */
  int ea[18],eb[18],dir[18],n=0; for(int r=0;r<3;r++)for(int c=0;c<3;c++){ int v=3*r+c; ea[n]=v;eb[n]=3*r+(c+1)%3;dir[n++]=0; ea[n]=v;eb[n]=3*((r+1)%3)+c;dir[n++]=1; }
  int fb[9]; for(int r=0;r<3;r++)for(int c=0;c<3;c++){ /* face with corner (r,c): right(r,c), down(r,c+1), right(r+1,c), down(r,c) */ fb[3*r+c]=(1<<(2*(3*r+c)))^(1<<(2*(3*r+(c+1)%3)+1))^(1<<(2*(3*((r+1)%3)+c)))^(1<<(2*(3*r+c)+1)); }
  static int area[1<<18]; memset(area,-1,sizeof area); for(int X=0;X<512;X++){ int b=0; for(int i=0;i<9;i++) if(X>>i&1) b^=fb[i]; int a=__builtin_popcount(X); if(area[b]<0||a<area[b]) area[b]=a; }
  int P[36],np=0,win[36]; for(int s=0;s<(1<<18);s++) if(__builtin_popcount(s)==5){ int deg[9]={0},ok=1,vv=0,cnt[2]={0,0}; for(int e=0;e<18;e++) if(s>>e&1){deg[ea[e]]++;deg[eb[e]]++;cnt[dir[e]]++;} for(int v=0;v<9;v++){ if(deg[v]!=0&&deg[v]!=2)ok=0; if(deg[v])vv++; } if(ok&&vv==5){ win[np]=cnt[0]==3?0:1; P[np++]=s; } }
  printf("pentagons %d; ",np); int mx=0; long hist[10]={0}; for(int i=0;i<np;i++){ int k=0; for(int j=0;j<np;j++) if(j!=i&&win[i]==win[j]){ int a=area[P[i]^P[j]]; hist[a<0?9:a]++; if(a==1)k++; } if(k>mx)mx=k; } printf("largest number of partners at area 1: %d (claim: at most 2); ordered pairs by area 1..4: %ld %ld %ld %ld, no filling: %ld\n",mx,hist[1],hist[2],hist[3],hist[4],hist[9]);
  return 0; }
