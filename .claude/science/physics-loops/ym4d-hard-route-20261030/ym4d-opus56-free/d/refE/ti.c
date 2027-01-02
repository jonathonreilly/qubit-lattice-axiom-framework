// thermodynamic integration of log Z^k(beta) for SU(2) on (Z/n)^2 x Z/M3 x Z/M4 with twist in (1,2) [and (3,4) if k=1]
// usage: ti n M3 M4 k sweeps seed betamax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r;r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;r.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;r.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;r.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return r;}
static inline Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double u01(void){return (nxt()>>11)*(1.0/9007199254740992.0);}
static double gs(void){double u=u01();if(u<1e-300)u=1e-300;return sqrt(-2*log(u))*cos(6.283185307179586*u01());}
int n,L[4],N,k; Q U[4][4096]; int nb[4][4096]; int np; int P[6*4096][4]; /* site,mu,nu,eta */
int nl[4][4096]; int lp[4][4096][12];
int idx(int*x){return x[0]+L[0]*(x[1]+L[1]*(x[2]+L[2]*x[3]));}
static inline double plq(int p){int x=P[p][0],m=P[p][1],v=P[p][2];Q q=mul(mul(U[m][x],U[v][nb[m][x]]),mul(cj(U[m][nb[v][x]]),cj(U[v][x])));return 1-P[p][3]*q.a;}
double act(void){double t=0;for(int p=0;p<np;p++)t+=plq(p);return t;}
void cold(void){for(int i=0;i<N;i++){int x[4],t=i;for(int m=0;m<4;m++){x[m]=t%L[m];t/=L[m];}
 for(int m=0;m<4;m++){Q o={1,0,0,0};U[m][i]=o;} if(x[0]==n-1){Q o={0,1,0,0};U[0][i]=o;} if(x[1]==n-1){Q o={0,0,1,0};U[1][i]=o;}}}
double run(double beta,long sw,double*err,double *acc){ // returns <S>
 double eps=beta>1?0.9/sqrt(beta):0.9; double sum=0; int nbk=40; double bk[40]; long per=sw/nbk; long th=sw/10; long A=0,T=0;
 for(long i=0;i<th;i++) for(int m=0;m<4;m++)for(int x=0;x<N;x++){double o=0;for(int j=0;j<nl[m][x];j++)o+=plq(lp[m][x][j]);Q old=U[m][x];Q g={1,eps*gs(),eps*gs(),eps*gs()};double r=1/sqrt(1+g.b*g.b+g.c*g.c+g.d*g.d);g.a*=r;g.b*=r;g.c*=r;g.d*=r;U[m][x]=mul(g,old);double w=0;for(int j=0;j<nl[m][x];j++)w+=plq(lp[m][x][j]);T++;if(w>o&&u01()>=exp(-beta*(w-o)))U[m][x]=old;else A++;
   if(i<th/2&&T%2000==0){double f=(double)A/T;if(f<0.4)eps*=0.93;if(f>0.6&&eps<1.5)eps*=1.07;A=T=0;}}
 A=T=0;
 for(int b=0;b<nbk;b++){double t=0;for(long i=0;i<per;i++){for(int m=0;m<4;m++)for(int x=0;x<N;x++){double o=0;for(int j=0;j<nl[m][x];j++)o+=plq(lp[m][x][j]);Q old=U[m][x];Q g={1,eps*gs(),eps*gs(),eps*gs()};double r=1/sqrt(1+g.b*g.b+g.c*g.c+g.d*g.d);g.a*=r;g.b*=r;g.c*=r;g.d*=r;U[m][x]=mul(g,old);double w=0;for(int j=0;j<nl[m][x];j++)w+=plq(lp[m][x][j]);T++;if(w>o&&u01()>=exp(-beta*(w-o)))U[m][x]=old;else A++;}
   t+=act();}
   for(int m=0;m<4;m++)for(int x=0;x<N;x++){Q q=U[m][x];double r=1/sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);q.a*=r;q.b*=r;q.c*=r;q.d*=r;U[m][x]=q;}
   bk[b]=t/per;sum+=bk[b];}
 double av=sum/nbk,v=0;for(int b=0;b<nbk;b++)v+=(bk[b]-av)*(bk[b]-av);*err=sqrt(v/(nbk-1)/nbk);*acc=(double)A/T;return av;}
double om(double a,double b,double c){return 2*asinh(sqrt(a+b+c));}
double logdet(int M3,int M4){double t=0;int E[3][2]={{0,1},{1,0},{1,1}};for(int e=0;e<3;e++)for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<M4;c++){double s1=sin(M_PI*(2*a+E[e][0])/(2.0*n)),s2=sin(M_PI*(2*b+E[e][1])/(2.0*n)),s4=sin(M_PI*c/M4);double w=om(s1*s1,s2*s2,s4*s4);t+=M3*w+2*log1p(-exp(-M3*w));}return t;}
static double kap(double b){return -3*log(2*M_PI*M_PI)+4.5*log(2*M_PI/b);}
int main(int c,char**v){n=atoi(v[1]);L[0]=L[1]=n;L[2]=atoi(v[2]);L[3]=atoi(v[3]);k=atoi(v[4]);long sw=atol(v[5]);uint64_t sd=atol(v[6]);double bmax=atof(v[7]);
 for(int i=0;i<4;i++){sd=sd*6364136223846793005ULL+1442695040888963407ULL;s[i]=sd^(sd>>29);} for(int i=0;i<50;i++)nxt();
 N=n*n*L[2]*L[3];np=0;for(int i=0;i<N;i++){int x[4],t=i;for(int m=0;m<4;m++){x[m]=t%L[m];t/=L[m];}for(int m=0;m<4;m++){int y[4]={x[0],x[1],x[2],x[3]};y[m]=(y[m]+1)%L[m];nb[m][i]=idx(y);}
  for(int m=0;m<4;m++)for(int q=m+1;q<4;q++){int eta=1;if(m==0&&q==1&&x[0]==n-1&&x[1]==n-1)eta=-1;if(k&&m==2&&q==3&&x[2]==L[2]-1&&x[3]==L[3]-1)eta=-1;P[np][0]=i;P[np][1]=m;P[np][2]=q;P[np][3]=eta;np++;}}
 for(int p=0;p<np;p++){int x=P[p][0],m=P[p][1],q=P[p][2];int l[4][2]={{m,x},{q,nb[m][x]},{m,nb[q][x]},{q,x}};for(int j=0;j<4;j++){int d=0;for(int r=0;r<nl[l[j][0]][l[j][1]];r++)if(lp[l[j][0]][l[j][1]][r]==p)d=1;if(!d)lp[l[j][0]][l[j][1]][nl[l[j][0]][l[j][1]]++]=p;}}
 cold();
 // Gauss-Legendre nodes: 6 on [0,1] in beta, then panels in t=log beta
 double gx[6]={-0.932469514203152,-0.661209386466265,-0.238619186083197,0.238619186083197,0.661209386466265,0.932469514203152},gw[6]={0.171324492379170,0.360761573048139,0.467913934572691,0.467913934572691,0.360761573048139,0.171324492379170};
 double F=0,E2=0;double er,ac;
 double fr=1.0; for(int i=0;i<6;i++){double b=0.5*fr*(1+gx[i]);double S=run(b,sw,&er,&ac);F-=0.5*fr*gw[i]*S;E2+=pow(0.5*fr*gw[i]*er,2);}
 double t0=log(fr);
 while(exp(t0)<bmax*0.999){double t1=t0+log(4.0);if(t1>log(bmax))t1=log(bmax);
  for(int i=0;i<6;i++){double t=t0+0.5*(t1-t0)*(1+gx[i]);double b=exp(t);double S=run(b,sw,&er,&ac);F-=0.5*(t1-t0)*gw[i]*b*S;E2+=pow(0.5*(t1-t0)*gw[i]*b*er,2);}
  t0=t1;double b=exp(t1);double pr=log(2.0)+N*kap(b)-logdet(L[2],L[3]);
  printf("n=%d M3=%d M4=%d k=%d beta=%.1f  logZ=%.4f +- %.4f   log(2 kappa^N/det L0)=%.4f  diff=%.4f  diff*beta=%.3f acc=%.2f\n",n,L[2],L[3],k,b,F,sqrt(E2),pr,F-pr,(F-pr)*b,ac);fflush(stdout);}
 return 0;}
