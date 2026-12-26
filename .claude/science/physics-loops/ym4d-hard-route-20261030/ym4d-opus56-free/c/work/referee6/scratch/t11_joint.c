/* End-to-end test of B.5:  |E O(s_0) O'(s_x')| <= P(0 ~ x')  with the joint law of (alpha, omega, S).
   clock spins Z_8, w = exp(b cos(2 pi (a-b)/8)); s=2, coarse lattice N0 x 2, 'alpha' in even residues, only the axis-3 rotations enter in B.5.
   Under the joint law omega'=Phi_alpha omega ~ law of sigma|Gamma and alpha is uniform and independent of omega'. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t S[4]={1,2,3,4};
static inline uint64_t rl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(S[1]*5,7)*9,t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rl(S[3],45);return r;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
#define Q 8
#define L1 4
static int L0;static int sg[64][L1];static double w[Q];
static int ell(int x){return ((x+Q/2)%Q+Q)%Q-Q/2;}
static int md(int a){return ((a%Q)+Q)%Q;}
/* boundary points of the cell in cyclic order: (0,0)(1,0)(2,0)(2,1)(2,2)(1,2)(0,2)(0,1) */
static const int B[8][2]={{0,0},{1,0},{2,0},{2,1},{2,2},{1,2},{0,2},{0,1}};
static double cal(const int*o){double z=0;for(int t=0;t<Q;t++)z+=w[md(t-o[1])]*w[md(t-o[3])]*w[md(t-o[5])]*w[md(t-o[7])];
  double p=1;for(int i=0;i<8;i++)p*=w[md(o[i]-o[(i+1)&7])];return z*sqrt(p);}
/* Phi on the boundary, corners given in 𝖳-coordinates low/high (a00,a10,a01,a11), directions + */
static void phib(int a00,int a10,int a01,int a11,int*f){
  f[0]=a00;f[2]=a10;f[4]=a11;f[6]=a01;f[1]=a00+ell(a10-a00)/2;f[7]=a00+ell(a01-a00)/2;f[3]=a10+ell(a11-a10)/2;f[5]=a01+ell(a11-a01)/2;}
int main(int c,char**v){double b=atof(v[1]);int N0=atoi(v[2]);long sw=atol(v[3]);L0=2*N0;
  for(int a=0;a<Q;a++)w[a]=exp(b*cos(2*M_PI*a/Q));
  for(int i=0;i<200;i++)nx();
  int N1=2,nc=N0*N1;double Ecc=0,Pc=0,Pany=0,gd=0;long n=0;int tgt=(N0/2)*N1; /* coarse vertex (N0/2,0) */
  double bE[10]={0},bP[10]={0};long bn[10]={0};
  for(long t=0;t<sw+sw/20;t++){
    for(int i=0;i<L0;i++)for(int j=0;j<L1;j++){int a=sg[i][j],d=md(a+1+(int)(U()*(Q-1)));
      int nb[4]={sg[(i+1)%L0][j],sg[(i+L0-1)%L0][j],sg[i][(j+1)%L1],sg[i][(j+L1-1)%L1]};double r=1;for(int k=0;k<4;k++)r*=w[md(d-nb[k])]/w[md(a-nb[k])];
      if(U()<r)sg[i][j]=d;}
    if(t<sw/20)continue;
    int bi=(int)((t-sw/20)*10/sw);
    double e=cos(2*M_PI*(sg[0][0]-sg[2*(N0/2)][0])/Q);Ecc+=e;bE[bi]+=e;
    /* joint law */
    int al[64];for(int i=0;i<nc;i++)al[i]=2*(int)(U()*(Q/2));
    int par[64];for(int i=0;i<nc;i++)par[i]=i;
    for(int k0=0;k0<N0;k0++)for(int k1=0;k1<N1;k1++){
      int o[8],f0[8],f[8],g[8];int V00=k0*N1+k1,V10=((k0+1)%N0)*N1+k1,V01=k0*N1+(k1+1)%N1,V11=((k0+1)%N0)*N1+(k1+1)%N1;
      for(int m=0;m<8;m++)o[m]=sg[(2*k0+B[m][0])%L0][(2*k1+B[m][1])%L1];
      phib(al[V00],al[V10],al[V01],al[V11],f0);double u=cal(o),mm=u;
      for(int x=0;x<256;x++){phib(2*(x&3),2*((x>>2)&3),2*((x>>4)&3),2*((x>>6)&3),f);for(int m=0;m<8;m++)g[m]=md(o[m]-f0[m]+f[m]);double z=cal(g);if(z<mm)mm=z;}
      gd+=1-mm/u;
      if(U()<1-mm/u){int r[4]={V00,V10,V01,V11};for(int m=1;m<4;m++){int a=r[0],bb=r[m];while(par[a]!=a)a=par[a];while(par[bb]!=bb)bb=par[bb];par[bb]=a;}}
    }
    int a=0,bb=tgt;while(par[a]!=a)a=par[a];while(par[bb]!=bb)bb=par[bb];Pc+=(a==bb);bP[bi]+=(a==bb);n++;bn[bi]++;}
  double sE=0,sP=0;for(int i=0;i<10;i++){double x=bE[i]/bn[i]-Ecc/n,y=bP[i]/bn[i]-Pc/n;sE+=x*x;sP+=y*y;}
  printf("b=%.2f N=%dx2 distance=%d s : E OO' = %9.5f +- %.5f   P(0~x') = %8.5f +- %.5f   mean P(k in S)=%.4f   %s\n",b,N0,N0/2,Ecc/n,sqrt(sE/90),Pc/n,sqrt(sP/90),gd/n/nc,Ecc/n<=Pc/n+3*sqrt((sE+sP)/90)?"ok":"VIOLATED");
  return 0;}
