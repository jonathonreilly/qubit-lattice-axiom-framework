#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q z;z.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;z.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;z.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;z.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return z;}
static inline Q dag(Q x){Q z={x.a,-x.b,-x.c,-x.d};return z;}
static int L,V;static Q*U;static int*up,*dn;
static inline Q staple(int x,int m){Q S={0,0,0,0};int xm=up[4*x+m];
 for(int n=0;n<4;n++){if(n==m)continue;int xn=up[4*x+n];
  /* U_n(x+m) U_m(x+n)^+ U_n(x)^+ */
  Q t=mul(mul(U[4*xm+n],dag(U[4*xn+m])),dag(U[4*x+n]));S.a+=t.a;S.b+=t.b;S.c+=t.c;S.d+=t.d;
  int xd=dn[4*x+n];int xmd=dn[4*xm+n];
  t=mul(mul(dag(U[4*xmd+n]),dag(U[4*xd+m])),U[4*xd+n]);S.a+=t.a;S.b+=t.b;S.c+=t.c;S.d+=t.d;}
 return S;}
static void heat(double beta){for(int m=0;m<4;m++)for(int x=0;x<V;x++){Q S=staple(x,m);double k=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);double al=beta*k;double a0;
  if(al>1.5){ /* Kennedy-Pendleton */ double lam2;do{double r1=rnd(),r2=rnd(),r3=rnd(),r4=rnd();double cc=cos(2*M_PI*r2);lam2=-(log(r1)+cc*cc*log(r3))/(2*al);if(r4*r4<=1-lam2)break;}while(1);a0=1-2*lam2;}
  else {double e=exp(-2*al);do{double r=rnd();a0=1+log(e+r*(1-e))/al;}while(rnd()>sqrt(1-a0*a0));}
  double rr=sqrt(1-a0*a0),ct=2*rnd()-1,st=sqrt(1-ct*ct),ph=2*M_PI*rnd();Q g={a0,rr*st*cos(ph),rr*st*sin(ph),rr*ct};Q Sd={S.a/k,-S.b/k,-S.c/k,-S.d/k};
  U[4*x+m]=mul(g,Sd);}}
static void over(void){for(int m=0;m<4;m++)for(int x=0;x<V;x++){Q S=staple(x,m);double k2=S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d;if(k2<1e-20)continue;Q Sd=dag(S);Q t=mul(mul(Sd,dag(U[4*x+m])),Sd);double f=1/k2;t.a*=f;t.b*=f;t.c*=f;t.d*=f;double n=1/sqrt(t.a*t.a+t.b*t.b+t.c*t.c+t.d*t.d);t.a*=n;t.b*=n;t.c*=n;t.d*=n;U[4*x+m]=t;}}
int main(int c,char**v){int Ls=atoi(v[1]),Lt=atoi(v[2]);double beta=atof(v[3]);int nth=atoi(v[4]),nm=atoi(v[5]),nor=atoi(v[6]);uint64_t sd=strtoull(v[7],0,10);const int nb=40;
 for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 int D[4]={Lt,Ls,Ls,Ls},st[4]={1,Lt,Lt*Ls,Lt*Ls*Ls};V=Lt*Ls*Ls*Ls;L=Ls;U=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);
 for(int x=0;x<V;x++){int y=x;for(int m=0;m<4;m++){int k=y%D[m];y/=D[m];up[4*x+m]=x+((k+1)%D[m]-k)*st[m];dn[4*x+m]=x+((k+D[m]-1)%D[m]-k)*st[m];}Q I={1,0,0,0};for(int m=0;m<4;m++)U[4*x+m]=I;}
 double e[40]={0},b[40]={0};int cn[40]={0};
 for(int i=0;i<nth;i++){heat(beta);for(int j=0;j<nor;j++)over();}
 for(int it=0;it<nm;it++){heat(beta);for(int j=0;j<nor;j++)over();int B=(int)((long)it*nb/nm);double E=0,M=0;
  for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){Q t=mul(mul(U[4*x+m],U[4*up[4*x+m]+n]),dag(mul(U[4*x+n],U[4*up[4*x+n]+m])));if(m==0)E+=1-t.a;else M+=1-t.a;}
  e[B]+=E/(3.0*V);b[B]+=M/(3.0*V);cn[B]++;}
 double q[3][2]={{0}};for(int i=0;i<nb;i++){double w[3]={e[i]/cn[i],b[i]/cn[i],0};w[2]=(w[0]+w[1])/2;for(int j=0;j<3;j++){q[j][0]+=w[j]/nb;q[j][1]+=w[j]*w[j]/nb;}}
 printf("Ls=%d Lt=%d beta=%g n=%d",Ls,Lt,beta,nm);for(int j=0;j<3;j++)printf(" %.7f %.1e",q[j][0],sqrt(fmax(0,q[j][1]-q[j][0]*q[j][0])/(nb-1)));printf("\n");return 0;}
