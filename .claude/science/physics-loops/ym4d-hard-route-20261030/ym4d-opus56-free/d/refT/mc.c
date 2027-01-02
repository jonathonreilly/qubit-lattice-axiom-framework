// Referee T. SU(2) Wilson theory (N=0 case) on the twisted box (2s,2s,M,M), twist in the (1,2) plane, s=2:
// covariance of e(x)=beta*sum_{mu<nu}|Im(eta_p U_p)|^2 at x and x+t e_3 (or e_4), against the Gaussian prediction
// 2 sum_a sum_{p,r} K^a_{pr}(t)^2 with the shifted momenta.  Weight exp(-beta sum(1-eta_p Re U_p)).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t st[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(st[1]*5,7)*9,t=st[1]<<17;st[2]^=st[0];st[3]^=st[1];st[1]^=st[2];st[0]^=st[3];st[2]^=t;st[3]=rl(st[3],45);return r;}
static inline double U01(){return((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
#define S2 4
static int M;static int V;static int nb[8][4096*4];static Q *L;static signed char *eta; // eta for plane 12 at site
static int site(int a,int b,int c,int d){return a+S2*(b+S2*(c+M*d));}
static int PL[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static inline double et(int x,int m,int n){return (m+n==1)?eta[x]:1;}
static Q heat(double k){ // density ~ sqrt(1-a^2) exp(k a)
  double a;for(;;){double r1=U01(),r2=U01(),r3=U01();double cs=cos(2*M_PI*r2);double la=-(log(r1)+cs*cs*log(r3))/(2*k)*1.0;double r=U01();if(r*r<=1-la){a=1-2*la;break;}}
  double ct=2*U01()-1,ph=2*M_PI*U01(),st_=sqrt(1-ct*ct),r=sqrt(fmax(0,1-a*a));Q q={a,r*st_*cos(ph),r*st_*sin(ph),r*ct};return q;}
static Q staple(int x,int m){Q A={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){int xm=nb[m][x],xn=nb[n][x],y=nb[4+n][x],ym=nb[m][y];
   int lo=m<n?m:n,hi=m<n?n:m;double e1=et(x,lo,hi),e2=et(y,lo,hi);
   // plaquette x,m,n: U_m(x)U_n(x+m)U_m(x+n)^* U_n(x)^*
   Q s=mul(L[4*xm+n],mul(cj(L[4*xn+m]),cj(L[4*x+n])));A.a+=e1*s.a;A.b+=e1*s.b;A.c+=e1*s.c;A.d+=e1*s.d;
   s=mul(cj(L[4*ym+n]),mul(cj(L[4*y+m]),L[4*y+n]));A.a+=e2*s.a;A.b+=e2*s.b;A.c+=e2*s.c;A.d+=e2*s.d;}return A;}
static void sweep(double beta,int or_){for(int x=0;x<V;x++)for(int m=0;m<4;m++){Q A=staple(x,m);double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);Q Ah={A.a/k,A.b/k,A.c/k,A.d/k};
   if(or_){Q t=mul(cj(Ah),mul(cj(L[4*x+m]),cj(Ah)));L[4*x+m]=t;}
   else{Q h=heat(beta*k);L[4*x+m]=mul(h,cj(Ah));}}}
static void renorm(){for(int i=0;i<4*V;i++){Q*q=&L[i];double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}}
int main(int c,char**v){double beta=atof(v[1]);M=atoi(v[2]);long nsw=atol(v[3]);st[0]=atol(v[4])*0x9E3779B97F4A7C15ULL+1;st[1]=0xD1B54A32D192ED03ULL;st[2]=99991;st[3]=7;for(int i=0;i<100;i++)nx();
  V=S2*S2*M*M;L=malloc(4*V*sizeof(Q));eta=malloc(V);
  for(int d=0;d<M;d++)for(int k=0;k<M;k++)for(int b=0;b<S2;b++)for(int a=0;a<S2;a++){int x=site(a,b,k,d);eta[x]=(a==S2-1&&b==S2-1)?-1:1;
    nb[0][x]=site((a+1)%S2,b,k,d);nb[4][x]=site((a+S2-1)%S2,b,k,d);nb[1][x]=site(a,(b+1)%S2,k,d);nb[5][x]=site(a,(b+S2-1)%S2,k,d);nb[2][x]=site(a,b,(k+1)%M,d);nb[6][x]=site(a,b,(k+M-1)%M,d);nb[3][x]=site(a,b,k,(d+1)%M);nb[7][x]=site(a,b,k,(d+M-1)%M);
    Q one={1,0,0,0};for(int m=0;m<4;m++)L[4*x+m]=one; if(a==S2-1){Q i={0,1,0,0};L[4*x+0]=i;} if(b==S2-1){Q j={0,0,1,0};L[4*x+1]=j;}}
  // Gaussian prediction on the box
  double pred[8]={0};double al[3][2]={{0,.5},{.5,0},{.5,.5}};
  for(int t=0;t<=4;t++)for(int a=0;a<3;a++){double complex K[6][6];memset(K,0,sizeof K);
    for(int i=0;i<S2;i++)for(int j=0;j<S2;j++)for(int k=0;k<M;k++)for(int l=0;l<M;l++){double q[4]={2*M_PI*(i+al[a][0])/S2,2*M_PI*(j+al[a][1])/S2,2*M_PI*k/M,2*M_PI*l/M};double complex D[4];double lap=0;for(int m=0;m<4;m++){D[m]=cexp(I*q[m])-1;lap+=creal(D[m]*conj(D[m]));}
      double complex d[6][4];memset(d,0,sizeof d);for(int p=0;p<6;p++){d[p][PL[p][1]]+=D[PL[p][0]];d[p][PL[p][0]]-=D[PL[p][1]];}
      for(int p=0;p<6;p++)for(int r=0;r<6;r++){double complex x=0;for(int m=0;m<4;m++)x+=d[p][m]*conj(d[r][m]);K[p][r]+=x/lap*cexp(-I*q[2]*t)/V;}}
    for(int p=0;p<6;p++)for(int r=0;r<6;r++)pred[t]+=2*creal(K[p][r])*creal(K[p][r]);}
  printf("beta=%g box 4x4x%dx%d; Gaussian prediction Cov(t), t=0..4: %.5f %.5f %.5f %.5f %.5f\n",beta,M,M,pred[0],pred[1],pred[2],pred[3],pred[4]);
  double *e=malloc(V*sizeof(double));int nbk=40;double B[5][64]={{0}},E1[64]={0};long per=nsw/nbk;
  for(long i=0;i<2000;i++){sweep(beta,i%2);}
  for(int b=0;b<nbk;b++){for(long i=0;i<per;i++){sweep(beta,0);sweep(beta,1);sweep(beta,1);if(i%50==0)renorm();
      double sm=0;for(int x=0;x<V;x++){double s=0;for(int p=0;p<6;p++){int m=PL[p][0],n=PL[p][1];Q u=mul(mul(L[4*x+m],L[4*nb[m][x]+n]),mul(cj(L[4*nb[n][x]+m]),cj(L[4*x+n])));s+=u.b*u.b+u.c*u.c+u.d*u.d;}e[x]=beta*s;sm+=e[x];}
      E1[b]+=sm/V/per;
      for(int t=0;t<=4;t++){double z=0;for(int x=0;x<V;x++){int y=x,w=x;for(int u=0;u<t;u++){y=nb[2][y];w=nb[3][w];}z+=0.5*e[x]*(e[y]+e[w]);}B[t][b]+=z/V/per;}}
  }
  double m1=0;for(int b=0;b<nbk;b++)m1+=E1[b]/nbk;printf("mean e=%.5f (Gaussian 9*(1-1/V..)=~9)\n",m1);
  for(int t=0;t<=4;t++){double m=0,s=0;for(int b=0;b<nbk;b++){double c0=B[t][b]-2*m1*E1[b]+m1*m1;m+=c0/nbk;}for(int b=0;b<nbk;b++){double c0=B[t][b]-2*m1*E1[b]+m1*m1;s+=(c0-m)*(c0-m);}s=sqrt(s/nbk/(nbk-1));
    printf("t=%d (T=%.1f): Cov=%.5f +- %.5f   prediction %.5f   ratio %.3f +- %.3f\n",t,t/2.0,m,s,pred[t],m/pred[t],s/pred[t]);}
}
