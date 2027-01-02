/* 2D U(1) spin model, Wolff. usage: con2d ACTION(0 Wilson b, 2 constraint t0) L p0 p1 np therm meas seed ; prints p, <m^2>, <m^2> L^(1/4) */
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
int main(int ac,char**av){int act=atoi(av[1]),L=atoi(av[2]);double p0=atof(av[3]),p1=atof(av[4]);int np=atoi(av[5]),th=atoi(av[6]),me=atoi(av[7]);seed(strtoull(av[8],0,10));
 int V=L*L;double*a=malloc(V*sizeof(double));int*st=malloc(V*sizeof(int));char*in=malloc(V);
 printf("# 2D action %d L=%d\n# p  <m^2>  <m^2>L^(1/4)\n",act,L);
 for(int ip=0;ip<np;ip++){double p=np>1?p0+(p1-p0)*ip/(np-1):p0,ct=cos(p);for(int i=0;i<V;i++)a[i]=0;double S=0;
  for(int t=0;t<th+me;t++){long done=0;while(done<V){   /* one "sweep" = clusters covering V sites */
    double r=rnd()*2*M_PI;   /* reflection x -> 2r - x (mirror line at angle r) */
    int x0=(int)(rnd()*V),n=0,sz=0;for(int i=0;i<V;i++)in[i]=0;st[n++]=x0;in[x0]=1;
    while(n){int x=st[--n];double ax=a[x],rx=wrap(2*r-ax);sz++;int i=x%L,j=x/L;int nb[4]={j*L+(i+1)%L,j*L+(i+L-1)%L,((j+1)%L)*L+i,((j+L-1)%L)*L+i};
      for(int k=0;k<4;k++){int y=nb[k];if(in[y])continue;double c0=cos(ax-a[y]),c1=cos(rx-a[y]);double pb;if(act==0)pb=1-exp(fmin(0,p*(c1-c0)));else pb=(c1>=ct)?0:1;if(pb>=1||rnd()<pb){in[y]=1;st[n++]=y;}}
      a[x]=rx;}
    done+=sz;}
   if(t>=th){double c=0,q=0;for(int i=0;i<V;i++){c+=cos(a[i]);q+=sin(a[i]);}S+=(c*c+q*q)/((double)V*V);}}
  S/=me;printf("%.4f %.6f %.6f\n",p,S,S*pow(L,0.25));fflush(stdout);}
 return 0;}
