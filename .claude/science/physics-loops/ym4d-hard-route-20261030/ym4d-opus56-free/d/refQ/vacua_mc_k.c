/* Independent test of (5.14)/(5.3) for ALL twists g = (a,b), prefactor included:
   SU(2), thin side n = 1, base M3 x 1, M3 = 1 or 2, twist n12 = 1, n13 = a, n23 = b, n34 = k.
   log Z^{g,k}(beta) = - int_0^beta <S> dbeta' (thermodynamic integration, Metropolis),
   compared with log( 2 kappa(beta)^N / det L_0^g ), kappa = (2 pi^2)^{-3} (2 pi/beta)^{9/2}.
   The number of vacua (4) and the stabiliser ({1,-1}) enter through the prefactor 2, so it is really tested here.   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static uint64_t st[4];
static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(st[1]*5,7)*9,t=st[1]<<17;st[2]^=st[0];st[3]^=st[1];st[1]^=st[2];st[0]^=st[3];st[2]^=t;st[3]=rotl(st[3],45);return r;}
static inline double U(void){return (nxt()>>11)*0x1.0p-53;}
static double gs(void){double u=U(),v=U();return sqrt(-2*log(1-u))*cos(2*M_PI*v);}
static Q haar(void){Q q={gs(),gs(),gs(),gs()};double n=sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);q.a/=n;q.b/=n;q.c/=n;q.d/=n;return q;}
static Q small(double s){Q q={1,s*gs(),s*gs(),s*gs()};double n=sqrt(1+q.b*q.b+q.c*q.c+q.d*q.d);q.a/=n;q.b/=n;q.c/=n;q.d/=n;return q;}
static int M3,ga,gb,gk;static Q L[2][4];
/* plaquette (mu,nu) at base site x; only direction 3 moves the site */
static inline double pl(int x,int mu,int nu){int xm=(mu==2)?(x+1)%M3:x,xn=(nu==2)?(x+1)%M3:x;Q p=mul(mul(L[x][mu],L[xm][nu]),mul(cj(L[xn][mu]),cj(L[x][nu])));double e=1;
  if(mu==0&&nu==1)e=-1;
  if(mu==0&&nu==2&&x==M3-1&&ga)e=-1;
  if(mu==1&&nu==2&&x==M3-1&&gb)e=-1;
  if(mu==2&&nu==3&&x==M3-1&&gk)e=-1;      /* M4 = 1 : one base plaquette is exceptional */
  return 1-e*p.a;}
static double S(void){double s=0;for(int x=0;x<M3;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)s+=pl(x,m,n);return s;}
static double meanS(double beta,long n,double*step){ /* continues from the present state */
  double s=S(),sum=0;long acc=0,tr=0;long th=n/5;
  for(long i=-th;i<n;i++){for(int x=0;x<M3;x++)for(int m=0;m<4;m++){Q o=L[x][m];L[x][m]=mul(small(*step),o);double s1=S();tr++;
        if(s1<=s||U()<exp(-beta*(s1-s))){s=s1;acc++;}else L[x][m]=o;}
    if(i<0&&((-i)%200)==0){double r=(double)acc/tr;*step*=r>0.45?1.1:0.9;if(*step>3)*step=3;acc=tr=0;}
    if(i>=0)sum+=s;}
  /* renormalise */ for(int x=0;x<M3;x++)for(int m=0;m<4;m++){Q*q=&L[x][m];double nn=sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a/=nn;q->b/=nn;q->c/=nn;q->d/=nn;}
  return sum/n;}
static double detL0(int a,int b){ /* colours i,j,k : thin momenta (0,pi),(pi,0),(pi,pi); k4 = 0; k3 in (2 pi Z + phi)/M3 */
  double d=1;double chi[3]={a?-1:1,b?-1:1,(a^b)?-1:1};double t[3]={1,1,2};
  for(int c=0;c<3;c++)for(int j=0;j<M3;j++){double k3=(2*M_PI*j+(chi[c]<0?M_PI:0))/M3;d*=4*t[c]+4*pow(sin(k3/2),2);}
  return d;}
int main(int argc,char**argv){
  M3=atoi(argv[1]);long n=atol(argv[2]);double bmax=atof(argv[3]);int nch=atoi(argv[4]);
  int P=32; /* Gauss-Legendre by composite Simpson in s = log(1+beta/2) */
  double smax=log(1+bmax/2);double h=smax/(2*P);
  for(int kk=0;kk<2;kk++)for(int g=0;g<4;g++){ga=g&1;gb=g>>1;gk=kk;double tot=0,tot2=0;double part[3]={0,0,0};
    for(int ch=0;ch<nch;ch++){st[0]=12345+1000*g+ch;st[1]=987654321ULL*(ch+1);st[2]=55555+g;st[3]=777+M3;for(int i=0;i<50;i++)nxt();
      for(int x=0;x<M3;x++)for(int m=0;m<4;m++)L[x][m]=haar();
      double step=2;double I=0;
      for(int i=0;i<=2*P;i++){double s=i*h;double b=2*(exp(s)-1);double w=(i==0||i==2*P)?1:(i&1)?4:2;I+=w*(b+2)*meanS(b,n,&step);}
      I*=h/3;tot+=-I;tot2+=I*I;}
    double m=tot/nch,err=sqrt(fmax(0,tot2/nch-m*m)/(nch>1?nch-1:1));
    double N=M3;double lk=-3*log(2*M_PI*M_PI)+4.5*log(2*M_PI/bmax);double pred=log(2)+N*lk-log(detL0(ga,gb));
    printf("k %d M3 %d g (%d,%d) beta %.0f : log Z = %.4f +- %.4f   prediction log(2 kappa^N/det L0^g) = %.4f   difference %.4f   (det L0^g = %.1f)\n",gk,M3,ga,gb,bmax,m,err,pred,m-pred,detL0(ga,gb));fflush(stdout);}
  return 0;}
