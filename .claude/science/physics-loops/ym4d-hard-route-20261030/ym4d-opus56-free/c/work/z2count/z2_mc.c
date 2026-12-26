/* Z_2 lattice gauge theory in d = 4, weight prod_p (1 + u s_p), u = tanh(b2). Heat bath. Prints E = <s_p> and
   M = (E-u)/(1-u E), the expectation of s_p in the theory without the plaquette p. Numerical guide only.
   usage: z2_mc L u therm meas seed start(0 hot,1 cold) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t s0=s[0],s1=s[1],r=s0+s1;s1^=s0;s[0]=rotl(s0,24)^s1^(s1<<16);s[1]=rotl(s1,37);return r;}
static inline double U01(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
int main(int c,char**v){if(c<7){fprintf(stderr,"usage\n");return 1;}
  int L=atoi(v[1]);double u=atof(v[2]);int th=atoi(v[3]),me=atoi(v[4]);uint64_t seed=strtoull(v[5],0,10);int cold=atoi(v[6]);
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xBF58476D1CE4E5B9ULL+7;for(int i=0;i<50;i++)nxt();
  int V=L*L*L*L;int(*nb)[8]=malloc(sizeof(int)*8*V);signed char*g=malloc(4*V);int st[4]={1,L,L*L,L*L*L};
  for(int i=0;i<V;i++)for(int m=0;m<4;m++){int x=(i/st[m])%L;nb[i][m]=i+(((x+1)%L)-x)*st[m];nb[i][m+4]=i+(((x+L-1)%L)-x)*st[m];}
  for(int i=0;i<4*V;i++)g[i]=cold?1:((nxt()>>63)?1:-1);
  double b=atanh(u),pr[13];for(int k=-6;k<=6;k++)pr[k+6]=1/(1+exp(-2*b*k));
  double S=0,SB[20]={0};int nb20=me/20;
  for(int t=0;t<th+me;t++){
    for(int m=0;m<4;m++)for(int i=0;i<V;i++){int k=0,im=nb[i][m];
      for(int n=0;n<4;n++)if(n!=m){int in=nb[i][n],id=nb[i][n+4],imd=nb[im][n+4];
        k+=g[4*im+n]*g[4*in+m]*g[4*i+n];k+=g[4*imd+n]*g[4*id+m]*g[4*id+n];}
      g[4*i+m]=U01()<pr[k+6]?1:-1;}
    if(t>=th){long e=0;for(int i=0;i<V;i++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)e+=g[4*i+m]*g[4*nb[i][m]+n]*g[4*nb[i][n]+m]*g[4*i+n];
      double E=(double)e/(6.0*V);S+=E;int q=(t-th)/nb20;if(q<20)SB[q]+=E/nb20;}}
  double E=S/me,var=0;for(int q=0;q<20;q++)var+=(SB[q]-E)*(SB[q]-E);double err=sqrt(var/(20*19));
  double M=(E-u)/(1-u*E),dM=err*(1-u*u)/((1-u*E)*(1-u*E));double w=u/pow(1+u*M,9);
  printf("L=%d u=%.4f %s E=%.6f(%.6f) M=%.6f(%.6f) 4u^5=%.6f v=u/(1+uM)^9=%.5f bound uM/(1+uM)=%.6f\n",L,u,cold?"cold":"hot",E,err,M,dM,4*pow(u,5),w,u*M/(1+u*M));return 0;}
