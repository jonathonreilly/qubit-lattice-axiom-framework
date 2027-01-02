/* Finite-group version (Q_8 inside SU(2)) of the positivity claim (T), direction 3, of Section 3.3.
   Longitudinal torus (2,1), transverse (M3, M4). Checks Z(M3)=Tr T_3^{M3} against a brute-force sum of the model's weight, and T_3>=0. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double Q[8][4]; static int mul[8][8],inv[8]; static double ip[8][8];
static void qm(const double*a,const double*b,double*r){r[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];r[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];r[2]=a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1];r[3]=a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0];}
static void setup(void){for(int i=0;i<8;i++){memset(Q[i],0,sizeof Q[i]);Q[i][i/2]=(i&1)?-1:1;}
 for(int i=0;i<8;i++)for(int j=0;j<8;j++){double r[4];qm(Q[i],Q[j],r);for(int k=0;k<8;k++){double d=0;for(int l=0;l<4;l++)d+=fabs(r[l]-Q[k][l]);if(d<1e-9)mul[i][j]=k;}double s=0;for(int l=0;l<4;l++)s+=Q[i][l]*Q[j][l];ip[i][j]=s;}
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(mul[i][j]==0)inv[i]=j;}
/* brute force weight of the face model on (2,1,M3,M4); q3[u][x3][x4], q4[u][x3][x4] */
static double brute(int M3,int M4,double beta,double lam){int nv=4*M3*M4;long tot=1;for(int i=0;i<nv;i++)tot*=8;double Z=0;
 for(long c=0;c<tot;c++){int v[16];long t=c;for(int i=0;i<nv;i++){v[i]=t&7;t>>=3;}
  #define q3(u,a,b) v[(((u)*M3+(a)%M3)*M4+(b)%M4)*2]
  #define q4(u,a,b) v[(((u)*M3+(a)%M3)*M4+(b)%M4)*2+1]
  double S=0;for(int a=0;a<M3;a++)for(int b=0;b<M4;b++){ /* direction 1: bonds u->u+1 for u=0,1 ; direction 2 (side 1): loops */
    for(int u=0;u<2;u++){S+=beta*(ip[q3(u,a,b)][q3((u+1)%2,a,b)]+ip[q4(u,a,b)][q4((u+1)%2,a,b)]);S+=beta*2;
      int p=mul[mul[q3(u,a,b)][q4(u,a+1,b)]][mul[inv[q3(u,a,b+1)]][inv[q4(u,a,b)]]]; S+=lam*Q[p][0];}}
  Z+=exp(S);} return Z/tot;}
static int dig(int s,int k){return (s>>(3*k))&7;}
/* T_3 on functions of Q(u,x4): index u*M4+x4 */
static double*Tmat(int M4,double beta,double lam,int*dim){int n=2*M4;int D=1;for(int i=0;i<n;i++)D*=8;*dim=D;double*A=calloc((size_t)D*D,sizeof(double));
 /* A(Q,Q')= sum_g f(g) 1[Q = g.Q'] / |G|^n (kernel w.r.t. counting) */
 for(int g=0;g<D;g++){double S=0;for(int b=0;b<M4;b++)for(int u=0;u<2;u++)S+=beta*ip[dig(g,u*M4+b)][dig(g,((u+1)%2)*M4+b)]+beta;double f=exp(S)/D;
  for(int q=0;q<D;q++){int r=0;for(int u=0;u<2;u++)for(int b=0;b<M4;b++){int k=u*M4+b,k2=u*M4+(b+1)%M4;r|=mul[mul[dig(g,k)][dig(q,k)]][inv[dig(g,k2)]]<<(3*k);}A[(size_t)r*D+q]+=f;}}
 /* K = exp(lam sum <Q,Q'>), normalised counting measure 1/D ; T = w^1/2 K A w^1/2 */
 double k1[8][8];for(int i=0;i<8;i++)for(int j=0;j<8;j++)k1[i][j]=exp(lam*ip[i][j])/8;
 double*B=malloc(sizeof(double)*D);
 for(int c=0;c<D;c++){for(int r=0;r<D;r++)B[r]=A[(size_t)r*D+c];
  for(int k=0;k<n;k++){int st=1<<(3*k);for(int r=0;r<D;r++)if(dig(r,k)==0){double t[8],o[8];for(int i=0;i<8;i++)t[i]=B[r+i*st];for(int i=0;i<8;i++){o[i]=0;for(int j=0;j<8;j++)o[i]+=k1[i][j]*t[j];}for(int i=0;i<8;i++)B[r+i*st]=o[i];}}
  for(int r=0;r<D;r++)A[(size_t)r*D+c]=B[r];}
 for(int q=0;q<D;q++){double S=0;for(int b=0;b<M4;b++)for(int u=0;u<2;u++)S+=beta*ip[dig(q,u*M4+b)][dig(q,((u+1)%2)*M4+b)]+beta;B[q]=exp(S/2);}
 for(int r=0;r<D;r++)for(int c=0;c<D;c++)A[(size_t)r*D+c]*=B[r]*B[c];
 free(B);return A;}
int main(void){setup();double beta=0.9,lam=0.7;
 for(int M4=1;M4<=2;M4++){int D;double*T=Tmat(M4,beta,lam,&D);double asym=0,t1=0,t2=0;for(int r=0;r<D;r++){t1+=T[(size_t)r*D+r];for(int c=0;c<D;c++){asym=fmax(asym,fabs(T[(size_t)r*D+c]-T[(size_t)c*D+r]));t2+=T[(size_t)r*D+c]*T[(size_t)c*D+r];}}
  printf("M4=%d dim=%d asymmetry %.1e  Tr T=%.10f brute Z(M3=1)=%.10f",M4,D,asym,t1,brute(1,M4,beta,lam)); if(M4==1)printf("  Tr T^2=%.8f brute Z(M3=2)=%.8f",t2,brute(2,1,beta,lam)); printf("\n");fflush(stdout);
  /* positivity: Cholesky of T + eps*Tr/D */
  double eps=1e-10*t1;int neg=0;double minp=1e300;for(int j=0;j<D&&!neg;j++){double*Tj=T+(size_t)j*D;for(int k=0;k<j;k++){} double d=Tj[j]+eps;for(int k=0;k<j;k++)d-=Tj[k]*Tj[k];if(d<=0){neg=1;printf("   NOT positive at pivot %d: %g\n",j,d);break;}minp=fmin(minp,d);d=sqrt(d);Tj[j]=d;for(int i=j+1;i<D;i++){double*Ti=T+(size_t)i*D;double s=Ti[j];for(int k=0;k<j;k++)s-=Ti[k]*Tj[k];Ti[j]=s/d;}}
  if(!neg)printf("   T_3 + 1e-10 Tr is positive definite (smallest pivot %.2e, trace %.3e)\n",minp,t1);
  free(T);}
 /* control: with lambda<0 positivity must be able to fail */
 {int D;double*T=Tmat(1,beta,-0.7,&D);double t1=0;for(int r=0;r<D;r++)t1+=T[(size_t)r*D+r];double eps=1e-10*t1;int neg=0;for(int j=0;j<D&&!neg;j++){double*Tj=T+(size_t)j*D;double d=Tj[j]+eps;for(int k=0;k<j;k++)d-=Tj[k]*Tj[k];if(d<=0){neg=1;printf("control lambda<0: not positive (pivot %d: %g), as expected\n",j,d);break;}d=sqrt(d);Tj[j]=d;for(int i=j+1;i<D;i++){double*Ti=T+(size_t)i*D;double s=Ti[j];for(int k=0;k<j;k++)s-=Ti[k]*Tj[k];Ti[j]=s/d;}}if(!neg)printf("control lambda<0: positive\n");}
 return 0;}
