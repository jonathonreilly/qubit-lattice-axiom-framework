// SU(2) Wilson action on N x L^3 (all sides >= 2), 't Hooft twist in the three space planes (tw=1) or periodic (tw=0). Heat bath (Kennedy-Pendleton) + overrelaxation. GUIDE.
// Prints V^2 beta^2 Cov(E(t,0),B(0,0)) for all distances on the time axis, 64 blocks. usage: mc4g N L1 L2 L3 beta sweeps tw seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double ur(void){return((nx()>>11)+.5)*0x1.0p-53;}
static inline Q mul(Q x,Q y){Q z={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return z;}
static inline Q inv(Q x){Q z={x.a,-x.b,-x.c,-x.d};return z;}
#define MV 2048
static Q U[MV][4];static int up[MV][4],dn[MV][4],V,dm[4];static signed char sg[MV][4][4];static double beta;
static inline double pq(int x,int m,int n){Q p=mul(U[x][m],U[up[x][m]][n]),q=mul(U[x][n],U[up[x][n]][m]);return sg[x][m][n]*(p.a*q.a+p.b*q.b+p.c*q.c+p.d*q.d);}
static Q staple(int x,int m){Q S={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){int y=up[x][m],z=up[x][n];Q t=mul(mul(U[y][n],inv(U[z][m])),inv(U[x][n]));double g=sg[x][m][n];S.a+=g*t.a;S.b+=g*t.b;S.c+=g*t.c;S.d+=g*t.d;
    int w=dn[x][n];int yw=up[w][m];t=mul(mul(inv(U[yw][n]),inv(U[w][m])),U[w][n]);g=sg[w][m][n];S.a+=g*t.a;S.b+=g*t.b;S.c+=g*t.c;S.d+=g*t.d;}return S;}
static void upd(int x,int m,int or){Q S=staple(x,m);double k=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);Q W={S.a/k,S.b/k,S.c/k,S.d/k};// weight exp(beta*Re tr/2 (U S)) = exp(beta k a0), a = U W
  if(or){Q w=inv(W);U[x][m]=mul(mul(w,inv(U[x][m])),w);return;}
  double al=beta*k,a0;for(;;){double r1=-log(ur())/al,r2=-log(ur())/al,c=cos(6.283185307179586*ur());double d=r1+r2*c*c;double r=ur();if(r*r<=1-.5*d&&d<2){a0=1-d;break;}}
  double r=sqrt(1-a0*a0),z=2*ur()-1,f=6.283185307179586*ur(),q=sqrt(1-z*z);Q a={a0,r*q*cos(f),r*q*sin(f),r*z};U[x][m]=mul(a,inv(W));}
int main(int c,char**v){int N=atoi(v[1]);for(int i=0;i<4;i++)dm[i]=atoi(v[1+i]);beta=atof(v[5]);long ns=atol(v[6]);int tw=atoi(v[7]);uint64_t sd=atol(v[8]);for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
  V=dm[0]*dm[1]*dm[2]*dm[3];for(int x=0;x<V;x++){int y[4],t=x;for(int i=3;i>0;i--){y[i]=t%dm[i];t/=dm[i];}y[0]=t;for(int m=0;m<4;m++){int z[4];for(int e=0;e<2;e++){for(int i=0;i<4;i++)z[i]=y[i];z[m]=(z[m]+(e?dm[m]-1:1))%dm[m];int q=((z[0]*dm[1]+z[1])*dm[2]+z[2])*dm[3]+z[3];if(e)dn[x][m]=q;else up[x][m]=q;}Q o={1,0,0,0};if(tw&&m>0&&y[m]==dm[m]-1){o.a=0;if(m==1)o.b=1;if(m==2)o.c=1;if(m==3)o.d=1;}U[x][m]=o;
      for(int n=0;n<4;n++)sg[x][m][n]=(tw&&m>0&&n>0&&m!=n&&y[m]==dm[m]-1&&y[n]==dm[n]-1)?-1:1;}}
  int nb=64;long per=ns/nb;static double cv[64][64],mE[64],mB[64],E[MV],B[MV];int sl=V/N;
  for(long it=-ns/20-200;it<per*nb;it++){for(int m=0;m<4;m++)for(int x=0;x<V;x++)upd(x,m,0);for(int o=0;o<2;o++)for(int m=0;m<4;m++)for(int x=0;x<V;x++)upd(x,m,1);
    if(it%500==0)for(int x=0;x<V;x++)for(int m=0;m<4;m++){Q*q=&U[x][m];double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}
    if(it>=0){int b=it/per;double e=0,h=0;for(int x=0;x<V;x++){E[x]=beta*(3-pq(x,0,1)-pq(x,0,2)-pq(x,0,3));B[x]=beta*(3-pq(x,1,2)-pq(x,1,3)-pq(x,2,3));e+=E[x];h+=B[x];}mE[b]+=e/V;mB[b]+=h/V;
      for(int d=0;d<N;d++){double z=0;for(int x=0;x<V;x++)z+=E[(x+d*sl)%V]*B[x];cv[b][d]+=z/V;}}}
  double ME=0,MB=0;for(int b=0;b<nb;b++){ME+=mE[b]/per/nb;MB+=mB[b]/per/nb;}printf("%dx%dx%dx%d beta=%g tw=%d <bE>=%.4f <bB>=%.4f |",dm[0],dm[1],dm[2],dm[3],beta,tw,ME,MB);
  for(int d=0;d<(N+1)/2;d++){double x=0,x2=0;for(int b=0;b<nb;b++){double q=(.5*(cv[b][d]+cv[b][N-1-d])/per-(mE[b]/per)*(mB[b]/per))*V*V;x+=q;x2+=q*q;}x/=nb;x2=sqrt((x2/nb-x*x)/(nb-1));printf("  t=%.1f %+.4g(%.2g)",d+.5,x,x2);}printf("\n");fflush(stdout);}
