// 2D Ising on L1 x L2 tori: exact sector traces by dense transfer matrices (LAPACK via Accelerate).
// Sectors x=(chi,m): m = antiperiodic seam in space, chi = parity under the global flip.
// N(a;b) = Z_{00}(a;b): neutral trace, time a, ring b.
// (X)  crossing  N(a;b) = 1/2 sum_x Z_x(b;a)
// (D)  domination Z_x <= Z_00
// (NS) N(a;2b) <= N(b;a) * N(a;b)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#define BM 11
static double *ev[BM+1][2][2]; static int nev[BM+1];
static void spectra(int b,double K){
  int n=1<<b, h=n/2; double *w=malloc(n*sizeof(double));
  for(int m=0;m<2;m++){
    for(int s=0;s<n;s++){int e=0;for(int x=0;x<b;x++){int a=1-2*((s>>x)&1),c=1-2*((s>>((x+1)%b))&1);if(m&&x==b-1)c=-c;e+=a*c;}w[s]=exp(0.5*K*(e-b));}
    for(int chi=0;chi<2;chi++){
      double *A=malloc((size_t)h*h*sizeof(double));double sg=chi?-1:1;
      for(int i=0;i<h;i++)for(int j=0;j<h;j++){
        int d1=__builtin_popcount(i^j),d2=b-d1; // overlap b-2d
        A[(size_t)i*h+j]=w[i]*w[j]*(exp(-2*K*d1)+sg*exp(-2*K*d2));}
      if(!ev[b][chi][m])ev[b][chi][m]=malloc(h*sizeof(double));
      char jz='N',ul='U';__LAPACK_int N=h,lwork=-1,info;double wk;
      dsyev_(&jz,&ul,&N,A,&N,ev[b][chi][m],&wk,&lwork,&info);
      lwork=(int)wk;double*work=malloc(lwork*sizeof(double));
      dsyev_(&jz,&ul,&N,A,&N,ev[b][chi][m],work,&lwork,&info);
      if(info)printf("lapack info %d\n",(int)info);
      for(int i=0;i<h;i++)if(ev[b][chi][m][i]<0)ev[b][chi][m][i]=0;
      free(work);free(A);}
  } nev[b]=h; free(w);}
static double Z(int t,int b,int c,int m){double s=0;for(int i=0;i<nev[b];i++)s+=pow(ev[b][c][m][i],t);return s;}
int main(){double Kc=0.5*log(1+sqrt(2.0));double Ks[]={0.05,0.2,0.35,0.42,Kc,0.46,0.55,0.8,1.2};
 for(int q=0;q<9;q++){double K=Ks[q];for(int b=3;b<=10;b++)spectra(b,K);
  double xe=0,dm=0,r1=0,r2=0,rmin=9;int ba=0,bb=0;
  for(int a=3;a<=10;a++)for(int b=3;b<=10;b++){
    double Nab=Z(a,b,0,0),Nba=Z(b,a,0,0),s=0,s2=0,mx=0;
    for(int c=0;c<2;c++)for(int m=0;m<2;m++){double z=Z(b,a,c,m);s+=z;if(z>mx)mx=z;s2+=Z(2*b,a,c,m);}
    xe=fmax(xe,fabs(0.5*s/Nab-1));dm=fmax(dm,mx/Nba);
    double r=0.5*s2/(Nba*Nab);if(r>r2){r2=r;ba=a;bb=b;} if(r<rmin)rmin=r;
    if(2*b<=10)r1=fmax(r1,Z(a,2*b,0,0)/(Nba*Nab));}
  printf("K=%.4f  crossing err %.1e  max Zx/Z00 %.10f  max NS ratio direct %.8f  crossed %.8f at a=%d b=%d  min %.4f\n",K,xe,dm,r1,r2,ba,bb,rmin);}
 return 0;}
