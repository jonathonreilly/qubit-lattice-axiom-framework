// refD: exact doubling defect of one XY sheet, Delta(n1,n2) = 4 log z(n1,n2) - log z(2n1,2n2), by the charge-basis transfer matrix; full traces.
// T = K^{1/2} m^2 K^{1/2} on charges k in Z^{n1}, |k|<=Kc. z(n1,n2) = Tr T^{n2} (sum over all charge sectors).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double Ib[400];
static void bessel(double y,int nmax,double*out){int M=nmax+60+(int)(3*sqrt(40*y+1));double*f=calloc(M+2,sizeof(double));f[M]=1e-300;for(int n=M;n>0;n--){f[n-1]=f[n+1]+2.0*n/y*f[n];if(f[n-1]>1e250)for(int j=n-1;j<M+2;j++)f[j]*=1e-250;}double s=f[0];for(int j=1;j<=M;j++)s+=2*f[j];for(int j=0;j<=nmax;j++)out[j]=f[j]/s;free(f);}
static int n1,Kc;static long dim;static double*Kh;
static void apply(double*x,double*tmp){int B=2*Kc+1;for(long i=0;i<dim;i++)x[i]*=Kh[i]; // m^2 = prod_u sum_s I_s e^{is(q_u-q_{u+1})}
  for(int u=0;u<n1;u++){int u2=(u+1)%n1;if(u2==u)continue;long s1=1,s2=1;for(int j=0;j<u;j++)s1*=B;for(int j=0;j<u2;j++)s2*=B;memset(tmp,0,dim*sizeof(double));
    for(long i=0;i<dim;i++){double v=x[i];if(v==0)continue;int a=(i/s1)%B,b=(i/s2)%B;for(int s=-2*Kc;s<=2*Kc;s++){int a2=a+s,b2=b-s;if(a2<0||a2>=B||b2<0||b2>=B)continue;tmp[i+(a2-a)*s1+(b2-b)*s2]+=Ib[abs(s)]*v;}}memcpy(x,tmp,dim*sizeof(double));}
  for(long i=0;i<dim;i++)x[i]*=Kh[i];}
static double logz(int a,int b,double beta,int K){n1=a;Kc=K;bessel(beta,300,Ib);int B=2*K+1;dim=1;for(int u=0;u<a;u++)dim*=B;Kh=malloc(dim*8);for(long i=0;i<dim;i++){long r=i;double p=1;for(int u=0;u<a;u++){p*=Ib[abs((int)(r%B)-K)];r/=B;}Kh[i]=sqrt(p);}
  double*x=malloc(dim*8),*t=malloc(dim*8),tr=0;int h=b/2;for(long e=0;e<dim;e++){memset(x,0,dim*8);x[e]=1;for(int j=0;j<h;j++)apply(x,t);if(b%2==0){double s=0;for(long i=0;i<dim;i++)s+=x[i]*x[i];tr+=s;}else{double*y=malloc(dim*8);memcpy(y,x,dim*8);apply(x,t);double s=0;for(long i=0;i<dim;i++)s+=x[i]*y[i];tr+=s;free(y);}}
  double extra=(a==1)?beta*b:0; free(x);free(t);free(Kh);return log(tr)+2.0*a*b*beta-((a==1)?beta*b:0)+extra*0;}
int main(){double bs[]={0.2,0.5,0.8,1.2,2.0,4.0,8.0};for(int i=0;i<7;i++){double b=bs[i];int K=b<1?4:(b<3?6:8);double z22=logz(2,2,b,K),z44=logz(4,4,b,b<1?3:(b<3?4:5));printf("beta=%.1f  one XY sheet: Delta(2,2)=4 log z(2,2)-log z(4,4)=%.6f",b,4*z22-z44);double z23=logz(2,3,b,K),z46=logz(4,6,b,b<1?3:(b<3?4:5));printf("   Delta(2,3)=%.6f   (1.5 log beta = %.3f)\n",4*z23-z46,1.5*log(b));fflush(stdout);}return 0;}
