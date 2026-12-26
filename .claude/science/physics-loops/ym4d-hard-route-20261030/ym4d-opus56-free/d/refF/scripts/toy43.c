// Random finite test of the chain of Lemma 4.3 with explicit constants:
//  X = H^{1/2} S H^{1/2}/mubar  <=>  eigenvalues x_i <= max(1-nu_i, 1-delta/2)
//  nu = (1-eta-(8/delta) D2max) a0 + D2min/2 - D4max/(8 eta) - (4/delta) M1^2
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define M 14
#define Q 5
#define N (M*Q)
static double rnd(){return rand()/(RAND_MAX+1.0);}
static void jac(int n,double*a,double*v){for(int i=0;i<n;i++)for(int j=0;j<n;j++)v[i*n+j]=(i==j);
 for(int s=0;s<60;s++){double off=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)off+=a[i*n+j]*a[i*n+j];if(off<1e-22)break;
  for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){double apq=a[p*n+q];if(fabs(apq)<1e-300)continue;double th=(a[q*n+q]-a[p*n+p])/(2*apq);double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1));double c=1/sqrt(t*t+1),z=t*c;
   for(int k=0;k<n;k++){double x=a[k*n+p],y=a[k*n+q];a[k*n+p]=c*x-z*y;a[k*n+q]=z*x+c*y;}
   for(int k=0;k<n;k++){double x=a[p*n+k],y=a[q*n+k];a[p*n+k]=c*x-z*y;a[q*n+k]=z*x+c*y;}
   for(int k=0;k<n;k++){double x=v[k*n+p],y=v[k*n+q];v[k*n+p]=c*x-z*y;v[k*n+q]=z*x+c*y;}}}}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?1:x>y?-1:0;}
int main(){ srand(7); double worst=1e9,worstrel=1e9; int used=0,bind=0;
 for(int tr=0;tr<400;tr++){ double t=0.02+0.4*rnd()*rnd(); // heat time
  double c[M][M],hs[M][M],a0[M]; for(int i=0;i<M;i++)for(int j=0;j<M;j++){c[i][j]=hs[i][j]=0;for(int k=0;k<M;k++){double e=exp(-t*(2-2*cos(2*M_PI*k/M))*M*M/39.5);double co=cos(2*M_PI*k*(i-j)/M)/M;c[i][j]+=e*co;hs[i][j]+=sqrt(e)*co;}}
  for(int k=0;k<M;k++)a0[k]=1-exp(-t*(2-2*cos(2*M_PI*k/M))*M*M/39.5);
  // matter: S_U = B + g*cos,sin perturbations, made positive
  double A0[Q][Q],A1[Q][Q],A2[Q][Q]; for(int i=0;i<Q;i++)for(int j=0;j<=i;j++){A0[i][j]=A0[j][i]=(i==j?0:0.05*(rnd()-.5));A1[i][j]=A1[j][i]=rnd()-.5;A2[i][j]=A2[j][i]=rnd()-.5;}
  for(int i=0;i<Q;i++)A0[i][i]=(i==0?1.0:0.6*rnd()); double g=0.5*rnd();
  static double S[M][Q][Q]; double Om[M][Q],mu1[M],r2=0,mub=0; int bad=0;
  for(int m=0;m<M;m++){double a[Q*Q],v[Q*Q],F[Q][Q];double ph=2*M_PI*m/M; for(int i=0;i<Q;i++)for(int j=0;j<Q;j++)F[i][j]=A0[i][j]+g*(cos(ph)*A1[i][j]+sin(ph)*A2[i][j]);
   for(int i=0;i<Q;i++)for(int j=0;j<Q;j++){double s=0;for(int k=0;k<Q;k++)s+=F[i][k]*F[j][k];S[m][i][j]=s;a[i*Q+j]=s;}
   jac(Q,a,v); int b=0;for(int i=1;i<Q;i++)if(a[i*Q+i]>a[b*Q+b])b=i; double m2=0;for(int i=0;i<Q;i++)if(i!=b&&a[i*Q+i]>m2)m2=a[i*Q+i]; mu1[m]=a[b*Q+b]; if(m2/mu1[m]>r2)r2=m2/mu1[m]; if(mu1[m]>mub)mub=mu1[m];
   for(int i=0;i<Q;i++)Om[m][i]=v[i*Q+b]; if(m){double o=0;for(int i=0;i<Q;i++)o+=Om[m][i]*Om[m-1][i];if(o<0)for(int i=0;i<Q;i++)Om[m][i]*=-1;}}
  double de=1-r2; if(de<0.05)continue; {double o=0;for(int i=0;i<Q;i++)o+=Om[0][i]*Om[M-1][i];if(o<0)bad=1;} if(bad)continue;
  double D2mx=0,D2mn=9,D4=0,M1=0; for(int m=0;m<M;m++){double s2=0,s4=0,h[Q]={0};for(int n=0;n<M;n++){double o=0;for(int i=0;i<Q;i++){o+=Om[m][i]*Om[n][i];h[i]+=c[m][n]*Om[n][i];}double d2=2-2*o;s2+=c[m][n]*d2;s4+=c[m][n]*d2*d2;}
   double x=0;for(int i=0;i<Q;i++)x+=(h[i]-Om[m][i])*(h[i]-Om[m][i]); x=sqrt(x); if(s2>D2mx)D2mx=s2;if(s2<D2mn)D2mn=s2;if(s4>D4)D4=s4;if(x>M1)M1=x;}
  static double X[N*N],V[N*N],T1[N][N]; memset(T1,0,sizeof T1);
  for(int m=0;m<M;m++)for(int n=0;n<M;n++)for(int i=0;i<Q;i++)for(int j=0;j<Q;j++){double s=0;for(int k=0;k<M;k++)s+=hs[m][k]*S[k][i][j]*hs[k][n];T1[m*Q+i][n*Q+j]=s/mub;}
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)X[i*N+j]=T1[i][j]; jac(N,X,V); double x[N];for(int i=0;i<N;i++)x[i]=X[i*N+i];qsort(x,N,sizeof(double),cmp);
  double best=1e9; int nb=0; for(double eta=0.05;eta<0.96;eta+=0.05){ double k=1-eta-8/de*D2mx; if(k<=0)continue; double nu[M];for(int i=0;i<M;i++)nu[i]=-(k*a0[i]+D2mn/2-D4/(8*eta)-4/de*M1*M1); qsort(nu,M,sizeof(double),cmp);
   for(int i=0;i<N;i++){double b=1-de/2; if(i<M&&1+nu[i]>b)b=1+nu[i]; else b=b; double gap=b-x[i]; if(gap<best)best=gap; if(i<M&&1+nu[i]>1-de/2)nb++;}}
  if(best<1e8){used++; if(nb>0)bind++; if(best<worst)worst=best;} }
 printf("instances used %d, with binding nu_i %d, min over all of [max(1-nu_i,1-delta/2)-x_i] = %.3e (must be >= 0)\n",used,bind,worst); }
