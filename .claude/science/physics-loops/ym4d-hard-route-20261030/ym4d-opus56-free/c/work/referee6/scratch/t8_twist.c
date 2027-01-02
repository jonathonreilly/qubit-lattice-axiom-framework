/* R(h,h)/|h|^2 for the pinned square cell Q={0..s}^2, f=eta(z_1) in F, h=df, O(n) spins n=2,3, w=exp(beta s.s').
   R(h,h) = <beta sum h_e^2 (s_x.s_y)_{12}> - Var-type term <X(h)^2>   (minus (second derivative of Z)/Z; the claim is an upper bound C(1+b)^2/log s)
   boundary: 0 constant e1, 1 random, 2.. winding (bc-1) times in the 12-plane */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t S[4];
static inline uint64_t rl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(S[1]*5,7)*9,t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rl(S[3],45);return r;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static double bump(double t){if(t<=0)return 0;if(t>=1)return 1;double a=exp(-1/t),b=exp(-1/(1-t));return a/(a+b);}
static double eta(double t){return t<=.5?.5*bump((t-.2)/.2):1-.5*bump(((1-t)-.2)/.2);}
#define MX 130
static double q[MX][MX][3];
int main(int c,char**v){
  int n=atoi(v[1]);double be=atof(v[2]);int s=atoi(v[3]);long sw=atol(v[4]);int bc=atoi(v[5]);
  S[0]=0x9E3779B97F4A7C15ULL;S[1]=12345+s;S[2]=678+n*7;S[3]=91011+bc;for(int i=0;i<100;i++)nx();
  for(int i=0;i<=s;i++)for(int j=0;j<=s;j++){double a=0,z=0;
    int per=(j==0)?i:(i==s)?s+j:(j==s)?2*s+(s-i):(i==0)?3*s+(s-j):0;
    if(bc==1){a=2*M_PI*U();z=n==3?2*U()-1:0;}
    else if(bc>=2)a=2*M_PI*(bc-1)*per/(4.0*s);
    if((i%s)&&(j%s)){a=0.3*(U()-.5);z=0;}
    double r=sqrt(1-z*z);q[i][j][0]=r*cos(a);q[i][j][1]=r*sin(a);q[i][j][2]=z;}
  double h[MX];double h2=0;for(int i=0;i<s;i++){h[i]=eta((i+1.0)/s)-eta((double)i/s);h2+=h[i]*h[i]*(s-1);}
  double A=0,X1=0,X2=0,m2=0;long N=0;int nb=20;double bA[20]={0},bX[20]={0},bXX[20]={0};long bN[20]={0};
  long th=sw/10;
  for(long t=0;t<sw+th;t++){
    for(int o=0;o<4;o++)
    for(int i=1;i<s;i++)for(int j=1;j<s;j++){
      double H[3];for(int k=0;k<3;k++)H[k]=q[i-1][j][k]+q[i+1][j][k]+q[i][j-1][k]+q[i][j+1][k];
      double hh=H[0]*H[0]+H[1]*H[1]+H[2]*H[2];if(hh<1e-20)continue;
      double*p=q[i][j];
      if(o<3){double d=2*(p[0]*H[0]+p[1]*H[1]+p[2]*H[2])/hh;for(int k=0;k<3;k++)p[k]=d*H[k]-p[k];
              double nn=1/sqrt(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);for(int k=0;k<3;k++)p[k]*=nn;}
      else{double hn=sqrt(hh),K=be*hn;double e[3]={H[0]/hn,H[1]/hn,H[2]/hn};
        if(n==3){double u=U();double cs=1+log(u+(1-u)*exp(-2*K))/K;if(cs<-1)cs=-1;double sn=sqrt(fmax(0,1-cs*cs));double ph=2*M_PI*U();
          double a[3]={0,0,0};int im=fabs(e[0])<.6?0:1;a[im]=1;double x[3]={e[1]*a[2]-e[2]*a[1],e[2]*a[0]-e[0]*a[2],e[0]*a[1]-e[1]*a[0]};
          double xn=1/sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]);for(int k=0;k<3;k++)x[k]*=xn;
          double y[3]={e[1]*x[2]-e[2]*x[1],e[2]*x[0]-e[0]*x[2],e[0]*x[1]-e[1]*x[0]};
          for(int k=0;k<3;k++)p[k]=cs*e[k]+sn*(cos(ph)*x[k]+sin(ph)*y[k]);}
        else{ /* von Mises, Best-Fisher */
          double ta=1+sqrt(1+4*K*K),rh=(ta-sqrt(2*ta))/(2*K),r=(1+rh*rh)/(2*rh),f;
          for(;;){double z=cos(M_PI*U());f=(1+r*z)/(r+z);double cc=K*(r-f),u=U();if(cc*(2-cc)-u>0||log(cc/u)+1-cc>=0)break;}
          double sn=sqrt(fmax(0,1-f*f));if(U()<.5)sn=-sn;p[0]=f*e[0]-sn*e[1];p[1]=f*e[1]+sn*e[0];p[2]=0;}
      }}
    if(t<th)continue;
    double a=0,x=0;for(int i=0;i<s;i++)for(int j=1;j<s;j++){double*p=q[i][j],*r=q[i+1][j];a+=h[i]*h[i]*(p[0]*r[0]+p[1]*r[1]);x+=h[i]*(p[1]*r[0]-p[0]*r[1]);}
    a*=be;x*=be;int b=(int)((t-th)*nb/sw);bA[b]+=a;bX[b]+=x;bXX[b]+=x*x;bN[b]++;
  }
  double m=0,mm=0,w=0,ww=0,v1=0;for(int b=0;b<nb;b++){double r=(bA[b]-bXX[b])/bN[b]/h2;m+=r;mm+=r*r;v1+=bX[b]/bN[b];double rr=r+0;w+=rr;ww+=rr*rr;}
  m/=nb;mm=sqrt(fmax(0,mm/nb-m*m)/(nb-1));v1/=nb;
  /* m = -(Z''/Z)/|h|^2 ; v1 = Z'/Z ; also -(log Z)'' = m + v1^2/|h|^2 */
  printf("O(%d) beta=%.2f s=%3d bc=%d : R/|h|^2 = %8.4f +- %.4f   v=<X>=%8.3f   |h|^2=%.3f   R*log s/(1+b)^2 = %8.4f\n",n,be,s,bc,m,mm,v1,h2,m*h2*log(s)/(1+be)/(1+be));
  return 0;}
