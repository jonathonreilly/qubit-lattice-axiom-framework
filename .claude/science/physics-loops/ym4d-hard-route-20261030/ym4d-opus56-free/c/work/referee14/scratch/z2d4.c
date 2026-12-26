// Z2, d=4, exact: boxes (nt;2,2,2), nt=1,2, via Walsh-Hadamard. slice directions a,b,c.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NB 24
#define SZ (1L<<NB)
static float *dummy; static double *E,*Et,*k0,*k1,*A,*B;
static void wht(double*x){for(int s=0;s<NB;s++){long h=1L<<s;for(long i=0;i<SZ;i+=2*h)for(long j=i;j<i+h;j++){double u=x[j],v=x[j+h];x[j]=u+v;x[j+h]=u-v;}}}
static inline int L(int mu,int s){return 3*s+mu;} // site s bits: a=1,b=2,c=4
static unsigned pmask[3][8];static int npl[3][2]={{0,1},{0,2},{1,2}};
static void masks(void){for(int p=0;p<3;p++)for(int s=0;s<8;s++){int m=npl[p][0],n=npl[p][1];pmask[p][s]=(1u<<L(m,s))^(1u<<L(n,s^(1<<m)))^(1u<<L(m,s^(1<<n)))^(1u<<L(n,s));}}
typedef struct{double Z1,Z2,Zi1,Zi2,Zc1,Zc2,W1,W2,C1,C2;}R; // bi[3]: ab,ac,bc ; bt[3]: ta,tb,tc
static R run(const double*bi,const double*bt,int full){R r;memset(&r,0,sizeof r);
  double wf[3];for(int p=0;p<3;p++)wf[p]=exp(-2*bi[p]);
  unsigned WL=pmask[0][0];unsigned CH=0;for(int y=0;y<2;y++)for(int x=0;x<2;x++)CH^=1u<<L(0,x+2*y); // chi_a(y=0)chi_a(y=1): lines along a at b=0,1 (c=0)
  unsigned cs=0;for(int b=0;b<2;b++)for(int c=0;c<2;c++)cs|=1u<<L(0,0+2*b+4*c); // links a at x_a=0
  for(long U=0;U<SZ;U++){int cnt[3]={0,0,0};for(int p=0;p<3;p++)for(int s=0;s<8;s++)cnt[p]+=__builtin_parity((unsigned)U&pmask[p][s]);
    double e=pow(wf[0],0)*1;static double pw[3][9];if(U==0)for(int p=0;p<3;p++){pw[p][0]=1;for(int i=1;i<9;i++)pw[p][i]=pw[p][i-1]*wf[p];}
    E[U]=pw[0][cnt[0]]*pw[1][cnt[1]]*pw[2][cnt[2]];int c=cnt[0];for(int z=0;z<2;z++){int q=__builtin_parity((unsigned)U&pmask[0][4*z]);c+=1-2*q;}Et[U]=pw[0][c]*pw[1][cnt[1]]*pw[2][cnt[2]];}
  // k(W)=prod w ; ktilde = gauge average
  double wt_[3];for(int m=0;m<3;m++)wt_[m]=exp(-2*bt[m]);unsigned gm[8];for(int s=0;s<8;s++){gm[s]=0;for(int m=0;m<3;m++)gm[s]^=(1u<<L(m,s))^(1u<<L(m,s^(1<<m)));}
  unsigned mk[3]={0,0,0};for(int m=0;m<3;m++)for(int s=0;s<8;s++)mk[m]|=1u<<L(m,s);double pw2[3][9];for(int m=0;m<3;m++){pw2[m][0]=1;for(int i=1;i<9;i++)pw2[m][i]=pw2[m][i-1]*wt_[m];}
  #define KK(W) (pw2[0][__builtin_popcount((W)&mk[0])]*pw2[1][__builtin_popcount((W)&mk[1])]*pw2[2][__builtin_popcount((W)&mk[2])])
  unsigned gs[128];for(int g=0;g<128;g++){gs[g]=0;for(int s=0;s<7;s++)if(g>>s&1)gs[g]^=gm[s];}
  double kt0=0,ktc=0;for(int g=0;g<128;g++){kt0+=KK(gs[g]);ktc+=KK(gs[g]^cs);}kt0/=128;ktc/=128;
  double s0=0,si=0,sw=0,sc=0;for(long U=0;U<SZ;U++){s0+=E[U];si+=Et[U];sw+=E[U]*(1-2*__builtin_parity((unsigned)U&WL));sc+=E[U]*(1-2*__builtin_parity((unsigned)U&CH));}
  r.Z1=kt0*s0/SZ;r.Zi1=kt0*si/SZ;r.Zc1=ktc*s0/SZ;r.W1=sw/s0;r.C1=sc/s0; if(!full)return r;
  for(long W=0;W<SZ;W++)k0[W]=KK((unsigned)W);
  memcpy(k1,k0,SZ*8);for(int s=0;s<7;s++){for(long W=0;W<SZ;W++){long V=W^gm[s];if(W<V){double m=0.5*(k1[W]+k1[V]);k1[W]=k1[V]=m;}}} // gauge average
  // autocorrelations: C(W)=sum_U f(U)E(U^W)
  memcpy(A,E,SZ*8);wht(A);
  // pairs: (E,E),(Et,Et),(W E,E),(CH E,E)
  for(int q=0;q<4;q++){if(q==0){for(long i=0;i<SZ;i++)B[i]=A[i]*A[i];}
    else if(q==1){memcpy(B,Et,SZ*8);wht(B);for(long i=0;i<SZ;i++)B[i]*=B[i];}
    else{unsigned M=q==2?WL:CH;for(long i=0;i<SZ;i++)B[i]=A[i^M]*A[i];} // multiplication by character = shift
    wht(B);double s=0,t=0;for(long W=0;W<SZ;W++){s+=B[W]*k0[W]*k1[W];if(q==0)t+=B[W]*k0[W]*k1[W^cs];}
    s/=(double)SZ*(double)SZ*(double)SZ;t/=(double)SZ*(double)SZ*(double)SZ;if(q==0){r.Z2=s;r.Zc2=t;}if(q==1)r.Zi2=s;if(q==2)r.W2=s/r.Z2;if(q==3)r.C2=s/r.Z2;}
  return r;}
static double rnd(){return rand()/(RAND_MAX+1.0);}
int main(int c,char**v){srand(atoi(v[1]));int nt=atoi(v[2]);double lo=atof(v[3]),hi=atof(v[4]);E=malloc(SZ*8);Et=malloc(SZ*8);k0=malloc(SZ*8);k1=malloc(SZ*8);A=malloc(SZ*8);B=malloc(SZ*8);masks();
  double cons=0,ra=0,rb=0,tw=0,wl=0,cr=0,emin=1e9;int pass=0;
  for(int t=0;t<nt;t++){double sc=lo*exp(rnd()*log(hi/lo));double b[4][4];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)b[i][j]=b[j][i]=sc*exp(1.0*(rnd()-0.5)*2);
    double lz2=0,eps=-1;R r3;for(int i=3;i>=0;i--){int a=-1,bb=-1,cc=-1;for(int j=0;j<4;j++)if(j!=i){if(a<0)a=j;else if(bb<0)bb=j;else cc=j;}
      if(i==0){a=1;bb=2;cc=3;}
      double bi[3]={b[a][bb],b[a][cc],b[bb][cc]},bt[3]={b[i][a],b[i][bb],b[i][cc]};R r=run(bi,bt,i==3||i==0);
      if(i==3){r3=r;lz2=log(r.Z2);} // slice (0,1,2): twist (0,1) in the slice
      if(i==0){double e=fabs(r.Z2/r3.Z2-1);if(e>cons)cons=e;e=fabs(r.Zc2/r3.Zi2-1);if(e>cons)cons=e;} // C_1 insertion with time 0
      double e=2*log(r.Z1)-lz2;if(e>eps)eps=e;}
    double o1=(r3.Z1-r3.Zi1)/(2*r3.Z1),o2=(r3.Z2-r3.Zi2)/(2*r3.Z2);
    if(o1>1e-9){ra=fmax(ra,r3.C1/(2*sqrt(o1)));rb=fmax(rb,r3.W1/(sqrt(2)*pow(o1,.25)));}if(o2>1e-9){ra=fmax(ra,r3.C2/(2*sqrt(o2)));rb=fmax(rb,r3.W2/(sqrt(2)*pow(o2,.25)));}
    if(eps<emin)emin=eps;if(eps<=0.01){pass++;double q=50*eps;tw=fmax(tw,log(r3.Z2/r3.Zi2)/(0.03*q*q));wl=fmax(wl,r3.W2/(3*sqrt(q)));cr=fmax(cr,r3.C2/(2*q));}
    if(nt<=6)printf("  eps %.4g o(2,2,2,2)=%.3g W=%.3g c_1=%.3g\n",eps,o2,r3.W2,r3.C2);}
  printf("d=4 Z2: trials %d consistency %.1e | C5a %.3f C5b %.3f | min eps %.3g passed %d: twist/bound %.3g W/bound %.3g c_R/bound %.3g\n",nt,cons,ra,rb,emin,pass,tw,wl,cr);return 0;}
