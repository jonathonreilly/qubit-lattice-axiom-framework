// Check of A.3 Step 2 (a)-(d): lambda_N >= (1/2) log N, sum S(f,f*) = -i lam hh, ||h||, sup|h+hh|, sum|h-hh|, ||T||^2/(1+log N), min-sum/(1+log N).
// Full annulus or a random subgraph (sites and bonds deleted).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double ex(double s){return s<=0?0:exp(-1/s);}
static double step(double s){double a=ex(s),b=ex(1-s);return a/(a+b);} // 0 for s<=0, 1 for s>=1
static double th(double s,double a,double b){s=fabs(s);return 1-step((s-a)/(b-a));} // 1 for |s|<=a, 0 for |s|>=b
static double dth(double s,double a,double b){double h=1e-5;return (th(s+h,a,b)-th(s-h,a,b))/(2*h);}
#define A0 1.15
#define B0 1.85
static double Theta(double x,double y){return th(x,A0,B0)*th(y,A0,B0);}
static double gm(int m,double x,double y){return m==0?dth(x,A0,B0)*th(y,A0,B0):th(x,A0,B0)*dth(y,A0,B0);}
static double chi(double x,double y){return th(x,B0,1.99)*th(y,B0,1.99)-th(x,1.01,A0)*th(y,1.01,A0);}
static double phi(int m,int sg,double x,double y){return 0.5*(chi(x,y)+(sg?-1:1)*gm(m,x,y));}
int main(int argc,char**argv){int N=atoi(argv[1]);double pdel=argc>2?atof(argv[2]):0;srand48(argc>3?atoi(argv[3]):1);
 int W=4*N+3;int c=2*N+1;char*site=calloc(W*W,1);
 for(int x=-2*N;x<=2*N;x++)for(int y=-2*N;y<=2*N;y++){int r=abs(x)>abs(y)?abs(x):abs(y);if(r>=N&&r<=2*N&&drand48()>=pdel)site[(x+c)*W+y+c]=1;}
 int cap=2*W*W;int*ex_=malloc(cap*sizeof(int)),*ey=malloc(cap*sizeof(int)),*ed=malloc(cap*sizeof(int));int E=0;
 for(int x=-2*N;x<=2*N;x++)for(int y=-2*N;y<=2*N;y++)for(int d=0;d<2;d++){int x2=x+(d==0),y2=y+(d==1);if(x2>2*N||y2>2*N)continue;if(site[(x+c)*W+y+c]&&site[(x2+c)*W+y2+c]&&drand48()>=pdel){ex_[E]=x;ey[E]=y;ed[E]=d;E++;}}
 double lam=0;int M1=0;for(int p=1;p<=N;p++)for(int q=-N;q<=N;q++){int r=p>abs(q)?p:abs(q);lam+=N*pow(r,-3)*sin(2*M_PI*p/(16.0*N));M1++;}
 double hn=0,sup=0,l1=0,hhn=0;double*hh=malloc(E*sizeof(double));for(int e=0;e<E;e++){double x=ex_[e]/(double)N,y=ey[e]/(double)N,x2=(ex_[e]+(ed[e]==0))/(double)N,y2=(ey[e]+(ed[e]==1))/(double)N;double h=Theta(x2,y2)-Theta(x,y);int m=ed[e];hh[e]=(phi(m,0,x,y)*phi(m,0,x2,y2)-phi(m,1,x,y)*phi(m,1,x2,y2))/N;hn+=h*h;hhn+=hh[e]*hh[e];if(fabs(h+hh[e])>sup)sup=fabs(h+hh[e]);l1+=fabs(h-hh[e]);}
 int M=4*M1;float*re=malloc((size_t)M*E*sizeof(float)),*im=malloc((size_t)M*E*sizeof(float));double*rr=malloc(M*sizeof(double)),*sp=calloc(M,sizeof(double)),*nd=calloc(M,sizeof(double));double*S1=calloc(E,sizeof(double));double*S0=calloc(E,sizeof(double));int k=0;double pinmax=0;
 double*ph1=malloc(E*sizeof(double)),*ph2=malloc(E*sizeof(double));
 for(int m=0;m<2;m++)for(int sg=0;sg<2;sg++){for(int e=0;e<E;e++){double x=ex_[e]/(double)N,y=ey[e]/(double)N,x2=(ex_[e]+(ed[e]==0))/(double)N,y2=(ey[e]+(ed[e]==1))/(double)N;ph1[e]=phi(m,sg,x,y);ph2[e]=phi(m,sg,x2,y2);int r1=abs(ex_[e])>abs(ey[e])?abs(ex_[e]):abs(ey[e]);if((r1==N||r1==2*N)&&fabs(ph1[e])>pinmax)pinmax=fabs(ph1[e]);}
  for(int p=1;p<=N;p++)for(int q=-N;q<=N;q++){int r=p>abs(q)?p:abs(q);rr[k]=r;double pm=sg?-p:p;double p0=m==0?pm:q,p1=m==0?q:pm;double A=pow(r,-1.5);double kx=2*M_PI*p0/(16.0*N),ky=2*M_PI*p1/(16.0*N);
   for(int e=0;e<E;e++){double a1=kx*ex_[e]+ky*ey[e],a2=a1+(ed[e]==0?kx:ky);double f1r=A*ph1[e]*cos(a1),f1i=A*ph1[e]*sin(a1),f2r=A*ph2[e]*cos(a2),f2i=A*ph2[e]*sin(a2);re[(size_t)k*E+e]=f2r-f1r;im[(size_t)k*E+e]=f2i-f1i;nd[k]+=(f2r-f1r)*(f2r-f1r)+(f2i-f1i)*(f2i-f1i);double aa=fmax(fabs(A*ph1[e]),fabs(A*ph2[e]));if(aa>sp[k])sp[k]=aa;
    // S(f,f*)=(1/2)(f(x)f*(y)-f*(x)f(y)) = i Im(f(x) f*(y))
    S1[e]+=f1i*f2r-f1r*f2i;}
   k++;}}
 double dS=0,mS=0;for(int e=0;e<E;e++){double t=fabs(S1[e]+lam*hh[e]);if(t>dS)dS=t;if(fabs(lam*hh[e])>mS)mS=fabs(lam*hh[e]);}
 double T2=0,mn=0;for(int i=0;i<M;i++)for(int j=i;j<M;j++){double a=0,b=0;float*ri=re+(size_t)i*E,*ii=im+(size_t)i*E,*rj=re+(size_t)j*E,*ij=im+(size_t)j*E;float fa=0,fb=0;
   #pragma clang loop vectorize(enable)
   for(int e=0;e<E;e++){fa+=ri[e]*rj[e]+ii[e]*ij[e];fb+=ri[e]*ij[e]-ii[e]*rj[e];}a=fa;b=fb;double w=i==j?1:2;T2+=w*(a*a+b*b);mn+=w*fmin(sp[i]*sp[i]*nd[j],sp[j]*sp[j]*nd[i]);}
 double L=1+log(N);printf("N %3d del %.2f edges %6d modes %6d | lam/(0.5 log N) %.3f | max|S+i lam hh| %.1e (scale %.1e) pinmax %.1e | |h| %.3f |hh| %.3f N sup|h+hh| %.2f N sum|h-hh| %.2f | T2/(1+logN) %.3f minsum/(1+logN) %.3f | [T2(1+logN)^-1]/... total/lam^2*logN %.2f\n",N,pdel,E,M,lam/(0.5*log(N)),dS,mS,pinmax,sqrt(hn),sqrt(hhn),N*sup,N*l1,T2/L,mn/L,(T2+mn)/lam/lam*log(N));return 0;}
