/* Heat bath for finite subgroups of SU(2): 2D chiral spin model and 4D gauge theory.
   usage: sub MODEL GROUP L beta0 beta1 nbeta therm meas start seed
   MODEL 2 or 4; GROUP Z2 Z4 Q8 2T 2O 2I; start 0 cold, 1 hot, 2 half/half (each beta restarts from `start`) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct { double a,b,c,d; } Q;
static Q G[200]; static int nG=0;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return (nxt()>>11)*0x1.0p-53;}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q conjq(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline double dot(Q x,Q y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
static void addg(Q q){for(int i=0;i<nG;i++){if(fabs(G[i].a-q.a)+fabs(G[i].b-q.b)+fabs(G[i].c-q.c)+fabs(G[i].d-q.d)<1e-9)return;}G[nG++]=q;}
static void closure(void){int ch=1;while(ch){ch=0;int n=nG;for(int i=0;i<n;i++)for(int j=0;j<n;j++){int o=nG;addg(mul(G[i],G[j]));if(nG>o)ch=1;if(nG>150){fprintf(stderr,"closure\n");exit(1);}}}}
static void build(const char*g){Q one={1,0,0,0},m={-1,0,0,0},i={0,1,0,0},j={0,0,1,0},w={.5,.5,.5,.5};double r=sqrt(.5),p=(1+sqrt(5))/2;Q o={r,r,0,0},ic={p/2,1/(2*p),.5,0};
 addg(one);addg(m);
 if(!strcmp(g,"Z2"))return; addg(i); if(!strcmp(g,"Z4")){closure();return;} addg(j); if(!strcmp(g,"Q8")){closure();return;}
 addg(w); if(!strcmp(g,"2T")){closure();return;} if(!strcmp(g,"2O")){addg(o);closure();return;} if(!strcmp(g,"2I")){addg(ic);closure();return;} exit(2);}
static inline Q draw(Q h,double b){double c[200],t=0;for(int k=0;k<nG;k++){t+=exp(b*(dot(G[k],h)-6.0));c[k]=t;}double u=rnd()*t;int lo=0,hi=nG-1;while(lo<hi){int md=(lo+hi)/2;if(c[md]>u)hi=md;else lo=md+1;}return G[lo];}
int main(int ac,char**av){
 int model=atoi(av[1]);build(av[2]);int L=atoi(av[3]);double b0=atof(av[4]),b1=atof(av[5]);int nb=atoi(av[6]),th=atoi(av[7]),me=atoi(av[8]),st=atoi(av[9]);seed(strtoull(av[10],0,10));
 int D=model==2?2:4;long V=1;for(int k=0;k<D;k++)V*=L;int nl=model==2?1:4;
 int(*up)[4]=malloc(V*sizeof*up),(*dn)[4]=malloc(V*sizeof*dn);long str[4]={1,L,(long)L*L,(long)L*L*L};
 for(long x=0;x<V;x++)for(int m=0;m<D;m++){int c=(x/str[m])%L;up[x][m]=(int)(x+((c+1)%L-c)*str[m]);dn[x][m]=(int)(x+((c+L-1)%L-c)*str[m]);}
 Q*U=malloc(V*nl*sizeof(Q));
 printf("# model %d group %s |G|=%d L=%d start=%d\n# beta  1-e  C  |m|  last\n",model,av[2],nG,L,st);
 for(int ib=0;ib<nb;ib++){double b=nb>1?b0+(b1-b0)*ib/(nb-1):b0;
  for(long x=0;x<V;x++){int hot=st==1||(st==2&&((x/str[D-1])%L)>=L/2);for(int m=0;m<nl;m++)U[nl*x+m]=hot?G[(int)(rnd()*nG)]:G[0];}
  double E=0,E2=0,M=0,last=0;int nlast=0;
  for(int t=0;t<th+me;t++){double e=0;
   if(model==2){for(long x=0;x<V;x++){Q h={0,0,0,0};for(int m=0;m<2;m++){Q p=U[up[x][m]],q=U[dn[x][m]];h.a+=p.a+q.a;h.b+=p.b+q.b;h.c+=p.c+q.c;h.d+=p.d+q.d;}U[x]=draw(h,b);}
    Q mm={0,0,0,0};for(long x=0;x<V;x++){for(int m=0;m<2;m++)e+=dot(U[x],U[up[x][m]]);mm.a+=U[x].a;mm.b+=U[x].b;mm.c+=U[x].c;mm.d+=U[x].d;}
    e/=2.0*V;if(t>=th)M+=sqrt(dot(mm,mm))/V;
   }else{for(long x=0;x<V;x++)for(int m=0;m<4;m++){Q A={0,0,0,0};for(int n=0;n<4;n++){if(n==m)continue;long xm=up[x][m],xn=up[x][n],y=dn[x][n],ym=dn[xm][n];
      Q p=mul(mul(U[4*x+n],U[4*xn+m]),conjq(U[4*xm+n]));Q q=mul(mul(conjq(U[4*y+n]),U[4*y+m]),U[4*ym+n]);A.a+=p.a+q.a;A.b+=p.b+q.b;A.c+=p.c+q.c;A.d+=p.d+q.d;}
      U[4*x+m]=draw(A,b);}
    if(t>=th||t%10==0){for(long x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){Q p=mul(U[4*x+m],U[4*up[x][m]+n]);Q q=mul(U[4*x+n],U[4*up[x][n]+m]);e+=dot(p,q);}e/=6.0*V;}
   }
   if(t>=th){E+=e;E2+=e*e;if(t>=th+me*3/4){last+=e;nlast++;}}}
  E/=me;E2/=me;M/=me;double np=model==2?2.0:6.0;
  printf("%.4f %.6f %.4f %.4f %.6f\n",b,1-E,b*b*np*V*(E2-E*E),M,1-last/nlast);fflush(stdout);}
 return 0;}
