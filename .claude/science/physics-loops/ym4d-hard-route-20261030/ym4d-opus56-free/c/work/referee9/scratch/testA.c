/* Test A: steps (2)-(4) of B.9 for abstract corner functions u_k.
   alpha in Z_q^V, u_k random integer functions of the three differences of the corner values,
   theta=(t0,t1) in Z_q^2.  term_S(theta)=sum_alpha prod_{k in S}(u_k^theta - m_k)  (arithmetic mod 2^64).
   'winds' is computed by an explicit search on the covering, literally as in the text. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int N0,N1,q,nc;
static u64 tab[16][64]; /* u_k - m_k , index d1+q*d2+q*q*d3 */
static u64 rng=88172645463325252ULL;
static u64 rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
/* literal search on the covering: window of offsets -W..W in units of periods */
#define W 6
static int dist[ (2*W+1)*8 ][ (2*W+1)*8 ];
static int qx[200000],qy[200000];
static int winds(int S,int*minl,int*distinct_ok){
  int best=1<<30; *distinct_ok=1;
  int A=(2*W+1)*N0,B=(2*W+1)*N1;
  static int px[(2*W+1)*8][(2*W+1)*8],py[(2*W+1)*8][(2*W+1)*8];
  for(int k=0;k<nc;k++) if(S>>k&1){
    int i0=k%N0,j0=k/N0;
    for(int a=0;a<A;a++)for(int b=0;b<B;b++)dist[a][b]=-1;
    int h=0,t=0; int sx=W*N0+i0,sy=W*N1+j0; dist[sx][sy]=0; px[sx][sy]=-1; qx[t]=sx;qy[t++]=sy;
    int done=0;
    while(h<t&&!done){int x=qx[h],y=qy[h++];
      for(int dx=-1;dx<=1&&!done;dx++)for(int dy=-1;dy<=1&&!done;dy++){ if(!dx&&!dy)continue;
        int X=x+dx,Y=y+dy; if(X<0||Y<0||X>=A||Y>=B)continue;
        int c=(X%N0)+N0*(Y%N1); if(!(S>>c&1))continue; if(dist[X][Y]>=0)continue;
        dist[X][Y]=dist[x][y]+1; px[X][Y]=x;py[X][Y]=y; qx[t]=X;qy[t++]=Y;
        if(c==k){ /* translate by p!=0 */
          int l=dist[X][Y]; 
          if(l<best){best=l;
            /* check: first l cells project to different cells */
            int seen=0,ok=1; int u=px[X][Y],v=py[X][Y]; int cnt=0;
            while(u>=0){int cc=(u%N0)+N0*(v%N1); if(seen>>cc&1)ok=0; seen|=1<<cc; cnt++; int nu=px[u][v],nv=nu>=0?py[u][v]:0; u=nu;v=nv;}
            if(cnt!=l)ok=0; *distinct_ok=ok;}
          done=1;}
      }}
  }
  *minl=best; return best<(1<<30);
}
int main(int argc,char**argv){
  N0=atoi(argv[1]);N1=atoi(argv[2]);q=atoi(argv[3]); if(argc>4)rng^=strtoull(argv[4],0,10)*0x9E3779B97F4A7C15ULL; for(int i=0;i<10;i++)rnd();
  nc=N0*N1; int nS=1<<nc; int q3=q*q*q;
  for(int k=0;k<nc;k++){u64 mn=~0ULL; for(int i=0;i<q3;i++){tab[k][i]=1+rnd()%1000; if(tab[k][i]<mn)mn=tab[k][i];} for(int i=0;i<q3;i++)tab[k][i]-=mn;}
  long na=1; for(int i=0;i<nc;i++)na*=q;
  u64*T=calloc((size_t)nS,8),*T0=calloc((size_t)nS,8),*pr=malloc((size_t)nS*8);
  int*w=malloc(nS*sizeof(int)); int m=N0<N1?N0:N1; int nw=0,badl=0,badd=0; int hist[64]={0};
  for(int S=0;S<nS;S++){int ml,dk; w[S]=winds(S,&ml,&dk); if(w[S]){nw++; if(ml<m)badl++; if(!dk)badd++; hist[ml]++;}}
  printf("torus %dx%d q=%d: sets %d, winding %d, winding sets with minimal l<m: %d, with repeated cells in minimal sequence: %d\n",N0,N1,q,nS,nw,badl,badd);
  printf("  histogram of minimal l:"); for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]); printf("\n");
  int a[16];
  for(int t0=0;t0<q;t0++)for(int t1=0;t1<q;t1++){
    memset(T,0,(size_t)nS*8);
    for(long x=0;x<na;x++){ long y=x; for(int i=0;i<nc;i++){a[i]=y%q;y/=q;}
      pr[0]=1;
      for(int k=0;k<nc;k++){int i=k%N0,j=k/N0; int i1=(i+1)%N0,j1=(j+1)%N1; int si=(i+1>=N0)?t0:0,sj=(j+1>=N1)?t1:0;
        int A1=a[i+N0*j],A2=a[i1+N0*j]+si,A4=a[i+N0*j1]+sj,A3=a[i1+N0*j1]+si+sj;
        int d1=((A2-A1)%q+q)%q,d2=((A4-A1)%q+q)%q,d3=((A3-A1)%q+q)%q;
        u64 v=tab[k][d1+q*d2+q*q*d3]; int half=1<<k; for(int s=0;s<half;s++)pr[half+s]=pr[s]*v;}
      for(int s=0;s<nS;s++)T[s]+=pr[s];
    }
    if(!t0&&!t1){memcpy(T0,T,(size_t)nS*8);continue;}
    int vio=0,eqw=0; for(int s=0;s<nS;s++){ if(!w[s]&&T[s]!=T0[s])vio++; if(w[s]&&T[s]==T0[s])eqw++; }
    printf("  theta=(%d,%d): non-winding sets with different terms: %d ; winding sets with equal terms: %d of %d\n",t0,t1,vio,eqw,nw);
  }
  return 0;}
