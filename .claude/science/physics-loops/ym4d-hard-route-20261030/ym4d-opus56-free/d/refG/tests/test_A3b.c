/* Referee test of the test family in the proof of Prop. A.3: items (a),(b),(c),(d), full annulus graph. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static double bump(double t){return t<=0?0:exp(-1/t);}
static double step(double t){ /* 0 for t<=0, 1 for t>=1 */ return bump(t)/(bump(t)+bump(1-t));}
/* Theta(z)=th(z1)th(z2), th=1 for |t|<=1.1, 0 for |t|>=1.9 : equal to 1 near [-1,1]^2, 0 outside compact subset of (-2,2)^2 */
static double th(double t){return 1-step((fabs(t)-1.3)/0.4);}
static double dth(double t){double e=1e-5;return (th(t+e)-th(t-e))/(2*e);}
static double Theta(double a,double b){return th(a)*th(b);}
static double g(int m,double a,double b){return m==0?dth(a)*th(b):th(a)*dth(b);}
/* chi: 1 on supports of g_m, compact support in the open annulus 1<|z|<2 */
static double chi(double a,double b){double r=fmax(fabs(a),fabs(b));return step((r-1.02)/0.26)*(1-step((r-1.72)/0.26));}
static double phi(int m,int s,double a,double b){return 0.5*(chi(a,b)+s*g(m,a,b));}
int main(int argc,char**argv){
  int Ns[]={2,3,4,6,8,12,16,24};int nn=argc>1?atoi(argv[1]):6;
  for(int q=0;q<nn;q++){int N=Ns[q];int L=4*N+1;
    int *id=malloc(L*L*sizeof(int));int nv=0;double*px=malloc(L*L*8),*py=malloc(L*L*8);int*vx=malloc(L*L*4),*vy=malloc(L*L*4);
    for(int x=-2*N;x<=2*N;x++)for(int y=-2*N;y<=2*N;y++){int r=abs(x)>abs(y)?abs(x):abs(y);int k=(x+2*N)*L+y+2*N;id[k]=-1;if(r>=N){id[k]=nv;vx[nv]=x;vy[nv]=y;px[nv]=(double)x/N;py[nv]=(double)y/N;nv++;}}
    int *ea=malloc(2*nv*4),*eb=malloc(2*nv*4),*ed=malloc(2*nv*4),ne=0;
    for(int v=0;v<nv;v++)for(int d=0;d<2;d++){int x=vx[v]+(d==0),y=vy[v]+(d==1);if(x>2*N||y>2*N)continue;int w=id[(x+2*N)*L+y+2*N];if(w<0)continue;ea[ne]=v;eb[ne]=w;ed[ne]=d;ne++;}
    /* modes */
    int nm=0,cap=4*(2*N+1)*(2*N+1);cd **U=malloc(cap*sizeof(cd*));double*finf=malloc(cap*8),*un=malloc(cap*8);
    cd*Q=calloc(ne,sizeof(cd));double lam=0;double pinmax=0;
    for(int m=0;m<2;m++)for(int s=1;s>=-1;s-=2)for(int p1=-N;p1<=N;p1++)for(int p2=-N;p2<=N;p2++){int pm=m==0?p1:p2;if(s*pm<=0)continue;int r=abs(p1)>abs(p2)?abs(p1):abs(p2);
      if(m==0&&s==1)lam+=N*pow(r,-3)*sin(2*M_PI*p1/(16.0*N));
      cd*f=malloc(nv*sizeof(cd));double mx=0;for(int v=0;v<nv;v++){f[v]=pow(r,-1.5)*phi(m,s,px[v],py[v])*cexp(I*2*M_PI*(p1*vx[v]+p2*vy[v])/(16.0*N));if(cabs(f[v])>mx)mx=cabs(f[v]);
        int R=abs(vx[v])>abs(vy[v])?abs(vx[v]):abs(vy[v]);if((R==N||R==2*N)&&cabs(f[v])>pinmax)pinmax=cabs(f[v]);}
      cd*u=malloc(ne*sizeof(cd));double n2=0;for(int e=0;e<ne;e++){u[e]=f[eb[e]]-f[ea[e]];n2+=creal(u[e]*conj(u[e]));Q[e]+=0.5*(f[ea[e]]*conj(f[eb[e]])-conj(f[ea[e]])*f[eb[e]]);}
      U[nm]=u;finf[nm]=mx;un[nm]=n2;nm++;free(f);}
    double errQ=0,sumhh=0,supp=0,nh=0;
    for(int e=0;e<ne;e++){int a=ea[e],b=eb[e],m=ed[e];double hh=(phi(m,1,px[a],py[a])*phi(m,1,px[b],py[b])-phi(m,-1,px[a],py[a])*phi(m,-1,px[b],py[b]))/N;double h=Theta(px[b],py[b])-Theta(px[a],py[a]);
      double d=cabs(Q[e]+I*lam*hh);if(d>errQ)errQ=d;sumhh+=fabs(h-hh);if(fabs(h+hh)>supp)supp=fabs(h+hh);nh+=h*h;}
    double T2=0,mn=0;for(int i=0;i<nm;i++)for(int j=0;j<=i;j++){cd t=0;cd*a=U[i],*b=U[j];for(int e=0;e<ne;e++)t+=a[e]*conj(b[e]);double w=i==j?1:2;T2+=w*creal(t*conj(t));mn+=w*fmin(finf[i]*finf[i]*un[j],finf[j]*finf[j]*un[i]);}
    double L1=1+log(N);
    printf("N=%2d edges=%5d modes=%5d pins max|f|=%.1e  Q=-i lam hh err %.1e  lam=%.4f >= .5 logN=%.4f  ||h||^2=%.3f N*sum|h-hh|=%.3f N*sup|h+hh|=%.3f  ||T||^2/(1+logN)=%.3f  sum min/(1+logN)=%.3f  ratio (||T||^2)/lam^2*logN=%.2f\n",N,ne,nm,pinmax,errQ,lam,0.5*log(N),nh,N*sumhh,N*supp,T2/L1,mn/L1,T2/lam/lam*log(N));fflush(stdout);
    for(int i=0;i<nm;i++)free(U[i]);free(U);free(finf);free(un);free(Q);free(id);free(px);free(py);free(vx);free(vy);free(ea);free(eb);free(ed);}
  return 0;}
