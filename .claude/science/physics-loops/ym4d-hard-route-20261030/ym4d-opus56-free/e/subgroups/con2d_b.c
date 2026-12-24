/* 2D U(1) spin model, Wolff. usage: con2d ACTION(0 Wilson b, 2 constraint t0) L p0 p1 np therm meas seed start(0 cold, 1 random relaxed) ; prints p, <m^2>, <m^2> L^(1/4) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return (nxt()>>11)*0x1.0p-53;}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
static inline double wrap(double t){t=fmod(t,2*M_PI);if(t>M_PI)t-=2*M_PI;if(t<=-M_PI)t+=2*M_PI;return t;}
static double*a;static int L;
static long local(int act,double p,double pen){long bad=0;double ct=p;for(int j=0;j<L;j++)for(int i=0;i<L;i++){int x=j*L+i;int nb[4]={j*L+(i+1)%L,j*L+(i+L-1)%L,((j+1)%L)*L+i,((j+L-1)%L)*L+i};
  double o=a[x],c=wrap(o+(2*rnd()-1)*(act==0?1.5:p));double d=0;for(int k=0;k<4;k++){double t0=fabs(wrap(o-a[nb[k]])),t1=fabs(wrap(c-a[nb[k]]));if(act==0)d+=p*(cos(t1)-cos(t0));else d-=pen*(fmax(0,t1-ct)-fmax(0,t0-ct));}
  if(d>=0||rnd()<exp(d))a[x]=c;}
  if(act)for(int j=0;j<L;j++)for(int i=0;i<L;i++){int x=j*L+i;if(fabs(wrap(a[x]-a[j*L+(i+1)%L]))>ct+1e-12)bad++;if(fabs(wrap(a[x]-a[((j+1)%L)*L+i]))>ct+1e-12)bad++;}
  return bad;}
int main(int ac,char**av){int sta=ac>9?atoi(av[9]):0;int act=atoi(av[1]);L=atoi(av[2]);double p0=atof(av[3]),p1=atof(av[4]);int np=atoi(av[5]),th=atoi(av[6]),me=atoi(av[7]);seed(strtoull(av[8],0,10));
 int V=L*L;a=malloc(V*sizeof(double));int*st=malloc(V*sizeof(int));char*in=malloc(V);
 printf("# 2D action %d L=%d\n# p  <m^2>  <m^2>L^(1/4)\n",act,L);
 for(int ip=0;ip<np;ip++){double p=np>1?p0+(p1-p0)*ip/(np-1):p0,ct=cos(p);for(int i=0;i<V;i++)a[i]=sta?wrap(rnd()*2*M_PI):0;double S=0;if(act&&sta){long bad=1;double pen=1;for(int r=0;r<20000&&bad;r++){bad=local(act,p,pen);pen*=1.01;if(pen>1e4)pen=1e4;}if(bad){printf("%.4f relaxation failed %ld\n",p,bad);continue;}}
  for(int t=0;t<th+me;t++){for(int q=0;q<4;q++)local(act,p,1e9);for(int done=0;done<3;done++){   /* one "sweep" = clusters covering V sites */
    double r=rnd()*2*M_PI;   /* reflection x -> 2r - x (mirror line at angle r) */
    int x0=(int)(rnd()*V),n=0,sz=0;for(int i=0;i<V;i++)in[i]=0;st[n++]=x0;in[x0]=1;
    while(n){int x=st[--n];double ax=a[x],rx=wrap(2*r-ax);sz++;int i=x%L,j=x/L;int nb[4]={j*L+(i+1)%L,j*L+(i+L-1)%L,((j+1)%L)*L+i,((j+L-1)%L)*L+i};
      for(int k=0;k<4;k++){int y=nb[k];if(in[y])continue;double c0=cos(ax-a[y]),c1=cos(rx-a[y]);double pb;if(act==0)pb=1-exp(fmin(0,p*(c1-c0)));else pb=(c1>=ct)?0:1;if(pb>=1||rnd()<pb){in[y]=1;st[n++]=y;}}
      a[x]=rx;}
    }
   if(t>=th){double c=0,q=0;for(int i=0;i<V;i++){c+=cos(a[i]);q+=sin(a[i]);}S+=(c*c+q*q)/((double)V*V);}}
  S/=me;printf("%.4f %.6f %.6f\n",p,S,S*pow(L,0.25));fflush(stdout);}
 return 0;}
