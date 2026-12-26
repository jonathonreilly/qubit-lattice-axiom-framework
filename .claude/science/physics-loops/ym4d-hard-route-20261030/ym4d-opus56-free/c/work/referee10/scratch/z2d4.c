// Z_2 gauge theory in d=4, isotropic: eps(1,1,1,1)=2 log Z(1,2,2,2)-log Z(2,2,2,2), exact by Walsh transforms on the slice (2,2,2) (24 links)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define L 24
#define N (1<<L)
static void wht(double*a){for(int h=1;h<N;h<<=1)for(int i=0;i<N;i+=2*h)for(int j=i;j<i+h;j++){double x=a[j],y=a[j+h];a[j]=x+y;a[j+h]=x-y;}}
int main(void){ double*D=malloc(8L*N),*k=malloc(8L*N); int st[8]; // star masks for gauge transformations
 int pm[64],np=0; for(int s=0;s<8;s++)for(int m=0;m<3;m++)for(int q=m+1;q<3;q++){int y=s^(1<<m),z=s^(1<<q);pm[np++]=(1<<(3*s+m))^(1<<(3*y+q))^(1<<(3*z+m))^(1<<(3*s+q));}
 for(int s=0;s<8;s++){st[s]=0;for(int m=0;m<3;m++)st[s]^=(1<<(3*s+m))^(1<<(3*(s^(1<<m))+m));}
 double be[]={.02,.04,.05,.0555,.06,.1,.2,.3,.4,.4407,.5,.6,.8,1.2,2,3};
 for(int ib=0;ib<16;ib++){double b=be[ib],t=tanh(b),c=exp(-b)*cosh(b);
  double wt[25];for(int i=0;i<=24;i++)wt[i]=exp(-2*b*i);double tp[25];tp[0]=1;for(int i=1;i<=24;i++)tp[i]=tp[i-1]*t;
  double sD=0;for(int u=0;u<N;u++){int n=0;for(int p=0;p<np;p++)n+=__builtin_parity(u&pm[p]);D[u]=wt[n];sD+=D[u];}
  for(int S=0;S<N;S++){int ok=1;for(int s=0;s<8;s++)if(__builtin_parity(S&st[s])){ok=0;break;}k[S]=ok?tp[__builtin_popcount(S)]:0;}
  wht(k); double c24=pow(c,24); // kernel of P K: c^24 * k(V)
  double z1=c24*k[0]*sD/N;
  wht(D);for(int u=0;u<N;u++)D[u]*=D[u];wht(D); // D = N*(D*D)
  double s=0;for(int u=0;u<N;u++)s+=k[u]*k[u]*D[u]; double z2=c24*c24*s/N/N/N;
  printf("beta=%.4f  eps(1,1,1,1)=%.6f\n",b,2*log(z1)-log(z2));fflush(stdout);}
 printf("log 8=%.4f, self-dual point .4407\n",log(8));return 0;}
