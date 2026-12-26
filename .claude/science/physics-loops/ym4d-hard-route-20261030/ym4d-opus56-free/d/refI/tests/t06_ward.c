/* Referee I: the local Ward identity (6.3) for O(3) spins, first step by quadrature, second step by Monte Carlo.
   Sites 1,2 free; 3,4,5 pinned. Bonds (1,2),(1,3),(2,4),(1,5),(2,3) with couplings of both signs.
   f(s) = u.s_1 + v.(cubic harmonic of s_1), zero mean under rotations.
   Step 1: U = {1}, 2 also pinned first (exact quadrature), then both free (MC).
   Step 2: b_1 = (1,2), U_1 = {1,2}. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct {double x,y,z;} V;
static V v3(double a,double b,double c){V r={a,b,c};return r;}
static double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static V cr(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static V sc(double t,V a){return v3(t*a.x,t*a.y,t*a.z);}
static V ad(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}
/* rotation by angle th about unit axis n */
static V rot(V n,double th,V s){double c=cos(th),q=sin(th);return ad(ad(sc(c,s),sc(q,cr(n,s))),sc((1-c)*dot(n,s),n));}
static unsigned long long S0=88172645463325252ULL;
static double U01(void){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return (S0>>11)*(1.0/9007199254740992.0);}
static V rs(void){double z=2*U01()-1,p=2*M_PI*U01(),r=sqrt(1-z*z);return v3(r*cos(p),r*sin(p),z);}
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static V uu;static double f(V s){double a=dot(uu,s);return a+0.7*(5*a*a*a-3*a)/2;}
static double b12,b13,b24,b15,b23;static V p3,p4,p5;
/* J_b^X for bond (x,y) with x rotated: d/ds b (e^{sX}s_x).s_y = b (X x s_x).s_y, X as a rotation vector */
static double J(double b,V X,V sx,V sy){return b*dot(cr(X,sx),sy);}
static double w1(V s1,V s2){return exp(b12*dot(s1,s2)+b13*dot(s1,p3)+b24*dot(s2,p4)+b15*dot(s1,p5)+b23*dot(s2,p3));}
int main(int c,char**a){
  int seed=c>1?atoi(a[1]):1;double B=c>2?atof(a[2]):1.0;long N=c>3?atol(a[3]):100000000L;
  S0+=seed*1000003ULL;for(int i=0;i<50;i++)U01();
  uu=rs();p3=rs();p4=rs();p5=rs();b12=B*(2*U01()-1);b13=B*(2*U01()-1);b24=B*(2*U01()-1);b15=B*(2*U01()-1);b23=B*(2*U01()-1);
  if(fabs(b12)<0.3*B)b12=0.5*B;
  /* (1) quadrature: s_2 pinned to a random value */
  {V s2=rs();int n=14,m=28,nt=14,ns=8;double x[64],w[64],xt[64],wt[64],xs[64],ws[64];gl(n,x,w);gl(nt,xt,wt);gl(ns,xs,ws);
   double Z=0,E=0,R=0;
   for(int i=0;i<n;i++)for(int j=0;j<m;j++){double r=sqrt(1-x[i]*x[i]),ph=2*M_PI*(j+0.5)/m;V s1=v3(r*cos(ph),r*sin(ph),x[i]);double W=w[i]*w1(s1,s2);Z+=W;E+=W*f(s1);
     for(int k=0;k<n;k++)for(int l=0;l<m;l++){double q=sqrt(1-x[k]*x[k]),psi=2*M_PI*(l+0.25)/m;V ax=v3(q*cos(psi),q*sin(psi),x[k]);
       double Jb=J(b12,ax,s1,s2)+J(b13,ax,s1,p3)+J(b15,ax,s1,p5);double in=0;
       for(int t=0;t<nt;t++){double th=M_PI*(xt[t]+1),d=wt[t]*sin(th/2)*sin(th/2);/* Haar: sin^2(th/2) dth/pi on (0,2pi), dth = pi dxt */
         for(int u=0;u<ns;u++)in+=d*0.5*ws[u]*th*f(rot(ax,0.5*(xs[u]+1)*th,s1));}
       R+=W*(w[k]/(2.0*m))*Jb*in;}}
   printf("first step, quadrature: E[F] = %.10f   sum_b E[F_b] = %.10f\n",E/Z,R/Z);}
  /* (2) MC: s_1,s_2 free. E[f]; sum_b E[F_b] over dU_0; E[F_{b1}] and sum_{b2 in dU_1} E[F_{b1 b2}], b1=(1,2) */
  double Z=0,A0=0,A1=0,A2=0,A3=0,v1=0,v2=0,v3_=0;
  for(long i=0;i<N;i++){V s1=rs(),s2=rs();double W=w1(s1,s2);Z+=W;A0+=W*f(s1);
    /* two independent (g,t) */
    double th1,th2;do{th1=2*M_PI*U01();}while(U01()>sin(th1/2)*sin(th1/2));do{th2=2*M_PI*U01();}while(U01()>sin(th2/2)*sin(th2/2));
    V n1=rs(),n2=rs();double t1=U01(),t2=U01();V X1=sc(th1,n1),X2=sc(th2,n2);
    /* first step */
    double f1=f(rot(n1,t1*th1,s1));double q12=f1*J(b12,X1,s1,s2),q=q12+f1*(J(b13,X1,s1,p3)+J(b15,X1,s1,p5));
    A1+=W*q;v1+=W*q*W*q;A2+=W*q12;v2+=W*q12*W*q12;
    /* second step for b1=(1,2): F_{b1b2}(s) = int F_{b1}(R_{U1}(e^{t2 X2}) s) J_{b2}^{X2}(s) */
    V r1=rot(n2,t2*th2,s1),r2=rot(n2,t2*th2,s2);
    double g=f(rot(n1,t1*th1,r1))*J(b12,X1,r1,r2);
    double J2=J(b13,X2,s1,p3)+J(b15,X2,s1,p5)+J(b24,X2,s2,p4)+J(b23,X2,s2,p3);
    double q2=g*J2;A3+=W*q2;v3_+=W*q2*W*q2;}
  printf("both free, MC N=%ld: E[f] = %.5f   first step = %.5f +- %.5f\n",N,A0/Z,A1/Z,sqrt(v1)/Z);
  printf("   E[F_{b1}] = %.5f +- %.5f   second step = %.5f +- %.5f\n",A2/Z,sqrt(v2)/Z,A3/Z,sqrt(v3_)/Z);
  return 0;}
