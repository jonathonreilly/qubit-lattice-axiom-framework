// Z_2 lattice gauge theory, d=3 (and d=4 for tiny boxes), couplings b[mu][nu] per plane.
// (1) brute force over ALL link configurations: Z, Ztw, Wilson loops, Polyakov pairs
// (2) operators built from the definitions of 1.1 / C.1 on all functions of the slice, traces of powers
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXD 4
typedef struct {int d,n[MAXD],V,L;} Box;
static double b[MAXD][MAXD];
static int site(const Box*B,const int*x){int s=0;for(int m=B->d-1;m>=0;m--)s=s*B->n[m]+((x[m]%B->n[m])+B->n[m])%B->n[m];return s;}
static void coord(const Box*B,int s,int*x){for(int m=0;m<B->d;m++){x[m]=s%B->n[m];s/=B->n[m];}}
static void mk(Box*B,int d,const int*n){B->d=d;B->V=1;for(int m=0;m<d;m++){B->n[m]=n[m];B->V*=n[m];}B->L=d*B->V;}
// brute force; labels of directions given by lab[] (so couplings can be permuted)
typedef struct {double Z,Ztw,W[8][8],Pol[8];} Res;
static void brute(const Box*B,Res*R){
  int np=0; static unsigned long long pm[4096]; static double wp[4096],wm[4096]; static int tw[4096];
  for(int s=0;s<B->V;s++){int x[4];coord(B,s,x);
    for(int m=0;m<B->d;m++)for(int k=m+1;k<B->d;k++){int y[4],z[4];memcpy(y,x,16);memcpy(z,x,16);y[m]++;z[k]++;
      pm[np]=(1ULL<<(s*B->d+m))^(1ULL<<(site(B,y)*B->d+k))^(1ULL<<(site(B,z)*B->d+m))^(1ULL<<(s*B->d+k));
      wp[np]=1;wm[np]=exp(-2*b[m][k]); tw[np]=(m==0&&k==1&&x[0]==0&&x[1]==0); np++; }}
  int nW=0; static unsigned long long lm[64];static int lt[64],lr[64];
  for(int T=1;T<=B->n[0]-1&&T<8;T++)for(int r=1;2*r<=B->n[1]&&r<8;r++){unsigned long long m=0;int x[4]={0,0,0,0};
    for(int t=0;t<T;t++){x[0]=t;x[1]=0;m^=1ULL<<(site(B,x)*B->d+0);x[1]=r;m^=1ULL<<(site(B,x)*B->d+0);}
    for(int s=0;s<r;s++){x[1]=s;x[0]=0;m^=1ULL<<(site(B,x)*B->d+1);x[0]=T;m^=1ULL<<(site(B,x)*B->d+1);}
    lm[nW]=m;lt[nW]=T;lr[nW]=r;nW++;}
  unsigned long long pl[8];int nP=0;for(int r=1;2*r<=B->n[1]&&r<8;r++){unsigned long long m=0;int x[4]={0,0,0,0};for(int t=0;t<B->n[0];t++){x[0]=t;x[1]=0;m^=1ULL<<(site(B,x)*B->d);x[1]=r;m^=1ULL<<(site(B,x)*B->d);}pl[nP++]=m;}
  memset(R,0,sizeof(*R));
  for(unsigned long long c=0;c<(1ULL<<B->L);c++){double w=1,wt=1;
    for(int p=0;p<np;p++){int s=__builtin_parityll(c&pm[p]);double f=s?wm[p]:1.0;w*=f;wt*=tw[p]?(s?1.0:wm[p]):f;}
    R->Z+=w;R->Ztw+=wt;
    for(int i=0;i<nW;i++)R->W[lt[i]][lr[i]]+=__builtin_parityll(c&lm[i])?-w:w;
    for(int i=0;i<nP;i++)R->Pol[i+1]+=__builtin_parityll(c&pl[i])?-w:w; }
  double N=pow(2,B->L); for(int i=0;i<nW;i++)R->W[lt[i]][lr[i]]/=R->Z; for(int i=0;i<nP;i++)R->Pol[i+1]/=R->Z; R->Z/=N;R->Ztw/=N; }
// operators: direction i, slice of the other directions
static int dimS; static int insertF=0;
static double* transfer(const Box*B,int dir,int twist,int*flipmask){ // twist only for dir>=2; flipmask: C_1 (dir 0) or C_0 (dir 1)
  int o[3],k=0,n[3];for(int m=0;m<B->d;m++)if(m!=dir){o[k]=m;n[k]=B->n[m];k++;}
  Box S;mk(&S,B->d-1,n);int D=S.d,l=S.L,dim=1<<l;dimS=dim;
  double*V=malloc(dim*sizeof(double));
  for(int c=0;c<dim;c++){double v=0;for(int s=0;s<S.V;s++){int x[4];coord(&S,s,x);for(int m=0;m<D;m++)for(int q=m+1;q<D;q++){int y[4],z[4];memcpy(y,x,16);memcpy(z,x,16);y[m]++;z[q]++;
      int bit=((c>>(s*D+m))^(c>>(site(&S,y)*D+q))^(c>>(site(&S,z)*D+m))^(c>>(s*D+q)))&1;
      if(twist&&o[m]==0&&o[q]==1&&x[m]==0&&x[q]==0)bit^=1;
      v+=b[o[m]][o[q]]*(bit?2.0:0.0);}}V[c]=v;}
  double*Kd=malloc(dim*sizeof(double));// K(U,U')=Kd[U^U']/2^l (normalised Haar), averaged over gauge group
  double*Kg=calloc(dim,sizeof(double));
  for(int c=0;c<dim;c++){double w=1;for(int s=0;s<S.V;s++)for(int m=0;m<D;m++)if((c>>(s*D+m))&1){double be=b[o[m]<dir?o[m]:dir][o[m]<dir?dir:o[m]];w*=exp(-2*be);}if(insertF==1&&(c&1))w=-w;Kd[c]=w/dim;}
  int ng=1<<S.V;for(int g=0;g<ng;g++){int mask=0;for(int s=0;s<S.V;s++){int x[4];coord(&S,s,x);for(int m=0;m<D;m++){int y[4];memcpy(y,x,16);y[m]++;int e=((g>>s)^(g>>site(&S,y)))&1;mask|=e<<(s*D+m);}}for(int c=0;c<dim;c++)Kg[c]+=Kd[c^mask]/ng;}
  double*T=malloc((size_t)dim*dim*sizeof(double));for(int c=0;c<dim;c++)for(int e=0;e<dim;e++)T[(size_t)c*dim+e]=exp(-V[c]/2)*Kg[c^e]*exp(-V[e]/2);
  if(flipmask){int mask=0;for(int s=0;s<S.V;s++){int x[4];coord(&S,s,x);for(int m=0;m<D;m++){ // C_1: links of direction 1 at x_1=0 in slice orth. to 0; C_0: links of direction 0 at x_0=0 in slice orth. to 1
        int t=(dir==0)?1:0;if(o[m]==t&&x[m]==0)mask|=1<<(s*D+m);}}*flipmask=mask;}
  free(V);free(Kd);free(Kg);return T;}
static double*mul(const double*A,const double*C,int n){double*R=calloc((size_t)n*n,sizeof(double));for(int i=0;i<n;i++)for(int k=0;k<n;k++){double a=A[(size_t)i*n+k];if(a!=0)for(int j=0;j<n;j++)R[(size_t)i*n+j]+=a*C[(size_t)k*n+j];}return R;}
static double trp(const double*T,int n,int p,int flip,int*dummy){double*R=malloc((size_t)n*n*sizeof(double));memcpy(R,T,(size_t)n*n*sizeof(double));for(int i=1;i<p;i++){double*Q=mul(R,T,n);free(R);R=Q;}double t=0;for(int i=0;i<n;i++)t+=R[(size_t)i*n+(i^flip)];free(R);return t;}

// slice orthogonal to 0 has directions (1,2): link index site*2+0 is direction 1 -> bit 0 is U_1 at the origin
int main(){ srand48(5); double worst=0,w2=0,wb=0; int viol=0;
  for(int rep=0;rep<60;rep++){ int n[3]={1,2,2}; Box B;mk(&B,3,n); double hi=(rep%3==0)?.4:(rep%3==1?.8:1.6);
    for(int m=0;m<3;m++)for(int k=m+1;k<3;k++)b[m][k]=drand48()*hi;
    insertF=0;double*T=transfer(&B,0,0,0);int D=dimS;insertF=1;double*A=transfer(&B,0,0,0);insertF=0;
    double*v=malloc(D*8),*u=malloc(D*8);for(int i=0;i<D;i++)v[i]=1;double l0=0;for(int it=0;it<3000;it++){double s=0;for(int i=0;i<D;i++){u[i]=0;for(int j=0;j<D;j++)u[i]+=T[i*D+j]*v[j];s+=u[i]*u[i];}s=sqrt(s);double s0=l0;l0=s;for(int i=0;i<D;i++)v[i]=u[i]/s;if(fabs(l0-s0)<1e-15*l0&&it>20)break;}
    double*T2=mul(T,T,D),*T3=mul(T2,T,D);double*T4=mul(T2,T2,D);double t1=0,t2=0,t4=0,a2=0,a4=0,q2=0,q4=0;
    for(int i=0;i<D;i++){t1+=T[i*D+i];t2+=T2[i*D+i];t4+=T4[i*D+i];for(int j=0;j<D;j++){a2+=A[i*D+j]*T[j*D+i];a4+=A[i*D+j]*T3[j*D+i];}
      int c=i;Box S;int nn[2]={2,2};mk(&S,2,nn);int bit=((c>>0)^(c>>(1*2+1))^(c>>(2*2+0))^(c>>1))&1;double f=bit?-1:1;q2+=f*T2[i*D+i];q4+=f*T4[i*D+i];}
    double S1=t1/l0-1, d1=2*log(t1)-log(t2); // N'=(1,2,2), N=(2,2,2), E_0N=(4,2,2)
    double df=fabs(a2/t2-a4/t4),dg=fabs(q2/t2-q4/t4); double r=(df>dg?df:dg)/(4*S1); if(r>worst)worst=r; if(r>1)viol++;
    if(d1<=.1){double x=S1/(.54*d1);if(x>w2)w2=x;} double x=(2*log(t2)-log(t4))/(.6*d1*d1);if(d1<=.1&&x>wb)wb=x;
    free(T);free(A);free(T2);free(T3);free(T4);free(u);free(v);}
  printf("C.5(a): 60 random couplings, plaquettes (0,1) and (1,2), boxes (2,2,2) and (4,2,2): max |diff|/(4S)=%.4f, violations %d\n",worst,viol);
  printf("1.2(b): max S/(.54 d)=%.4f ; 1.2(c): max d(E n)/(.6 d^2)=%.4f\n",w2,wb);return 0;}
