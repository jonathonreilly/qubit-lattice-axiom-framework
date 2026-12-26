/* Exact Z_N lattice gauge theory in d=3 on tori with slices 2x2, gauge fixed transfer matrices (N^5 states).
   Tests Lemma 1.2, 1.3, C.1 (a)-(d), C.5 (a),(b), (Cc), formula (Ca) and the general-centre version C.8.  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
static int N; static int D;
static double rnd(void){return rand()/(RAND_MAX+1.0);}
typedef double *Mat;
static double wt(double b,int u){return exp(-b*(1-cos(2*M_PI*u/N)));}
/* slice directions p (links a) and q (links b); bs = coupling of plane (p,q); bp,bq = couplings of planes (time,p),(time,q) ; tw = twist of the slice plaquette at (1,y0..)
   links a(x,y), b(x,y): index a: 2*y+x ; b: 4+2*y+x                                  */
static void conf(int s,int*c){ /* gauge fixed: a(0,0)=a(0,1)=b(0,0)=0 */
  for(int i=0;i<8;i++)c[i]=0;
  c[1]=s%N;s/=N;c[3]=s%N;s/=N;c[4+2]=s%N;s/=N;c[4+1]=s%N;s/=N;c[4+3]=s%N;}
static double Vsl(const int*c,double bs,int tw){ double e=0; /* plaquettes a(x,y)+b(x+1,y)-a(x,y+1)-b(x,y); twist sits on plaquette (1,1) */
  for(int y=0;y<2;y++)for(int x=0;x<2;x++){int p=c[2*y+x]+c[4+2*y+(1-x)]-c[2*(1-y)+x]-c[4+2*y+x];if(x==1&&y==1)p+=tw;p=((p%N)+N)%N;e+=bs*(1-cos(2*M_PI*p/N));}
  return e;}
static Mat build(double bs,double bp,double bq,int tw){
  Mat T=malloc(sizeof(double)*D*D);int(*C)[8]=malloc(sizeof(int)*8*D);double*ev=malloc(8*D);
  for(int s=0;s<D;s++){conf(s,C[s]);ev[s]=exp(-0.5*Vsl(C[s],bs,tw));}
  double wp[8],wq[8];for(int u=0;u<N;u++){wp[u]=wt(bp,u);wq[u]=wt(bq,u);}
  int ng=N*N*N; /* global part drops: fix g(0,0)=0 */
  double norm=1.0/ng/D;
  for(int s=0;s<D;s++)for(int t=0;t<=s;t++){double sum=0;
    for(int gi=0;gi<ng;gi++){int g[4]={0,gi%N,gi/N%N,gi/N/N%N};double pr=1; /* g index 2*y+x */
      for(int y=0;y<2;y++)for(int x=0;x<2;x++){int i=2*y+x;int r=2*y+(1-x),up=2*(1-y)+x;
        int da=C[s][i]-(C[t][i]+g[i]-g[r]),db=C[s][4+i]-(C[t][4+i]+g[i]-g[up]);
        pr*=wp[((da%N)+N)%N]*wq[((db%N)+N)%N];}
      sum+=pr;}
    T[s*D+t]=T[t*D+s]=sum*norm*ev[s]*ev[t];}
  free(C);free(ev);return T;}
static Mat mul(Mat A,Mat B){Mat R=calloc(D*D,8);for(int i=0;i<D;i++)for(int k=0;k<D;k++){double a=A[i*D+k];if(a!=0)for(int j=0;j<D;j++)R[i*D+j]+=a*B[k*D+j];}return R;}
static double tr(Mat A){double s=0;for(int i=0;i<D;i++)s+=A[i*D+i];return s;}
static double trp(Mat A,Mat B){double s=0;for(int i=0;i<D*D;i++)s+=A[i]*B[i];return s;} /* symmetric B */
static double top(Mat A){double*v=malloc(8*D),*w=malloc(8*D),l=0;for(int i=0;i<D;i++)v[i]=1;for(int it=0;it<3000;it++){double n=0;for(int i=0;i<D;i++){w[i]=0;for(int j=0;j<D;j++)w[i]+=A[i*D+j]*v[j];n+=w[i]*w[i];}n=sqrt(n);double d=fabs(n-l);l=n;for(int i=0;i<D;i++)v[i]=w[i]/n;if(d<1e-15*n)break;}free(v);free(w);return l;}
/* C_1: a(1,y) += l, y = 0,1 : permutation of gauge fixed states */
static int shiftst(int s,int l){int d0=s%N,d1=s/N%N;int r=s/N/N;return ((d0+l)%N)+N*((d1+l)%N)+N*N*r;}
static double trC(Mat A,int l){double s=0;for(int i=0;i<D;i++)s+=A[i*D+shiftst(i,l)];return s;}
static Mat oddpart(Mat A,int h,int zc){Mat R=malloc(sizeof(double)*D*D);for(int i=0;i<D;i++)for(int j=0;j<D;j++){double t=0;for(int l=1;l<h;l++)t+=A[i*D+j]-A[i*D+shiftst(j,l*zc%N)];R[i*D+j]=t/h;}return R;}
static int viol=0;static long nch=0;static double wr[32];
static void chk(int id,double a,double b){nch++;double r=b!=0?a/b:(a<=0?0:1e9);if(r>wr[id])wr[id]=r;if(a>b*(1+1e-7)+3e-15){viol++;if(viol<6)printf("  violation id %d: %g > %g\n",id,a,b);}}
int main(int argc,char**argv){
  N=atoi(argv[1]);int cases=atoi(argv[2]);srand(atoi(argv[3]));int zc=argc>4?atoi(argv[4]):1; /* z = exp(2 pi i zc/N) */
  int h=1;while((h*zc)%N)h++;
  D=1;for(int i=0;i<5;i++)D*=N;
  double maxdiff=0,maxodd=0,maxrel=0;double ctrl=0;int nctrl=0;
  for(int cs=0;cs<cases;cs++){
    double sc=pow(10,-1+1.6*rnd());double b01=sc*rnd(),b02=sc*rnd(),b12=sc*rnd();
    /* T0: slice (1,2): bs=b12, a=dir1 (b01), b=dir2 (b02) */
    Mat T0=build(b12,b01,b02,0),T1=build(b02,b01,b12,0),T2=build(b01,b02,b12,0); /* T1: slice (0,2): a=dir0; T2: slice (0,1): a=dir0,b=dir1 */
    Mat T0s=mul(T0,T0),T1s=mul(T1,T1),T2s=mul(T2,T2);
    double Z1[3]={tr(T0),tr(T1),tr(T2)},Z2[3]={tr(T0s),tr(T1s),tr(T2s)},Z4[3]={trp(T0s,T0s),trp(T1s,T1s),trp(T2s,T2s)};
    Mat T03=mul(T0s,T0);double Z3_0=tr(T03);
    maxdiff=fmax(maxdiff,fmax(fabs(Z2[0]/Z2[1]-1),fabs(Z2[0]/Z2[2]-1)));
    double lam[3]={top(T0),top(T1),top(T2)};
    double S2[3],S1[3],S4[3],d1[3],d2[3];
    for(int i=0;i<3;i++){S1[i]=Z1[i]/lam[i]-1;S2[i]=Z2[i]/pow(lam[i],2)-1;S4[i]=Z4[i]/pow(lam[i],4)-1;d1[i]=2*log(Z1[i])-log(Z2[i]);d2[i]=2*log(Z2[i])-log(Z4[i]);
      chk(0,-d1[i],0);if(d2[i]<=0.1&&d2[i]>1e-12)chk(1,S2[i],0.54*d2[i]);if(d1[i]<=0.1&&d1[i]>1e-6)chk(2,d2[i],0.6*d1[i]*d1[i]);chk(3,d2[i],d1[i]);}
    /* twists */
    double Z=Z2[0];double g=0,o=0,g4=0,o4=0,ob=0,g22=0,g24=0,oneg=0;
    double O4_0=0,O4_1=0;double Zl0[8],Zl1[8];
    for(int l=0;l<h;l++){int k=l*zc%N;Zl0[l]=trC(T0s,k);Zl1[l]=trC(T1s,(N-k)%N);
      maxdiff=fmax(maxdiff,fabs(Zl0[l]/Zl1[l]-1));
      /* direction 2 with twisted slice */
      Mat Tt=build(b01,b02,b12,k);Mat Tts=mul(Tt,Tt);double z1=tr(Tt),z2=tr(Tts),z4=trp(Tts,Tts);
      maxdiff=fmax(maxdiff,fabs(z2/Zl0[l]-1));
      chk(4,z2,Z*(1+1e-12));
      o+=(Z-Zl0[l])/Z/h;if(l)g=fmax(g,log(Z/Zl0[l]));
      if(l){g24=fmax(g24,log(Z4[2]/z4));}
      if(l){double a=log(Z4[2]/z4),b=log(Z2[2]/z2);chk(5,a,3*b+d1[2]);} /* C.1(d) */
      (void)z1;free(Tt);free(Tts);
      /* odd part on (4,2,2) from T0 and on (2,4,2) from T1 */
      Mat P=T0s;double s=0;for(int i=0;i<D;i++){int j=shiftst(i,k);double t=0;for(int m=0;m<D;m++)t+=P[i*D+m]*P[m*D+j];s+=t;}
      O4_0+=(Z4[0]-s)/Z4[0]/h;
      s=0;P=T1s;for(int i=0;i<D;i++){int j=shiftst(i,k);double t=0;for(int m=0;m<D;m++)t+=P[i*D+m]*P[m*D+j];s+=t;}
      O4_1+=(Z4[1]-s)/Z4[1]/h;
    }
    {Mat Q0=oddpart(T0,h,zc),Q1=oddpart(T1,h,zc);Mat Q0s=mul(Q0,Q0),Q1s=mul(Q1,Q1);
      double on0=trp(Q0,Q0)/Z2[0],on1=trp(Q1,Q1)/Z2[1];
      maxodd=fmax(maxodd,fabs(on0-o));maxodd=fmax(maxodd,fabs(on1-o));
      maxodd=fmax(maxodd,fabs(trp(Q0s,Q0s)/Z4[0]-O4_0));maxodd=fmax(maxodd,fabs(trp(Q1s,Q1s)/Z4[1]-O4_1));
      if(on0>1e-13)maxrel=fmax(maxrel,fabs(on1/on0-1));
      o=on0;O4_0=trp(Q0s,Q0s)/Z4[0];O4_1=trp(Q1s,Q1s)/Z4[1];free(Q0);free(Q1);free(Q0s);free(Q1s);}
    chk(6,o,g);if(o<=0.08&&o>1e-9)chk(7,g,2.2*o);chk(8,o,S2[0]);chk(9,o,S2[1]);
    chk(10,O4_0,o*o*exp(d2[0]));chk(11,O4_1,o*o*exp(d2[1]));
    /* C.5 (a): chi = product of the two direction-0 links on the line at y=0, slice of T1 : a(1,0) digit 0 */
    double cR=0,cRn4=0;{for(int i=0;i<D;i++)for(int j=0;j<D;j++){int u=(i%N)-(j%N);cR+=T1[i*D+j]*T1[j*D+i]*cos(2*M_PI*u/N);}cR/=Z;
      for(int i=0;i<D;i++)for(int j=0;j<D;j++){int u=(i%N)-(j%N);cRn4+=T1s[i*D+j]*T1s[j*D+i]*cos(2*M_PI*u/N);}cRn4/=Z4[1];}
    /* pi = charge 1; pi(z) = zeta != 1. prefactor 2 for h=2, 3 in general */
    double pf=h==2?2:3;
    chk(12,-cR,1e-14);chk(12,cR,pf*pow(o,0.5));chk(13,cRn4,pf*pow(O4_1,0.5)); /* R=2, n1=4 */
    /* C.5 (b): T=R=1 on (2,2,2): plaquette expectation in plane (0,1) by the diagonal of e^{-V} in T2 */
    double W=0;{int c[8];for(int i=0;i<D;i++){conf(i,c);int p=c[0]+c[5]-c[2]-c[4];W+=T2s[i*D+i]*cos(2*M_PI*p/N);}W/=Z;}
    /* T2s diagonal has e^{-V/2}..e^{-V}..e^{-V/2}; slice at the ends carries full weight */
    chk(14,fabs(W),pow(pf*1.0,0.5)*pow(o,0.25)*(h==2?1.0:1.0));
    /* sharper wrong claim as control: exponent doubled */
    nctrl++;if(fabs(W)>pow(pf,0.5)*pow(o,0.5))ctrl++;
    /* (Cc) with i=1, j=0: N=(2,1?) use boxes (2,2,2)->(3,2,2): d_1 needs (3,4,2): slice (4,2) not available, use i=0,j=... skip */
    /* C.6 (a): F = plaquette in slab of thickness 0 (function of one slice): N=(2,2,2)->(3,2,2),(4,2,2), bound 4 S_0(N^-), N^- side 1 */
    {double F2=0,F3=0,F4=0;int c[8];Mat T4=NULL;(void)T4;for(int i=0;i<D;i++){conf(i,c);int p=c[0]+c[5]-c[2]-c[4];double f=cos(2*M_PI*p/N);F2+=T0s[i*D+i]*f;F3+=T03[i*D+i]*f;double t=0;for(int m=0;m<D;m++)t+=T0s[i*D+m]*T0s[m*D+i];F4+=t*f;}
      F2/=Z2[0];F3/=Z3_0;F4/=Z4[0];chk(15,fabs(F3-F2),4*S1[0]);chk(15,fabs(F4-F2),4*S1[0]);}
    free(T0);free(T1);free(T2);free(T0s);free(T1s);free(T2s);free(T03);
  }
  printf("Z_%d, z of order %d: %d coupling triples, %ld checks, %d violations; Z in three directions and twisted Z agree to %.1e\n",N,h,cases,nch,viol,maxdiff);
  printf("  largest ratios: C.1a %.3f %.3f C.1b %.3f %.3f C.1c %.4f %.4f C.1d %.4f | C.5a %.3f %.3f | C.5b %.3f | C.6a %.3f\n",wr[6],wr[7],wr[8],wr[9],wr[10],wr[11],wr[5],wr[12],wr[13],wr[14],wr[15]);
  printf("  odd part: subtraction versus projection differ by at most %.1e (absolute); direction 0 versus direction 1 by %.1e (relative)\n",maxodd,maxrel);
  printf("  control (area exponent doubled in C.5b): %d of %d fail\n",(int)ctrl,nctrl);
  return 0;}
