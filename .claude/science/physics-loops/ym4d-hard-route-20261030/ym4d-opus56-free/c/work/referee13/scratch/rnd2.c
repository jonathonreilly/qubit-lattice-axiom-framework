/* two passes: first the global minimum l over all starts, then all starts whose shortest chain attains it: first l cells must project to distinct cells */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define G 400
static int N0,N1,N;static int di[8]={-1,-1,-1,0,0,1,1,1},dj[8]={-1,0,1,-1,1,-1,0,1};
static int D_[G][G],stp[G][G],par[G][G],cur=0,qi[G*G],qj[G*G];static int O=G/2;static char S[128];
static int md(int a,int n){a%=n;return a<0?a+n:a;}static int cell(int I,int J){return md(I,N0)*N1+md(J,N1);}
int main(int c_,char**v){N0=atoi(v[1]);N1=atoi(v[2]);int T=atoi(v[3]);srand(atoi(v[4]));N=N0*N1;int depth=N+2;if(depth>O-6)depth=O-6;
 long tested=0,rep=0,lolli=0,lolrep=0;
 for(int t=0;t<T;t++){double p=0.15+0.6*rand()/RAND_MAX;for(int c=0;c<N;c++)S[c]=rand()<p*RAND_MAX;int best[4]={0,1<<29,1<<29,1<<29};
  for(int pass=0;pass<2;pass++)for(int c=0;c<N;c++)if(S[c]){int h=0,q=0;cur++;int i0=c/N1,j0=c%N1;qi[q]=i0;qj[q++]=j0;stp[i0+O][j0+O]=cur;D_[i0+O][j0+O]=0;par[i0+O][j0+O]=-1;int got[4]={0};
    while(h<q){int I=qi[h],J=qj[h],me=h;h++;int d=D_[I+O][J+O];
     if(d&&md(I-i0,N0)==0&&md(J-j0,N1)==0){int m=(I!=i0)|((J!=j0)<<1);for(int D=1;D<4;D++)if(m&D){if(!pass){if(d<best[D])best[D]=d;}
        else if(!got[D]||d==best[D]){char u[128];memset(u,0,sizeof u);int z=par[I+O][J+O],bad=0;while(z>=0){int e=cell(qi[z],qj[z]);if(u[e])bad=1;u[e]=1;z=par[qi[z]+O][qj[z]+O];}
           if(d==best[D]){tested++;rep+=bad;}else{lolli++;lolrep+=bad;}got[D]=1;}}}
     if(d==depth)continue;for(int s=0;s<8;s++){int a=I+di[s],b=J+dj[s];if(a+O<1||a+O>=G-1||b+O<1||b+O>=G-1)continue;if(!S[cell(a,b)]||stp[a+O][b+O]==cur)continue;stp[a+O][b+O]=cur;D_[a+O][b+O]=d+1;par[a+O][b+O]=me;qi[q]=a;qj[q++]=b;}}}
 }
 printf("%dx%d: globally shortest winding chains tested %ld, with repeated cell %ld (longer chains, shortest from their start only: %ld, repeated %ld)\n",N0,N1,tested,rep,lolli,lolrep);return 0;}
