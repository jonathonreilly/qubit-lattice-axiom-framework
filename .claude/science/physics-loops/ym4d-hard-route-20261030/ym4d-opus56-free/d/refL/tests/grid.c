// sums over shifted grids: sum_k log(lap+rho) - v I, uniformly in th ; also twisted log det L0 - 3 v I and h sums
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(){ double I=1.99970764; 
 // more precise I
 {double sum=0;int N=4000000;double lo=-45,hi=14;for(int i=0;i<N;i++){double u=lo+(hi-lo)*(i+0.5)/N;double aa=exp(u);double z=2*aa,b;if(z<40){double t=1,ss=1;for(int k=1;k<300;k++){t*=z*z/4/(k*(double)k);ss+=t;if(t<1e-18*ss)break;}b=ss*exp(-z);}else{double r=1/(8*z);b=(1+r*(1+r*(4.5+r*(37.5+r*(459.375+r*7441.875)))))/sqrt(2*M_PI*z);}sum+=(exp(-aa)-b*b*b*b);}I=sum*(hi-lo)/N;}
 printf("I=%.10f\n",I);
 int S[]={4,8,16,32,64};
 for(int q=0;q<5;q++){int s=S[q];double v=pow(s,4);double rho=pow(s,-20);
  double mn=1e9,mxx=-1e9;
  for(int tr=0;tr<(s<=16?60:s<=32?12:3);tr++){double th[4];for(int m=0;m<4;m++){double r=rand()/(RAND_MAX+1.0);th[m]=tr==0?0:tr==1?1e-6:tr==2?M_PI:2*M_PI*r;}
   double*e[4];for(int m=0;m<4;m++){e[m]=malloc(sizeof(double)*s);for(int k=0;k<s;k++)e[m][k]=4*pow(sin((2*M_PI*k+th[m])/(2*s)),2);}
   long double t=0;for(int a=0;a<s;a++)for(int b=0;b<s;b++)for(int c=0;c<s;c++){double f=e[0][a]+e[1][b]+e[2][c];for(int d=0;d<s;d++)t+=log(f+e[3][d]+rho);}
   double r=t-v*I;if(r<mn)mn=r;if(r>mxx)mxx=r;if(tr<3)printf("  s=%d th-type %d: %.6f\n",s,tr,r);}
  printf("s=%d  min %.4f max %.4f   (log(1/rho)=%.2f)\n",s,mn,mxx,20*log(s));}
}
