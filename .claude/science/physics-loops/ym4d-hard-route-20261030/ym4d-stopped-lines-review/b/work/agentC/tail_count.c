/* Free lattice gauge field in D=4: size of the cut-off tail T_R in F_p = <F, dh_R> + <F, T_R>  (dF=0).
   Guide only (floating point). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static int N; static double *G;
#define IDX(a,b,c,d) ((((size_t)(((a)%N+N)%N)*N+(((b)%N+N)%N))*N+(((c)%N+N)%N))*N+(((d)%N+N)%N))
static double g(int a,int b,int c,int d){return G[IDX(a,b,c,d)];}
static void fft1(cd*a,int n,int s){ /* iterative radix 2 */
  for(int i=1,j=0;i<n;i++){int bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){cd t=a[i];a[i]=a[j];a[j]=t;}}
  for(int len=2;len<=n;len<<=1){double ang=s*2*M_PI/len;cd wl=cexp(I*ang);
    for(int i=0;i<n;i+=len){cd w=1;for(int k=0;k<len/2;k++){cd u=a[i+k],v=a[i+k+len/2]*w;a[i+k]=u+v;a[i+k+len/2]=u-v;w*=wl;}}}
}
static double chi(double t){ if(t<=0.5)return 1; if(t>=1)return 0; double u=(t-0.5)*2; return 1-u*u*u*(10-15*u+6*u*u);}
static double Rcut;
static double cut(double a,double b,double c,double d){return chi(sqrt(a*a+b*b+c*c+d*d)/Rcut);}
/* centre of plaquette p at (.5,.5,0,0) */
static double h1(int a,int b,int c,int d,int cutq){double v=g(a-1,b,c,d)-g(a,b,c,d); return cutq? v*cut(a-0.5,b,c,d):v;}
static double h0(int a,int b,int c,int d,int cutq){double v=-g(a,b-1,c,d)+g(a,b,c,d); return cutq? v*cut(a,b-0.5,c,d):v;}
static double B2(int a,int b,int c,int d,int cutq){double v=g(a,b,c+1,d)-g(a,b,c,d); return cutq? v*cut(a,b,c+0.5,d):v;}
static double B3(int a,int b,int c,int d,int cutq){double v=g(a,b,c,d+1)-g(a,b,c,d); return cutq? v*cut(a,b,c,d+0.5):v;}
/* dh components */
static void dh(int a,int b,int c,int d,int q,double*o){
  o[0]=h1(a+1,b,c,d,q)-h1(a,b,c,d,q)-h0(a,b+1,c,d,q)+h0(a,b,c,d,q);      /*01*/
  o[1]=-h0(a,b,c+1,d,q)+h0(a,b,c,d,q);                                    /*02*/
  o[2]=-h0(a,b,c,d+1,q)+h0(a,b,c,d,q);                                    /*03*/
  o[3]=-h1(a,b,c+1,d,q)+h1(a,b,c,d,q);                                    /*12*/
  o[4]=-h1(a,b,c,d+1,q)+h1(a,b,c,d,q);                                    /*13*/
  o[5]=0;}
static void dsB(int a,int b,int c,int d,int q,double*o){
  o[0]=B2(a,b,c-1,d,q)-B2(a,b,c,d,q)+B3(a,b,c,d-1,q)-B3(a,b,c,d,q);
  o[1]=-B2(a,b-1,c,d,q)+B2(a,b,c,d,q);
  o[2]=-B3(a,b-1,c,d,q)+B3(a,b,c,d,q);
  o[3]=B2(a-1,b,c,d,q)-B2(a,b,c,d,q);
  o[4]=B3(a-1,b,c,d,q)-B3(a,b,c,d,q);
  o[5]=0;}
int main(int argc,char**argv){
  N=argc>1?atoi(argv[1]):32; size_t V=(size_t)N*N*N*N;
  cd*A=malloc(V*sizeof(cd)); double*lam=malloc(N*sizeof(double));
  for(int k=0;k<N;k++)lam[k]=2-2*cos(2*M_PI*k/N);
  size_t i=0; for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int c=0;c<N;c++)for(int d=0;d<N;d++,i++){double L=lam[a]+lam[b]+lam[c]+lam[d];A[i]=(i==0)?0:1.0/L/(double)V;}
  cd*t=malloc(N*sizeof(cd));
  for(int dir=0;dir<4;dir++){size_t st=1;for(int k=0;k<3-dir;k++)st*=N;
    for(size_t base=0;base<V;base++){ if((base/st)%N)continue; for(int k=0;k<N;k++)t[k]=A[base+k*st]; fft1(t,N,1); for(int k=0;k<N;k++)A[base+k*st]=t[k];}}
  G=malloc(V*sizeof(double)); for(i=0;i<V;i++)G[i]=creal(A[i]); free(A);
  double k0[6]; dh(0,0,0,0,0,k0); double Kpp=k0[0];
  printf("N=%d G(0)=%.6f K(p,p)=%.8f\n",N,G[0],Kpp);
  printf("%5s %12s %12s %12s %12s %12s %12s | R^4-scaled: %10s %10s %10s | l1(h)/R\n","R","||T||^2","<K,T>","<gR,T>","<T,KT>","gR(p)","check","||T||^2","<K,T>","<T,KT>");
  double Rs[]={4,5,6,8,10,12,14,16,20,24,28}; int nR=sizeof(Rs)/sizeof(double);
  for(int r=0;r<nR;r++){ if(Rs[r]>N/2-2)break; Rcut=Rs[r]; int M=(int)Rcut+2;
    double T2=0,KT=0,gT=0,gp=0,l1=0,maxout=0;
    for(int a=-M;a<=M;a++)for(int b=-M;b<=M;b++)for(int c=-M;c<=M;c++)for(int d=-M;d<=M;d++){
      double x[6],y[6],k[6]; dh(a,b,c,d,1,x); dsB(a,b,c,d,1,y); dh(a,b,c,d,0,k);
      l1+=fabs(h1(a,b,c,d,1))+fabs(h0(a,b,c,d,1));
      for(int j=0;j<6;j++){ double T=-x[j]-y[j]; if(j==0&&a==0&&b==0&&c==0&&d==0){T+=1;gp=x[0];} T2+=T*T; KT+=k[j]*T; gT+=x[j]*T; }
    }
    double TKT=Kpp-gp-gT; /* exact identity up to the torus zero mode 1/V */
    double R4=pow(Rcut,4);
    printf("%5.0f %12.4e %12.4e %12.4e %12.4e %12.8f %12.3e | %10.4f %10.4f %10.4f | %8.4f\n",Rcut,T2,KT,gT,TKT,gp,KT-gT-TKT,T2*R4,KT*R4,TKT*R4,l1/Rcut);
  }
  return 0;}
