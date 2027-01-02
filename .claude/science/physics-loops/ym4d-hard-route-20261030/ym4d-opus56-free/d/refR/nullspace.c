// Referee R, own test 1.  Algebraic content of Lemma B.10, exact mod p.
// Chain on a finite graph (all self loops allowed, so T = c + A is >= 0 for large c), flip sig = involutive automorphism.
// s = 8 steps, w = 1 = s/8.  Rules o_j(a,b,c), j mod 8, on allowed triples.
// sym bit 1: half translation o_{j+4} = o_j ; bit 2: reflection o_{-j}(c,b,a) = o_j(a,b,c) ; bit 4: o_j(sig.) = o_j.
// N_s = rules whose sum vanishes on ALL loops of length s.  Question: do they vanish on all loops of length ks closed by sig^e ?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; static const u64 P=2147483647ULL;
#define NM 16
#define S 8
static int n,adj[NM][NM],sg[NM],dist[NM][NM]; static int id[S][NM][NM][NM],par[S*NM*NM*NM]; static int col[S*NM*NM*NM],nc;
static u64 pw(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
static int fnd(int x){while(par[x]!=x)x=par[x]=par[par[x]];return x;}
#define ID(j,a,b,c) ((((j)*n+(a))*n+(b))*n+(c))
static u64 *B[4000]; static int piv[4000],rk; static int nl; static int x[S+2];
static void addrow(void){static u64 r[4000];memset(r,0,sizeof(u64)*nc);
  for(int j=0;j<S;j++){int a=x[(j+S-1)%S],b=x[j],c=x[(j+1)%S];r[col[fnd(ID(j,a,b,c))]]+=1;}
  for(int i=0;i<rk;i++){u64 f=r[piv[i]];if(f){f=P-f;for(int k=0;k<nc;k++)r[k]=(r[k]+f*B[i][k])%P;}}
  int k=0;while(k<nc&&!r[k])k++; if(k==nc)return; u64 iv=pw(r[k],P-2);B[rk]=malloc(sizeof(u64)*nc);for(int i=0;i<nc;i++)B[rk][i]=r[i]*iv%P;piv[rk]=k;
  for(int i=0;i<rk;i++){u64 f=B[i][k];if(f){f=P-f;for(int q=0;q<nc;q++)B[i][q]=(B[i][q]+f*B[rk][q])%P;}} rk++;}
static void rec(int j){if(j==S){if(adj[x[S-1]][x[0]]){nl++;addrow();}return;}for(int y=0;y<n;y++)if(adj[x[j-1]][y]&&dist[y][x[0]]<=S-j){x[j]=y;rec(j+1);}}
static u64 val[4000];
static u64 O(int j,int a,int b,int c){return val[col[fnd(ID(((j%S)+S)%S,a,b,c))]];}
static int check(int L,int e){ // 1 if the sum vanishes on all loops of length L closed by sig^e
  static u64 v[2][NM][NM];static char h[2][NM][NM];
  for(int x0=0;x0<n;x0++)for(int x1=0;x1<n;x1++)if(adj[x0][x1]){int X0=e?sg[x0]:x0,X1=e?sg[x1]:x1;memset(h,0,sizeof h);int cu=0;h[0][x0][x1]=1;v[0][x0][x1]=0;
    if(dist[x1][X0]>L-1)continue;
    for(int j=1;j<L;j++){int nx=1-cu;memset(h[nx],0,sizeof h[nx]);
      for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(h[cu][a][b])for(int c=0;c<n;c++)if(adj[b][c]&&dist[c][X0]<=L-j-1){u64 w=(v[cu][a][b]+O(j,a,b,c))%P;
        if(h[nx][b][c]){if(v[nx][b][c]!=w)return 0;}else{h[nx][b][c]=1;v[nx][b][c]=w;}}
      cu=nx;}
    for(int a=0;a<n;a++)if(h[cu][a][X0]){u64 w=(v[cu][a][X0]+O(L,a,X0,X1))%P;if(w)return 0;}}
  return 1;}
static int run(int sym,const char*name){int N=S*n*n*n;for(int i=0;i<N;i++)par[i]=i;
  for(int j=0;j<S;j++)for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)if(adj[a][b]&&adj[b][c]){int i=ID(j,a,b,c),k;
    if(sym&1){k=ID((j+S/2)%S,a,b,c);par[fnd(i)]=fnd(k);} if(sym&2){k=ID((S-j)%S,c,b,a);par[fnd(i)]=fnd(k);} if(sym&4){k=ID(j,sg[a],sg[b],sg[c]);par[fnd(i)]=fnd(k);}}
  nc=0;for(int i=0;i<N;i++)col[i]=-1; for(int j=0;j<S;j++)for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)if(adj[a][b]&&adj[b][c]){int r=fnd(ID(j,a,b,c));if(col[r]<0)col[r]=nc++;}
  if(nc>=4000){printf("too many\n");return 0;}
  for(int i=0;i<rk;i++)free(B[i]);rk=0;nl=0; for(int y=0;y<n;y++){x[0]=y;rec(1);}
  char isp[4000]={0};for(int i=0;i<rk;i++)isp[piv[i]]=1; for(int k=0;k<nc;k++)val[k]=isp[k]?0:((u64)rand()*31+rand())%P;
  for(int i=0;i<rk;i++){u64 t=0;for(int k=0;k<nc;k++)if(!isp[k])t=(t+B[i][k]*val[k])%P;val[piv[i]]=(P-t)%P;}
  printf("%-34s sym=%d n=%d loops(s)=%d unknowns=%d nullity=%d | s:%d",name,sym,n,nl,nc,nc-rk,check(S,0));
  int ok=1;for(int k=2;k<=4;k++)for(int e=0;e<2;e++){if(e&&!(sym&4)){continue;}int r=check(k*S,e);printf(" %d%s:%d",k*S,e?"sig":"",r);ok&=r;}printf("\n");return ok;}
static void floyd(void){for(int i=0;i<n;i++)for(int j=0;j<n;j++)dist[i][j]=i==j?0:adj[i][j]?1:99;for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(dist[i][k]+dist[k][j]<dist[i][j])dist[i][j]=dist[i][k]+dist[k][j];}
static void cyc(int m){n=m;memset(adj,0,sizeof adj);for(int i=0;i<n;i++){adj[i][i]=adj[i][(i+1)%n]=adj[(i+1)%n][i]=1;sg[i]=(i+n/2)%n;}floyd();}
int main(void){setvbuf(stdout,0,_IONBF,0);char nm[64];int bad=0;
  for(int m=8;m<=14;m+=2){cyc(m);sprintf(nm,"cycle, sig=rotation");if(!run(7,nm))bad++;}
  for(int m=8;m<=14;m+=2){cyc(m);for(int i=0;i<n;i++)sg[i]=(n-i)%n;sprintf(nm,"cycle, sig=reflection of states");if(!run(7,nm))bad++;}
  for(int m=8;m<=14;m+=2){cyc(m);sprintf(nm,"cycle, no loop-reflection");run(5,nm);}
  for(int m=8;m<=14;m+=2){cyc(m);sprintf(nm,"cycle, no half translation");run(6,nm);}
  // random graphs with involution, components allowed
  for(int seed=1;seed<=40;seed++){srand(seed);n=2*(4+rand()%3);int m=n/2;memset(adj,0,sizeof adj);for(int i=0;i<n;i++){adj[i][i]=1;sg[i]=(i+m)%n;}
    int E=m-1+rand()%3;for(int k=0;k<E;k++){int a=rand()%n,b=rand()%n;adj[a][b]=adj[b][a]=1;adj[sg[a]][sg[b]]=adj[sg[b]][sg[a]]=1;}floyd();sprintf(nm,"random graph %d",seed);if(!run(7,nm))bad++;}
  printf("violations with (B.13): %d\n",bad);return 0;}
