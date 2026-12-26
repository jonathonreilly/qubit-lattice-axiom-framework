// Test of Theorem E on N x 1 x 1 x 1, N odd (GUIDE). mc1.c plus a move along the maximal torus: U_j(t) -> U_j(t) exp(i e n), n = axis of U_k (k != j, unchanged), e uniform; symmetric, keeps Haar measure.
// prints K_meas = <E'B'>/(4(n/2 - N<beta(E+B)>)) at the separation N/2, to be compared with K_{N,1}; E' = N beta E - (4.5N-3), B' = N beta B - 1.5, n = 9N-3.
// Original header: SU(2) Wilson action on the periodic lattice N x 1 x 1 x 1 (GUIDE). Links U_j(t), j=0..2, one temporal holonomy h at the seam.
// measures beta^2 N^2 Cov(E(t),B(t')) as a function of the separation |t+1/2-t'|
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double ur(void){return (nx()>>11)*0x1.0p-53;}
static double gs(void){double u=ur()+1e-300,v=ur();return sqrt(-2*log(u))*cos(6.283185307179586*v);}
static inline Q mul(Q x,Q y){Q z={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return z;}
static inline Q inv(Q x){Q z={x.a,-x.b,-x.c,-x.d};return z;}
// 1 - tr/2 computed without cancellation: |x-y|^2/2 for unit quaternions
static inline double df(Q x,Q y){double a=x.a-y.a,b=x.b-y.b,c=x.c-y.c,d=x.d-y.d;return .5*(a*a+b*b+c*c+d*d);}
static Q rnd(double sg){double x=sg*gs(),y=sg*gs(),z=sg*gs(),r=sqrt(x*x+y*y+z*z),f=r>1e-12?sin(r)/r:1;Q q={cos(r),f*x,f*y,f*z};return q;}
static void nrm(Q*q){double n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=n;q->b*=n;q->c*=n;q->d*=n;}
#define NM 256
static Q U[3][NM],h; static int N; static double beta;
static inline double Bp(Q x,Q y){return df(mul(x,y),mul(y,x));}
static inline double El(int j,int t,Q x,Q y){ // plaquette between slice t (value x) and t+1 (value y)
  if(t==N-1) return df(mul(x,h),mul(h,y)); return df(x,y);}
int main(int c,char**v){
  N=atoi(v[1]);beta=atof(v[2]);long nm=atol(v[3]);int sk=atoi(v[4]);uint64_t sd=atol(v[5]);
  for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
  Q one={1,0,0,0};h=one;for(int j=0;j<3;j++)for(int t=0;t<N;t++)U[j][t]=one;
  double s1=1.2/sqrt(beta),s2=.6*pow(beta,-.25),s3=.5; long a1=0,n1=0,a2=0,n2=0,a3=0,n3=0;
  int nb=64; static double cEB[64][NM],mE[64],mB[64],cBB[64][NM]; long per=nm/nb;
  static double E[NM],B[NM];
  long therm=nm*sk/20;
  for(long it=-therm;it<nm*sk;it++){
    if(it<0 && (-it)%200==0 && it<-therm/4){double r;
      if(n1){r=(double)a1/n1;s1*=r>.5?1.05:.95;a1=n1=0;} if(n2){r=(double)a2/n2;s2*=r>.4?1.05:.95;a2=n2=0;} if(n3){r=(double)a3/n3;s3*=r>.4?1.05:.95;if(s3>2)s3=2;a3=n3=0;}}
    for(int t=0;t<N;t++)for(int j=0;j<3;j++){
      int tm=(t+N-1)%N,tp=(t+1)%N,k=(j+1)%3,l=(j+2)%3;Q o=U[j][t],w=mul(rnd(s1),o);
      double d=El(j,t,w,U[j][tp])+El(j,tm,U[j][tm],w)+Bp(w,U[k][t])+Bp(w,U[l][t])-El(j,t,o,U[j][tp])-El(j,tm,U[j][tm],o)-Bp(o,U[k][t])-Bp(o,U[l][t]);
      n1++;if(d<=0||ur()<exp(-beta*d)){U[j][t]=w;a1++;}}
    for(int r=0;r<2;r++)for(int j=0;j<3;j++){ // global right multiplication
      Q V=rnd(s2);int k=(j+1)%3,l=(j+2)%3;double d=0;static Q nw[NM];
      for(int t=0;t<N;t++){nw[t]=mul(U[j][t],V);d+=Bp(nw[t],U[k][t])+Bp(nw[t],U[l][t])-Bp(U[j][t],U[k][t])-Bp(U[j][t],U[l][t]);}
      d+=El(j,N-1,nw[N-1],nw[0])-El(j,N-1,U[j][N-1],U[j][0]);
      n2++;if(d<=0||ur()<exp(-beta*d)){a2++;for(int t=0;t<N;t++)U[j][t]=nw[t];}}
    for(int r=0;r<3;r++)for(int j=0;j<3;j++){ // move along the torus
      int k=(j+1+(int)(2*ur()))%3; if(k==j)k=(j+1)%3; int l=3-j-k; Q w=U[k][(int)(N*ur())]; double vn=sqrt(w.b*w.b+w.c*w.c+w.d*w.d); if(vn<1e-14)continue;
      double e=(r==0?6.283185307179586:(r==1?.6:.06))*(ur()-.5),se=sin(e)/vn; Q V={cos(e),se*w.b,se*w.c,se*w.d}; double d=0;static Q nw[NM];
      for(int t=0;t<N;t++){nw[t]=mul(U[j][t],V);d+=Bp(nw[t],U[k][t])+Bp(nw[t],U[l][t])-Bp(U[j][t],U[k][t])-Bp(U[j][t],U[l][t]);if(t)d+=El(j,t-1,nw[t-1],nw[t])-El(j,t-1,U[j][t-1],U[j][t]);}
      d+=El(j,N-1,nw[N-1],nw[0])-El(j,N-1,U[j][N-1],U[j][0]);
      if(d<=0||ur()<exp(-beta*d)){for(int t=0;t<N;t++)U[j][t]=nw[t];}}
    if(N%1==0){ // the same for the seam holonomy
      Q w=U[(int)(3*ur())][N-1]; double vn=sqrt(w.b*w.b+w.c*w.c+w.d*w.d); if(vn>1e-14){double e=6.283185307179586*(ur()-.5),se=sin(e)/vn; Q V={cos(e),se*w.b,se*w.c,se*w.d}; Q o=h;double d=0;for(int j=0;j<3;j++)d-=El(j,N-1,U[j][N-1],U[j][0]);h=mul(V,o);for(int j=0;j<3;j++)d+=El(j,N-1,U[j][N-1],U[j][0]);if(!(d<=0||ur()<exp(-beta*d)))h=o;}}
    for(int r=0;r<2;r++){Q o=h;double d=0;for(int j=0;j<3;j++)d-=El(j,N-1,U[j][N-1],U[j][0]);h=mul(rnd(r?s3:s3*.1),o);for(int j=0;j<3;j++)d+=El(j,N-1,U[j][N-1],U[j][0]);
      if(r)n3++;if(d<=0||ur()<exp(-beta*d)){if(r)a3++;}else h=o;}
    if(it%1000==0){for(int j=0;j<3;j++)for(int t=0;t<N;t++)nrm(&U[j][t]);nrm(&h);}
    if(it>=0&&it%sk==0){long m=it/sk;int b=m/per;if(b>=nb)b=nb-1;
      double sE=0,sB=0;
      for(int t=0;t<N;t++){E[t]=0;for(int j=0;j<3;j++)E[t]+=El(j,t,U[j][t],U[j][(t+1)%N]);B[t]=Bp(U[0][t],U[1][t])+Bp(U[1][t],U[2][t])+Bp(U[0][t],U[2][t]);E[t]*=beta;B[t]*=beta;sE+=E[t];sB+=B[t];}
      mE[b]+=sE/N;mB[b]+=sB/N;
      for(int d=0;d<N;d++){double x=0,y=0;for(int t=0;t<N;t++){x+=E[(t+d)%N]*B[t];y+=B[(t+d)%N]*B[t];}cEB[b][d]+=x/N;cBB[b][d]+=y/N;}}
  }
  double ME=0,MB=0;for(int b=0;b<nb;b++){ME+=mE[b];MB+=mB[b];}ME/=nb*per;MB/=nb*per;
  printf("N=%d beta=%g  <beta E>=%.5f (Gauss 4.5)  <beta B>=%.5f  acc %.2f %.2f %.2f\n",N,beta,ME,MB,(double)a1/n1,(double)a2/n2,(double)a3/n3);
  printf("  sep   beta^2 N^2 Cov(E,B)   err\n");double tot=0,te=0;
  for(int d=0;d<(N+1)/2;d++){double x=0,x2=0;for(int b=0;b<nb;b++){double e=mE[b]/per,m=mB[b]/per;double cv=.5*(cEB[b][d]+cEB[b][N-1-d])/per-e*m;/*jackknife-free block estimate*/cv*=(double)N*N;x+=cv;x2+=cv*cv;}
    x/=nb;x2=sqrt((x2/nb-x*x)/(nb-1));printf("  %4.1f/%d  %+.4f  %.4f\n",d+.5,N,x,x2);{double q=(2*d+1==N)?1:2;tot+=q*x/N;te+=q*q*x2*x2/N/N;}}
  {int d=(N-1)/2;double e0=(4.5*N-3)/N,b0=1.5/N,K[64],X[64],Y[64],sx=0,sy=0;for(int b=0;b<nb;b++){double e=mE[b]/per,m=mB[b]/per;X[b]=(double)N*N*(cEB[b][d]/per-e0*m-b0*e+e0*b0);Y[b]=4*(.5*(9*N-3)-N*(e+m));sx+=X[b];sy+=Y[b];}
   double x=0,x2=0;for(int b=0;b<nb;b++){K[b]=(sx-X[b])/(sy-Y[b]);x+=K[b];}x/=nb;for(int b=0;b<nb;b++)x2+=(K[b]-x)*(K[b]-x);x2=sqrt(x2*(nb-1.)/nb);
   printf("  ell = %.4f  <E'B'> = %+.4f  K_meas = %+.4f (%.4f)\n",nb/sy,sx/nb,x,x2);}
  printf("  average over separations: %+.4f (%.4f)\n",tot,sqrt(te));
}
