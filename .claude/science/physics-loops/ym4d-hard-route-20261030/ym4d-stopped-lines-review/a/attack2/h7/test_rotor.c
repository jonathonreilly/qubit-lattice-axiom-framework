// Test S (task H7): one exact NONLINEAR block step on periods R_c and 2 R_c, with a compact zero mode, windings and the scalar.
// Chain of O(2) rotors, L R_c sites, weight exp(beta(cos(th_x - th_{x+1}) - 1)), blocks of L = 3, normalised block kernel
// exp(beta kappa (cos(V_y - th_{Ly}) - 1)) / z(beta kappa).   rho_R(V) = Tr prod_y T^L M_{V_y}   (transfer matrix, grid of n angles).
// If the exponent of rho_R is a sum of local terms that do not see the period, up to terms wrapping around the ring, then
//     D_R(V) = log rho_{2R}(V o cover) - 2 log rho_R(V)
// is O(exp(-c R_c)) with c independent of beta for smooth V (all scalars and regular terms cancel; for very rough V see the last line).  Compared with the same ratio for the full
// partition function (no block variable), which has the physical finite-size effect exp(-L R_c/(2 beta)), and with an almost untied step.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int n; static const int L=3;
static void mul(double*A,const double*B,const double*Cm){for(int i=0;i<n;i++){double*a=A+i*n;memset(a,0,sizeof(double)*n);
  for(int k=0;k<n;k++){double b=B[i*n+k];if(b==0)continue;const double*c=Cm+k*n;for(int j=0;j<n;j++)a[j]+=b*c[j];}}}
static double tr(const double*A){double s=0;for(int i=0;i<n;i++)s+=A[i*n+i];return s;}
static double rescale(double*A){double m=0;for(int i=0;i<n*n;i++)if(fabs(A[i])>m)m=fabs(A[i]);for(int i=0;i<n*n;i++)A[i]/=m;return log(m);}
static double *TL; // T^L with measure 1/n
static void makeT(double beta){ // L-fold convolution of the positive kernel: only positive terms, so the tails keep relative accuracy
  double*t=malloc(sizeof(double)*n),*g=malloc(sizeof(double)*n),*h=malloc(sizeof(double)*n);
  for(int j=0;j<n;j++)t[j]=g[j]=exp(beta*(cos(2*M_PI*j/n)-1));
  for(int l=1;l<L;l++){for(int j=0;j<n;j++){double s=0;for(int m=0;m<n;m++)s+=g[m]*t[(j-m+n)%n];h[j]=s/n;}memcpy(g,h,sizeof(double)*n);}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)TL[i*n+j]=g[(i-j+n)%n]/n;free(t);free(g);free(h);}
static double zk(double bk){double s=0;for(int j=0;j<n;j++)s+=exp(bk*(cos(2*M_PI*j/n)-1));return s/n;}
// returns log Tr B and log Tr B^2 for the ring with block field V
static void rho(const double*V,int R,double bk,double*l1,double*l2){double*A=malloc(sizeof(double)*n*n),*B=malloc(sizeof(double)*n*n),*F=malloc(sizeof(double)*n*n);double lg=0;
  double lz=log(zk(bk));
  for(int y=0;y<R;y++){for(int i=0;i<n;i++)for(int j=0;j<n;j++)F[i*n+j]=TL[i*n+j]*exp(bk*(cos(V[y]-2*M_PI*j/n)-1));
    if(y==0){memcpy(A,F,sizeof(double)*n*n);}else{mul(B,A,F);double*t=A;A=B;B=t;} lg+=rescale(A)-lz;}
  *l1=lg+log(tr(A));mul(B,A,A);*l2=2*lg+log(tr(B));free(A);free(B);free(F);}
static unsigned long s0=12345;static double rnd(){s0=s0*6364136223846793005UL+1442695040888963407UL;return (double)(s0>>11)/9007199254740992.0;}
int main(){double betas[]={5,40,200};int ns[]={96,160,256};
  for(int ib=0;ib<3;ib++){double beta=betas[ib];n=ns[ib];TL=malloc(sizeof(double)*n*n);makeT(beta);
    printf("beta=%g grid %d   columns: R_c | D for V=0 | D for V of winding number 1 | max|D| over 6 rough random V | same, almost untied (kappa=1e-3/beta), V=0 | full partition function\n",beta,n);
    for(int R=1;R<=14;R=(R<8?R+1:R+3)){double V[64],a,b,D0,Dw,Dr=0,Du,Dz;
      for(int y=0;y<R;y++)V[y]=0;rho(V,R,beta,&a,&b);D0=b-2*a;
      rho(V,R,1e-3,&a,&b);Du=b-2*a; rho(V,R,0,&a,&b);Dz=b-2*a;
      for(int y=0;y<R;y++)V[y]=2*M_PI*y/R;rho(V,R,beta,&a,&b);Dw=b-2*a;
      for(int k=0;k<6;k++){for(int y=0;y<R;y++)V[y]=2*M_PI*rnd();rho(V,R,beta,&a,&b);if(fabs(b-2*a)>Dr)Dr=fabs(b-2*a);}
      printf("  %2d  %+.3e  %+.3e  %.3e   %+.3e   %+.3e\n",R,D0,Dw,Dr,Du,Dz);fflush(stdout);}
    // Hessian of -log rho_R at V=0 and the kinetic number  kin_R = -1/2 sum_{|y|<R/2} y^2 K_R(y) / beta  (compare ML1 clause (b));
    // and the most awkward block field V = (0,pi,0,pi,...), where the ring of flags is one single connected forced label
    double bk=beta; double*A=malloc(sizeof(double)*n*n),*Q=malloc(sizeof(double)*n*n),*B=malloc(sizeof(double)*n*n),*P[41]; double lz=0;(void)lz;
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i*n+j]=TL[i*n+j]*exp(0.5*bk*(cos(2*M_PI*i/n)-1)+0.5*bk*(cos(2*M_PI*j/n)-1));
    rescale(A); int RR[]={6,8,10,14,20,28,40}; P[1]=A; for(int k=2;k<=40;k++){P[k]=malloc(sizeof(double)*n*n);mul(P[k],P[k-1],A);}
    double kin[7];
    for(int q=0;q<7;q++){int R=RR[q];double z=tr(P[R]),k=0;
      for(int y=1;2*y<R;y++){double c=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)c+=sin(2*M_PI*i/n)*P[y][i*n+j]*sin(2*M_PI*j/n)*P[R-y][j*n+i];
        double Ky=-beta*c/z; k+=-(double)y*y*Ky;} kin[q]=k;}
    printf("  kinetic number / beta:");for(int q=0;q<7;q++)printf(" R=%d: %.10f",RR[q],kin[q]);printf("\n");
    printf("  D for V=(0,pi,0,pi,...):");for(int R=2;R<=12;R+=2){double V[64],a,b;for(int y=0;y<R;y++)V[y]=(y&1)?M_PI:0;rho(V,R,beta,&a,&b);printf(" R=%d: %+.2e",R,b-2*a);}printf("\n");
    for(int k=1;k<=40;k++)free(P[k]);free(Q);free(B);
    free(TL);}
  return 0;}
