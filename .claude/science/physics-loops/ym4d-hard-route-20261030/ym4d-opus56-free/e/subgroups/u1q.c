/* 4D compact U(1) gauge theory, Metropolis. usage: u1 ACTION(0 Wilson,1 Villain,2 constraint |t|<=b) L b0 b1 nb therm meas start seed
   Wilson: exp(b cos t). Villain: sum_n exp(-b (t-2 pi n)^2/2). start 0 cold, 1 hot, 2 half/half; for action 2 start 1 is relaxed under a growing penalty.
   Prints beta, <1-cos>, last-quarter <1-cos>, fraction of plaquettes with |t| > pi/2. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define NT 65536
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return (nxt()>>11)*0x1.0p-53;}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
static double lw[NT],cs[NT];   /* angles are integers mod 65536 */
int main(int ac,char**av){int act=atoi(av[1]),L=atoi(av[2]);double b0=atof(av[3]),b1=atof(av[4]);int nb=atoi(av[5]),th=atoi(av[6]),me=atoi(av[7]),st=atoi(av[8]);seed(strtoull(av[9],0,10));
 long V=(long)L*L*L*L,str[4]={1,L,(long)L*L,(long)L*L*L};int(*up)[4]=malloc(V*sizeof*up),(*dn)[4]=malloc(V*sizeof*dn);
 for(long x=0;x<V;x++)for(int m=0;m<4;m++){int c=(x/str[m])%L;up[x][m]=(int)(x+((c+1)%L-c)*str[m]);dn[x][m]=(int)(x+((c+L-1)%L-c)*str[m]);}
 uint16_t*A=malloc(4*V*sizeof*A);for(int i=0;i<NT;i++)cs[i]=cos(2*M_PI*i/NT);
 printf("# action %d L=%d start=%d\n# beta  <1-cos>  last  frac(|t|>pi/2)\n",act,L,st);
 for(int ib=0;ib<nb;ib++){double b=nb>1?b0+(b1-b0)*ib/(nb-1):b0;
  for(int i=0;i<NT;i++){double t=2*M_PI*(i<NT/2?i:i-NT)/NT;if(act==0)lw[i]=b*cos(t);else if(act==2)lw[i]=fabs(t)<=b?0:-1e6;else{double w=0;for(int n=-6;n<=6;n++){double u=t-2*M_PI*n;w+=exp(-b*u*u/2);}lw[i]=log(w);}}
  for(long x=0;x<V;x++){int hot=st==1||(st==2&&((x/str[3])%L)>=L/2);for(int m=0;m<4;m++)A[4*x+m]=hot?(uint16_t)(nxt()>>40):0;}
  double E=0,last=0,F=0,PL=0;
  if(act==2&&st==1){static double keep[NT];for(int i=0;i<NT;i++)keep[i]=lw[i];double pen=1;long bad=1;int r=0;
   for(;r<20000&&bad;r++){for(int i=0;i<NT;i++){double t=fabs(2*M_PI*(i<NT/2?i:i-NT)/NT);lw[i]=t<=b?0:-pen*(t-b);}
    for(long x=0;x<V;x++)for(int m=0;m<4;m++){uint16_t P[6];int k=0;for(int n=0;n<4;n++){if(n==m)continue;long xm=up[x][m],xn=up[x][n],y=dn[x][n],ym=dn[xm][n];
      P[k++]=(uint16_t)(A[4*xm+n]-A[4*xn+m]-A[4*x+n]);P[k++]=(uint16_t)(-A[4*ym+n]-A[4*y+m]+A[4*y+n]);}
     for(int h=0;h<4;h++){uint16_t o=A[4*x+m],c=(uint16_t)(o+(int)((2*rnd()-1)*NT/2*0.55));double d=0;for(int q=0;q<6;q++)d+=lw[(uint16_t)(c+P[q])]-lw[(uint16_t)(o+P[q])];if(d>=0||rnd()<exp(d))A[4*x+m]=c;}}
    bad=0;for(long x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){uint16_t p=(uint16_t)(A[4*x+m]+A[4*up[x][m]+n]-A[4*up[x][n]+m]-A[4*x+n]);if(lw[p]<0)bad++;}
    pen*=1.01;if(pen>1e4)pen=1e4;}
   for(int i=0;i<NT;i++)lw[i]=keep[i];if(bad){printf("%.4f relaxation failed, %ld violations\n",b,bad);fflush(stdout);continue;}}int nl=0;int step=(int)(NT/2*0.55);
  for(int t=0;t<th+me;t++){
   for(long x=0;x<V;x++)for(int m=0;m<4;m++){uint16_t P[6];int k=0;for(int n=0;n<4;n++){if(n==m)continue;long xm=up[x][m],xn=up[x][n],y=dn[x][n],ym=dn[xm][n];
      P[k++]=(uint16_t)(A[4*xm+n]-A[4*xn+m]-A[4*x+n]);P[k++]=(uint16_t)(-A[4*ym+n]-A[4*y+m]+A[4*y+n]);}
     for(int h=0;h<4;h++){uint16_t o=A[4*x+m],c=(uint16_t)(o+(int)((2*rnd()-1)*step));double d=0;for(int q=0;q<6;q++)d+=lw[(uint16_t)(c+P[q])]-lw[(uint16_t)(o+P[q])];if(d>=0||rnd()<exp(d))A[4*x+m]=c;}}
   if(t>=th){double e=0;long f=0;for(long x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){uint16_t p=(uint16_t)(A[4*x+m]+A[4*up[x][m]+n]-A[4*up[x][n]+m]-A[4*x+n]);e+=1-cs[p];if(p>NT/4&&p<3*NT/4)f++;}
    for(int m=0;m<4;m++){double pc=0,ps=0;for(long x=0;x<V;x++){if((x/str[m])%L)continue;uint16_t q=0;long y=x;for(int k=0;k<L;k++){q+=A[4*y+m];y=up[y][m];}pc+=cs[q];ps+=cs[(uint16_t)(q-NT/4)];}PL+=sqrt(pc*pc+ps*ps)*L/V/4;}
    e/=6.0*V;E+=e;F+=f/(6.0*V);if(t>=th+me*3/4){last+=e;nl++;}}}
  printf("%.4f %.6f %.6f %.6f  |P|=%.4f\n",b,E/me,last/nl,F/me,PL/me);fflush(stdout);}
 return 0;}
