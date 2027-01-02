// sum_k h(k) over shifted grids for W(q)=B(q)^*B(q)+c, B(q)=1+sum_mu M_mu (e^{iq_mu}-1) : is it v h_0 + o(1) uniformly in th ?
// also variant with W(0) NOT scalar, to see that the hypothesis is needed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd; static double M[5][6][6];
static double ldet4(cd A[4][4]){double L=0;for(int j=0;j<4;j++){double d=creal(A[j][j]);for(int k=0;k<j;k++)d-=creal(A[j][k]*conj(A[j][k]));L+=log(d);double r=sqrt(d);A[j][j]=r;for(int i=j+1;i<4;i++){cd t=A[i][j];for(int k=0;k<j;k++)t-=A[i][k]*conj(A[j][k]);A[i][j]=t/r;}}return L;}
static double hh(double*k,double w){cd D[4];double lap=0;for(int m=0;m<4;m++){D[m]=cexp(I*k[m])-1;lap+=creal(D[m]*conj(D[m]));} if(lap<1e-20)return 3*log(w);
    cd d[6][4];memset(d,0,sizeof d);int q=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++,q++){d[q][n]+=D[m];d[q][m]-=D[n];}
    cd Bq[6][6];for(int i=0;i<6;i++)for(int j=0;j<6;j++){Bq[i][j]=M[4][i][j];for(int m=0;m<4;m++)Bq[i][j]+=M[m][i][j]*D[m];}
    cd Bd[6][4];for(int i=0;i<6;i++)for(int j=0;j<4;j++){Bd[i][j]=0;for(int l=0;l<6;l++)Bd[i][j]+=Bq[i][l]*d[l][j];}
    cd A[4][4];for(int i=0;i<4;i++)for(int j=0;j<4;j++){A[i][j]=D[i]*conj(D[j]);for(int l=0;l<6;l++)A[i][j]+=conj(Bd[l][i])*Bd[l][j]+0.3*conj(d[l][i])*d[l][j];A[i][j]/=lap;}
    return ldet4(A);}
int main(int c,char**a){int nons=atoi(a[1]);srand(11);for(int m=0;m<5;m++)for(int i=0;i<6;i++)for(int j=0;j<6;j++)M[m][i][j]=m==4?(i==j?(nons?1+0.5*(i==0)-0.4*(i==5):1.0):0.0):0.15*(2*(rand()/(RAND_MAX+1.0))-1);
 double ths[5][4]={{0,0,0,0},{1e-3,0,0,0},{M_PI,0,0,0},{M_PI,M_PI,0,0},{1.1,2.3,-0.7,0.4}};
 for(int s=4;s<=24;s=s<8?8:s+8){double r[5];for(int t=0;t<5;t++){double S=0;for(int x=0;x<s;x++)for(int y=0;y<s;y++)for(int z=0;z<s;z++)for(int u=0;u<s;u++){double k[4]={(2*M_PI*x+ths[t][0])/s,(2*M_PI*y+ths[t][1])/s,(2*M_PI*z+ths[t][2])/s,(2*M_PI*u+ths[t][3])/s};S+=hh(k,1.3);}r[t]=S;}
  printf("s=%2d : sum h(th)-sum h(pi,pi,0,0) = th=0: %.5f  th~0: %.5f  (pi,0,0,0): %.5f  generic: %.5f\n",s,r[0]-r[3],r[1]-r[3],r[2]-r[3],r[4]-r[3]);}
}
