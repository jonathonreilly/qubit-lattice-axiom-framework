/* energy of the function f_j of Lemma 3.4, Step 1; also the vanishing and range claims */
#include <stdio.h>
#include <math.h>
static double Theta(double x,double y,double xm,double xp){return (atan((xp-x)/y)-atan((xm-x)/y))/M_PI;}
static double F(double x,double y,double xm,double xp,double a){
  double dx=x<xm?xm-x:(x>xp?x-xp:0); double d=sqrt(dx*dx+y*y); double e=1-2/a*d; if(e<0)e=0; return Theta(x,y,xm,xp)*e;}
int main(){
  for(int a=8;a<=1024;a*=2) for(int nn=1;nn<=2;nn++) for(int j=1;j<=2;j++){
    int n=nn*a; double xm=j*a+0.5,xp=(j+1)*a+0.5; double E=0,Et=0; double mx=0,mn=0,bd=0,dmax=0;
    for(int x=1;x<=4*a;x++) for(int t=1;t<=n;t++){
      double f=-F(x,n-t+0.5,xm,xp,a); if(f>mx)mx=f; if(f<mn)mn=f;
      if(t==1||x==1||x==4*a){ if(fabs(f)>bd) bd=fabs(f);}
      if(t<n){double g=-F(x,n-t-1+0.5,xm,xp,a); double d=f-g; E+=d*d; if(fabs(d)>dmax)dmax=fabs(d);}
      if(x<4*a){double g=-F(x+1,n-t+0.5,xm,xp,a); double d=f-g; E+=d*d; if(fabs(d)>dmax)dmax=fabs(d);}
      if(t==n){double ind=(x>=j*a+1&&x<=(j+1)*a)?1:0; double d=ind+f; Et+=d*d; if(fabs(d)>dmax)dmax=fabs(d);}
    }
    if(j==1||a==8) printf("a=%d n=%d j=%d  E=%.4f (twisted part %.4f) E/log a=%.4f  f in [%.3f,%.3f] boundary max|f|=%.1e max|delta|=%.3f\n",a,n,j,E+Et,Et,(E+Et)/log(a),mn,mx,bd,dmax);
  }
  return 0;}
