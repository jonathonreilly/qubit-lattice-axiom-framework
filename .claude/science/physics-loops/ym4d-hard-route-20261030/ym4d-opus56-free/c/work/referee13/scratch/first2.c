/* d=3, SU(2) replaced by the subgroup Q8 (w_b class function, positive definite; Lemma B.1 uses nothing else).
   Torus 2x2 (sites 00,10,11,01), transverse side M_2.  K(a,b)=sum_g prod_e w_{bM}(a_e g_{x+e} b_e^{-1} g_x^{-1}).
   V(b): four plaquettes of the (0,1) plane.
   Case A: M_2=2, Y_0={y}: Z(a)=sum_b W(b)K(a,b)^2          (without the factor W(a)<=1: stronger claim)
   Case B: M_2=2, both sites frozen, a over y only: Z(a)=K(a,1)^2
   Case C: M_2=3, Y_0={y,y+1}: Z(a)=K(a,1) sum_b W(b)K(1,b)K(b,a) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int mul[8][8],inv[8];static double re_[8];
/* elements: 0:1 1:-1 2:i 3:-i 4:j 5:-j 6:k 7:-k */
static void init(){int q[8][4]={{1,0,0,0},{-1,0,0,0},{0,1,0,0},{0,-1,0,0},{0,0,1,0},{0,0,-1,0},{0,0,0,1},{0,0,0,-1}};
 for(int a=0;a<8;a++)for(int b=0;b<8;b++){int*x=q[a],*y=q[b];int r[4]={x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3],x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2],x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1],x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0]};
  for(int c=0;c<8;c++)if(q[c][0]==r[0]&&q[c][1]==r[1]&&q[c][2]==r[2]&&q[c][3]==r[3])mul[a][b]=c;}
 for(int a=0;a<8;a++){re_[a]=q[a][0];for(int b=0;b<8;b++)if(mul[a][b]==0)inv[a]=b;}}
static double wM[8],wL[8];
/* edges: e0:(00)->(10) dir0, e1:(10)->(00) dir0, e2:(01)->(11) dir0, e3:(11)->(01) dir0, e4:(00)->(01) dir1, e5:(01)->(00) dir1, e6:(10)->(11) dir1, e7:(11)->(10) dir1 */
static double P1[64][8][8],P2[64][8][8],P3[64][8][8],P4[64][8][8];
static void prep(const int*a){for(int b=0;b<64;b++){int b1=b/8,b2=b%8;for(int g=0;g<8;g++)for(int h=0;h<8;h++){
  /* w(a g_{end} b^{-1} g_{start}^{-1}) */
  #define E(ae,be,gs,ge) wM[mul[mul[mul[ae][ge]][inv[be]]][inv[gs]]]
  P1[b][g][h]=E(a[0],b1,g,h)*E(a[1],b2,h,g);      /* g=g00,h=g10 */
  P2[b][g][h]=E(a[6],b1,g,h)*E(a[7],b2,h,g);      /* g=g10,h=g11 */
  P3[b][g][h]=E(a[3],b1,g,h)*E(a[2],b2,h,g);      /* g=g11,h=g01 */
  P4[b][g][h]=E(a[5],b1,g,h)*E(a[4],b2,h,g);      /* g=g01,h=g00 */
 }}}
static double W(const int*b){ /* plaquettes U0(x)U1(x+e0)U0(x+e1)^-1 U1(x)^-1 */
  #define PL(u0,u1,v0,v1) wL[mul[mul[mul[b[u0]][b[u1]]][inv[b[v0]]]][inv[b[v1]]]]
  return PL(0,6,2,4)*PL(1,4,3,6)*PL(2,7,0,5)*PL(3,5,1,7);}
static double Kmat(int b12,int b67,int b32,int b54){double A[8][8],B[8][8];double t=0;
  for(int i=0;i<8;i++)for(int j=0;j<8;j++){double s=0,r=0;for(int k=0;k<8;k++){s+=P1[b12][i][k]*P2[b67][k][j];r+=P3[b32][i][k]*P4[b54][k][j];}A[i][j]=s;B[i][j]=r;}
  for(int i=0;i<8;i++)for(int j=0;j<8;j++)t+=A[i][j]*B[j][i];return t;}
static double K0[32768];static double Wb[32768];
static void zs(const int*a,double*zA,double*zB,double*zC,int store){prep(a);double s=0,c=0;
  *zB=Kmat(0,0,0,0);
  /* gauge fix b: e0=e4=e6=1 (tree 00-10,00-01,10-11), sum over e1,e2,e3,e5,e7 */
  int n=0;for(int e1=0;e1<8;e1++)for(int e2=0;e2<8;e2++)for(int e3=0;e3<8;e3++)for(int e5=0;e5<8;e5++)for(int e7=0;e7<8;e7++,n++){
    if(store){int b[8]={0,e1,e2,e3,0,e5,0,e7};Wb[n]=W(b);}
    double k=Kmat(e1,e7,e3*8+e2,e5*8);if(store)K0[n]=k;s+=Wb[n]*k*k;c+=Wb[n]*K0[n]*k;}
  *zA=s;*zC=*zB*c;*zB=*zB**zB;}
int main(int argc,char**argv){init();double bM=atof(argv[1]),bL=atof(argv[2]);int tries=atoi(argv[3]);srand(atoi(argv[4]));
  for(int c=0;c<8;c++){wM[c]=exp(-bM*(1-re_[c]));wL[c]=exp(-bL*(1-re_[c]));}
  int one[8]={0};double A1,B1,C1;zs(one,&A1,&B1,&C1,1);double mA=0,mB=0,mC=0,fA=9,fB=9,fC=9;
  for(int t=0;t<tries;t++){int a[8];for(int i=0;i<8;i++)a[i]=rand()%8;if(t%3==1){int k=rand()%8;for(int i=0;i<8;i++)if(i!=k)a[i]=0;}
    double A,B,C;zs(a,&A,&B,&C,0);if(A/A1>mA)mA=A/A1;if(B/B1>mB)mB=B/B1;if(C/C1>mC)mC=C/C1;}
  /* flat fields: seam edges e1,e3 =g0 ; e5,e7 = g1, commuting */
  double maxc=0;for(int g0=0;g0<8;g0++)for(int g1=0;g1<8;g1++)if(mul[g0][g1]==mul[g1][g0]){int a[8]={0,g0,0,g0,0,g1,0,g1};double A,B,C;zs(a,&A,&B,&C,0);
    if(A/A1<fA)fA=A/A1;if(B/B1<fB)fB=B/B1;if(C/C1<fC)fC=C/C1;if(A/A1>maxc)maxc=A/A1;if(B/B1>maxc)maxc=B/B1;if(C/C1>maxc)maxc=C/C1;}
  printf("bM=%.2f bL=%.2f: max Z(a)/Z(1)-1 over %d random a: A %.2e B %.2e C %.2e | flat a: min A %.4f B %.4f C %.4f, max %.12f\n",bM,bL,tries,mA-1,mB-1,mC-1,fA,fB,fC,maxc);
  return 0;}
