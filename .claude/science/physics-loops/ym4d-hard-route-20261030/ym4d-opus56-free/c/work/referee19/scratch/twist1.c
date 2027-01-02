/* line 251: weak coupling cost of ONE centre twist for SU(2) on a symmetric 4-torus.
   F = log Z - log Z_tw, dF/dlog(beta) = beta(<S>_tw - <S>).  Zero mode counting: beta<S> -> (codim of the flat set)/2.
   One-site torus: 4 matrices, S = sum_{mu<nu}(1 - 1/2 tr U_mu U_nu U_mu^+ U_nu^+), twist: sign -1 in plane (0,1).
   Prediction: twisted 9/2, untwisted 3 - 1/(log beta + c), so slope 3/2 + 1/(log beta + c), not 2.                      */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{double a[4];}Q;
static unsigned long long st=88172645463325252ULL;
static double rnd(void){st^=st<<13;st^=st>>7;st^=st<<17;return (st>>11)*(1.0/9007199254740992.0);}
static double gau(void){double u=rnd()+1e-300,v=rnd();return sqrt(-2*log(u))*cos(2*M_PI*v);}
static Q mul(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
/* 1 - 1/2 tr [U,V] = 2|u x v|^2 for U=(u0,u), V=(v0,v): exact, no cancellation; for the twisted plane 1 + 1/2 tr = 2 - 2|u x v|^2 */
static double comm(Q x,Q y){double c1=x.a[2]*y.a[3]-x.a[3]*y.a[2],c2=x.a[3]*y.a[1]-x.a[1]*y.a[3],c3=x.a[1]*y.a[2]-x.a[2]*y.a[1];return 2*(c1*c1+c2*c2+c3*c3);}
/* for the twisted plane: 1+1/2tr = 2(1-|uxv|^2), written as 2[(1-|u|^2|v|^2) + (u.v)^2] */
static double twp(Q x,Q y){double uu=1-x.a[0]*x.a[0],vv=1-y.a[0]*y.a[0],d=x.a[1]*y.a[1]+x.a[2]*y.a[2]+x.a[3]*y.a[3];
 double one=x.a[0]*x.a[0]+uu*y.a[0]*y.a[0];(void)vv;return 2*(one+d*d);}
static double S(Q*U,int tw){double s=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)s+=(tw&&m==0&&n==1)?twp(U[0],U[1]):comm(U[m],U[n]);return s;}
static double run(double beta,int tw,long sweeps,double*err){
 Q U[4];for(int i=0;i<4;i++){U[i].a[0]=1;U[i].a[1]=U[i].a[2]=U[i].a[3]=0;}
 if(tw){U[0]=(Q){{0,1,0,0}};U[1]=(Q){{0,0,1,0}};}
 double s=S(U,tw),sum=0,blk[20]={0};long cnt=0;long per=sweeps/20;
 double lo=0.5/sqrt(beta),hi=1.0; /* proposal widths log-uniform: moves along the flat valley and across it */
 for(long t=-sweeps/10;t<sweeps;t++){for(int i=0;i<4;i++){double w=lo*pow(hi/lo,rnd());Q e;e.a[1]=w*gau();e.a[2]=w*gau();e.a[3]=w*gau();e.a[0]=1;
   double n=sqrt(1+e.a[1]*e.a[1]+e.a[2]*e.a[2]+e.a[3]*e.a[3]);for(int j=0;j<4;j++)e.a[j]/=n;
   Q old=U[i];U[i]=mul(e,old);n=0;for(int j=0;j<4;j++)n+=U[i].a[j]*U[i].a[j];n=sqrt(n);for(int j=0;j<4;j++)U[i].a[j]/=n;
   double s2=S(U,tw);if(s2<=s||rnd()<exp(-beta*(s2-s)))s=s2;else U[i]=old;}
  /* move along the valley: common rotation angle rescaling of one matrix towards/away from the centre */
  {int i=(int)(4*rnd());Q old=U[i];double v=sqrt(old.a[1]*old.a[1]+old.a[2]*old.a[2]+old.a[3]*old.a[3]);if(v>1e-12){double th=atan2(v,old.a[0]);double th2=M_PI*rnd();
     for(int j=1;j<4;j++)U[i].a[j]=old.a[j]/v*sin(th2);U[i].a[0]=cos(th2);double s2=S(U,tw);double r=(sin(th2)*sin(th2))/(sin(th)*sin(th))*exp(-beta*(s2-s));
     if(rnd()<r)s=s2;else U[i]=old;}}
  if(t>=0){sum+=s;cnt++;int b=t/per;if(b<20)blk[b]+=s;}}
 double m=sum/cnt,v=0;for(int b=0;b<20;b++){double x=blk[b]/per-m;v+=x*x;}*err=beta*sqrt(v/20/19);return beta*m;}
int main(void){printf("   beta    beta<S>_tw        beta<S>          slope dF/dlog beta   3/2+1/log(beta)\n");
 double bs[]={1e1,1e2,1e3,1e4,1e6,1e8};for(int i=0;i<6;i++){double e1,e2;double a=run(bs[i],1,2000000,&e1),b=run(bs[i],0,8000000,&e2);
  printf("%8.0e  %7.4f(%.4f)  %7.4f(%.4f)   %7.4f(%.4f)       %.4f\n",bs[i],a,e1,b,e2,a-b,sqrt(e1*e1+e2*e2),1.5+1/log(bs[i]));fflush(stdout);}
 return 0;}
