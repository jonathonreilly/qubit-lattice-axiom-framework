/* SU(2) Wilson action in d = 4 with plane-dependent couplings, heat bath. Weight exp( sum_p beta_p (1/2) tr U_p ).
   beta_L on plane (0,1), beta_M on (0,2),(0,3),(1,2),(1,3), beta_T on (2,3).  Numerical guide only. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t s0=s[0],s1=s[1],r=s0+s1;s1^=s0;s[0]=rotl(s0,24)^s1^(s1<<16);s[1]=rotl(s1,37);return r;}
static inline double U01(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q z;z.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;z.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;z.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;z.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return z;}
static inline Q cj(Q x){Q z={x.a,-x.b,-x.c,-x.d};return z;}
static inline Q add(Q x,Q y){Q z={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return z;}
static inline Q scal(double t,Q x){Q z={t*x.a,t*x.b,t*x.c,t*x.d};return z;}
static inline double nrm(Q x){return sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d);}
static Q rndq(void){Q z;double n;do{z.a=2*U01()-1;z.b=2*U01()-1;z.c=2*U01()-1;z.d=2*U01()-1;n=nrm(z);}while(n>1||n<1e-3);return scal(1/n,z);}
static Q hb(double k){double x0;if(k<1e-8)return rndq();
  if(k>1.7){double d;for(;;){double r1=U01(),r2=U01(),r3=U01(),r4=U01();double c=cos(2*M_PI*r2);d=-(log(r1)+log(r3)*c*c)/k;if(r4*r4<=1-0.5*d)break;}x0=1-d;}
  else{double e=exp(-2*k);for(;;){double r=U01();x0=1+log(e+(1-e)*r)/k;if(U01()<=sqrt(fmax(0,1-x0*x0)))break;}}
  double r=sqrt(fmax(0,1-x0*x0)),ct=2*U01()-1,st=sqrt(fmax(0,1-ct*ct)),ph=2*M_PI*U01();Q z={x0,r*st*cos(ph),r*st*sin(ph),r*ct};return z;}
static int L[4],V;static int(*nb)[8];static Q*u;static double B[4][4];
static int idx(int*c){return((c[3]*L[2]+c[2])*L[1]+c[1])*L[0]+c[0];}
static void setup(void){V=L[0]*L[1]*L[2]*L[3];nb=malloc(sizeof(int)*8*V);u=malloc(sizeof(Q)*4*V);int c[4];
  for(c[3]=0;c[3]<L[3];c[3]++)for(c[2]=0;c[2]<L[2];c[2]++)for(c[1]=0;c[1]<L[1];c[1]++)for(c[0]=0;c[0]<L[0];c[0]++){int i=idx(c);
    for(int m=0;m<4;m++){int t=c[m];c[m]=(t+1)%L[m];nb[i][m]=idx(c);c[m]=(t+L[m]-1)%L[m];nb[i][m+4]=idx(c);c[m]=t;}}}
static void sweep(void){for(int m=0;m<4;m++)for(int i=0;i<V;i++){Q w={0,0,0,0};int im=nb[i][m];
    for(int n=0;n<4;n++)if(n!=m){double b=B[m][n];if(b==0)continue;int in=nb[i][n],id=nb[i][n+4],imd=nb[im][n+4];
      Q s1=mul(mul(u[4*im+n],cj(u[4*in+m])),cj(u[4*i+n]));Q s2=mul(mul(cj(u[4*imd+n]),cj(u[4*id+m])),u[4*id+n]);w=add(w,scal(b,add(s1,s2)));}
    double k=nrm(w);if(k<1e-12){u[4*i+m]=rndq();continue;}Q v=mul(hb(k),scal(1/k,cj(w)));u[4*i+m]=scal(1/nrm(v),v);}}
static double plq(int i,int m,int n){return mul(mul(u[4*i+m],u[4*nb[i][m]+n]),mul(cj(u[4*nb[i][n]+m]),cj(u[4*i+n]))).a;}
static void en(double*eL,double*eM,double*eT){double a=0,b=0,c=0;for(int i=0;i<V;i++){a+=plq(i,0,1);c+=plq(i,2,3);b+=plq(i,0,2)+plq(i,0,3)+plq(i,1,2)+plq(i,1,3);}*eL=a/V;*eM=b/(4.0*V);*eT=c/V;}
int main(int c,char**v){if(c<12){fprintf(stderr,"usage: full_mc L0 L1 L2 L3 bL bT bM_start bM_end nsteps therm meas [seed]\n");return 1;}
  for(int m=0;m<4;m++)L[m]=atoi(v[1+m]);double bL=atof(v[5]),bT=atof(v[6]),b0=atof(v[7]),b1=atof(v[8]);int ns=atoi(v[9]),th=atoi(v[10]),me=atoi(v[11]);
  uint64_t seed=c>12?strtoull(v[12],0,10):1;s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xBF58476D1CE4E5B9ULL+7;for(int i=0;i<50;i++)nxt();
  setup();
  for(int cold=0;cold<2;cold++){Q one={1,0,0,0};for(int i=0;i<4*V;i++)u[i]=cold?one:rndq();
    for(int st=0;st<=ns;st++){double f=ns?(double)st/ns:0,b=cold?b1+(b0-b1)*f:b0+(b1-b0)*f;
      if(bL<0){for(int m=0;m<4;m++)for(int n=0;n<4;n++)B[m][n]=b;} /* isotropic scan */
      else{for(int m=0;m<4;m++)for(int n=0;n<4;n++)B[m][n]=b;B[0][1]=B[1][0]=bL;B[2][3]=B[3][2]=bT;}
      for(int t=0;t<th;t++)sweep();double S=0,S2=0,A=0,T=0;
      for(int t=0;t<me;t++){sweep();double x,y,z;en(&x,&y,&z);A+=x;S+=y;S2+=y*y;T+=z;}S/=me;S2=S2/me-S*S;
      printf("%s bM=%.4f eM=%.5f sd=%.5f eL=%.5f eT=%.5f\n",cold?"cold":"hot ",b,S,sqrt(fmax(0,S2)),A/me,T/me);fflush(stdout);}}
  return 0;}
