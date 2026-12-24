// Referee T. Remark "a growing base": sum over the twisted grids of log lap(k) on the box (2s,2s,ks,ks) minus 3 v I  = O(log s + k^2) ?
// difference = - int da/a  v [ prod_mu theta_mu(a) - prod_mu p_a(0) ],  theta_mu(a)=(1/l)sum_k exp(-4 a sin^2(k/2)).
#include <stdio.h>
#include <math.h>
static const double PI=3.14159265358979323846;
static double th(int l,double shift,double a){double x=0;for(int i=0;i<l;i++){double k=2*PI*(i+shift)/l;double s=sin(k/2);x+=exp(-4*a*s*s);}return x/l;}
int main(){int S[]={4,8,16,32};int K[]={2,4,8,16,32};double al[3][2]={{0,.5},{.5,0},{.5,.5}};
 for(int is=0;is<4;is++)for(int ik=0;ik<5;ik++){int s=S[is],k=K[ik];double v=4.0*k*k*pow(s,4);double tot=0;double lo=log(1e-3),hi=log(60.0*s*s);int n=600;double h=(hi-lo)/n;
  for(int c=0;c<3;c++)for(int i=0;i<=n;i++){double a=exp(lo+i*h);double p0=th(4096,0,a);double t1=th(2*s,al[c][0],a),t2=th(2*s,al[c][1],a),t3=th(k*s,0,a);
    double d=t1*t2*t3*t3-p0*p0*p0*p0;double w=(i==0||i==n)?0.5:1;tot-=w*h*v*d;}
  printf("s=%2d k=%2d  log det L_0 - 3 v I = %12.5f   /k^2 = %9.5f\n",s,k,tot,tot/k/k);}
}
