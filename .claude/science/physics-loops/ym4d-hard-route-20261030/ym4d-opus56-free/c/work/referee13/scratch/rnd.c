/* random S on larger tori: winding by definition (BFS on the covering) vs period lattice; q_mu single valued; l>=L; the first l cells of a shortest chain distinct */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define G 400
static int N0,N1,N;static int di[8]={-1,-1,-1,0,0,1,1,1},dj[8]={-1,0,1,-1,1,-1,0,1};
static int D_[G][G],stp[G][G],par[G][G],cur=0,qi[G*G],qj[G*G];static int O=G/2;static char S[128];
static int md(int a,int n){a%=n;return a<0?a+n:a;}static int fl(int a,int n){return(a-md(a,n))/n;}
static int cell(int I,int J){return md(I,N0)*N1+md(J,N1);}
int main(int c_,char**v){N0=atoi(v[1]);N1=atoi(v[2]);int T=atoi(v[3]);srand(atoi(v[4]));N=N0*N1;int depth=2*N+2;if(depth>O-6)depth=O-6;
 long mis=0,qf=0,qc=0,lf=0,rep=0,w[4]={0},exceed=0;int mxl=0;
 for(int t=0;t<T;t++){double p=0.15+0.6*rand()/RAND_MAX;for(int c=0;c<N;c++)S[c]=rand()<p*RAND_MAX;
  int cl[128],p0[128],p1[128],st[128],root[128],nc=0,pm=0;for(int c=0;c<N;c++)cl[c]=-1;
  for(int c=0;c<N;c++)if(S[c]&&cl[c]<0){int h=0,q=0;st[q++]=c;cl[c]=nc;root[nc++]=c;p0[c]=c/N1;p1[c]=c%N1;while(h<q){int k=st[h++];for(int s=0;s<8;s++){int a=p0[k]+di[s],b=p1[k]+dj[s],e=cell(a,b);if(S[e]&&cl[e]<0){cl[e]=nc-1;p0[e]=a;p1[e]=b;st[q++]=e;}}}}
  for(int c=0;c<N;c++)if(S[c])for(int s=0;s<8;s++){int a=p0[c]+di[s],b=p1[c]+dj[s],e=cell(a,b);if(S[e]){if(a!=p0[e])pm|=1;if(b!=p1[e])pm|=2;}}
  int best[4]={0,1<<29,1<<29,1<<29};int multi=0;
  for(int c=0;c<N;c++)if(S[c]){int h=0,q=0;cur++;int i0=c/N1,j0=c%N1;qi[q]=i0;qj[q++]=j0;stp[i0+O][j0+O]=cur;D_[i0+O][j0+O]=0;par[i0+O][j0+O]=-1;int got[4]={0,0,0,0};
    int q0[128],q1[128];char seen[128];memset(seen,0,sizeof seen);int isroot=(root[cl[c]]==c);
    while(h<q){int I=qi[h],J=qj[h],me=h;h++;int d=D_[I+O][J+O];
     if(isroot)for(int a=0;a<2;a++)for(int b=0;b<2;b++){int X=cell(I+a,J+b),x0=fl(I+a,N0),x1=fl(J+b,N1);if(!seen[X]){seen[X]=1;q0[X]=x0;q1[X]=x1;}else{if(q0[X]!=x0)multi|=1;if(q1[X]!=x1)multi|=2;}}
     if(d&&md(I-i0,N0)==0&&md(J-j0,N1)==0){int m=(I!=i0)|((J!=j0)<<1);for(int D=1;D<4;D++)if((m&D)&&!got[D]){got[D]=1;if(d<best[D]){best[D]=d;}
         /* walk back: cells 1..l (all but the last) */ }
        /* distinctness is claimed only for the overall shortest chain: tested below */}
     if(d==depth)continue;for(int s=0;s<8;s++){int a=I+di[s],b=J+dj[s];if(a+O<1||a+O>=G-1||b+O<1||b+O>=G-1)continue;if(!S[cell(a,b)]||stp[a+O][b+O]==cur)continue;stp[a+O][b+O]=cur;D_[a+O][b+O]=d+1;par[a+O][b+O]=me;qi[q]=a;qj[q++]=b;}}
    for(int D=1;D<4;D++)if(got[D]){/* find a shortest admissible end from this start and test it if it is the current global minimum */
       for(int z=0;z<q;z++){int I=qi[z],J=qj[z];int d=D_[I+O][J+O];if(d==best[D]&&md(I-i0,N0)==0&&md(J-j0,N1)==0&&(((I!=i0)|((J!=j0)<<1))&D)){char u[128];memset(u,0,sizeof u);int z2=par[I+O][J+O];int bad=0;int k=0;while(z2>=0){int e=cell(qi[z2],qj[z2]);if(u[e])bad=1;u[e]=1;z2=par[qi[z2]+O][qj[z2]+O];k++;}
           /* only meaningful if best[D] is final minimum; recheck later by storing */ if(bad)rep++;break;}}}
  }
  for(int D=1;D<4;D++){int a=(pm&D)!=0,b=best[D]<(1<<29);if(a!=b)mis++;if(!b&&(multi&D))qf++;if(b&&!(multi&D))qc++;if(b){w[D]++;int L=D==1?N0:D==2?N1:(N0<N1?N0:N1);if(best[D]<L)lf++;if(best[D]>N)exceed++;if(best[D]>mxl)mxl=best[D];}}
 }
 printf("%dx%d random S:%d  mismatch %ld, q multivalued/not winding %ld, winding/q single %ld, l<L %ld, l>N %ld, repeated cell in shortest chain from a start %ld, winding counts %ld %ld %ld, max l %d\n",N0,N1,T,mis,qf,qc,lf,exceed,rep,w[1],w[2],w[3],mxl);return 0;}
