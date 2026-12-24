/* Same shift for 4D Z_2 lattice gauge theory (weight exp(beta sum_p s_p)), the gauge twin of the ordered Ising model.
   I_2(beta,n) = <S_{2n}> - 16 <S_n>, S = sum_p (1 - s_p) = d Phi_2 / d beta.   Bulk transition: beta_c = (1/2) log(1+sqrt 2) = 0.4406868.
   Heat bath, cold start (above beta_c the ordered phase dominates the large torus; the small one is checked from a hot start as well).
   args: seconds  n1 beta1 n2 beta2 ... */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
static uint64_t S[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(S[0]+S[3],23)+S[0],t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rl(S[3],45);return r;}
static inline double U(void){return((nx()>>11)+0.5)*0x1p-53;}
static void seed(uint64_t s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;uint64_t z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;S[i]=z^(z>>31);}}
static double now(void){return(double)clock()/CLOCKS_PER_SEC;}
static void run(int n,double b,double T,int hot,double*mean,double*err,long*ns){int V=n*n*n*n;signed char*u=malloc(4*V);int*up=malloc(16*V),*dn=malloc(16*V);int p[4]={1,n,n*n,n*n*n};
 for(int x=0;x<V;x++)for(int m=0;m<4;m++){int c=x/p[m]%n;up[4*x+m]=x+((c+1)%n-c)*p[m];dn[4*x+m]=x+((c+n-1)%n-c)*p[m];u[4*x+m]=hot?(U()<.5?1:-1):1;}
 double pr[13];for(int h=-6;h<=6;h++)pr[h+6]=1/(1+exp(-2*b*h));
 double t0=now();long th=0,N=0,cap=1<<24;float*z=malloc(sizeof(float)*cap);double inv=1.0/(6.0*V);
 for(;;){double t=now()-t0;if(t>T||N>=cap)break;for(int r=0;r<8;r++){double s=0;for(int x=0;x<V;x++)for(int m=0;m<4;m++){int xm=up[4*x+m],h=0;for(int k=0;k<4;k++)if(k!=m){int xk=up[4*x+k],y=dn[4*x+k],ym=up[4*y+m];h+=u[4*xm+k]*u[4*xk+m]*u[4*x+k]+u[4*ym+k]*u[4*y+m]*u[4*y+k];}
    int e=U()<pr[h+6]?1:-1;u[4*x+m]=e;}
   for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int k=m+1;k<4;k++)s+=1-u[4*x+m]*u[4*up[4*x+m]+k]*u[4*up[4*x+k]+m]*u[4*x+k];
   if(t<0.1*T)th++;else if(N<cap)z[N++]=s*inv;}}
 int B=40;long w=N/B;double q=0,mm=0;for(int j=0;j<B;j++){double s=0;for(long i=0;i<w;i++)s+=z[j*w+i];s/=w;mm+=s;q+=s*s;}mm/=B;*mean=mm;*err=sqrt((q/B-mm*mm)/(B-1));*ns=N;free(z);free(u);free(up);free(dn);}
int main(int c,char**v){double T=atof(v[1]);int np=(c-2)/2;seed(77);printf("# 4D Z2 gauge: n beta  u_n cold(err) u_n hot(err)  u_2n cold(err)  I2 +- err  sigma  sweeps\n");
 for(int i=0;i<np;i++){int n=atoi(v[2+2*i]);double b=atof(v[3+2*i]),t=T/np,a,ea,h,eh,d,ed;long N1,N2,N3;run(n,b,.3*t,0,&a,&ea,&N1);run(n,b,.3*t,1,&h,&eh,&N2);run(2*n,b,.4*t,0,&d,&ed,&N3);
  double w1=1/(ea*ea),w2=1/(eh*eh),um=(a*w1+h*w2)/(w1+w2),em=sqrt(1/(w1+w2)),f=6*pow(2*n,4),I=f*(d-um),E=f*sqrt(em*em+ed*ed);
  printf("%d %.5f  %.6f(%.6f) %.6f(%.6f)  %.6f(%.6f)  %.2f +- %.2f  %.1f  %ld %ld %ld\n",n,b,a,ea,h,eh,d,ed,I,E,I/E,N1,N2,N3);fflush(stdout);}
 return 0;}
