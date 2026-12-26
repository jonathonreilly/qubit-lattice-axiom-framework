/* Migdal-Kadanoff flow on SU(2) class functions: weight -> weight^(L^2) (bond moving), then L^2-fold convolution. */
#include <stdio.h>
#include <math.h>
#include <string.h>
#define M 4000
#define N 160
static double t[M],h[M],chi[N+1][M];
static void init(void){for(int i=0;i<M;i++){t[i]=M_PI*(i+.5)/M;h[i]=2./M*sin(t[i])*sin(t[i]);for(int n=1;n<=N;n++)chi[n][i]=sin(n*t[i])/sin(t[i]);}}
static void ratios(const double*f,double p,double*r){double mx=-1e300;for(int i=0;i<M;i++)if(f[i]>mx)mx=f[i];static double g[M];for(int i=0;i<M;i++)g[i]=exp(p*(f[i]-mx))*h[i];
 for(int n=1;n<=N;n++){double s=0;for(int i=0;i<M;i++)s+=chi[n][i]*g[i];r[n]=s/n;}for(int n=N;n>=1;n--)r[n]/=r[1];}
static void mk(double*f,int L){double r[N+1];ratios(f,L*L,r);for(int i=0;i<M;i++){double s=0;for(int n=1;n<=N;n++)s+=n*pow(r[n]>0?r[n]:0,L*L)*chi[n][i];f[i]=log(s>1e-250?s:1e-250);}}
static void wil(double b,double*f){for(int i=0;i<M;i++)f[i]=b*cos(t[i]);}
static double beff(const double*f){double r[N+1],g[M];ratios(f,1,r);double u=r[2],lo=1e-8,hi=200;for(int k=0;k<60;k++){double m=(lo+hi)/2;wil(m,g);double q[N+1];ratios(g,1,q);if(q[2]<u)lo=m;else hi=m;}return lo;}

/* GUIDE only. Phi2[f](D) = 96 D^4 Int_0^1 ds ( <l>_D - <l>_2D ), plaquette weight exp(s*l), l = f (class function, table in cos theta). */
#include <stdlib.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t S[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline double U01(void){uint64_t r=rl(S[1]*5,7)*9,u=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=u;S[3]=rl(S[3],45);return(r>>11)*0x1p-53;}
static inline Q mul(Q x,Q y){return(Q){x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q cj(Q x){return(Q){x.a,-x.b,-x.c,-x.d};}
#define NT 4096
static double tab[NT+2];static inline double ell(double c){double y=(1-c)*.5;if(y<0)y=0;if(y>1)y=1;y=sqrt(y)*NT;int i=(int)y;if(i>=NT)i=NT-1;double e=y-i;return tab[i]*(1-e)+tab[i+1]*e;}
static void maketab(const double*f){for(int j=0;j<=NT;j++){double y=(double)j/NT,th=2*asin(y),z=th/M_PI*M-.5;int i=(int)floor(z);if(i<0)i=0;if(i>M-2)i=M-2;double e=z-i;tab[j]=f[i]*(1-e)+f[i+1]*e;}double m=tab[0];for(int j=0;j<=NT;j++)tab[j]-=m;}
typedef struct{int D,V;Q*u;int*up,*dn;double w;}Lat;
static Q rnd(double w){double a,b,c,n;do{a=2*U01()-1;b=2*U01()-1;c=2*U01()-1;n=a*a+b*b+c*c;}while(n>1);a*=w;b*=w;c*=w;double r=1/sqrt(1+a*a+b*b+c*c);return(Q){r,a*r,b*r,c*r};}
static void mkl(Lat*L,int D){L->D=D;L->V=D*D*D*D;L->u=malloc(sizeof(Q)*4*L->V);L->up=malloc(16*L->V);L->dn=malloc(16*L->V);L->w=1;int p[4]={1,D,D*D,D*D*D};
 for(int x=0;x<L->V;x++)for(int m=0;m<4;m++){int c=x/p[m]%D;L->up[4*x+m]=x+((c+1)%D-c)*p[m];L->dn[4*x+m]=x+((c+D-1)%D-c)*p[m];L->u[4*x+m]=(Q){1,0,0,0};}}
static inline Q plq(Lat*L,int x,int m,int n){return mul(mul(L->u[4*x+m],L->u[4*L->up[4*x+m]+n]),cj(mul(L->u[4*x+n],L->u[4*L->up[4*x+n]+m])));}
static double meas(Lat*L){double s=0;for(int x=0;x<L->V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)s+=ell(plq(L,x,m,n).a);return s/(6*L->V);}
static void sweep(Lat*L,double s,int tune){long ac=0,tot=0;for(int x=0;x<L->V;x++)for(int m=0;m<4;m++){Q*u=&L->u[4*x+m];
 if(L->D==1){for(int h=0;h<6;h++){double e0=0,e1=0;for(int n=0;n<4;n++)if(n!=m)e0+=ell(plq(L,x,m,n).a);Q o=*u;*u=mul(rnd(L->w),o);for(int n=0;n<4;n++)if(n!=m)e1+=ell(plq(L,x,m,n).a);tot++;if(U01()<exp(s*(e1-e0)))ac++;else*u=o;}}
 else{Q st[6];int k=0;for(int n=0;n<4;n++)if(n!=m){int xm=L->up[4*x+m],xn=L->up[4*x+n],y=L->dn[4*x+n],ym=L->up[4*y+m];
   st[k++]=mul(mul(L->u[4*xm+n],cj(L->u[4*xn+m])),cj(L->u[4*x+n]));st[k++]=mul(mul(cj(L->u[4*ym+n]),cj(L->u[4*y+m])),L->u[4*y+n]);}
  double e0=0;for(k=0;k<6;k++)e0+=ell(mul(*u,st[k]).a);
  for(int h=0;h<4;h++){Q o=mul(rnd(L->w),*u);double e1=0;for(k=0;k<6;k++)e1+=ell(mul(o,st[k]).a);tot++;if(U01()<exp(s*(e1-e0))){*u=o;e0=e1;ac++;}}}}
 if(tune){double r=(double)ac/tot;L->w*=r>.5?1.08:.93;if(L->w>20)L->w=20;}}
static void run(int D,double s,long ns,double*mean,double*err){Lat L;mkl(&L,D);for(int i=0;i<300+ns/10;i++)sweep(&L,s,i<250);int B=40;double a=0,q=0;for(int b=0;b<B;b++){double z=0;for(long i=0;i<ns/B;i++){sweep(&L,s,0);z+=meas(&L);}z/=ns/B;a+=z;q+=z*z;}a/=B;*mean=a;*err=sqrt((q/B-a*a)/(B-1));free(L.u);free(L.up);free(L.dn);}
/* args: L(0 = Wilson itself) beta D s_index n_s nsD ns2D seed ; Simpson node i of n_s intervals on s in [smin,1] */
int main(int c,char**v){init();int Lb=atoi(v[1]);double b=atof(v[2]);int D=atoi(v[3]);double s=atof(v[4]);long n1=atol(v[5]),n2=atol(v[6]);S[0]=atol(v[7])*0x9E3779B97F4A7C15ull+1;S[1]=S[0]*31+7;S[2]=S[1]^0xABCDEF;S[3]=99;for(int i=0;i<50;i++)U01();
 static double f[M];wil(b,f);if(Lb)mk(f,Lb);maketab(f);double a1,e1,a2,e2;run(D,s,n1,&a1,&e1);run(2*D,s,n2,&a2,&e2);double k=96.*D*D*D*D;
 printf("L=%d beta=%.3f D=%d s=%.4f  l_D=%.6f(%.6f) l_2D=%.6f(%.6f)  dPhi/ds=%.4f +- %.4f\n",Lb,b,D,s,a1,e1,a2,e2,k*(a1-a2),k*sqrt(e1*e1+e2*e2));}
