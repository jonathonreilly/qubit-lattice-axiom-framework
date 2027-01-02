// 2D Ising analogue of the neutral doubling step (attack.md section 2), exact torus partition functions.
// Z^{(e1,e2)}: antiperiodic seam in direction i if e_i=1. Kaufman's four products Q_{s1 s2}.
// N_1 = (Z00 + Z10)/2  (even states, direction 1 = time),  N_2 = (Z00 + Z01)/2,  M = max(log N_1, log N_2).
// 2D version of the constants: crossing N_j = (1/2) * sum over 4 sectors, so the cap is 2 instead of 4:
//   a_i(x) <= 1/36  =>  a_i(D_i x) <= 1.05 a_i(x)^2 ;  A = 4M(x)-M(2x) <= 1/75 => A(2x) <= 6.6 A(x)^2.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double Kc;
static double logQ(int M,int N,double K,int s1,int s2){ // s=1: half-integer momenta
  double c=cosh(2*K)*cosh(2*K), s=sinh(2*K), tot=0, comp=0;
  for(int p=0;p<M;p++){ double cp=cos(2*M_PI*(p+0.5*s1)/M);
    for(int q=0;q<N;q++){ double v=c-s*(cp+cos(2*M_PI*(q+0.5*s2)/N));
      if(!s1&&!s2&&p==0&&q==0){ // (1-sinh2K)^2 written exactly
        double u=1-s; v=u*u; if(v<1e-300) return -INFINITY; }
      double y=0.5*log(v)-comp,t=tot+y; comp=(t-tot)-y; tot=t; } }
  return tot+M*N*log(2.0); }
typedef struct{double l00,l10,l01,l11;}Zs;
static Zs part(int M,int N,double K){
  double q00=logQ(M,N,K,0,0),q01=logQ(M,N,K,0,1),q10=logQ(M,N,K,1,0),q11=logQ(M,N,K,1,1);
  double m=fmax(fmax(q01,q10),fmax(q11,q00)); double sg=(K<Kc)?-1:1;
  double a=sg*exp(q00-m),b=exp(q01-m),c=exp(q10-m),d=exp(q11-m); Zs z;
  z.l00=m+log(0.5*( a+b+c+d));      // periodic, periodic
  z.l10=m+log(0.5*(-a+b-c+d));      // seam in direction 1  (sign pattern checked by enumeration below)
  z.l01=m+log(0.5*(-a-b+c+d));
  z.l11=m+log(0.5*(-a+b+c-d));
  return z; }
static double lse(double x,double y){double m=fmax(x,y);return m+log(exp(x-m)+exp(y-m));}
static double enumer(int M,int N,double K,int e1,int e2){ int n=M*N; double s=0; 
  for(long c=0;c<(1L<<n);c++){ int e=0; for(int i=0;i<M;i++)for(int j=0;j<N;j++){
      int a=1-2*((c>>(i*N+j))&1),r=1-2*((c>>(((i+1)%M)*N+j))&1),u=1-2*((c>>(i*N+(j+1)%N))&1);
      if(e1&&i==M-1)r=-r; if(e2&&j==N-1)u=-u; e+=a*(r+u);} s+=exp(K*e);} return log(s);}
static double Mx(int a,int b,double K,double*n1,double*n2){Zs z=part(a,b,K);
  double x=lse(z.l00,z.l10)-log(2.0),y=lse(z.l00,z.l01)-log(2.0); if(n1){*n1=x;*n2=y;} return fmax(x,y);}
int main(int argc,char**argv){ double cut=argc>1?atof(argv[1]):1e-7; Kc=0.5*log(1+sqrt(2.0)); double w=0;
  double T[]={0.2,0.43,0.47,0.7}; int sz[][2]={{3,3},{3,4},{4,3},{4,4},{3,5}};
  for(int t=0;t<4;t++)for(int k=0;k<5;k++){int a=sz[k][0],b=sz[k][1];Zs z=part(a,b,T[t]);
    w=fmax(w,fabs(z.l00-enumer(a,b,T[t],0,0)));w=fmax(w,fabs(z.l10-enumer(a,b,T[t],1,0)));
    w=fmax(w,fabs(z.l01-enumer(a,b,T[t],0,1)));w=fmax(w,fabs(z.l11-enumer(a,b,T[t],1,1)));}
  printf("max |log Z formula - enumeration| = %.2e\n",w);
  double r1=0,r2=0,amin=1; long c1=0,c2=0; double wo[5]={0},wa[6]={0};
  double fullA=0;
  for(int ik=0;ik<120;ik++){ double K=0.02+ik*0.0125; if(fabs(K-Kc)<1e-6)continue;
    for(int a=3;a<=14;a++)for(int b=3;b<=14;b++){
      double m=Mx(a,b,K,0,0);
      for(int i=0;i<2;i++){ int a2=i?a:2*a,b2=i?2*b:b,a4=i?a:4*a,b4=i?4*b:b;
        double m2=Mx(a2,b2,K,0,0),z=2*m-m2; amin=fmin(amin,z);
        if(z<=1.0/36&&z>cut){double z2=2*m2-Mx(a4,b4,K,0,0); c1++; if(z2/(z*z)>r1){r1=z2/(z*z);wa[0]=K;wa[1]=a;wa[2]=b;wa[3]=i+1;wa[4]=z;wa[5]=z2;} } }
      double m2=Mx(2*a,2*b,K,0,0),A=4*m-m2;
      if(A<=1.0/75&&A>10*cut){double A2=4*m2-Mx(4*a,4*b,K,0,0); c2++; if(A2/(A*A)>r2){r2=A2/(A*A);wo[0]=K;wo[1]=a;wo[2]=b;wo[3]=A;wo[4]=A2;}
        if(K>Kc){Zs f=part(a,b,K),g=part(2*a,2*b,K); fullA=fmax(fullA,4*f.l00-g.l00);} }
    }}
  printf("min over all boxes of a_i(x) = %.3e (theorem: >= 0)\n",amin);
  printf("one axis:  cases %ld, max a_i(D_i x)/a_i(x)^2 = %.4f (bound 1.05) at K=%.4f x=(%g,%g) axis %g a=%.3e a'=%.3e\n",c1,r1,wa[0],wa[1],wa[2],wa[3],wa[4],wa[5]);
  printf("full step: cases %ld, max A(2x)/A(x)^2 = %.4f (bound 6.6) at K=%.4f x=(%g,%g) A=%.3e A2=%.3e\n",c2,r2,wo[0],wo[1],wo[2],wo[3],wo[4]);
  printf("ordered phase: largest full defect 4logZ(x)-logZ(2x) among boxes whose neutral defect is <=1/75: %.4f (3 log 2 = %.4f)\n",fullA,3*log(2.0));
  return 0;}
