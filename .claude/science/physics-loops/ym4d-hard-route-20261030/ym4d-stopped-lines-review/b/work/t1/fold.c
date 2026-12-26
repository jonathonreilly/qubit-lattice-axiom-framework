// Test T1b. GUIDE only. Top eigenvalue of the folded transported adjacency of the closed tile [0,6]^4
// (row 2145/2155 event), own implementation. Field: links of the complementary colour inside [0,m]^4 near a corner
// are drawn with tilt exp(kappa Re q) on chords of a spanning forest (forest links = 1), all others Haar.
// Prints lambda_top, number of chords n, Haar relative entropy n*(kappa r(kappa) - log M(kappa)).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double U01(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static void sph(double*v){for(;;){double x=2*U01()-1,y=2*U01()-1,z=2*U01()-1,n=x*x+y*y+z*z;if(n<1&&n>1e-12){n=sqrt(n);v[0]=x/n;v[1]=y/n;v[2]=z/n;return;}}}
static Q vmf(double a){double x;for(;;){double u=U01();x=a>1e-9?1+log(u+(1-u)*exp(-2*a))/a:2*u-1;if(U01()<sqrt(fmax(0,1-x*x)))break;}
  double v[3];sph(v);double t=sqrt(fmax(0,1-x*x));Q w={x,v[0]*t,v[1]*t,v[2]*t};return w;}
static int S=6;static int ROT[4]={0,2,3,1};
static int colour(int*c,int ax){int v=ax;for(int o=0;o<4;o++)if(c[o]&1)v^=ROT[ax^o];return v;}
static int id(int*c,int ax){return 4*(c[0]+7*(c[1]+7*(c[2]+7*c[3])))+ax;}
#define NL (4*2401)
static int selidx[NL],cmpidx[NL],ns=0,nc=0;static double mult(int*c,int a,int b){int m=1;for(int k=0;k<4;k++)if(k==a||k==b||!(c[k]==0||c[k]==S))m*=2;return m;}
typedef struct{int i0,i1,s0,s1,k[4];double w;} F;static F*fc;static int nf=0;static Q comp[NL];
static double *fm; // face 4x4 blocks
static void buildblocks(void){Q e[4]={{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1}};
  for(int f=0;f<nf;f++){F*p=fc+f;for(int a=0;a<4;a++)for(int b=0;b<4;b++){Q u[4];for(int k=0;k<4;k++){if(p->k[k]>=0)u[k]=comp[p->k[k]];}u[p->s0]=e[a];u[p->s1]=e[b];
    Q t=mul(mul(u[0],u[1]),mul(cj(u[2]),cj(u[3])));fm[16*f+4*a+b]=p->w*t.a;}}}
static void apply(double*x,double*y){memset(y,0,sizeof(double)*4*ns);for(int f=0;f<nf;f++){F*p=fc+f;double*m=fm+16*f,*x0=x+4*p->i0,*x1=x+4*p->i1,*y0=y+4*p->i0,*y1=y+4*p->i1;
  for(int a=0;a<4;a++)for(int b=0;b<4;b++){y0[a]+=m[4*a+b]*x1[b];y1[b]+=m[4*a+b]*x0[a];}}}
static double top(int K){int n=4*ns;static double*V=0;if(!V)V=malloc(sizeof(double)*n*(size_t)(K+1));double*al=calloc(K+1,8),*be=calloc(K+1,8);double nn=0;for(int i=0;i<n;i++){V[i]=U01()-0.5;nn+=V[i]*V[i];}nn=sqrt(nn);for(int i=0;i<n;i++)V[i]/=nn;
  int k;for(k=0;k<K;k++){double*v=V+(size_t)n*k,*w=V+(size_t)n*(k+1);apply(v,w);double a=0;for(int i=0;i<n;i++)a+=v[i]*w[i];al[k]=a;
    for(int r=0;r<2;r++)for(int j=0;j<=k;j++){double*u=V+(size_t)n*j,d=0;for(int i=0;i<n;i++)d+=u[i]*w[i];for(int i=0;i<n;i++)w[i]-=d*u[i];}
    double b=0;for(int i=0;i<n;i++)b+=w[i]*w[i];b=sqrt(b);be[k]=b;if(b<1e-10){k++;break;}for(int i=0;i<n;i++)w[i]/=b;}
  // largest eigenvalue of tridiagonal by bisection (Sturm)
  double lo=-20,hi=20;for(int it=0;it<80;it++){double x=(lo+hi)/2;int cnt=0;double q=1;for(int i=0;i<k;i++){double bb=i?be[i-1]*be[i-1]:0;q=al[i]-x-(i?bb/(fabs(q)<1e-300?1e-300:q):0);if(q>0)cnt++;}if(cnt>0)lo=x;else hi=x;}
  free(al);free(be);return lo;}
static int par[2401];static int fnd(int x){while(par[x]!=x)x=par[x]=par[par[x]];return x;}
static double logM(double t){double term=1,sum=1;for(int j=1;j<400;j++){term*=(t*t/4)/(j*(j+1.0));sum+=term;if(term<1e-17*sum)break;}return log(sum);}
static double rr(double t){double h=1e-4*(1+t);return (logM(t+h)-logM(t-h))/(2*h);}
int main(int c,char**v){int m=atoi(v[1]);double kap=atof(v[2]);int ns0=atoi(v[3]);int K=atoi(v[4]);int bg=atoi(v[5]);seed(777+(int)(1000*kap)+m*31+bg);
  int x[4];for(int i=0;i<NL;i++)selidx[i]=cmpidx[i]=-1;
  for(x[3]=0;x[3]<=S;x[3]++)for(x[2]=0;x[2]<=S;x[2]++)for(x[1]=0;x[1]<=S;x[1]++)for(x[0]=0;x[0]<=S;x[0]++)for(int a=0;a<4;a++)if(x[a]<S){if(colour(x,a)<2)selidx[id(x,a)]=ns++;else cmpidx[id(x,a)]=nc++;}
  fc=malloc(sizeof(F)*20000);
  for(x[3]=0;x[3]<=S;x[3]++)for(x[2]=0;x[2]<=S;x[2]++)for(x[1]=0;x[1]<=S;x[1]++)for(x[0]=0;x[0]<=S;x[0]++)for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)if(x[a]<S&&x[b]<S){
    int y[4][4];int ax[4]={a,b,a,b};for(int k=0;k<4;k++)memcpy(y[k],x,sizeof(x));y[1][a]++;y[2][b]++;F p;int nsl=0;double md=1;for(int k=0;k<4;k++){int l=id(y[k],ax[k]);p.k[k]=cmpidx[l];if(selidx[l]>=0){if(nsl==0){p.i0=selidx[l];p.s0=k;}else{p.i1=selidx[l];p.s1=k;}nsl++;md*=mult(y[k],ax[k],-1);}}
    if(nsl!=2){printf("bad\n");return 1;}p.w=mult(x,a,b)/sqrt(md);fc[nf++]=p;}
  fm=malloc(sizeof(double)*16*nf);
  // chords of the complementary graph on [0,m]^4
  char*tree=calloc(nc,1),*inb=calloc(nc,1);int nch=0,ntr=0;for(int i=0;i<2401;i++)par[i]=i;
  for(x[3]=0;x[3]<=m;x[3]++)for(x[2]=0;x[2]<=m;x[2]++)for(x[1]=0;x[1]<=m;x[1]++)for(x[0]=0;x[0]<=m;x[0]++)for(int a=0;a<4;a++)if(x[a]<m){int l=cmpidx[id(x,a)];if(l<0)continue;inb[l]=1;int p=id(x,0)/4;int y[4];memcpy(y,x,sizeof(x));y[a]++;int q=id(y,0)/4;int P=fnd(p),R=fnd(q);if(P!=R){par[P]=R;tree[l]=1;ntr++;}else nch++;}
  double kl=kap*rr(kap)-logM(kap);
  // flat check
  for(int i=0;i<nc;i++){Q one={1,0,0,0};comp[i]=one;}buildblocks();if(bg==0)printf("nodes %d comp %d faces %d flat top %.6f\n",ns,nc,nf,top(K));
  double sum=0,mn=99,mx=-99;for(int t=0;t<ns0;t++){for(int i=0;i<nc;i++){if(inb[i]){if(tree[i]){Q one={1,0,0,0};comp[i]=one;}else comp[i]=vmf(kap);}else comp[i]=vmf(0);}
    buildblocks();double l=top(K);sum+=l;if(l<mn)mn=l;if(l>mx)mx=l;}
  printf("m %d kappa %.2f r %.4f chords %d tree %d KL/chord %.4f cost %.2f | lambda min %.4f mean %.4f max %.4f (n=%d)\n",m,kap,rr(kap),nch,ntr,kl,nch*kl,mn,sum/ns0,mx,ns0);
  return 0;}
