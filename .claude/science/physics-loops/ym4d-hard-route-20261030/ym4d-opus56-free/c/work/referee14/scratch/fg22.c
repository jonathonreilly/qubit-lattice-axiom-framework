// d=3, slice 2x2, finite nonabelian group (order 8): boxes (nt;2,2), nt=1,2, all entries of T by contraction of the 4-cycle of gauge rotations
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
typedef double complex cd;
static int g=8,mul[8][8],inv_[8],zc;static cd rep[8][2][2];static double rch[8];
static void order8(int quat){cd A[2][2],B[2][2];if(quat){A[0][0]=I;A[0][1]=0;A[1][0]=0;A[1][1]=-I;B[0][0]=0;B[0][1]=1;B[1][0]=-1;B[1][1]=0;}
  else{A[0][0]=0;A[0][1]=-1;A[1][0]=1;A[1][1]=0;B[0][0]=1;B[0][1]=0;B[1][0]=0;B[1][1]=-1;}
  cd P[2][2]={{1,0},{0,1}};for(int k=0;k<4;k++){for(int e=0;e<2;e++)for(int i=0;i<2;i++)for(int j=0;j<2;j++)rep[k+4*e][i][j]=e?P[i][0]*B[0][j]+P[i][1]*B[1][j]:P[i][j];
    cd Q[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)Q[i][j]=P[i][0]*A[0][j]+P[i][1]*A[1][j];memcpy(P,Q,sizeof P);}
  for(int a=0;a<8;a++)for(int b=0;b<8;b++){cd Q[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)Q[i][j]=rep[a][i][0]*rep[b][0][j]+rep[a][i][1]*rep[b][1][j];
    int f=-1;for(int c=0;c<8;c++){double s=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)s+=cabs(Q[i][j]-rep[c][i][j]);if(s<1e-9)f=c;}mul[a][b]=f;}
  for(int c=0;c<8;c++)if(cabs(rep[c][0][0]+1)+cabs(rep[c][1][1]+1)+cabs(rep[c][0][1])<1e-9)zc=c;
  for(int a=0;a<8;a++){for(int b=0;b<8;b++)if(mul[a][b]==0)inv_[a]=b;rch[a]=creal(rep[a][0][0]+rep[a][1][1])/2;}}
// sites 0=(0,0),1=(1,0),2=(0,1),3=(1,1). links: a0:0->1 a1:1->0 a2:2->3 a3:3->2 ; b0:0->2 b1:1->3 b2:2->0 b3:3->1. tree a0=b0=b1=1. free: a1,a2,a3,b2,b3
static double wa[8],wb[8],wi[8];
// matrix of a pair of links: F(gx,gy)= w(U1 (gx V1 gy^-1)^-1) w(U2 (gy V2 gx^-1)^-1)
static void pairm(const double*w,int U1,int V1,int U2,int V2,double*F){for(int x=0;x<8;x++)for(int y=0;y<8;y++)F[8*x+y]=w[mul[U1][inv_[mul[mul[x][V1]][inv_[y]]]]]*w[mul[U2][inv_[mul[mul[y][V2]][inv_[x]]]]];}
static void m8(const double*A,const double*B,double*C){for(int i=0;i<8;i++)for(int j=0;j<8;j++){double s=0;for(int k=0;k<8;k++)s+=A[8*i+k]*B[8*k+j];C[8*i+j]=s;}}
typedef struct{double Z[3],Zi[3],Zc[3],W[3],C[3];}Res; // index nt ; Zi: in-slice twist, Zc: twist in plane (t,a) ; W 1x1 loop ab ; C = <chi_a(0)chi_a(R=1)>
static int code(int a1,int a2,int a3,int b2,int b3){return a1+8*(a2+8*(a3+8*(b2+8*b3)));}
static double *ev,*evt,*Wl,*Cl;
static void slicefun(void){ // plaquettes at (x,y): a(x,y) b(x+1,y) a(x,y+1)^-1 b(x,y)^-1
  for(int c=0;c<32768;c++){int a1=c&7,a2=(c>>3)&7,a3=(c>>6)&7,b2=(c>>9)&7,b3=(c>>12)&7;
    int A[4]={0,a1,a2,a3},B[4]={0,0,b2,b3}; // index by site
    double e=1,et=1;for(int s=0;s<4;s++){int sx=s^1,sy=s^2;int p=mul[mul[mul[A[s]][B[sx]]][inv_[A[sy]]]][inv_[B[s]]];e*=wi[p];et*=wi[s==0?mul[p][zc]:p];if(s==0)Wl[c]=rch[p];}
    ev[c]=sqrt(e);evt[c]=sqrt(et); double ch0=rch[mul[A[0]][A[1]]],ch1=rch[mul[A[2]][A[3]]];Cl[c]=ch0*ch1;}}
static Res run(double bi,double ba,double bb,int do2){
  for(int u=0;u<8;u++){wa[u]=exp(-ba*(1-rch[u]));wb[u]=exp(-bb*(1-rch[u]));wi[u]=exp(-bi*(1-rch[u]));}
  slicefun();Res r;memset(&r,0,sizeof r);double nrm=1.0/(4096.0*32768.0);
  static double (*M01)[64],(*M01c)[64],(*M13)[64],(*M20)[64],(*M32)[64],(*M32c)[64];
  if(!M01){M01=malloc(64*512);M01c=malloc(64*512);M13=malloc(64*512);M20=malloc(64*512);M32=malloc(4096*512);M32c=malloc(4096*512);}
  // M01(g0,g1): a0,a1 ; M13(g1,g3): b1,b3 ; M32(g3,g2): a3: 3->2 , a2: 2->3 ; M20(g2,g0): b2: 2->0 , b0: 0->2
  for(int U=0;U<8;U++)for(int V=0;V<8;V++){pairm(wa,0,0,U,V,M01[8*U+V]);pairm(wa,0,zc,U,V,M01c[8*U+V]);pairm(wb,0,0,U,V,M13[8*U+V]);pairm(wb,U,V,0,0,M20[8*U+V]);
    for(int U2=0;U2<8;U2++)for(int V2=0;V2<8;V2++){pairm(wa,U,V,U2,V2,M32[8*(8*U+V)+0+ (8*U2+V2) + 56*(8*U+V)]);pairm(wa,U,V,U2,mul[zc][V2],M32c[64*(8*U+V)+(8*U2+V2)]);}}
  // index of M32: 64*(8*Ua3+Va3)+(8*Ua2+Va2); C_a multiplies a0 (site 0) and a2 (site 2) i.e. links a at x=0
  // nt=1 : diagonal
  for(int c=0;c<32768;c++){int a1=c&7,a2=(c>>3)&7,a3=(c>>6)&7,b2=(c>>9)&7,b3=(c>>12)&7;double X[64],Y[64];
    m8(M01[9*a1],M13[9*b3],X);m8(M32[64*9*a3+9*a2],M20[9*b2],Y);double s=0;for(int i=0;i<8;i++)for(int j=0;j<8;j++)s+=X[8*i+j]*Y[8*j+i];s*=nrm;
    r.Z[1]+=s*ev[c]*ev[c];r.Zi[1]+=s*evt[c]*evt[c];r.W[1]+=s*ev[c]*ev[c]*Wl[c];r.C[1]+=s*ev[c]*ev[c]*Cl[c];
    m8(M01c[9*a1],M13[9*b3],X);m8(M32c[64*9*a3+9*a2],M20[9*b2],Y);s=0;for(int i=0;i<8;i++)for(int j=0;j<8;j++)s+=X[8*i+j]*Y[8*j+i];r.Zc[1]+=s*nrm*ev[c]*ev[c];}
  if(do2){ // X block: (a1,a1',b3,b3') ; Y: (a3,a3',a2,a2',b2,b2')
    double*X=malloc(4096*64*8),*Xc=malloc(4096*64*8),*Y=malloc(262144L*64*8),*Yc=malloc(262144L*64*8);
    for(int i=0;i<64;i++)for(int j=0;j<64;j++){m8(M01[i],M13[j],X+64*(64*i+j));m8(M01c[i],M13[j],Xc+64*(64*i+j));}
    for(int i=0;i<4096;i++)for(int j=0;j<64;j++){double Q[64];m8(M32[i],M20[j],Q);for(int a=0;a<8;a++)for(int b=0;b<8;b++)Y[64L*(64*i+j)+8*b+a]=Q[8*a+b];m8(M32c[i],M20[j],Q);for(int a=0;a<8;a++)for(int b=0;b<8;b++)Yc[64L*(64*i+j)+8*b+a]=Q[8*a+b];}
    const int BL=16;double*K=malloc(BL*262144L*8),*Kc=malloc(BL*262144L*8);
    for(int b0=0;b0<4096;b0+=BL){cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasTrans,BL,262144,64,1,X+64L*b0,64,Y,64,0,K,262144);cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasTrans,BL,262144,64,1,Xc+64L*b0,64,Yc,64,0,Kc,262144);
      for(int b=0;b<BL;b++){double pz=0,pw=0,pc=0,pi=0,pcc=0;int xx=b0+b;int b3p=xx&7,b3=(xx>>3)&7,a1p=(xx>>6)&7,a1=(xx>>9)&7;double*k=K+b*262144L,*kc=Kc+b*262144L;
        for(int y=0;y<262144;y++){int b2p=y&7,b2=(y>>3)&7,a2p=(y>>6)&7,a2=(y>>9)&7,a3p=(y>>12)&7,a3=(y>>15)&7;
          int c=code(a1,a2,a3,b2,b3),cp=code(a1p,a2p,a3p,b2p,b3p);double s=k[y]*nrm*32768.0,sc=kc[y]*nrm*32768.0;
          double e2=ev[c]*ev[c]*ev[cp]*ev[cp];double v=s*s*e2;pz+=v;pw+=v*Wl[c];pc+=v*Cl[c];pi+=s*s*evt[c]*evt[c]*evt[cp]*evt[cp];pcc+=s*sc*e2;}r.Z[2]+=pz;r.W[2]+=pw;r.C[2]+=pc;r.Zi[2]+=pi;r.Zc[2]+=pcc;}}
    double f=1.0/(32768.0*32768.0);r.Z[2]*=f;r.W[2]*=f;r.C[2]*=f;r.Zi[2]*=f;r.Zc[2]*=f;free(X);free(Xc);free(Y);free(Yc);free(K);free(Kc);}
  for(int n=1;n<=(do2?2:1);n++){r.W[n]/=r.Z[n];r.C[n]/=r.Z[n];}
  return r;}
int main(int argc,char**argv){order8(atoi(argv[1]));int nt=atoi(argv[2]);srand(atoi(argv[3]));double smax=atof(argv[4]);ev=malloc(32768*8);evt=malloc(32768*8);Wl=malloc(32768*8);Cl=malloc(32768*8);
  double wa_=0,wb_=0,wd=0,cons=0;int pass=0;double r1=0,r2=0,r3=0,emin=1e9;
  for(int t=0;t<nt;t++){double sc=0.02*exp(log(smax/0.02)*rand()/(RAND_MAX+1.0));double b[3];for(int i=0;i<3;i++)b[i]=sc*exp(2.0*rand()/(RAND_MAX+1.0)-1); // b[0]=b01 b[1]=b02 b[2]=b12
    // time = direction 2: slice (0,1): in-slice b01, a=0: b02, b=1: b12
    Res A=run(b[0],b[1],b[2],1);
    // time = 0: slice (1,2): in b12, a=1: b01, b=2: b02.  time = 1: slice (0,2): in b02, a=0: b01, b=2: b12
    Res B=run(b[2],b[0],b[1],t<2),C=run(b[1],b[0],b[2],0);
    if(t<2){double e=fabs(B.Z[2]/A.Z[2]-1);if(e>cons)cons=e;e=fabs(B.Zc[2]/A.Zi[2]-1);if(e>cons)cons=e;}
    for(int n=1;n<=2;n++){double o=(A.Z[n]-A.Zi[n])/(2*A.Z[n]);if(o<1e-9)continue;double v=A.C[n]/(2*sqrt(o));if(v>wa_)wa_=v;v=fabs(A.W[n])/(sqrt(8)*pow(o,0.25));if(v>wb_)wb_=v;if(A.C[n]<0)printf("c_R<0\n");}
    double e2=2*log(A.Z[1])-log(A.Z[2]),e0=2*log(B.Z[1])-log(A.Z[2]),e1=2*log(C.Z[1])-log(A.Z[2]);double eps=fmax(e2,fmax(e0,e1));if(eps<emin)emin=eps;
    if(eps<=0.01){pass++;double sg=log(1/(50*eps))/2;double g=log(A.Z[2]/A.Zi[2]);double v=g/(0.03*exp(-4*sg));if(v>r1)r1=v;v=fabs(A.W[2])/(3*exp(-sg));if(v>r2)r2=v;v=A.C[2]/(2*50*eps);if(v>r3)r3=v;}}
  printf("%s trials %d consistency %.1e | C5a ratio %.3f C5b (delta=2) ratio %.3f | test passed %d times (min eps %.2e): twist/bound %.3g  W/bound %.3g  c_R/bound %.3g\n",atoi(argv[1])?"Q8":"D4",nt,cons,wa_,wb_,pass,emin,r1,r2,r3);
  return 0;}
