/* referee Y: Theorem 12 (a) at N=0: Wilson SU(2), weight exp(-(B/2) sum |1-U_p|^2) on S^4 periodic; F_p = min(1, B|1-U_p|^2).
   Kennedy-Pendleton heat bath + overrelaxation. Prints E F and Cov(F_p, F_{p+R e_mu}), mu orthogonal to p, R=1,2,3. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}q;
static uint64_t st[4];
static inline uint64_t rl(uint64_t x,int k){return x<<k|x>>(64-k);}
static inline uint64_t nx(void){uint64_t r=rl(st[1]*5,7)*9,t=st[1]<<17;st[2]^=st[0];st[3]^=st[1];st[1]^=st[2];st[0]^=st[3];st[2]^=t;st[3]=rl(st[3],45);return r;}
static inline double U01(void){return ((nx()>>11)+.5)/9007199254740992.0;}
static inline q mul(q x,q y){q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline q cj(q x){q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline q add(q x,q y){q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return r;}
static int S,V;static int *up,*dn;static q*Uu;
#define LK(x,m) Uu[4*(x)+(m)]
static q staple(int x,int m){q s={0,0,0,0};int n;int xm=up[4*x+m];for(n=0;n<4;n++)if(n!=m){int xn=up[4*x+n],y=dn[4*x+n],ym=up[4*y+m];
  s=add(s,mul(mul(LK(xm,n),cj(LK(xn,m))),cj(LK(x,n))));
  s=add(s,mul(mul(cj(LK(ym,n)),cj(LK(y,m))),LK(y,n)));}return s;}
int main(int c,char**v){S=atoi(v[1]);double B=atof(v[2]);int sw=atoi(v[3]),i,m,n,x,t;st[0]=1234567+atoi(v[4]);st[1]=987654321;st[2]=555;st[3]=42;for(i=0;i<100;i++)nx();
 V=S*S*S*S;up=malloc(16*V);dn=malloc(16*V);Uu=malloc(sizeof(q)*4*V);
 for(x=0;x<V;x++){int co[4],y=x;for(m=0;m<4;m++){co[m]=y%S;y/=S;}int p=1;for(m=0;m<4;m++){up[4*x+m]=x+(((co[m]+1)%S)-co[m])*p;dn[4*x+m]=x+(((co[m]+S-1)%S)-co[m])*p;p*=S;}}
 for(i=0;i<4*V;i++){q o={1,0,0,0};Uu[i]=o;}
 int pl[4][4],k=0;for(m=0;m<4;m++)for(n=m+1;n<4;n++)pl[m][n]=pl[n][m]=k++;
 float*F=malloc(sizeof(float)*6*V);double sF=0,cR[4]={0};long nm=0;int nb=20;double bF[20]={0},bC[20][4]={{0}};long bn[20]={0};int therm=sw/10;double phi=c>5?atof(v[5]):0.8;
 for(t=-therm;t<sw;t++){int o;for(o=0;o<3;o++)for(x=0;x<V;x++)for(m=0;m<4;m++){q s=staple(x,m);double k2=sqrt(s.a*s.a+s.b*s.b+s.c*s.c+s.d*s.d);q w={s.a/k2,s.b/k2,s.c/k2,s.d/k2};
    if(o){ /* U -> w^* U^* w^* */ q u=mul(mul(cj(w),cj(LK(x,m))),cj(w));double z=1/sqrt(u.a*u.a+u.b*u.b+u.c*u.c+u.d*u.d);u.a*=z;u.b*=z;u.c*=z;u.d*=z;LK(x,m)=u;}
    else{double al=B*k2,d;for(;;){double r1=-log(U01())/al,r2=-log(U01())/al,cc=cos(2*M_PI*U01());d=r2+r1*cc*cc;double r=U01();if(r*r<=1-d/2)break;}
      double a0=1-d,ra=sqrt(d*(2-d)),cz=2*U01()-1,sz=sqrt(1-cz*cz),ph=2*M_PI*U01();q g={a0,ra*sz*cos(ph),ra*sz*sin(ph),ra*cz};LK(x,m)=mul(g,cj(w));}}
  if(t<0)continue;
  double f=0;for(x=0;x<V;x++)for(m=0;m<4;m++)for(n=m+1;n<4;n++){q p=mul(mul(LK(x,m),LK(up[4*x+m],n)),cj(mul(LK(x,n),LK(up[4*x+n],m))));double e=B*((1-p.a)*(1-p.a)+p.b*p.b+p.c*p.c+p.d*p.d);if(e>1)e=1;F[6*x+pl[m][n]]=e-phi;f+=e;}
  double cc[4]={0};for(m=0;m<4;m++)for(n=m+1;n<4;n++){int j=pl[m][n],r;for(r=0;r<4;r++)if(r!=m&&r!=n)for(x=0;x<V;x++){int y=x,R;double a=F[6*x+j];for(R=1;R<=3;R++){y=up[4*y+r];cc[R]+=a*F[6*y+j];}}}
  int b=(int)((long)t*nb/sw);bF[b]+=f/(6.0*V);bn[b]++;for(i=1;i<4;i++)bC[b][i]+=cc[i]/(12.0*V);nm++;}
 double mF=0;for(i=0;i<nb;i++){mF+=bF[i]/bn[i]/nb;}double e=0;for(i=0;i<nb;i++)e+=pow(bF[i]/bn[i]-mF,2);printf("S=%d B=%g sweeps=%d: E F = %.6f +- %.6f",S,B,sw,mF,sqrt(e/nb/(nb-1)));
 int R;for(R=1;R<4;R++){double mm=0,ee=0;for(i=0;i<nb;i++)mm+=bC[i][R]/bn[i]/nb;for(i=0;i<nb;i++)ee+=pow(bC[i][R]/bn[i]-mm,2);printf("  Cov(%d)=%.3e +- %.1e",R,mm-(mF-phi)*(mF-phi),sqrt(ee/nb/(nb-1)));}printf("\n");(void)sF;(void)cR;return 0;}
