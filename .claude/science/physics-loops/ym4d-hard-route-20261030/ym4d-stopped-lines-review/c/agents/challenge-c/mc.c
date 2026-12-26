// SU(2) heat bath + overrelaxation with plaquette couplings b01=b*e^u, b23=b*e^-u, mixed b.  Prints mean plaquettes.
// usage: mc L beta u ntherm nmeas nor seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q r;r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;r.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;r.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;r.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static int L,V;static Q*G;static int*up,*dn;static double B[4][4];
static inline Q staple(int x,int m){Q t={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){double w=B[m][n];
 // forward: U_n(x+m) U_m(x+n)^+ U_n(x)^+
 Q q=mul(mul(G[4*up[4*x+m]+n],dag(G[4*up[4*x+n]+m])),dag(G[4*x+n]));
 int y=dn[4*x+n];int ym=up[4*y+m];
 Q r=mul(mul(dag(G[4*ym+n]),dag(G[4*y+m])),G[4*y+n]);
 t.a+=w*(q.a+r.a);t.b+=w*(q.b+r.b);t.c+=w*(q.c+r.c);t.d+=w*(q.d+r.d);}return t;}
static void hb(int x,int m){Q A=staple(x,m);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);Q Ah={A.a/k,A.b/k,A.c/k,A.d/k};
 double a0;
 if(k>1.0){ // Kennedy-Pendleton for density sqrt(1-a^2) exp(k a)
  for(;;){double r1=-log(U()),r2=-log(U()),c=cos(2*M_PI*U());double d=(r1+r2*c*c)/k;double u=U();if(u*u<=1-0.5*d){a0=1-d;if(a0>=-1)break;}}
 }else{for(;;){double e=exp(-2*k);a0=1+log(e+(1-e)*U())/k;if(U()<=sqrt(1-a0*a0))break;}}
 double st=sqrt(fmax(0,1-a0*a0)),ct=2*U()-1,ph=2*M_PI*U(),sn=sqrt(1-ct*ct);
 Q v={a0,st*sn*cos(ph),st*sn*sin(ph),st*ct};
 G[4*x+m]=mul(v,dag(Ah));}
static void orl(int x,int m){Q A=staple(x,m);double k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d;if(k2<1e-30)return;double k=sqrt(k2);Q Ah={A.a/k,A.b/k,A.c/k,A.d/k};
 Q o=dag(Ah);G[4*x+m]=mul(mul(o,dag(G[4*x+m])),o);
 double n=0;Q g=G[4*x+m];n=1/sqrt(g.a*g.a+g.b*g.b+g.c*g.c+g.d*g.d);G[4*x+m].a*=n;G[4*x+m].b*=n;G[4*x+m].c*=n;G[4*x+m].d*=n;}
static void plaq(double*p){double z[4][4]={{0}};for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){
  Q q=mul(mul(G[4*x+m],G[4*up[4*x+m]+n]),mul(dag(G[4*up[4*x+n]+m]),dag(G[4*x+n])));z[m][n]+=q.a;}
 p[0]=z[0][1]/V;p[1]=z[2][3]/V;p[2]=(z[0][2]+z[0][3]+z[1][2]+z[1][3])/(4.*V);}
int main(int c,char**v){L=atoi(v[1]);double b=atof(v[2]),u=atof(v[3]);int nt=atoi(v[4]),nm=atoi(v[5]),no=atoi(v[6]);uint64_t sd=atoll(v[7]);
 for(int i=0;i<4;i++){sd=sd*6364136223846793005ULL+1442695040888963407ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 V=L*L*L*L;G=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);
 int e[4]={1,L,L*L,L*L*L};
 for(int x=0;x<V;x++){int y=x;for(int m=0;m<4;m++){int cx=(x/e[m])%L;up[4*x+m]=x+(((cx+1)%L)-cx)*e[m];dn[4*x+m]=x+(((cx+L-1)%L)-cx)*e[m];Q o={1,0,0,0};G[4*x+m]=o;}(void)y;}
 for(int m=0;m<4;m++)for(int n=0;n<4;n++){B[m][n]=b;}B[0][1]=B[1][0]=b*exp(u);B[2][3]=B[3][2]=b*exp(-u);
 int nb=20;double S[3]={0},S2[3]={0},SD=0,SD2=0;double eu=exp(u);
 for(int i=0;i<nt;i++){for(int x=0;x<V;x++)for(int m=0;m<4;m++)hb(x,m);for(int o=0;o<no;o++)for(int x=0;x<V;x++)for(int m=0;m<4;m++)orl(x,m);}
 for(int k=0;k<nb;k++){double t[3]={0};for(int i=0;i<nm/nb;i++){for(int x=0;x<V;x++)for(int m=0;m<4;m++)hb(x,m);for(int o=0;o<no;o++)for(int x=0;x<V;x++)for(int m=0;m<4;m++)orl(x,m);double p[3];plaq(p);for(int j=0;j<3;j++)t[j]+=p[j];}
  for(int j=0;j<3;j++){t[j]/=(nm/nb);S[j]+=t[j];S2[j]+=t[j]*t[j];}double d=eu*t[0]-t[1]/eu;SD+=d;SD2+=d*d;}
 printf("%d %g %g",L,b,u);for(int j=0;j<3;j++){double m=S[j]/nb;printf(" %.8f %.8f",m,sqrt(fmax(0,(S2[j]/nb-m*m))/(nb-1)));}
 {double m=SD/nb;printf(" %.8f %.8f\n",m,sqrt(fmax(0,(SD2/nb-m*m))/(nb-1)));}
 return 0;}
