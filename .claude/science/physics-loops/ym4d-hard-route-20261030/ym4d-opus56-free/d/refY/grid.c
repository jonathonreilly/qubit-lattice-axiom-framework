/* referee Y: G(R) = Fourier coefficient at R e_3 of (|q1|^2+|q2|^2)/|q|^2 (W=1) and with a non-isotropic W-dependence,
   against the sums over shifted grids of mesh 2pi/s; and the eigenvalues G(0) +- G(R). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
/* entry (12,12) of d Q^-1 d^* for general W(q) (hermitian 6x6 >0): W^{-1/2} Pi W^{-1/2}. We take W(q)=w0+a*lap(q) (scalar) and a diagonal one is not needed here */
static double wfun(double lap,double a){return 1+a*lap;}
static double gridsum(int s,const double*th,int R,double a){long i,j,k,l;double sum=0;double*S[4],*c=malloc(sizeof(double)*s);int m;for(m=0;m<4;m++){S[m]=malloc(sizeof(double)*s);for(i=0;i<s;i++){double q=(2*M_PI*i+th[m])/s;S[m][i]=4*sin(q/2)*sin(q/2);}}
 for(i=0;i<s;i++)c[i]=cos(R*(2*M_PI*i+th[2])/s);
 for(k=0;k<s;k++){double t=0;for(i=0;i<s;i++)for(j=0;j<s;j++){double n=S[0][i]+S[1][j];for(l=0;l<s;l++){double L=n+S[2][k]+S[3][l];if(L>1e-14)t+=n/L/wfun(L,a);}}sum+=t*c[k];}
 for(m=0;m<4;m++)free(S[m]);free(c);return sum/((double)s*s*s*s);}
int main(void){int R;double z[4]={0,0,0,0},h[4]={M_PI,M_PI,M_PI,M_PI};double t1[4]={0.4,1.9,2.7,-0.8};
 int as;double al[2]={0,0.3};
 for(as=0;as<2;as++){double a=al[as];printf("W = 1 + %.1f lap\n",a);
 for(R=0;R<=16;R+=(R<4?1:4)){/* reference: s=128 averaged over the 2 shifts 0 and pi (cancels the leading grid error in part) */
  double ref=0;int e;double sh[4];for(e=0;e<16;e++){int m;for(m=0;m<4;m++)sh[m]=(e>>m&1)?M_PI:0;ref+=gridsum(64,sh,R,a)/16;} /* = grid of mesh 2pi/128 */
  double e16=fabs(gridsum(16,z,R,a)-ref),e32=fabs(gridsum(32,z,R,a)-ref),f16=fabs(gridsum(16,t1,R,a)-ref),f32=fabs(gridsum(32,t1,R,a)-ref),g32=fabs(gridsum(32,h,R,a)-ref);
  double rr=R>0?R:1;
  printf(" R=%2d G=%.7f pi^2 R^4 G=%.4f | err*s/R: s=16 th=0 %.4f gen %.4f ; s=32 th=0 %.4f gen %.4f pi %.4f\n",R,ref,M_PI*M_PI*pow(R,4)*ref,e16*16/rr,f16*16/rr,e32*32/rr,f32*32/rr,g32*32/rr);fflush(stdout);}
 }
 return 0;}
