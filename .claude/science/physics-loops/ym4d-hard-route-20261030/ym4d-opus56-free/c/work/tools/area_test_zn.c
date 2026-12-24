/* Exact tests of Appendix C on small three-dimensional tori, for finite groups with a central element z, h(zg) = -h(g).
   Transfer matrices on gauge orbits.  Groups: Z_2, Z_4 (h = cos), Q_8 (h = half trace).
   Checks: Z^tw by direction 0 (C_1), direction 1 (C_0), direction 2 (V'); Lemma C.1 (a)-(d); Lemma C.4 for Z_2. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double D;
static int N,mul[8][8],inv[8],zc; static D h[8]; static const char*gname;
static void setgroup(int which){
  if(which==0){N=2;gname="Z_2";for(int a=0;a<2;a++){for(int b=0;b<2;b++)mul[a][b]=(a+b)%2;}h[0]=1;h[1]=-1;zc=1;}
  if(which==1){N=4;gname="Z_4";for(int a=0;a<4;a++)for(int b=0;b<4;b++)mul[a][b]=(a+b)%4;h[0]=1;h[1]=0;h[2]=-1;h[3]=0;zc=2;}
  if(which>=3&&which<=6){N=which;gname="Z_N";for(int a=0;a<N;a++)for(int b=0;b<N;b++)mul[a][b]=(a+b)%N;for(int a=0;a<N;a++)h[a]=cos(2*M_PI*a/N);zc=1;}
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

typedef double complex C;
static D trpermj(D*a,int n,int*pi,int j0){D s=0;for(int j=0;j<n;j++){int q=j;for(int k=0;k<j0;k++)q=pi[q];s+=a[(long)q*n+j];}return s;}
static void transfertw(D*t,D bs,D ba,D bb,int j0){ /* slice plaquette at site 0 multiplied by z^j0 */
  long ng=ipow(N,ns);D wa[8],wb[8];for(int a=0;a<N;a++){wa[a]=exp(-ba*(1-h[a]));wb[a]=exp(-bb*(1-h[a]));}
  int*U=malloc(sizeof(int)*norb*nl);D*ev=malloc(sizeof(D)*norb);
  for(int i=0;i<norb;i++){dec(rep[i],U+i*nl,nl);int*u=U+i*nl;D V=0;for(int s=0;s<ns;s++){int p=mul[mul[u[2*s]][u[2*na[s]+1]]][mul[inv[u[2*nb[s]]]][inv[u[2*s+1]]]];if(s==0)for(int k=0;k<j0;k++)p=mul[zc][p];V+=bs*(1-h[p]);}ev[i]=exp(-V/2);}
  memset(t,0,sizeof(D)*norb*norb);int g[16],v[32];
  for(long q=0;q<ng;q++){dec(q,g,ns);for(int j=0;j<norb;j++){gact(g,U+j*nl,v);for(int i=0;i<norb;i++){int*u=U+i*nl;D w=1;for(int s=0;s<ns;s++)w*=wa[mul[u[2*s]][inv[v[2*s]]]]*wb[mul[u[2*s+1]][inv[v[2*s+1]]]];t[(long)i*norb+j]+=w;}}}
  for(int i=0;i<norb;i++)for(int j=0;j<norb;j++)t[(long)i*norb+j]*=ev[i]*ev[j]*wt[j]/ng;free(U);free(ev);}
static void transferL(C*t,D bs,D ba,D bb,int R){
  long ng=ipow(N,ns);D wa[8],wb[8];C e[8];for(int a=0;a<N;a++){wa[a]=exp(-ba*(1-h[a]));wb[a]=exp(-bb*(1-h[a]));e[a]=cexp(2*M_PI*I*a/N);}
  int*U=malloc(sizeof(int)*norb*nl);D*ev=malloc(sizeof(D)*norb);
  for(int i=0;i<norb;i++){dec(rep[i],U+i*nl,nl);D V=0;for(int s=0;s<ns;s++)V+=bs*(1-plaq(U+i*nl,s));ev[i]=exp(-V/2);}
  memset(t,0,sizeof(C)*norb*norb);int g[16],v[32];
  for(long q=0;q<ng;q++){dec(q,g,ns);for(int j=0;j<norb;j++){gact(g,U+j*nl,v);C lj=1;for(int x=0;x<R;x++)lj*=e[v[2*x]];for(int i=0;i<norb;i++){int*u=U+i*nl;D w=1;for(int s=0;s<ns;s++)w*=wa[mul[u[2*s]][inv[v[2*s]]]]*wb[mul[u[2*s+1]][inv[v[2*s+1]]]];C li=1;for(int x=0;x<R;x++)li*=conj(e[u[2*x]]);t[(long)i*norb+j]+=w*li*lj;}}}
  for(int i=0;i<norb;i++)for(int j=0;j<norb;j++)t[(long)i*norb+j]*=ev[i]*ev[j]*wt[j]/ng;free(U);free(ev);}
static void cmm(C*c,C*a,C*b,int n){memset(c,0,sizeof(C)*n*n);for(int i=0;i<n;i++)for(int k=0;k<n;k++){C x=a[(long)i*n+k];for(int j=0;j<n;j++)c[(long)i*n+j]+=x*b[(long)k*n+j];}}
int main(int argc,char**argv){int which=atoi(argv[1]),maxs=atoi(argv[2]),sets=atoi(argv[3]);srand(argc>4?atoi(argv[4]):1);setgroup(which);D maxerr=0;
  int sl[][2]={{1,1},{2,1},{1,2},{2,2},{4,1},{1,4}};
  for(int q=0;q<6;q++){int a=sl[q][0],b=sl[q][1];if(a*b>maxs)continue;setslice(a,b);orbits();size_t sz=sizeof(D)*(size_t)norb*norb;D*t=malloc(sz),*t2=malloc(sz),*t4=malloc(sz),*t8=malloc(sz);int*pi=malloc(sizeof(int)*norb),*pi1=malloc(sizeof(int)*norb);
    for(int k=0;k<sets;k++){D b01=pow(10,-1.0+1.7*rnd()),b02=pow(10,-1.0+1.7*rnd()),b12=pow(10,-1.0+1.7*rnd());
      D F[4],G[4]={0,0,0,0};D z[4];
      for(int j0=0;j0<N;j0++){transfertw(t,b01,b02,b12,j0);mm(t2,t,t,norb);mm(t4,t2,t2,norb);mm(t8,t4,t4,norb);D zz[4]={tr(t,norb),tr(t2,norb),tr(t4,norb),tr(t8,norb)};
        for(int m=0;m<4;m++){if(j0==0){z[m]=zz[m];F[m]=log(z[m]);}else{D x=F[m]-log(zz[m]);if(x>G[m])G[m]=x;}}}
      for(int m=0;m+2<4;m++){D d2=2*F[m]-F[m+1];if(G[m+2]>OMIN)upd(2,G[m+2]/(4*G[m+1]+2*d2),"C.1(d)");}
      transfer(t,b12,b01,b02,0,0);D l0=lam0(t,norb);cperm_flip(pi,0);mm(t2,t,t,norb);mm(t4,t2,t2,norb);mm(t8,t4,t4,norb);D*pw[4]={t,t2,t4,t8};int e[4]={1,2,4,8};D Z[4],O[4];
      for(int m=0;m<4;m++){Z[m]=tr(pw[m],norb);D s=0,g=0;for(int j0=1;j0<N;j0++){D zj=trpermj(pw[m],norb,pi,j0);s+=Z[m]-zj;D x=log(Z[m]/zj);if(x>g)g=x;}O[m]=s/N;D o=O[m]/Z[m];if(o>OMIN){upd(0,o/g,"o<=g");if(N*o<=0.5)upd(1,g/(2*log(2)*N*o),"g<=2log2 N o");upd(3,o/(Z[m]/pow(l0,e[m])-1),"C.1(b)");}}
      for(int m=0;m+1<4;m++){D d0=2*log(Z[m])-log(Z[m+1]);D o=O[m]/Z[m],o2=O[m+1]/Z[m+1];if(o2>OMIN)upd(4,o2/(o*o*exp(d0)),"C.1(c)");}
      /* direction 1 with the same box (a,a,b) */
      {int m=(a==1)?0:(a==2)?1:2;D*s=malloc(sz),*s2=malloc(sz),*s4=malloc(sz);transfer(s,b02,b01,b12,0,0);mm(s2,s,s,norb);mm(s4,s2,s2,norb);D*pp[3]={s,s2,s4};for(int j0=0;j0<N;j0++){D er=fabs(trpermj(pp[m],norb,pi,j0)/trpermj(pw[m],norb,pi,j0)-1);if(er>maxerr)maxerr=er;}free(s);free(s2);free(s4);}
      for(int R=1;2*R<=a;R++){size_t cz=sizeof(C)*(size_t)norb*norb;C*w1=malloc(cz),*w2=malloc(cz),*w3=malloc(cz),*w4=malloc(cz),*c1=malloc(cz),*c2=malloc(cz),*c3=malloc(cz),*y=malloc(cz);transferL(w1,b12,b01,b02,R);cmm(w2,w1,w1,norb);cmm(w3,w2,w1,norb);cmm(w4,w2,w2,norb);for(long i=0;i<(long)norb*norb;i++){c1[i]=t[i];c2[i]=t2[i];}cmm(c3,c2,c1,norb);
        C tt=0;for(int i=0;i<norb;i++)tt+=w4[(long)i*norb+i];D p=creal(tt)/Z[2],o=O[2]/Z[2];if(fabs(cimag(tt))/Z[2]>1e-10){printf("imaginary part\n");bad++;}if(o>OMIN)upd(5,p/(3*pow(o,(D)R/a)),"p<=3o^{R/n1}");
        C*A[4]={0,c3,c2,c1};C*B[4]={0,w1,w2,w3};for(int T=1;T<4;T++){cmm(y,A[T],B[T],norb);C w=0;for(int i=0;i<norb;i++)w+=y[(long)i*norb+i];upd(6,cabs(w)/Z[2]/pow(p,T/4.0),"|W|<=p^{T/n0}");}
        free(w1);free(w2);free(w3);free(w4);free(c1);free(c2);free(c3);free(y);}
    }
    free(t);free(t2);free(t4);free(t8);free(pi);free(pi1);freeorb();}
  printf("Z_%d: max mismatch of Z^(j) between directions 0 and 1: %.1e\n",N,maxerr);
  printf("largest ratios (<=1): o/g %.5f; g/(2log2 N o) %.5f; C.1(d) %.5f; C.1(b) %.5f; C.1(c) %.5f; p bound %.5f; W bound %.5f; violations %d\n",maxr[0],maxr[1],maxr[2],maxr[3],maxr[4],maxr[5],maxr[6],bad);return bad?1:0;}
