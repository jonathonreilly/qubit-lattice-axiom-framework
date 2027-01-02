// 3D Ising on tori, couplings K0,K1,K2>=0, field h. N0 = unit cube sides (or side 1 in the directions of D and arbitrary in the others).
// sup over |F|<=1, F function of the 2x2x2 spins = L1 distance of the marginals.  Lemma C.6 (b) for f=1,2,3.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
static double K[3],h; static int SM=8;
typedef struct{int i,a,b; int n; double*T,*A[34]; double lam; double tr[34];}Tm; // A[m]=T^m m<=16 ; A[33]=T^256
static Tm c_[200]; static int nc=0;
static void clr(){for(int q=0;q<nc;q++){for(int m=1;m<34;m++)if(c_[q].A[m])free(c_[q].A[m]);}nc=0;}
static void oth(int i,int*j,int*k){*j=i==0?1:0;*k=i==2?1:2;}
#define MX 13
static Tm*get(int i,int a,int b){ for(int q=0;q<nc;q++)if(c_[q].i==i&&c_[q].a==a&&c_[q].b==b)return&c_[q]; Tm*t=&c_[nc++]; memset(t,0,sizeof*t); t->i=i;t->a=a;t->b=b; int j,k;oth(i,&j,&k); int w=a*b,n=1<<w;t->n=n; size_t sz=(size_t)n*n*sizeof(double); double*T=malloc(sz),*D=malloc(n*sizeof(double));
  for(int s=0;s<n;s++){double e=0;for(int y=0;y<b;y++)for(int x=0;x<a;x++){int p=(s>>(x+a*y))&1,r=(s>>((x+1)%a+a*y))&1,u=(s>>(x+a*((y+1)%b)))&1; e+=K[j]*(p==r?1:-1)+K[k]*(p==u?1:-1)+h*(p?1:-1);}D[s]=exp(e/2);}
  for(int s=0;s<n;s++)for(int r=0;r<n;r++)T[(size_t)s*n+r]=D[s]*D[r]*exp(K[i]*(w-2*__builtin_popcount(s^r)));
  double*v=malloc(n*sizeof(double)),*u=malloc(n*sizeof(double));for(int q=0;q<n;q++)v[q]=1;double l=0;for(int it=0;it<5000;it++){cblas_dgemv(CblasRowMajor,CblasNoTrans,n,n,1,T,n,v,1,0,u,1);double nn=cblas_dnrm2(n,u,1),lo=l;l=nn/cblas_dnrm2(n,v,1);for(int q=0;q<n;q++)v[q]=u[q]/nn;if(it>5&&fabs(l-lo)<1e-16*l)break;} for(size_t q=0;q<(size_t)n*n;q++)T[q]/=l; t->lam=l; t->A[1]=T;
  for(int m=2;m<=MX;m++){t->A[m]=malloc(sz);cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,n,n,n,1,t->A[m-1],n,T,n,0,t->A[m],n);} double*A=malloc(sz),*B=malloc(sz);memcpy(A,t->A[8],sz);for(int q=0;q<5;q++){cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,n,n,n,1,A,n,A,n,0,B,n);double*z=A;A=B;B=z;}free(B);t->A[33]=A;
  for(int m=1;m<34;m++)if(t->A[m]){double x=0;for(int q=0;q<n;q++)x+=t->A[m][(size_t)q*n+q];t->tr[m]=x;} free(D);free(v);free(u);return t;}
static int feas(int i,const int*n){int j,k;oth(i,&j,&k);return n[j]*n[k]<=SM&&(n[i]<=MX||n[i]==257);}
static double logZ(const int*n){int b=-1,bs=99;for(int i=0;i<3;i++){int j,k;oth(i,&j,&k);if(n[i]<=MX&&n[j]*n[k]<=SM&&n[j]*n[k]<bs){b=i;bs=n[j]*n[k];}}if(b<0)return NAN;int j,k;oth(b,&j,&k);Tm*t=get(b,n[j],n[k]);return n[b]*log(t->lam)+log(t->tr[n[b]]);}
static double di(int i,const int*n){int m[3]={n[0],n[1],n[2]};m[i]*=2;return 2*logZ(n)-logZ(m);}
static double Si(int i,const int*n){int j,k;oth(i,&j,&k);if(n[j]*n[k]>SM||n[i]>MX)return NAN;return get(i,n[j],n[k])->tr[n[i]]-1;}
static double uu(const int*n,int mask){double m=0;for(int i=0;i<3;i++)if(mask>>i&1){int b[3];for(int q=0;q<3;q++)b[q]=(mask>>q&1)&&q!=i?2*n[q]:n[q];double x=di(i,b);if(isnan(x))return NAN;if(x>m)m=x;}return m;}
static int marg(const int*n,double*P){int b=-1,bs=99;for(int i=0;i<3;i++){int j,k;oth(i,&j,&k);if(feas(i,n)&&n[j]*n[k]<bs){b=i;bs=n[j]*n[k];}}if(b<0)return 0;int j,k;oth(b,&j,&k);Tm*t=get(b,n[j],n[k]);int N=t->n;double*C=n[b]==257?t->A[33]:t->A[n[b]-1];memset(P,0,256*sizeof(double)); int a=n[j];
  int*pr=malloc(N*sizeof(int)),*qr=malloc(N*sizeof(int)); for(int s=0;s<N;s++){int p0=0,p1=0;for(int y=0;y<2;y++)for(int x=0;x<2;x++)if((s>>(x+a*y))&1){int X[3];X[j]=x;X[k]=y;X[b]=0;p0|=1<<(X[0]+2*X[1]+4*X[2]);X[b]=1;p1|=1<<(X[0]+2*X[1]+4*X[2]);}pr[s]=p0;qr[s]=p1;}
  for(int s=0;s<N;s++)for(int r=0;r<N;r++)P[pr[s]|qr[r]]+=t->A[1][(size_t)s*N+r]*C[(size_t)r*N+s]; double z=0;for(int q=0;q<256;q++)z+=P[q];for(int q=0;q<256;q++)P[q]/=z;free(pr);free(qr);return 1;}
static double rnd(){return rand()/(RAND_MAX+1.0);}
int main(int c,char**v){int seed=c>1?atoi(v[1]):1,nit=c>2?atoi(v[2]):10;if(c>3)SM=atoi(v[3]);srand(seed);double w[4]={0},wu=0,wc=0,wa=0;long n_[4]={0},nu=0,ncc=0,na=0;static double P[256],Q[256];char inf[4][200]={"","","",""};
 for(int it=0;it<nit;it++){double k0[3];for(int q=0;q<3;q++){k0[q]=0.05+rnd();if(rnd()<0.25)k0[q]*=0.1;}double h0=rnd()<0.5?0:(rnd()-0.5)*2;
  for(int mask=1;mask<8;mask++){int f=__builtin_popcount(mask);int n0[3];for(int q=0;q<3;q++)n0[q]=(mask>>q&1)?1:2+rand()%2;double tgt=pow(4,1-f)/100*(rnd()<0.7?0.99:rnd());double lo=0,hi=1;for(int r=0;r<30;r++){double mid=(lo+hi)/2;clr();for(int q=0;q<3;q++)K[q]=mid*k0[q];h=h0;double u=uu(n0,mask);if(isnan(u)){lo=-1;break;}if(u>tgt)hi=mid;else lo=mid;}if(lo<=0)continue;clr();for(int q=0;q<3;q++)K[q]=lo*k0[q];double u=uu(n0,mask);if(!(u<=pow(4,1-f)/100)||u<1e-9)continue;
   int n1[3];for(int q=0;q<3;q++)n1[q]=(mask>>q&1)?2:n0[q];if(!marg(n1,Q))continue;int sd[12]={2,3,4,5,6,7,8,9,10,12,13,257};
   for(int x=0;x<12;x++)for(int y=0;y<12;y++)for(int z=0;z<12;z++){int N[3]={(mask&1)?sd[x]:n0[0],(mask&2)?sd[y]:n0[1],(mask&4)?sd[z]:n0[2]};if((!(mask&1)&&x)||(!(mask&2)&&y)||(!(mask&4)&&z))continue;if(!marg(N,P))continue;double t=0;for(int q=0;q<256;q++)t+=fabs(P[q]-Q[q]);n_[f]++;if(t/u>w[f]){w[f]=t/u;snprintf(inf[f],200,"mask=%d N0=(%d,%d,%d) N=(%d,%d,%d) K=(%.4f,%.4f,%.4f) h=%.3f u=%.3e",mask,n0[0],n0[1],n0[2],N[0],N[1],N[2],K[0],K[1],K[2],h,u);}}
   for(int j=0;j<3;j++)if((mask>>j&1)&&f>=2)for(int s=2;s<4;s++){int m[3]={n0[0],n0[1],n0[2]};m[j]=s*n0[j];double x=uu(m,mask&~(1<<j));if(!isnan(x)){nu++;if(x/u>wu)wu=x/u;}}
   for(int r=0;r<40;r++){int m[3];for(int q=0;q<3;q++)m[q]=1+rand()%3;int i=rand()%3,j=(i+1+rand()%2)%3;int mp[3]={m[0],m[1],m[2]};mp[j]=m[j]+rand()%5;int e[3]={m[0],m[1],m[2]};e[i]*=2;double l=di(i,mp),rr=(double)mp[j]/m[j]*(di(i,m)+Si(j,e))+2*Si(j,m);if(isnan(l)||isnan(rr)||rr<1e-9)continue;ncc++;if(l/rr>wc)wc=l/rr;}
  }clr();}
 for(int f=1;f<=3;f++)printf("C.6(b) f=%d: %ld boxes, worst sup|dF|/u=%.4f (claim <= %d) at %s\n",f,n_[f],w[f],25*((1<<(2*f))-1),inf[f]);printf("u(N00)/u: %ld worst %.4f (claim <=4)\n(Cc): %ld worst ratio %.4f (claim <=1)\n",nu,wu,ncc,wc);}
