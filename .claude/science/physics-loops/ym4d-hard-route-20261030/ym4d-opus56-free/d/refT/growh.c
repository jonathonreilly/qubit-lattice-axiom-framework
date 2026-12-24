// Referee T. "sum_k h(k) = v h_0 + O(k^2 s^{-1} log s)" (Remark on a growing base) for a W with a term of order |q|.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static const double PI=3.14159265358979323846;
static int P[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static double A[6][6],vv[6];static double w=1.7,gam=0.3,alp=0.2;
static double rnd(){return 2.0*rand()/RAND_MAX-1;}
static double h(double*q){cd e[4],D[4];double lap=0;for(int d=0;d<4;d++){e[d]=cexp(I*q[d]);D[d]=e[d]-1;lap+=creal(D[d]*conj(D[d]));}
  if(lap<1e-20)return 3*log(w);
  cd d[6][4];memset(d,0,sizeof d);for(int p=0;p<6;p++){int m=P[p][0],n=P[p][1];d[p][n]+=D[m];d[p][m]-=D[n];}
  cd W[6][6];double s1=sin(q[0])+0.5*sin(q[2])-0.7*sin(q[3]);
  for(int p=0;p<6;p++)for(int r=0;r<6;r++)W[p][r]=(p==r?w+alp*lap:0)+I*gam*s1*A[p][r]+0.2*lap*vv[p]*vv[r];
  cd dW[6][4],Q[4][4];for(int p=0;p<6;p++)for(int m=0;m<4;m++){cd x=0;for(int r=0;r<6;r++)x+=W[p][r]*d[r][m];dW[p][m]=x;}
  for(int m=0;m<4;m++)for(int n=0;n<4;n++){cd x=D[m]*conj(D[n]);for(int p=0;p<6;p++)x+=conj(d[p][m])*dW[p][n];Q[m][n]=x/lap;}
  double ld=0;for(int c=0;c<4;c++){double pv=creal(Q[c][c]);ld+=log(pv);for(int i=c+1;i<4;i++){cd f=Q[i][c]/pv;for(int j=c;j<4;j++)Q[i][j]-=f*Q[c][j];}}
  return ld;}
static double sum(int n1,int n2,int n3,int n4,double a1,double a2,double a3,double a4){double S=0;
  for(int i=0;i<n1;i++)for(int j=0;j<n2;j++)for(int k=0;k<n3;k++){double T=0;for(int l=0;l<n4;l++){double q[4]={2*PI*(i+a1)/n1,2*PI*(j+a2)/n2,2*PI*(k+a3)/n3,2*PI*(l+a4)/n4};T+=h(q);}S+=T;}return S;}
int main(){srand(12345);for(int i=0;i<6;i++){vv[i]=rnd();for(int j=0;j<i;j++){A[i][j]=rnd();A[j][i]=-A[i][j];}}
  int M=72;double h0=sum(M,M,M,M,.5,.5,.5,.5)/pow(M,4);double h0b=sum(48,48,48,48,.5,.5,.5,.5)/pow(48,4);printf("h_0=%.10f (48: %.10f)\n",h0,h0b);fflush(stdout);
  double al[3][2]={{0,.5},{.5,0},{.5,.5}};int S[]={2,2,2,2,4,4,4,4,8,8,8},K[]={2,4,8,16,2,4,8,16,2,4,8};
  for(int t=0;t<11;t++){int s=S[t],k=K[t];double v=4.0*k*k*pow(s,4);double x=0;for(int c=0;c<3;c++)x+=sum(2*s,2*s,k*s,k*s,al[c][0],al[c][1],0,0);
    printf("s=%d k=%2d: sum h - 3 v h_0 = %10.6f   times s/k^2 = %9.6f\n",s,k,x-3*v*h0,(x-3*v*h0)*s/k/k);fflush(stdout);}
}
