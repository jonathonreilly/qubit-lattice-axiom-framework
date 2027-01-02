/* Exhaustive test of the combinatorics of B.9 (3),(4).
   Cells k=(i,j) of Z_{N0} x Z_{N1}; corners of k^ are (I+a,J+b), a,b in {0,1}.
   For every S and every nonempty D subset {0,1}:
   (A) winding decided BY DEFINITION: BFS on the covering (depth up to 2N+2), minimal l
   (B) winding decided independently by the period lattice of each class
   (C) for non winding S: q_mu(X), mu in D, single valued on a lifted component; for winding S not
   (D) every shortest winding chain: first l cells project to distinct cells; l>=L=min_{mu in D}N_mu
   (E) the union bound count and the Bernoulli(1/32) probability */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define G 160
static int N0,N1,N;
static int di[8]={-1,-1,-1,0,0,1,1,1},dj[8]={-1,0,1,-1,1,-1,0,1};
static int dist_[G][G]; static int stamp[G][G]; static int cur=0;
static int qi[G*G],qj[G*G];
static int md(int a,int n){a%=n;return a<0?a+n:a;}
static int fl(int a,int n){return (a-md(a,n))/n;}
static int cell(int I,int J){return md(I,N0)*N1+md(J,N1);}
static int O=G/2;
/* BFS from (i0,j0) ; returns min dist to translate p with p_mu!=0 for mu in D, for D=1,2,3 */
static int bfs(unsigned S,int i0,int j0,int depth,int *best){
  int h=0,t=0;cur++;
  best[1]=best[2]=best[3]=1<<29;
  qi[t]=i0;qj[t++]=j0;stamp[i0+O][j0+O]=cur;dist_[i0+O][j0+O]=0;
  while(h<t){int I=qi[h],J=qj[h];h++;int d=dist_[I+O][J+O];
    if(d>0&&md(I-i0,N0)==0&&md(J-j0,N1)==0){int p0=(I-i0)/N0,p1=(J-j0)/N1;
      int m=(p0!=0)|((p1!=0)<<1);
      for(int D=1;D<4;D++)if((m&D)&&d<best[D])best[D]=d;}
    if(d==depth)continue;
    for(int s=0;s<8;s++){int a=I+di[s],b=J+dj[s];
      if(a+O<1||a+O>=G-1||b+O<1||b+O>=G-1)continue;
      if(!((S>>cell(a,b))&1))continue;
      if(stamp[a+O][b+O]==cur)continue;
      stamp[a+O][b+O]=cur;dist_[a+O][b+O]=d+1;qi[t]=a;qj[t++]=b;}
  }
  return t;
}
/* DFS enumerating all shortest chains of length l from (i0,j0) to an admissible translate */
static long nchains,nbad; static int path[64];
static void dfs(unsigned S,int I,int J,int i0,int j0,int step,int l,int D,unsigned used){
  /* step cells already placed (k^_1..k^_step), current is k^_step */
  if(step==l+1){
    if(md(I-i0,N0)==0&&md(J-j0,N1)==0){int m=((I-i0)!=0)|(((J-j0)!=0)<<1);
      if(m&D){nchains++;unsigned u=0;int ok=1;for(int r=0;r<l;r++){if((u>>path[r])&1)ok=0;u|=1u<<path[r];}if(!ok)nbad++;}}
    return;}
  /* prune: need to be able to come back to a translate: skip pruning except trivial */
  for(int s=0;s<8;s++){int a=I+di[s],b=J+dj[s];int c=cell(a,b);
    if(!((S>>c)&1))continue;path[step]=c;dfs(S,a,b,i0,j0,step+1,l,D,0);}
}
int main(int argc,char**argv){
  N0=atoi(argv[1]);N1=atoi(argv[2]);int enumchains=argc>3?atoi(argv[3]):0;N=N0*N1;
  int depth=2*N+2; if(depth>O-8)depth=O-8;
  long mism=0,qfail=0,qconv=0,lfail=0,wind[4]={0},maxl[4]={0}; double pw[4]={0};
  long lcountfail=0; nchains=nbad=0;
  int minl[4]={99,99,99,99};
  for(unsigned S=0;S<(1u<<N);S++){
    int best[4],bb[4]={0,1<<29,1<<29,1<<29};
    /* independent method: spanning tree potentials + period lattice */
    int cls[32];for(int c=0;c<N;c++)cls[c]=-1;int ncl=0;int permask=0;int phi0[32],phi1[32];
    int st[32];
    int root[32];
    int multi_any[4]={0,0,0,0};
    for(int c=0;c<N;c++)if(((S>>c)&1)&&cls[c]<0){int h=0,t=0;st[t++]=c;cls[c]=ncl;phi0[c]=c/N1;phi1[c]=c%N1;root[ncl]=c;
      while(h<t){int k=st[h++];for(int s=0;s<8;s++){int a=phi0[k]+di[s],b=phi1[k]+dj[s];int e=cell(a,b);if(!((S>>e)&1))continue;
          if(cls[e]<0){cls[e]=ncl;phi0[e]=a;phi1[e]=b;st[t++]=e;}}}
      ncl++;}
    for(int c=0;c<N;c++)if((S>>c)&1)for(int s=0;s<8;s++){int a=phi0[c]+di[s],b=phi1[c]+dj[s];int e=cell(a,b);if(!((S>>e)&1))continue;
        if(a!=phi0[e])permask|=1; if(b!=phi1[e])permask|=2;}
    for(int c=0;c<N;c++)if((S>>c)&1){bfs(S,c/N1,c%N1,depth,best);for(int D=1;D<4;D++)if(best[D]<bb[D])bb[D]=best[D];}
    /* q single valued: component of root in covering up to depth */
    for(int r=0;r<ncl;r++){int t=bfs(S,root[r]/N1,root[r]%N1,depth,best);
      static int q0[64],q1[64],seen[64];for(int v=0;v<N;v++)seen[v]=0;
      for(int z=0;z<t;z++)for(int a=0;a<2;a++)for(int b=0;b<2;b++){int I=qi[z]+a,J=qj[z]+b;int v=cell(I,J);int x0=fl(I,N0),x1=fl(J,N1);
          if(!seen[v]){seen[v]=1;q0[v]=x0;q1[v]=x1;}else{int m=(q0[v]!=x0)|((q1[v]!=x1)<<1);for(int D=1;D<4;D++)if(m&D)multi_any[D]=1;}}}
    int pc=__builtin_popcount(S);double pr=pow(1/32.,pc)*pow(31/32.,N-pc);
    for(int D=1;D<4;D++){int w=(permask&D)!=0;int w2=bb[D]<(1<<29);
      if(w!=w2)mism++;
      if(!w2&&multi_any[D])qfail++;
      if(w2&&!multi_any[D])qconv++;
      if(w2){wind[D]++;pw[D]+=pr;int L=D==1?N0:D==2?N1:(N0<N1?N0:N1);
        if(bb[D]<L)lfail++; if(bb[D]>N)lcountfail++; if(bb[D]>maxl[D])maxl[D]=bb[D]; if(bb[D]<minl[D])minl[D]=bb[D];
        if(enumchains&&bb[D]<=enumchains){for(int c=0;c<N;c++)if((S>>c)&1){path[0]=c;dfs(S,c/N1,c%N1,c/N1,c%N1,1,bb[D],D,0);}}
      }}
  }
  printf("%dx%d subsets=%u mismatch(def vs lattice)=%ld q multivalued though not winding=%ld winding though q single=%ld l<L:%ld l>N:%ld\n",N0,N1,1u<<N,mism,qfail,qconv,lfail,lcountfail);
  for(int D=1;D<4;D++){int L=D==1?N0:D==2?N1:(N0<N1?N0:N1);
    printf("  D=%s winding sets=%ld l range %d..%ld  Bernoulli(1/32) P(wind)=%.3e  bound (N/6)4^-L=%.3e\n",D==1?"{0}":D==2?"{1}":"{0,1}",wind[D],minl[D],maxl[D],pw[D],N/6.*pow(4,-L));}
  if(enumchains)printf("  shortest winding chains enumerated=%ld, with repeated projected cell=%ld\n",nchains,nbad);
  return 0;}
