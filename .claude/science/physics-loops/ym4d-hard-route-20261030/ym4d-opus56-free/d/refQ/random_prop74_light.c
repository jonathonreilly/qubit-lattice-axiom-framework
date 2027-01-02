/* Try to violate Proposition 7.4 (and the inequalities in its proof) with random interacting two-frame models.
   Spin model on the base torus: site state = (sigma, tau), sigma = charge variable of Z/2, tau in {0,1} NEUTRAL,
   Z^g(M3,M4) = Tr T_3^{M3} C^g ; T_3 = D^{1/2} (W3 x ... x W3) D^{1/2} >= 0, T_4^g likewise with the twisted closing bond.
   W3, W4 are positive definite, entrywise > 0, invariant under the flip.  Neutral states may be lighter than charged ones,
   so the term 16 N(M,2M) in u is really used.   Hill climbing maximises  R = (-log u / M) / (true neutral gap), must stay <= 1. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s0=88172645463325252ULL;static double U(void){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (s0>>11)*0x1.0p-53;}
static double gs(void){return sqrt(-2*log(1-U()))*cos(2*M_PI*U());}
static void tred(double*a,int n,double*d,double*e){for(int i=n-1;i>0;i--){int l=i-1;double h=0,scale=0;if(l>0){for(int k=0;k<=l;k++)scale+=fabs(a[i*n+k]);if(scale==0)e[i]=a[i*n+l];else{for(int k=0;k<=l;k++){a[i*n+k]/=scale;h+=a[i*n+k]*a[i*n+k];}double f=a[i*n+l],g=f>=0?-sqrt(h):sqrt(h);e[i]=scale*g;h-=f*g;a[i*n+l]=f-g;f=0;for(int j=0;j<=l;j++){g=0;for(int k=0;k<=j;k++)g+=a[j*n+k]*a[i*n+k];for(int k=j+1;k<=l;k++)g+=a[k*n+j]*a[i*n+k];e[j]=g/h;f+=e[j]*a[i*n+j];}double hh=f/(h+h);for(int j=0;j<=l;j++){f=a[i*n+j];e[j]=g=e[j]-hh*f;for(int k=0;k<=j;k++)a[j*n+k]-=(f*e[k]+g*a[i*n+k]);}}}else e[i]=a[i*n+l];d[i]=h;}e[0]=0;for(int i=0;i<n;i++)d[i]=a[i*n+i];}
static void tqli(double*d,double*e,int n){for(int i=1;i<n;i++)e[i-1]=e[i];e[n-1]=0;for(int l=0;l<n;l++){int it=0,m;do{for(m=l;m<n-1;m++){double dd=fabs(d[m])+fabs(d[m+1]);if(fabs(e[m])<=1e-17*dd)break;}if(m!=l){if(it++==100)break;double g=(d[l+1]-d[l])/(2*e[l]),r=hypot(g,1);g=d[m]-d[l]+e[l]/(g+(g>=0?fabs(r):-fabs(r)));double s=1,c=1,p=0;int i;for(i=m-1;i>=l;i--){double f=s*e[i],b=c*e[i];e[i+1]=(r=hypot(f,g));if(r==0){d[i+1]-=p;e[m]=0;break;}s=f/r;c=g/r;g=d[i+1]-p;r=(d[i]-g)*s+2*c*b;d[i+1]=g+(p=s*r);g=c*r-b;}if(r==0&&i>=l)continue;d[l]-=p;e[l]=g;e[m]=0;}}while(m!=l);}}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?1:x>y?-1:0;}
/* parameters: for each of W3,W4: even block A (2x2, tau), odd block B (2x2), by Cholesky; site weight */
typedef struct{double p[14];}Par;
static double W3[4][4],W4[4][4],site[4];
static double sg(double x){return 1/(1+exp(-x));}
static int build(const Par*P){ /* state = sigma + 2 tau ; eigenvalue ratios of the blocks are in (0,LM) */
  const double LM=0.6;
  for(int w=0;w<2;w++){const double*p=P->p+6*w;double ph=0.15+1.27*sg(p[0]);double c=cos(ph),s=sin(ph),ln=LM*sg(p[1]);
    double A[2][2]={{c*c+ln*s*s,c*s-ln*s*c},{c*s-ln*s*c,s*s+ln*c*c}};
    double q=p[2],cc=cos(q),ss=sin(q),l1=LM*sg(p[3]),l2=LM*sg(p[4]);double B[2][2]={{l1*cc*cc+l2*ss*ss,(l1-l2)*cc*ss},{(l1-l2)*cc*ss,l1*ss*ss+l2*cc*cc}};
    for(int a=0;a<4;a++)for(int t=0;t<4;t++){double v=0.5*(A[a>>1][t>>1]+(((a^t)&1)?-1:1)*B[a>>1][t>>1]);if(v<=1e-9)return 0;(w?W4:W3)[a][t]=v;}}
  for(int a=0;a<4;a++)site[a]=exp(P->p[12]*(a>>1));return 1;}
/* spectrum of the slice operator on L sites: K = Wk (time) , space bonds Ws, twist = flip in the last space bond */
static void spec(int L,double Wk[4][4],double Ws[4][4],int tw,double**ev,int*n2){
  int N=1<<(2*L);double*D=malloc(N*sizeof(double));for(int s=0;s<N;s++){double v=1;for(int x=0;x<L;x++){int a=(s>>(2*x))&3,b=(s>>(2*((x+1)%L)))&3;if(tw&&x==L-1)b^=1;v*=Ws[a][b]*site[a];}D[s]=sqrt(v);}
  int half=N/2;int*rep=malloc(half*sizeof(int));int fl=0;for(int x=0;x<L;x++)fl|=1<<(2*x);int m=0;for(int s=0;s<N;s++)if(!(s&1))rep[m++]=s;
  for(int c=0;c<2;c++){double*A=malloc((size_t)half*half*sizeof(double));
    for(int i=0;i<half;i++)for(int j=0;j<=i;j++){int s=rep[i],t=rep[j],t2=t^fl;double k=1,k2=1;for(int x=0;x<L;x++){k*=Wk[(s>>(2*x))&3][(t>>(2*x))&3];k2*=Wk[(s>>(2*x))&3][(t2>>(2*x))&3];}
      double v=D[s]*(k*D[t]+(c?-1:1)*k2*D[t2]);A[i*half+j]=A[j*half+i]=v;}
    double*d=malloc(half*sizeof(double)),*e=malloc(half*sizeof(double));tred(A,half,d,e);tqli(d,e,half);qsort(d,half,sizeof(double),cmp);ev[c]=d;free(e);free(A);}
  *n2=half;free(D);free(rep);}
static double Tr(double*d,int n,int p,double l){double s=0;for(int i=n-1;i>=0;i--)s+=pow(d[i]/l,p);return s;}
static long tested=0,bad=0;static double Lmaxw=0;
static void chk(double x,double y,const char*w,int M){tested++;if(x>y*(1+1e-9)+1e-11){bad++;if(bad<20)printf("VIOLATION %s M=%d: %.6e > %.6e\n",w,M,x,y);}}
static double eval(const Par*P,int M,int M4max,int full,double*info){
  if(!build(P))return -1;double*e[9][2];int n[9];int need[9]={0};need[M]=need[2*M]=1;for(int L=2*M;L<=M4max;L++)need[L]=1;
  for(int L=1;L<=M4max;L++)if(need[L])spec(L,W3,W4,0,e[L],&n[L]);
  double R=-1;
  #define F(a,L) ((a)*log(e[L][0][0])+log(Tr(e[L][0],n[L],a,e[L][0][0])+Tr(e[L][1],n[L],a,e[L][0][0])))
  double Phi=4*F(M,M)-F(2*M,2*M);
  if(Phi>1e-6&&Phi<=0.02){double th=13*Phi,l=e[2*M][0][0];if(-log(e[2*M][0][1]/l)>-log(e[2*M][1][0]/l)){for(int L=1;L<=M4max;L++)if(need[L]){free(e[L][0]);free(e[L][1]);}return -3;}double N=Tr(e[2*M][0]+1,n[2*M]-1,M,l),Kc=Tr(e[2*M][1],n[2*M],M,l);double u=fmax(th*th,16*N);
    chk(N+Kc,0.052*th,"N+K",M);
    for(int L=2*M;L<=M4max;L++){double gap=-log(e[L][0][1]/e[L][0][0]);if(gap>24)continue;double b=-log(u)/M;chk(b,gap,"conclusion",M);if(b/gap>R)R=b/gap;
      double NN=Tr(e[L][0]+1,n[L]-1,M,e[L][0][0]);if(L<=4*M)chk(NN,0.2*u,"N(M,M4)<=0.2u",M);}
    if(M4max>=4*M){double r=exp(M*(2*log(l)-log(e[4*M][0][0])));double N2=Tr(e[4*M][0]+1,n[4*M]-1,M,e[4*M][0][0]);chk(1+N2,r*((1+N)*(1+N)+Kc*Kc),"one step",M);chk(N2,2.02*N+0.03*th*th,"2.02N+0.03Th",M);chk(log(r),th*th/39,"r",M);}
    if(full){ /* frames: compare with T_4^g traces */
      for(int g=0;g<2;g++){double*f[2];int nf;spec(M,W4,W3,g,f,&nf);for(int L=2*M;L<=2*M;L++){double a=Tr(f[0],nf,L,1)+Tr(f[1],nf,L,1);double b=Tr(e[L][0],n[L],M,1)+(g?-1:1)*Tr(e[L][1],n[L],M,1);Lmaxw=fmax(Lmaxw,fabs(a/b-1));}free(f[0]);free(f[1]);}}
    if(info){info[0]=Phi;info[1]=16*N/(th*th);info[2]=-log(e[2*M][0][1]/l);info[3]=-log(e[2*M][1][0]/l);}
  } else R=-2-fabs(Phi);
  for(int L=1;L<=M4max;L++)if(need[L]){free(e[L][0]);free(e[L][1]);}
  return R;}
int main(void){
  for(int M=1;M<=2;M++){int M4max=M==1?4:5;double best=0;double bi[4]={0};int starts=M==1?400:60,steps=M==1?300:120;int ok=0;double lightneutral=0;
    for(int st=0;st<starts;st++){Par P;double cur=-9;
      for(int t=0;t<3000&&cur<0;t++){double sc=0.05+1.2*U();for(int i=0;i<14;i++)P.p[i]=sc*gs();{double z=U()*7;int m=(int)(3*U());P.p[1]-=0.4*z;P.p[3]-=1.5*z;P.p[4]-=1.5*z;P.p[7]-=z*U();P.p[9]-=z*U();P.p[10]-=z*U();}cur=eval(&P,M,2*M,0,NULL);}
      if(cur<0)continue;ok++;double stp=0.15;double inf[4];
      for(int k=0;k<steps;k++){Par Q=P;for(int i=0;i<14;i++)Q.p[i]+=stp*gs()*(U()<0.4);double v=eval(&Q,M,2*M,0,NULL);if(v>cur){cur=v;P=Q;stp*=1.2;}else stp*=0.97;if(stp<1e-3)stp=0.1;}
      double v=eval(&P,M,M4max,1,inf);if(inf[2]<inf[3])lightneutral++;
      if(v>best){best=v;memcpy(bi,inf,sizeof bi);}}
    printf("M = %d : %d starts with Phi <= 1/50, base sides M4 = %d..%d ; largest (-log u/M)/(true neutral gap) = %.4f  [Phi %.2e, 16N/theta^2 %.2f, neutral gap %.3f, charged gap %.3f]; final points with a neutral state lighter than all charged ones: %.0f\n",M,ok,2*M,M4max,best,bi[0],bi[1],bi[2],bi[3],lightneutral);fflush(stdout);}
  printf("inequalities tested %ld, violated %ld ; frames 3 and 4 agree to %.1e\n",tested,bad,Lmaxw);return 0;}
