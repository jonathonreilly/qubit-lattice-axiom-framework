/* Explicit law on the twisted box (2s,2s,l3,l4), W=1: covariance of x_p, x_p' (planes (1,2), distance R in direction 3)
   for the three colours, compared with G(R) on the infinite lattice. Then Cov(min(1,|x|^2),min(1,|x'|^2)) by Monte Carlo. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double cov(int n,int l3,int l4,int e1,int e2,int R){
  double s=0; for(int a=0;a<n;a++){double k1=M_PI/n*(2*a+e1),A=4*pow(sin(k1/2),2);
   for(int b=0;b<n;b++){double k2=M_PI/n*(2*b+e2),B=4*pow(sin(k2/2),2);
    for(int c=0;c<l3;c++){double k3=2*M_PI*c/l3,C=4*pow(sin(k3/2),2);
     for(int d=0;d<l4;d++){double k4=2*M_PI*d/l4,D=4*pow(sin(k4/2),2); double q=A+B+C+D; if(q>1e-14) s+=(A+B)/q*cos(k3*R);}}}}
  return s/((double)n*n*l3*l4);
}
static unsigned long long st=1234567891234567ULL;
static double rnd(void){ st^=st<<13; st^=st>>7; st^=st<<17; return ((double)(st>>11)+0.5)/9007199254740992.0; }
static double gau(void){ return sqrt(-2*log(rnd()))*cos(2*M_PI*rnd()); }
int main(void){
  int e[3][2]={{0,1},{1,0},{1,1}};
  int sz[3][2]={{8,16},{16,32},{32,64}};
  double Ginf[7]={0.5,6.887472e-02,1.115272e-02,2.262238e-03,6.053963e-04,2.131313e-04,9.334333e-05};
  for(int i=0;i<3;i++) for(int R=0;R<=6;R+=2){ printf("n=2s=%d base %d R=%d :",sz[i][0],sz[i][1],R);
     for(int c=0;c<3;c++) printf(" %.4e",cov(sz[i][0],sz[i][1],sz[i][1],e[c][0],e[c][1],R)); printf("   G_inf=%.4e\n",Ginf[R]); }
  /* Monte Carlo + Mehler for R=2 : rho = G(2)/G(0) */
  double sg=0.5; for(int R=1;R<=2;R++){ double rho=Ginf[R]/Ginf[0]; long N=40000000; double m=0,m1=0,m2=0,v=0,f2=0,ff=0;
   for(long t=0;t<N;t++){ double a=0,b=0; for(int c=0;c<3;c++){ double x=gau(), y=rho*x+sqrt(1-rho*rho)*gau(); a+=x*x; b+=y*y; }
     double f=fmin(1,sg*a), g=fmin(1,sg*b); m+=f*g; m1+=f; m2+=g; v+=f*g*f*g; f2+=f*(a-3)/sqrt(6.0); ff+=f; }
   m/=N;m1/=N;m2/=N;f2/=N; printf("R=%d rho=%.4f Cov=%.4e +- %.1e , second chaos term rho^2|f_2|^2=%.4e\n",R,rho,m-m1*m2,sqrt(v/N/N),rho*rho*f2*f2); }
  return 0; }
