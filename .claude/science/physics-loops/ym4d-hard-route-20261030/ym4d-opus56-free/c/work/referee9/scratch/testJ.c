/* Test J: for every set S on small tori: shortest chain on the covering from a cell to a translate with p_0 != 0.
   Checks l >= N_0 and that the first l cells project to different cells (needed for the bound (N/6)4^{-n_0/s}). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum{W=7};
static int d[(2*W+1)*6][(2*W+1)*6],px[(2*W+1)*6][(2*W+1)*6],py[(2*W+1)*6][(2*W+1)*6],qx[9000],qy[9000];
int main(int argc,char**argv){int N0=atoi(argv[1]),N1=atoi(argv[2]),nc=N0*N1,A=(2*W+1)*N0,B=(2*W+1)*N1; long n=0,badl=0,badd=0,hist[40]={0};
  for(int S=1;S<(1<<nc);S++){int best=999,ok=1; for(int k=0;k<nc;k++)if(S>>k&1){ for(int a=0;a<A;a++)for(int b=0;b<B;b++)d[a][b]=-1; int sx=W*N0+k%N0,sy=W*N1+k/N0,h=0,t=0,done=0; d[sx][sy]=0;px[sx][sy]=-1;qx[t]=sx;qy[t++]=sy;
      while(h<t&&!done){int x=qx[h],y=qy[h++]; if(d[x][y]+1>=best)break; for(int dx=-1;dx<=1&&!done;dx++)for(int dy=-1;dy<=1&&!done;dy++){int X=x+dx,Y=y+dy; if((!dx&&!dy)||X<0||Y<0||X>=A||Y>=B||d[X][Y]>=0)continue; int c=X%N0+N0*(Y%N1); if(!(S>>c&1))continue; d[X][Y]=d[x][y]+1;px[X][Y]=x;py[X][Y]=y;qx[t]=X;qy[t++]=Y;
        if(c==k&&X!=sx){best=d[X][Y];ok=1;long seen=0;int u=px[X][Y],v=py[X][Y];while(u>=0){int cc=u%N0+N0*(v%N1);if(seen>>cc&1)ok=0;seen|=1L<<cc;int nu=px[u][v],nv=py[u][v];u=nu;v=nv;}done=1;}}}}
    if(best<999){n++;hist[best]++;if(best<N0)badl++;if(!ok)badd++;}}
  printf("%dx%d: sets winding in direction 0: %ld, with l<N_0: %ld, with repeated cells: %ld, l:",N0,N1,n,badl,badd);for(int i=0;i<40;i++)if(hist[i])printf(" %d:%ld",i,hist[i]);printf("\n");return 0;}
