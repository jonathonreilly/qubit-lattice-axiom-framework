/* sum over c of size k of sum over pairings 4^{#trails}; check 4^r <= (4/3)^{k-v} * that */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int KM=10; static int later[27][6],nl[27],ldir[27][6]; static int deg[27],dir[3];
static int E[16][2],ne; static long long tot[20]; static long N[20]; static long bad=0;
static int inc[27][6],ni[27];
static int mate[16][2]; /* mate[e][side] = (f*2+side') */
static double sumc; 
static int trails(){ char seen[32]={0}; int c=0; for(int h=0;h<2*ne;h++) if(!seen[h]){ c++; int x=h; do{ seen[x]=1; int y=x^1; seen[y]=1; x=mate[y>>1][y&1]; }while(x!=h&&!seen[x]); } return c; }
static int verts[27],nv;
static void pairv(int i,int mask){ /* pair half-edges at verts[i] */
  if(i==nv){ sumc+=pow(4,trails()); return; }
  int v=verts[i],n=ni[v]; int a=-1; for(int j=0;j<n;j++) if(!(mask>>j&1)){a=j;break;}
  if(a<0){pairv(i+1,0);return;}
  for(int b=a+1;b<n;b++) if(!(mask>>b&1)){ int x=inc[v][a],y=inc[v][b]; mate[x>>1][x&1]=y; mate[y>>1][y&1]=x; pairv(i,mask|1<<a|1<<b); }
}
static void process(int k){ N[k]++; for(int v=0;v<27;v++)ni[v]=0; for(int e=0;e<ne;e++){inc[E[e][0]][ni[E[e][0]]++]=2*e; inc[E[e][1]][ni[E[e][1]]++]=2*e+1;}
  nv=0; int p[27]; for(int v=0;v<27;v++){p[v]=v; if(ni[v])verts[nv++]=v;}
  for(int it=0;it<27;it++){int ch=0; for(int e=0;e<ne;e++){int a=p[E[e][0]],b=p[E[e][1]]; if(a!=b){ch=1; int q=a<b?a:b,o=a<b?b:a; for(int v=0;v<27;v++)if(p[v]==o)p[v]=q;}} if(!ch)break;}
  int nc=0; for(int i=0;i<nv;i++) if(p[verts[i]]==verts[i])nc++;
  sumc=0; pairv(0,0); tot[k]+=(long long)(sumc+.5); double r=k-nv+nc; if(pow(4,r)>pow(4./3,k-nv)*sumc*(1+1e-12))bad++; }
static void rec(int v,int k){ if(v==27){ if(k&&!(dir[0]&1)&&!(dir[1]&1)&&!(dir[2]&1)) process(k); return; }
  int odd=0; for(int x=v;x<27;x++)odd+=deg[x]&1; if(k+(odd+1)/2>KM) return;
  int n=nl[v]; for(int s=0;s<(1<<n);s++){ int c=__builtin_popcount(s); if((deg[v]+c)&1) continue; if(k+c>KM) continue; int save=ne;
    for(int i=0;i<n;i++) if(s>>i&1){int x=later[v][i];deg[x]++;dir[ldir[v][i]]++;E[ne][0]=v;E[ne][1]=x;ne++;}
    rec(v+1,k+c); ne=save; for(int i=0;i<n;i++) if(s>>i&1){int x=later[v][i];deg[x]--;dir[ldir[v][i]]--;} } }
int main(int argc,char**argv){ if(argc>1)KM=atoi(argv[1]); int pw[3]={1,3,9}; for(int v=0;v<27;v++){int n=0; for(int d=0;d<3;d++){int t=v/pw[d]%3; for(int j=1;j<3;j++){int x=v+(((t+j)%3)-t)*pw[d]; if(x>v){later[v][n]=x;ldir[v][n]=d;n++;}}} nl[v]=n;}
  rec(0,0); for(int k=1;k<=KM;k++) if(N[k]) printf("k=%d N=%ld sum_c sum_pairings 4^trails = %lld\n",k,N[k],tot[k]); printf("violations of 4^r bound: %ld\n",bad); }
