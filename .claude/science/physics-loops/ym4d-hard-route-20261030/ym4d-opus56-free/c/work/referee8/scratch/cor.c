// (1) Z(a) = kernel of T_2^{2} at (a,a), d=3, 2x2 torus, M_2=2, group Z3 or Z4 (exact enumeration)
// (2) E[ rho(c* sigma|eta)/rho(sigma|eta) ] = 1 for the joint law (S3, spins a_x on 2x2, background V), c* arbitrary site rotation
#include "group.h"
#define M(a,b) mul_[a][b]
#define I(a) inv_[a]
static double wM[MAXG],wL[MAXG];
static int nb(int x,int m){int x0=x&1,x1=x>>1; return m==0?(1-x0)+2*x1:x0+2*(1-x1);}
static double VL(const int U[2][4]){double r=1;for(int x=0;x<4;x++)r*=wL[M(M(U[0][x],U[1][nb(x,0)]),M(I(U[0][nb(x,1)]),I(U[1][x])))];return r;}
static void dec(int q,int U[2][4]){for(int m=0;m<2;m++)for(int x=0;x<4;x++){U[m][x]=q%nG;q/=nG;}}
int main(void){
  for(int gi=0;gi<2;gi++){ mkZ(3+gi); double bM=1.3,bL=0.7; for(int a=0;a<nG;a++){wM[a]=exp(-bM*(1-ch_[a]));wL[a]=exp(-bL*(1-ch_[a]));}
    int P4=nG*nG*nG*nG,P8=P4*P4; int a[2][4],one[2][4]={{0}}; for(int m=0;m<2;m++)for(int x=0;x<4;x++)a[m][x]=(int)(rnd()*nG);
    double Zd[2]={0,0},Zt[2]={0,0};
    for(int c=0;c<2;c++){ int (*A)[4]=c?one:a;
      // direct: slices: y=0 : A ; y=1 : V ; U_2(x,0)=g : from A-slice to V-slice ; U_2(x,1)=h : from V-slice to A-slice
      for(int v=0;v<P8;v++){int V[2][4];dec(v,V); double pl=VL(V);
        double G1=0,G2=0; for(int g=0;g<P4;g++){int s[4],q=g;for(int j=0;j<4;j++){s[j]=q%nG;q/=nG;} double p1=1,p2=1;
          for(int m=0;m<2;m++)for(int x=0;x<4;x++){int y=nb(x,m); p1*=wM[M(M(A[m][x],s[y]),M(I(V[m][x]),I(s[x])))]; p2*=wM[M(M(V[m][x],s[y]),M(I(A[m][x]),I(s[x])))]; } G1+=p1;G2+=p2;}
        Zd[c]+=pl*G1*G2/((double)P4*P4)/P8; 
        // transfer: T2(U,U') = sqrt(VL(U)) * avg_g prod wM( U_m(x) (g.U')_m(x)^-1 ) * sqrt(VL(U')),  (g.U')_m(x)=g_x U'_m(x) g_{x+m}^-1
        double t1=0,t2=0; for(int g=0;g<P4;g++){int s[4],q=g;for(int j=0;j<4;j++){s[j]=q%nG;q/=nG;} double p1=1,p2=1;
          for(int m=0;m<2;m++)for(int x=0;x<4;x++){int y=nb(x,m); int gV=M(M(s[x],V[m][x]),I(s[y])),gA=M(M(s[x],A[m][x]),I(s[y])); p1*=wM[M(A[m][x],I(gV))]; p2*=wM[M(V[m][x],I(gA))];} t1+=p1;t2+=p2;}
        Zt[c]+=VL(A)*pl*(t1/P4)*(t2/P4)/P8; }
      Zd[c]*=VL(A); }
    printf("Z%d: Z(a) direct %.12g  T_2^2(a,a) %.12g | Z(a)/Z(1)=%.6f\n",nG,Zd[0],Zt[0],Zd[0]/Zd[1]); }
  // (2)
  mkS3(); double bM=1.7,bL=0.9; for(int a=0;a<nG;a++){wM[a]=exp(-bM*(1-ch_[a]));wL[a]=exp(-bL*(1-ch_[a]));}
  int P4=nG*nG*nG*nG; int cs[4]; for(int j=0;j<4;j++)cs[j]=(int)(rnd()*nG); double num=0,Z=0,nq=0;
  for(int t=0;t<3000;t++){ int V[2][4]; for(int m=0;m<2;m++)for(int x=0;x<4;x++)V[m][x]=(int)(rnd()*nG); double pl=VL(V); double zr=0,z=0;
    for(int g=0;g<P4;g++){int s[4],r[4],q=g;for(int j=0;j<4;j++){s[j]=q%nG;q/=nG;r[j]=M(cs[j],s[j]);} double p=1,pr=1;
      for(int m=0;m<2;m++)for(int x=0;x<4;x++){int y=nb(x,m);p*=wM[M(s[y],M(I(V[m][x]),I(s[x])))];pr*=wM[M(r[y],M(I(V[m][x]),I(r[x])))];} z+=p; zr+=p*(pr/p);} 
    num+=pl*zr;Z+=pl*z; nq+=fabs(zr/z-1); }
  printf("S3: E[ratio] = %.14f ; mean |E[ratio|eta]-1| = %.1e\n",num/Z,nq/3000); }
