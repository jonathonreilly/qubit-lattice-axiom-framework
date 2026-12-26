/* Exact tests of Appendix C on small three-dimensional tori, for finite groups with a central element z, h(zg) = -h(g).
   Transfer matrices on gauge orbits.  Groups: Z_2, Z_4 (h = cos), Q_8 (h = half trace).
   Checks: Z^tw by direction 0 (C_1), direction 1 (C_0), direction 2 (V'); Lemma C.1 (a)-(d); Lemma C.4 for Z_2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef double D;
static int N,mul[8][8],inv[8],zc; static D h[8]; static const char*gname;
static void setgroup(int which){
  if(which==0){N=2;gname="Z_2";for(int a=0;a<2;a++){for(int b=0;b<2;b++)mul[a][b]=(a+b)%2;}h[0]=1;h[1]=-1;zc=1;}
  if(which==1){N=4;gname="Z_4";for(int a=0;a<4;a++)for(int b=0;b<4;b++)mul[a][b]=(a+b)%4;h[0]=1;h[1]=0;h[2]=-1;h[3]=0;zc=2;}
  if(which==2){N=8;gname="Q_8"; /* index = 2*u + s, u in {1,i,j,k}, s sign */
    int t[4][4]={{0,1,2,3},{1,0,3,2},{2,3,0,1},{3,2,1,0}}; int sg[4][4]={{0,0,0,0},{0,1,0,1},{0,1,1,0},{0,0,1,1}};
    for(int a=0;a<8;a++)for(int b=0;b<8;b++){int u=a/2,v=b/2;mul[a][b]=2*t[u][v]+((a%2+b%2+sg[u][v])%2);}
    for(int a=0;a<8;a++)h[a]=(a==0)?1:(a==1)?-1:0; zc=1;}
  for(int a=0;a<N;a++)for(int b=0;b<N;b++)if(mul[a][b]==0)inv[a]=b;
  for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int c=0;c<N;c++)if(mul[mul[a][b]][c]!=mul[a][mul[b][c]]){printf("not associative\n");exit(1);}
}
/* slice: sides La, Lb; links Ua(x)=c[2*s], Ub(x)=c[2*s+1], s = xa + La*xb */
static int La,Lb,ns,nl; static int na[64],nb[64];
static void setslice(int a,int b){La=a;Lb=b;ns=a*b;nl=2*ns;for(int y=0;y<b;y++)for(int x=0;x<a;x++){int s=x+a*y;na[s]=(x+1)%a+a*y;nb[s]=x+a*((y+1)%b);}}
static long ipow(int b,int e){long r=1;while(e--)r*=b;return r;}
static void dec(long c,int*u,int n){for(int i=0;i<n;i++){u[i]=c%N;c/=N;}}
static long enc(int*u,int n){long c=0;for(int i=n-1;i>=0;i--)c=c*N+u[i];return c;}
static void gact(int*g,int*u,int*v){for(int s=0;s<ns;s++){v[2*s]=mul[mul[g[s]][u[2*s]]][inv[g[na[s]]]];v[2*s+1]=mul[mul[g[s]][u[2*s+1]]][inv[g[nb[s]]]];}}
static D plaq(int*u,int s){int p=mul[mul[u[2*s]][u[2*na[s]+1]]][mul[inv[u[2*nb[s]]]][inv[u[2*s+1]]]];return h[p];}
static int norb;static long*rep;static D*wt;static int*orb;
static void orbits(void){long nc=ipow(N,nl),ng=ipow(N,ns);orb=malloc(nc*sizeof(int));for(long c=0;c<nc;c++)orb[c]=-1;rep=malloc(sizeof(long)*nc);wt=malloc(sizeof(D)*nc);norb=0;
  int u[32],v[32],g[16];
  for(long c=0;c<nc;c++)if(orb[c]<0){long cnt=0;dec(c,u,nl);for(long q=0;q<ng;q++){dec(q,g,ns);gact(g,u,v);long e=enc(v,nl);if(orb[e]<0){orb[e]=norb;cnt++;}}rep[norb]=c;wt[norb]=(D)cnt/nc;norb++;}
}
static void freeorb(void){free(orb);free(rep);free(wt);}
/* transfer matrix t_ij = w_j avg_g K^(U_i, gU_j); bs = coupling inside slice, ba, bb = couplings of time with directions a, b.
   tw=1: slice plaquette at site 0 has sign -1.  R>0: multiply by L(U_i)^-1 L(gU_j) (Z_2 only), L = product of Ua(0..R-1, yb=0) */
static void transfer(D*t,D bs,D ba,D bb,int tw,int R){
  long ng=ipow(N,ns);D wa[8],wb[8];for(int a=0;a<N;a++){wa[a]=exp(-ba*(1-h[a]));wb[a]=exp(-bb*(1-h[a]));}
  int*U=malloc(sizeof(int)*norb*nl);D*ev=malloc(sizeof(D)*norb);
  for(int i=0;i<norb;i++){dec(rep[i],U+i*nl,nl);D V=0;for(int s=0;s<ns;s++){D x=plaq(U+i*nl,s);if(tw&&s==0)x=-x;V+=bs*(1-x);}ev[i]=exp(-V/2);}
  memset(t,0,sizeof(D)*norb*norb);
  int g[16],v[32];
  for(long q=0;q<ng;q++){dec(q,g,ns);
    for(int j=0;j<norb;j++){gact(g,U+j*nl,v);D lj=1;for(int x=0;x<R;x++)lj*=h[v[2*x]];
      for(int i=0;i<norb;i++){int*u=U+i*nl;D w=1;for(int s=0;s<ns;s++)w*=wa[mul[u[2*s]][inv[v[2*s]]]]*wb[mul[u[2*s+1]][inv[v[2*s+1]]]];
        if(R){D li=1;for(int x=0;x<R;x++)li*=h[u[2*x]];w*=li*lj;}
        t[(long)i*norb+j]+=w;}}}
  for(int i=0;i<norb;i++)for(int j=0;j<norb;j++)t[(long)i*norb+j]*=ev[i]*ev[j]*wt[j]/ng;
  free(U);free(ev);
}
static void mm(D*c,D*a,D*b,int n){memset(c,0,sizeof(D)*n*n);for(int i=0;i<n;i++)for(int k=0;k<n;k++){D x=a[(long)i*n+k];if(x==0)continue;D*bk=b+(long)k*n,*ci=c+(long)i*n;for(int j=0;j<n;j++)ci[j]+=x*bk[j];}}
static D tr(D*a,int n){D s=0;for(int i=0;i<n;i++)s+=a[(long)i*n+i];return s;}
static D trperm(D*a,int n,int*pi){D s=0;for(int j=0;j<n;j++)s+=a[(long)pi[j]*n+j];return s;}
static D lam0(D*t,int n){D*v=malloc(sizeof(D)*n),*w=malloc(sizeof(D)*n);for(int i=0;i<n;i++)v[i]=1;D l=0;for(int it=0;it<4000;it++){D m=0;for(int i=0;i<n;i++){D s=0;for(int j=0;j<n;j++)s+=t[(long)i*n+j]*v[j];w[i]=s;if(s>m)m=s;}for(int i=0;i<n;i++)v[i]=w[i]/m;if(fabs(m-l)<1e-15*m&&it>50){l=m;break;}l=m;}free(v);free(w);return l;}
static int cperm_flip(int*pi,int dir){ /* flips sign of links in slice direction dir (0=a,1=b) crossing hyperplane x_dir = 0, all other coordinate */
  int u[32];for(int j=0;j<norb;j++){dec(rep[j],u,nl);for(int s=0;s<ns;s++){int x=(dir==0)?s%La:s/La;if(x==0)u[2*s+dir]=mul[zc][u[2*s+dir]];}pi[j]=orb[enc(u,nl)];}return 0;}
#define OMIN 1e-9
static D maxr[8];static int bad;
static void upd(int k,D r,const char*what){if(r>maxr[k])maxr[k]=r;if(r>1+1e-6){bad++;printf("  VIOLATION %s %s ratio %.6g\n",gname,what,r);}}
static D rnd(void){return rand()/(RAND_MAX+1.0);}
int main(int argc,char**argv){
  int which=atoi(argv[1]),maxs=atoi(argv[2]),sets=atoi(argv[3]);srand(argc>4?atoi(argv[4]):1);setgroup(which);
  D maxerr=0;
  int sl[][2]={{1,1},{2,1},{1,2},{2,2},{4,1},{1,4},{4,2},{2,4}};
  for(int q=0;q<8;q++){int a=sl[q][0],b=sl[q][1];if(a*b>maxs)continue;setslice(a,b);orbits();
    size_t sz=sizeof(D)*(size_t)norb*norb;D*t=malloc(sz),*t2=malloc(sz),*t4=malloc(sz),*t8=malloc(sz),*x=malloc(sz),*y=malloc(sz);int*pi=malloc(sizeof(int)*norb);
    printf("%s slice %dx%d orbits %d\n",gname,a,b,norb);
    for(int k=0;k<sets;k++){D b01=pow(10,-1.0+1.7*rnd()),b02=pow(10,-1.0+1.7*rnd()),b12=pow(10,-1.0+1.7*rnd());
      /* (i) direction 2: slice = (dir0, dir1) = (a,b) */
      D F[4],G[4],Zt[4];
      transfer(t,b01,b02,b12,0,0);mm(t2,t,t,norb);mm(t4,t2,t2,norb);mm(t8,t4,t4,norb);D z[4]={tr(t,norb),tr(t2,norb),tr(t4,norb),tr(t8,norb)};
      transfer(t,b01,b02,b12,1,0);mm(t2,t,t,norb);mm(t4,t2,t2,norb);mm(t8,t4,t4,norb);D zt[4]={tr(t,norb),tr(t2,norb),tr(t4,norb),tr(t8,norb)};
      for(int m=0;m<4;m++){F[m]=log(z[m]);G[m]=log(z[m])-log(zt[m]);Zt[m]=zt[m];D o=(z[m]-zt[m])/2/z[m];upd(0,o/(G[m]/2+1e-300)*(G[m]>OMIN),"C.1(a) o<=g/2");if(o<=0.25&&o>OMIN)upd(1,G[m]/(2.8*o),"C.1(a) g<=2.8o");}
      for(int m=0;m+2<4;m++){D d2=2*F[m]-F[m+1];if(G[m+2]>OMIN)upd(2,G[m+2]/(4*G[m+1]+2*d2),"C.1(d)");}
      (void)Zt;
      /* (ii) direction 0: slice = (dir1, dir2) = (a,b); couplings: slice b12, time with dir1 b01, with dir2 b02 */
      transfer(t,b12,b01,b02,0,0);D l0=lam0(t,norb);cperm_flip(pi,0);mm(t2,t,t,norb);mm(t4,t2,t2,norb);mm(t8,t4,t4,norb);
      D*pw[4]={t,t2,t4,t8};int e[4]={1,2,4,8};D Z[4],O[4];for(int m=0;m<4;m++){Z[m]=tr(pw[m],norb);O[m]=(Z[m]-trperm(pw[m],norb,pi))/2;}
      for(int m=0;m<4;m++){D o=O[m]/Z[m],S=Z[m]/pow(l0,e[m])-1;if(o>OMIN)upd(3,o/S,"C.1(b)");}
      for(int m=0;m+1<4;m++){D d0=2*log(Z[m])-log(Z[m+1]);D o=O[m]/Z[m],o2=O[m+1]/Z[m+1];if(o2>OMIN)upd(4,o2/(o*o*exp(d0)),"C.1(c)");}
      /* Lemma C.4 for Z_2, n0 = 4 or 8, slice sides (a,b), R<=a/2 */
      if(which==0)for(int R=1;2*R<=a;R++){D*tw=malloc(sz),*tw2=malloc(sz),*tw3=malloc(sz),*tw4=malloc(sz);transfer(tw,b12,b01,b02,0,R);mm(tw2,tw,tw,norb);mm(tw3,tw2,tw,norb);mm(tw4,tw2,tw2,norb);mm(x,t2,t,norb);
        D p=tr(tw4,norb)/Z[2],o=O[2]/Z[2];if(o>1e-12&&p/(2*pow(o,(D)R/a))>1)printf("  note: o=%.3e R=%d a=%d ratio-1=%.2e rounding of o about %.1e\n",o,R,a,p/(2*pow(o,(D)R/a))-1,2e-16/o);if(o>OMIN)upd(5,p/(2*pow(o,(D)R/a)),"p<=2o^{R/n1}");
        mm(y,x,tw,norb);D W1=tr(y,norb)/Z[2];mm(y,t2,tw2,norb);D W2=tr(y,norb)/Z[2];mm(y,t,tw3,norb);D W3=tr(y,norb)/Z[2];
        D W[4]={1,W1,W2,W3};for(int T=1;T<4;T++){upd(6,fabs(W[T])/pow(p,T/4.0),"|W|<=p^{T/n0}");}
        free(tw);free(tw2);free(tw3);free(tw4);}
      /* consistency of Z^tw between directions for box (n0,n1,n2) with n0=e, n1=a, n2=b against direction 2 with slice (e,a), only if both small */
      if(b<=8&&k<3){ /* direction 1 with slice (dir0,dir2): compare box (a,a,b): direction 0 slice (a,b) time a, direction 1 slice (a,b) time a */
        int m=(a==1)?0:(a==2)?1:2;D z0=Z[m],zt0=trperm(pw[m],norb,pi);
        D*s=malloc(sz),*s2=malloc(sz),*s4=malloc(sz);transfer(s,b02,b01,b12,0,0);mm(s2,s,s,norb);mm(s4,s2,s2,norb);D*pp[3]={s,s2,s4};D z1=tr(pp[m],norb),zt1=trperm(pp[m],norb,pi);
        D er=fabs(z1/z0-1)+fabs(zt1/zt0-1);if(er>maxerr)maxerr=er;free(s);free(s2);free(s4);}
    }
    free(t);free(t2);free(t4);free(t8);free(x);free(y);free(pi);freeorb();}
  /* direction 2 against direction 0 on the box (2,2,2) and (2,1,2),(1,2,2) */
  {D b01=0.7,b02=1.3,b12=0.4;D zA,ztA,zB,ztB;
   int bx[][3]={{2,2,2},{2,1,2},{1,2,2},{2,2,1}};
   for(int q=0;q<4;q++){int n0=bx[q][0],n1=bx[q][1],n2=bx[q][2];if(n0*n1>maxs||n1*n2>maxs)continue;
    setslice(n0,n1);orbits();D*t=malloc(sizeof(D)*norb*norb),*t2=malloc(sizeof(D)*norb*norb);transfer(t,b01,b02,b12,0,0);mm(t2,t,t,norb);zA=tr(n2==2?t2:t,norb);transfer(t,b01,b02,b12,1,0);mm(t2,t,t,norb);ztA=tr(n2==2?t2:t,norb);free(t);free(t2);freeorb();
    setslice(n1,n2);orbits();t=malloc(sizeof(D)*norb*norb);t2=malloc(sizeof(D)*norb*norb);int*pi=malloc(sizeof(int)*norb);transfer(t,b12,b01,b02,0,0);cperm_flip(pi,0);mm(t2,t,t,norb);zB=tr(n0==2?t2:t,norb);ztB=trperm(n0==2?t2:t,norb,pi);free(t);free(t2);free(pi);freeorb();
    printf("%s box %d%d%d: Z %.12g %.12g  Ztw %.12g %.12g\n",gname,n0,n1,n2,zA,zB,ztA,ztB);D er=fabs(zA/zB-1)+fabs(ztA/ztB-1);if(er>maxerr)maxerr=er;}}
  printf("%s: max relative mismatch of Z, Z^tw between directions %.2e\n",gname,maxerr);
  printf("largest ratios left/right (must be <= 1): o/(g/2) %.6f; g/(2.8 o) %.6f; C.1(d) %.6f; C.1(b) %.6f; C.1(c) %.6f; p bound %.6f; W<=p^(T/n0) %.6f; violations %d\n",maxr[0],maxr[1],maxr[2],maxr[3],maxr[4],maxr[5],maxr[6],bad);
  return bad?1:0;}
