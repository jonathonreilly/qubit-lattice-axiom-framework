// SU(2) Wilson action, any periodic box N x L1 x L2 x L3 with sides >= 1, 't Hooft twist given by commuting-up-to-sign holonomies gam (0 = 1, j = i sigma_j). Metropolis. GUIDE.
// Prints V^2 beta^2 Cov(E(t,r,0,0),B(0)) ; usage: mcgen N L1 L2 L3 beta sweeps gam seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double ur(void){return((nx()>>11)+.5)*0x1.0p-53;}
static double gs(void){return sqrt(-2*log(ur()))*cos(6.283185307179586*ur());}
static inline Q mul(Q x,Q y){Q z={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return z;}
#define MV 256
static Q U[MV][4];static int up[MV][4],dn[MV][4],V,dm[4],co[MV][4];static int sg[MV][4][4];
static double T[20001],dmx,hh,b0;static int nT;static inline double ss(double d){double x=d/hh;int i=(int)x;if(i<0)i=0;if(i>=nT-1)return (T[nT-1]+(x-(nT-1))*(T[nT-1]-T[nT-2]))/b0;x-=i;double p1=T[i],p2=T[i+1],m1=i?(p2-T[i-1])/2:(p2-p1),m2=i<nT-2?(T[i+2]-p1)/2:(p2-p1),x2=x*x,x3=x2*x;return ((2*x3-3*x2+1)*p1+(x3-2*x2+x)*m1+(3*x2-2*x3)*p2+(x3-x2)*m2)/b0;}
static inline double df(int x,int m,int n){Q p=mul(U[x][m],U[up[x][m]][n]),q=mul(U[x][n],U[up[x][n]][m]);double g=sg[x][m][n];double a=p.a-g*q.a,b=p.b-g*q.b,c=p.c-g*q.c,d=p.d-g*q.d;return .5*(a*a+b*b+c*c+d*d);}
static double loc(int x,int m){double r=0;for(int n=0;n<4;n++)if(n!=m){int w=dn[x][n];r+=ss(m<n?df(x,m,n):df(x,n,m));if(w!=x)r+=ss(m<n?df(w,m,n):df(w,n,m));}return r;}
int main(int c,char**v){for(int i=0;i<4;i++)dm[i]=atoi(v[1+i]);double beta=atof(v[5]);long ns=atol(v[6]);int gam[4];for(int i=0;i<4;i++)gam[i]=v[7][i]-'0';uint64_t sd=atol(v[8]);double bb=atof(v[9]);b0=beta;{FILE*f=fopen(v[10],"r");if(!f||fscanf(f,"%d %lf",&nT,&dmx)!=2)return 1;for(int i=0;i<nT;i++)if(fscanf(f,"%lf",T+i)!=1)return 1;fclose(f);hh=dmx/(nT-1);}for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
  V=dm[0]*dm[1]*dm[2]*dm[3];
  for(int x=0;x<V;x++){int t=x;for(int i=3;i>=0;i--){co[x][i]=t%dm[i];t/=dm[i];}}
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){for(int e=0;e<2;e++){int z[4];for(int i=0;i<4;i++)z[i]=co[x][i];z[m]=(z[m]+(e?dm[m]-1:1))%dm[m];int q=((z[0]*dm[1]+z[1])*dm[2]+z[2])*dm[3]+z[3];if(e)dn[x][m]=q;else up[x][m]=q;}
      Q o={1,0,0,0};if(gam[m]&&co[x][m]==dm[m]-1){o.a=0;if(gam[m]==1)o.b=1;if(gam[m]==2)o.c=1;if(gam[m]==3)o.d=1;}U[x][m]=o;
      for(int n=0;n<4;n++)sg[x][m][n]=(m!=n&&gam[m]&&gam[n]&&gam[m]!=gam[n]&&co[x][m]==dm[m]-1&&co[x][n]==dm[n]-1)?-1:1;}
  double st=.6/sqrt(bb);long ac=0,tr=0;int nb=64;long per=ns/nb;static double cv[64][MV],mE[64],mB[64];double E[MV],B[MV];int nr=dm[1],N=dm[0];
  for(long it=-ns/20-2000;it<per*nb;it++){for(int h=0;h<3;h++)for(int x=0;x<V;x++)for(int m=0;m<4;m++){Q o=U[x][m];double a=loc(x,m),p=st*gs(),q=st*gs(),r=st*gs(),n=sqrt(p*p+q*q+r*r),f=sin(n)/n;Q w={cos(n),f*p,f*q,f*r};U[x][m]=mul(w,o);double d=loc(x,m)-a;tr++;if(d>0&&ur()>=exp(-beta*d))U[x][m]=o;else ac++;}
    if(it<0&&it%100==0&&tr){double r=(double)ac/tr;st*=r>.45?1.05:.95;if(st>1.5)st=1.5;ac=tr=0;}
    if(it%500==0)for(int x=0;x<V;x++)for(int m=0;m<4;m++){Q*q=&U[x][m];double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}
    if(it>=0){int b=it/per;double e=0,h=0;for(int x=0;x<V;x++){E[x]=bb*(df(x,0,1)+df(x,0,2)+df(x,0,3));B[x]=bb*(df(x,1,2)+df(x,1,3)+df(x,2,3));e+=E[x];h+=B[x];}mE[b]+=e/V;mB[b]+=h/V;
      for(int t=0;t<N;t++)for(int r=0;r<nr;r++){double z=0;for(int x=0;x<V;x++){int y=(((co[x][0]+t)%N*dm[1]+(co[x][1]+r)%nr)*dm[2]+co[x][2])*dm[3]+co[x][3];z+=E[y]*B[x];}cv[b][t*nr+r]+=z/V;}}}
  double ME=0,MB=0;for(int b=0;b<nb;b++){ME+=mE[b]/per/nb;MB+=mB[b]/per/nb;}printf("table %s b=%g ",v[10],bb);printf("%dx%dx%dx%d gam=%s beta=%g acc %.2f <bE>=%.4f <bB>=%.4f |",dm[0],dm[1],dm[2],dm[3],v[7],beta,(double)ac/tr,ME,MB);
  for(int t=0;t<(N+1)/2;t++)for(int r=0;r<=nr/2;r++){double x=0,x2=0;for(int b=0;b<nb;b++){double z=.5*(cv[b][t*nr+r]+cv[b][(N-1-t)*nr+r])/per;double q=(z-(mE[b]/per)*(mB[b]/per))*V*V;x+=q;x2+=q*q;}x/=nb;x2=sqrt((x2/nb-x*x)/(nb-1));printf("  t=%.1f r=%d %+.4f(%.4f) [x beta %+.3f(%.3f)]",t+.5,r,x,x2,bb*x,bb*x2);}printf("\n");fflush(stdout);}
