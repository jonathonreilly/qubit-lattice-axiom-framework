/* H10: is the constant field the minimum of the action for its own outer links?
   D = links with base in {-b..m-1+b}^4, all other links pinned to U_2(x)=exp(i s3 f x1), rest 1.
   Start: hot (random) D links; anneal by heat bath from beta0 to beta1, then over-relaxed cooling.
   Print the final action next to the action of the constant field.
   usage: cool m b f nstart seed annealsweeps */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double w,x,y,z;} Q;
static inline Q qm(Q a,Q b){Q r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,
 a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static inline Q qc(Q a){Q r={a.w,-a.x,-a.y,-a.z};return r;}
static uint64_t s0=88172645463325252ULL,s1=1234567;
static double ur(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
static double gr(void){double u=ur(),v=ur();if(u<1e-300)u=1e-300;return sqrt(-2*log(u))*cos(2*M_PI*v);}
static int m,b,L,N,*nb,*pb;static Q*U;static char*act;
static void co(int s,int*x){for(int i=0;i<4;i++){x[i]=s%L;s/=L;}}
static Q staple(int s,int mu){Q A={0,0,0,0};int xm=nb[4*s+mu];
 for(int nu=0;nu<4;nu++)if(nu!=mu){
  Q t=qm(qm(U[4*xm+nu],qc(U[4*nb[4*s+nu]+mu])),qc(U[4*s+nu]));A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;
  int d=pb[4*s+nu],dm=pb[4*xm+nu];t=qm(qm(qc(U[4*dm+nu]),qc(U[4*d+mu])),U[4*d+nu]);A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;}
 return A;}
static Q nrm(Q a){double n=1/sqrt(a.w*a.w+a.x*a.x+a.y*a.y+a.z*a.z);Q r={a.w*n,a.x*n,a.y*n,a.z*n};return r;}
static double act_S(void){double S=0;for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int a=nb[4*s+mu],c=nb[4*s+nu];if(a<0||c<0)continue;
  if(!(act[4*s+mu]||act[4*a+nu]||act[4*c+mu]||act[4*s+nu]))continue;
  S+=1-qm(qm(U[4*s+mu],U[4*a+nu]),qc(qm(U[4*s+nu],U[4*c+mu]))).w;}return S;}
/* clover field strength at site s (interior), vector part; charge density q = (1/(4 pi^2)) (F12.F34 - F13.F24 + F14.F23), F = angle vector (U_p ~ exp(F)) */
static Q leaf(int s,int mu,int nu){/* sum of four leaves */
 int a=nb[4*s+mu],c=nb[4*s+nu],d=pb[4*s+mu],e=pb[4*s+nu];Q r={0,0,0,0},t;
 t=qm(qm(U[4*s+mu],U[4*a+nu]),qc(qm(U[4*s+nu],U[4*c+mu])));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int dc=nb[4*d+nu];t=qm(qm(U[4*s+nu],qc(U[4*dc+mu])),qm(qc(U[4*d+nu]),U[4*d+mu]));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int de=pb[4*d+nu];t=qm(qm(qc(U[4*d+mu]),qc(U[4*de+nu])),qm(U[4*de+mu],U[4*e+nu]));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int ae=pb[4*a+nu];t=qm(qm(qc(U[4*e+nu]),U[4*e+mu]),qm(U[4*ae+nu],qc(U[4*s+mu])));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 r.x/=4;r.y/=4;r.z/=4;return r;}
static double charge(double*peak,int*px){double q=0,mx=0;int x[4];for(int s=0;s<N;s++){co(s,x);int ok=1;for(int i=0;i<4;i++)if(x[i]<1||x[i]>L-2)ok=0;if(!ok)continue;
 Q F[4][4];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)F[i][j]=leaf(s,i,j);
#define DD(a,b) (a.x*b.x+a.y*b.y+a.z*b.z)
 double d=(DD(F[0][1],F[2][3])-DD(F[0][2],F[1][3])+DD(F[0][3],F[1][2]))/(2*M_PI*M_PI);q+=d;if(fabs(d)>fabs(mx)){mx=d;memcpy(px,x,16);}}*peak=mx;return q;}
static Q hb(Q A,double beta){double k=sqrt(A.w*A.w+A.x*A.x+A.y*A.y+A.z*A.z);double bk=beta*k;double x0;
 /* density sqrt(1-x^2) exp(bk x): Kennedy-Pendleton */
 for(;;){double r1=ur(),r2=ur(),r3=ur(),r4=ur();if(r1<1e-300)r1=1e-300;if(r3<1e-300)r3=1e-300;double c=cos(2*M_PI*r2);double d=-(log(r1)+c*c*log(r3))/bk;x0=1-d;if(d<2&&r4*r4<=1-0.5*d)break;}
 double r=sqrt(fmax(0,1-x0*x0));double ct=2*ur()-1,ph=2*M_PI*ur(),st=sqrt(1-ct*ct);Q v={x0,r*st*cos(ph),r*st*sin(ph),r*ct};Q a=nrm(A);return qm(v,qc(a));}
int main(int c,char**v){m=atoi(v[1]);b=atoi(v[2]);double f=atof(v[3]);int ns=atoi(v[4]);s0^=(uint64_t)atoi(v[5])*7919;int sw=atoi(v[6]);
 L=m+2*b+3;N=L*L*L*L;nb=malloc(16*N);pb=malloc(16*N);U=malloc(sizeof(Q)*4*N);act=calloc(4*N,1);Q*Uf=malloc(sizeof(Q)*4*N);int x[4],pw[4]={1,L,L*L,L*L*L};
 for(int s=0;s<N;s++){co(s,x);for(int i=0;i<4;i++){nb[4*s+i]=x[i]+1<L?s+pw[i]:-1;pb[4*s+i]=x[i]>0?s-pw[i]:-1;}
  int in=1;for(int i=0;i<4;i++)if(x[i]<1||x[i]>m+2*b)in=0;for(int mu=0;mu<4;mu++){act[4*s+mu]=in;Q g={1,0,0,0};if(mu==1){g.w=cos(f*(x[0]-1-b));g.z=sin(f*(x[0]-1-b));}Uf[4*s+mu]=g;}}
 memcpy(U,Uf,sizeof(Q)*4*N);double Sf=act_S();double pk0;int px0[4];double q0=charge(&pk0,px0);printf("Q(constant)=%.5f  ",q0);printf("m=%d b=%d f=%.5f f(m+2b)^2=%.2f  S(constant field)=%.8f\n",m,b,f,f*(m+2*b)*(m+2*b),Sf);
 for(int k=0;k<ns;k++){memcpy(U,Uf,sizeof(Q)*4*N);for(int l=0;l<4*N;l++)if(act[l]){Q g={gr(),gr(),gr(),gr()};U[l]=nrm(g);}
  double Sh=act_S();
  for(int i=0;i<sw;i++){double be=0.5*pow(200.0,(double)i/sw);for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)if(act[4*s+mu])U[4*s+mu]=hb(staple(s,mu),be);}
  double last=1e9,S=0;int it;for(it=0;it<20000;it++){for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)if(act[4*s+mu]){Q a=nrm(staple(s,mu));Q w=qc(a);
     /* over-relaxed cooling: rotate a bit beyond the minimum */
     Q d=qm(w,qc(U[4*s+mu]));if(d.w>0.2){double om=1.7;double n=sqrt(d.x*d.x+d.y*d.y+d.z*d.z);double th=om*atan2(n,d.w);double q=n>1e-14?sin(th)/n:om;Q g={cos(th),q*d.x,q*d.y,q*d.z};U[4*s+mu]=nrm(qm(g,U[4*s+mu]));}else U[4*s+mu]=w;}
   if(it%20==19){S=act_S();if(fabs(last-S)<1e-10)break;last=S;}}
  double pk;int px[4]={0,0,0,0};double q=charge(&pk,px);printf(" start %2d: hot action %8.2f  final %.8f  final-S(f) %+.3e  sweeps %d  Qclover %+.4f  peak %.4f at %d %d %d %d (centre %.1f)\n",k,Sh,S,S-Sf,it,q,pk,px[0],px[1],px[2],px[3],(L-1)/2.0);fflush(stdout);}
 return 0;}
