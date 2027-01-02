/* independent check (referee W): FF(t) by a brute-force sum over all four momenta */
#include <stdio.h>
#include <math.h>
#include <complex.h>
int main(void){
  const double PI=acos(-1.0);
  int ss[2]={8,16};
  for(int is=0;is<2;is++){
    int s=ss[is], n=2*s, L3=24*s, N4=(is==0?16*s:10*s), T[3]={1,2,4};
    double sh[3][2]={{0,.5},{.5,0},{.5,.5}}, FF[3]={0,0,0};
    static const int pl[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    for(int a=0;a<3;a++){
      double re[3][6][6]={{{0}}};
      for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<L3;k++)for(int l=0;l<N4;l++){
        double q[4]={PI/s*(i+sh[a][0]),PI/s*(j+sh[a][1]),2*PI*k/L3,2*PI*l/N4};
        double complex D[4]; double lap=0;
        for(int m=0;m<4;m++){D[m]=cexp(I*q[m])-1; lap+=creal(D[m]*conj(D[m]));}
        /* curl d: (dA)_{mu nu} = D_mu A_nu - D_nu A_mu ; (d d*)_{P,R} */
        for(int P=0;P<6;P++)for(int R=0;R<6;R++){
          int m=pl[P][0],u=pl[P][1],r=pl[R][0],t=pl[R][1]; double complex g=0;
          if(u==t) g+=D[m]*conj(D[r]);
          if(u==r) g-=D[m]*conj(D[t]);
          if(m==t) g-=D[u]*conj(D[r]);
          if(m==r) g+=D[u]*conj(D[t]);
          if(g==0) continue;
          g/=lap;
          for(int x=0;x<3;x++) re[x][P][R]+=creal(g*cexp(-I*q[2]*(double)(T[x]*s)));
        }
      }
      double v=(double)n*n*L3*N4;
      for(int x=0;x<3;x++)for(int P=0;P<6;P++)for(int R=0;R<6;R++){double f=re[x][P][R]/v; FF[x]+=2*f*f;}
    }
    for(int x=0;x<3;x++) printf("s=%d T=%d  FF s^8 T e^{pi T} = %.4f\n",s,T[x],FF[x]*pow(s,8)*T[x]*exp(PI*T[x]));
    fflush(stdout);
  }
  return 0;
}
