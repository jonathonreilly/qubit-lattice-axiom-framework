/* Number of finite sets C of plaquettes of Z^d (d = 3, 4) with p in C, connected through common links, every link in an even number
   of plaquettes of C, by size |C| <= nmax.  Method: take a touched link, decide all its plaquettes that are still open, parity even; every C is met exactly once.
   usage: zcount d nmax [file for the sets with |C| <= nlist] [nlist]     box mode for a cross-check: zcount -box d n0 n1 .. (all sizes, free boundary box) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define S 14
static int d,nmax; static int *PL; /* plaquette -> 4 links */ static int (*LP)[6]; static int *LN;
static signed char*st; /* 0 open 1 in 2 out */ static unsigned char*cnt,*tch,*prc; static int touched[4096],nt=0; static int in[256],nin=0;
static uint64_t N[256]; static FILE*fo=NULL;static int nlist=0;static uint64_t nodes=0;
static int ns=1,ext[4]={1,1,1,1};
static int site(int*x){int i=0;for(int m=d-1;m>=0;m--)i=i*ext[m]+x[m];return i;}
static int npl=0,(*PC)[6];
static void build(void){ns=1;for(int m=0;m<d;m++)ns*=ext[m];int nlk=ns*d,mp=ns*d*(d-1)/2;PL=malloc(sizeof(int)*4*mp);PC=malloc(sizeof(int)*6*mp);LP=malloc(sizeof(int)*6*nlk);LN=calloc(nlk,sizeof(int));
  st=calloc(mp,1);cnt=calloc(nlk,1);tch=calloc(nlk,1);prc=calloc(nlk,1);int x[4]={0,0,0,0};
  for(int i=0;i<ns;i++){int t=i;for(int m=0;m<d;m++){x[m]=t%ext[m];t/=ext[m];}
    for(int a=0;a<d;a++)for(int b=a+1;b<d;b++)if(x[a]+1<ext[a]&&x[b]+1<ext[b]){int l[4];l[0]=i*d+a;x[a]++;l[1]=site(x)*d+b;x[a]--;x[b]++;l[2]=site(x)*d+a;x[b]--;l[3]=i*d+b;
      for(int k=0;k<4;k++){PL[4*npl+k]=l[k];LP[l[k]][LN[l[k]]++]=npl;}for(int m=0;m<4;m++)PC[npl][m]=m<d?x[m]:0;PC[npl][4]=a;PC[npl][5]=b;npl++;}}}
static int odd=0;
static inline void put(int q){st[q]=1;in[nin++]=q;for(int k=0;k<4;k++){int l=PL[4*q+k];if(!tch[l]){touched[nt++]=l;tch[l]=1;}cnt[l]++;if(cnt[l]&1)odd++;else odd--;}}
static inline void unput(int q,int nt0){nin--;for(int k=3;k>=0;k--){int l=PL[4*q+k];if(cnt[l]&1)odd--;else odd++;cnt[l]--;}while(nt>nt0)tch[touched[--nt]]=0;st[q]=0;}
static void leaf(void){N[nin]++;if(fo&&nin<=nlist){fprintf(fo,"%d",nin);for(int i=0;i<nin;i++){int*c=PC[in[i]];fprintf(fo," %d,%d,%d,%d,%d,%d",c[0],c[1],c[2],c[3],c[4],c[5]);}fprintf(fo,"\n");}}
static void rec(int from){nodes++;
  if(nin+(odd+3)/4>nmax)return;
  int l=-1;
  if(odd){for(int i=0;i<nt;i++){int t=touched[i];if(!prc[t]&&(cnt[t]&1)){l=t;break;}}if(l<0)return;}
  else{if(nin+6>nmax){leaf();return;} /* a larger closed set would contain a closed set of at least 6 further plaquettes */
    int i=from;for(;i<nt;i++){int t=touched[i];if(!prc[t]){l=t;break;}}from=i;if(l<0){leaf();return;}}
  int U[6],k=0;for(int i=0;i<LN[l];i++)if(st[LP[l][i]]==0)U[k++]=LP[l][i];
  int need=cnt[l]&1;prc[l]=1;int nt0=nt;
  for(int s=0;s<(1<<k);s++){int b=__builtin_popcount(s);if((b&1)!=need||nin+b>nmax)continue;int nts[6];int j=0;
    for(int i=0;i<k;i++)if(s>>i&1){nts[j++]=nt;put(U[i]);}else st[U[i]]=2;
    rec(from);
    for(int i=k-1;i>=0;i--)if(s>>i&1)unput(U[i],nts[--j]);else st[U[i]]=0;}
  prc[l]=0;(void)nt0;}
int main(int c,char**v){
  if(!strcmp(v[1],"-box")){d=atoi(v[2]);for(int m=0;m<d;m++)ext[m]=atoi(v[3+m]);build();nmax=npl;uint64_t T=0;/* p = plaquette 0 and also a middle one */
    for(int w=0;w<2;w++){int p=w?npl/2:0;memset(N,0,sizeof N);put(p);rec(0);unput(p,0);printf("box plaquettes %d p=%d:",npl,p);for(int i=0;i<=npl;i++)if(N[i]){printf(" %d:%llu",i,(unsigned long long)N[i]);T+=N[i];}printf("\n");}return 0;}
  d=atoi(v[1]);nmax=atoi(v[2]);for(int m=0;m<d;m++)ext[m]=S;build();if(c>4){fo=fopen(v[3],"w");nlist=atoi(v[4]);}
  int p=-1;for(int i=0;i<npl;i++){int ok=PC[i][4]==0&&PC[i][5]==1;for(int m=0;m<d;m++)ok&=PC[i][m]==S/2-1;if(ok)p=i;}
  put(p);rec(0);printf("d=%d nmax=%d nodes %llu\n",d,nmax,(unsigned long long)nodes);for(int i=0;i<=nmax;i++)if(N[i])printf("n_%d = %llu\n",i,(unsigned long long)N[i]);if(fo)fclose(fo);return 0;}
