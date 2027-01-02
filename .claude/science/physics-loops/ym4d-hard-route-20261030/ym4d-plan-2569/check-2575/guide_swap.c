// Guide only. The tree-frame exchange of INPUT:163-171 on a periodic 4D SU(2) lattice.
// Checks on random configurations (gauge-scrambled, link noise eps):
//  1 sigma is an involution; 2 marks A1 o sigma = A2 and A2 o sigma = A1 for gauge-invariant loops in the inner cube;
//  3 cut links and everything outside the two enlarged cubes unchanged; 4 action change = change over faces that touch a swapped link
//    and leave the inner cube; 5 |Delta| / (sum over enlarged-cube faces of H_p) stays bounded.
// Fail line: any of 1-4 worse than 1e-10; for 5 growth with 1/eps.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;} Q;
static Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static Q inv(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static double U01(void){return (rand()+0.5)/(RAND_MAX+1.0);}
static double gs(void){return sqrt(-2*log(U01()))*cos(2*M_PI*U01());}
static Q nrm(Q x){double n=sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d);x.a/=n;x.b/=n;x.c/=n;x.d/=n;return x;}
static Q haar(void){Q q={gs(),gs(),gs(),gs()};return nrm(q);}
static Q near1(double e){Q q={1,e*gs(),e*gs(),e*gs()};return nrm(q);}
enum{LS=6,LT=14,V=LS*LS*LS*LT};
static int id(int x,int y,int z,int t){x=(x+LS)%LS;y=(y+LS)%LS;z=(z+LS)%LS;t=(t+LT)%LT;return x+LS*(y+LS*(z+LS*t));}
static void co(int s,int*c){c[0]=s%LS;s/=LS;c[1]=s%LS;s/=LS;c[2]=s%LS;s/=LS;c[3]=s;}
static int up(int s,int m){int c[4];co(s,c);c[m]++;return id(c[0],c[1],c[2],c[3]);}
typedef Q Cf[V][4];
static double H(Cf u,int s,int i,int j){Q p=mul(mul(u[s][i],u[up(s,i)][j]),mul(inv(u[up(s,j)][i]),inv(u[s][j])));return 1-p.a;}
// enlarged cube: spatial 0..4, time T0-1..T0+3; inner cube: 1..3, T0..T0+2
static int inBox(int s,int t0,int in){int c[4];co(s,c);for(int k=0;k<3;k++)if(c[k]<(in?1:0)||c[k]>(in?3:4))return 0;return c[3]>=(in?t0:t0-1)&&c[3]<=(in?t0+2:t0+3);}
static int par[V],pdir[V],ord[V],nord;static char tree[V][4]; // tree of cube 1; cube 2 by translation
static void mktree(int t0){int q[V],h=0,e=0;static char seen[V];memset(seen,0,sizeof seen);memset(tree,0,sizeof tree);nord=0;
 int r=id(1,1,1,t0);q[e++]=r;seen[r]=1;par[r]=-1;
 for(int pass=0;pass<2;pass++){ h=0; while(h<e){int s=q[h++];if(!pass||1){for(int m=0;m<4;m++)for(int sg=0;sg<2;sg++){int c[4];co(s,c);c[m]+=sg?-1:1;
   if(c[m]<0||(m<3&&c[m]>=LS)||(m==3&&c[m]>=LT))continue;int n=id(c[0],c[1],c[2],c[3]);if(seen[n]||!inBox(n,t0,pass==0))continue;
   seen[n]=1;par[n]=s;pdir[n]=sg?m+4:m;tree[sg?n:s][m]=1;q[e++]=n;}}} }
 for(int i=0;i<e;i++)ord[nord++]=q[i];}
static int shiftT(int s,int b){int c[4];co(s,c);return id(c[0],c[1],c[2],c[3]+b);}
static void gauge(Cf u,int b,Q*g){for(int i=0;i<nord;i++){int s=ord[i],S=shiftT(s,b);if(par[s]<0){Q o={1,0,0,0};g[S]=o;continue;}int P=shiftT(par[s],b);
  // V = g(x) U g(y)^-1 = 1 on tree bonds
  if(pdir[s]<4)g[S]=mul(g[P],u[P][pdir[s]]);else g[S]=mul(g[P],inv(u[S][pdir[s]-4]));}}
static void swapc(Cf u,Cf w,int t0,int b){static Q g[V];memcpy(w,u,sizeof(Cf));for(int i=0;i<V;i++){Q o={1,0,0,0};g[i]=o;}gauge(u,0,g);gauge(u,b,g);
 for(int s=0;s<V;s++)for(int m=0;m<4;m++){int e=up(s,m);if(!inBox(s,t0,1)||!inBox(e,t0,1)||tree[s][m])continue;int c[4],d[4];co(s,c);co(e,d);
   int S=shiftT(s,b),E=shiftT(e,b);Q v1=mul(mul(g[s],u[s][m]),inv(g[e])),v2=mul(mul(g[S],u[S][m]),inv(g[E]));
   w[s][m]=mul(mul(inv(g[s]),v2),g[e]);w[S][m]=mul(mul(inv(g[S]),v1),g[E]);}}
static Q wl(Cf u,int s,const int*p,int n){Q r={1,0,0,0};for(int i=0;i<n;i++){int d=p[i];if(d<4){r=mul(r,u[s][d]);s=up(s,d);}else{int c[4];co(s,c);c[d-4]--;s=id(c[0],c[1],c[2],c[3]);r=mul(r,inv(u[s][d-4]));}}return r;}
static double mark(Cf u,int t0,int b){static const int a[4]={0,1,4,5},c[8]={0,0,3,3,4,4,7,7},d[6]={0,1,3,4,5,7},e[8]={2,2,3,1,6,6,5,7};int s=shiftT(id(1,1,1,t0),b);
 Q q1=wl(u,s,a,4),q2=wl(u,s,c,8),q3=wl(u,s,d,6),q4=wl(u,s,e,8);return q1.a+2*q2.a*q3.a-0.7*q4.a*q4.a+q2.a;}
static Cf u,w,z;
int main(void){srand(2575);int t0=2,b=6;mktree(t0);double e1=0,e2=0,e3=0,e4=0,inv5=0;int nt=0;for(int s=0;s<V;s++)for(int m=0;m<4;m++)nt+=tree[s][m];
 printf("tree bonds %d (sites in enlarged cube 625, so 624 expected)\n",nt);
 double eps[6]={2,0.5,0.1,0.02,0.004,0.0008};for(int k=0;k<6;k++){double rmax=0,mv=0;for(int tr=0;tr<10;tr++){
  static Q h[V];for(int s=0;s<V;s++)h[s]=haar();for(int s=0;s<V;s++)for(int m=0;m<4;m++)u[s][m]=mul(mul(h[s],k==0?haar():near1(eps[k])),inv(h[up(s,m)]));
  swapc(u,w,t0,b);swapc(w,z,t0,b);
  for(int s=0;s<V;s++)for(int m=0;m<4;m++){double x=fabs(z[s][m].a-u[s][m].a)+fabs(z[s][m].b-u[s][m].b)+fabs(z[s][m].c-u[s][m].c)+fabs(z[s][m].d-u[s][m].d);if(x>e1)e1=x;
    int e=up(s,m);int in=(inBox(s,t0,1)&&inBox(e,t0,1))||(inBox(s,t0+b,1)&&inBox(e,t0+b,1));if(!in){double y=fabs(w[s][m].a-u[s][m].a)+fabs(w[s][m].b-u[s][m].b);if(y>e3)e3=y;}}
  double x=fabs(mark(w,t0,0)-mark(u,t0,b))+fabs(mark(w,t0,b)-mark(u,t0,0));if(x>e2)e2=x;double y=fabs(mark(u,t0,0)-mark(u,t0,b));if(y>mv)mv=y;
  double D=0,B=0,HB=0;for(int s=0;s<V;s++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){double hu=H(u,s,i,j),hw=H(w,s,i,j);D+=hw-hu;
    int si=up(s,i),sj=up(s,j),sij=up(si,j);int c1[4]={s,si,sj,sij};
    int en1=1,en2=1,in1=1,in2=1;for(int q=0;q<4;q++){en1&=inBox(c1[q],t0,0);en2&=inBox(c1[q],t0+b,0);in1&=inBox(c1[q],t0,1);in2&=inBox(c1[q],t0+b,1);}
    if(en1||en2){HB+=hu;if(!in1&&!in2)B+=hw-hu;}}
  double er=fabs(D-B)/(1e-300+HB);if(er>e4)e4=er;double r=fabs(D)/HB;if(r>rmax)rmax=r;}
  printf("link noise %.4f: max |Delta|/(beta sum H over enlarged cubes) = %.3f   size of A1-A2 seen %.2e\n",eps[k],rmax,mv);}
 printf("involution %.1e  mark exchange %.1e  outside unchanged %.1e  boundary-only action change %.1e  -> %s\n",e1,e2,e3,e4,(e1<1e-10&&e2<1e-10&&e3<1e-10&&e4<1e-10)?"PASS":"FAIL");return 0;}
