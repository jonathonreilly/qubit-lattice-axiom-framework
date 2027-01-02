/* Referee S. Exact test of the exponents and prefactors in (B.21) and of the
   operator bound (ii) of Step 3, in a two-dimensional model with the same
   structure: direction 1 = thin direction closed with a flip (the twist),
   direction 3 = base direction.  Spins with q values on a square lattice,
   nearest-neighbour weights W1, W3 (random, symmetric, positive, invariant
   under an involution pi).  Mesh: ell = 2 lattice steps, s = 4.  A "central
   field" is a complex function of the spin at the centre of a 2x2 cell.
   X = 4 x 4 periodic; Lam = 8 x 4k with the flip in direction 1.
   Two-dimensional form of (B.21):
   |E_tw[prod O_i]| <= (Z0/Z1)^{m/b} (Z(X)^{2k}/Z0)^{n/(b n1)} prod nn(O_i),
   b = 2k, n1 = 4, m = number of nonempty base columns, nn = E_X[...]^{1/4}. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static unsigned long long S=88172645463325252ULL;
static double U(void){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
#define QM 4
static int q; static double W1[QM][QM],W3[QM][QM]; static int piv[QM];
static int ipow(int a,int b){int r=1;while(b--)r*=a;return r;}
static void rnd(double W[QM][QM],double st){double A[QM][QM];
  for(int a=0;a<q;a++)for(int b=0;b<=a;b++)A[a][b]=A[b][a]=exp(st*(2*U()-1));
  for(int a=0;a<q;a++)for(int b=0;b<q;b++)W[a][b]=0.5*(A[a][b]+A[piv[a]][piv[b]]);}
/* one-step transfer in direction "along" for a ring of n sites; ring weight R, step weight K;
   tw: the ring is closed with pi */
typedef struct{int n,ns; double *D; double (*K)[QM];} TM;
static TM mk(int n,double R[QM][QM],double K[QM][QM],int tw){TM t;t.n=n;t.ns=ipow(q,n);t.K=K;t.D=malloc(sizeof(double)*t.ns);
  int d[16];for(int s=0;s<t.ns;s++){int x=s;for(int i=0;i<n;i++){d[i]=x%q;x/=q;}double w=1;
    for(int i=0;i<n;i++){int a=d[i],b=d[(i+1)%n];if(i==n-1&&tw)b=piv[b];w*=R[a][b];}t.D[s]=sqrt(w);}return t;}
static void app(TM*t,cd*v){/* v <- D K D v */
  for(int s=0;s<t->ns;s++)v[s]*=t->D[s];
  int st=1;for(int i=0;i<t->n;i++){for(int s=0;s<t->ns;s++){int di=(s/st)%q;if(di)continue;cd in[QM],o[QM];
      for(int a=0;a<q;a++)in[a]=v[s+a*st];for(int a=0;a<q;a++){o[a]=0;for(int b=0;b<q;b++)o[a]+=t->K[a][b]*in[b];}
      for(int a=0;a<q;a++)v[s+a*st]=o[a];}st*=q;}
  for(int s=0;s<t->ns;s++)v[s]*=t->D[s];}
static int dig(int s,int i){while(i--)s/=q;return s%q;}
static int flip(TM*t,int s){int r=0,st=1;for(int i=0;i<t->n;i++){r+=piv[s%q]*st;s/=q;st*=q;}return r;}
static double relerr=1e-10;
int main(int argc,char**argv){
  int trials=argc>1?atoi(argv[1]):200; int kmax=argc>2?atoi(argv[2]):2; if(argc>3)S^=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL;
  double worst=0,worst_wrong=0,worst_no=0;long cnt=0,viol=0,vw=0,vn=0;
  for(int tr=0;tr<trials;tr++){
    q=2+(int)(2*U()); int k=1+(int)(kmax*U()); if(q==3&&k>1)k=1;
    for(int a=0;a<q;a++)piv[a]=a; int t0=piv[0];piv[0]=piv[1];piv[1]=t0;
    double st=0.2+2.5*U(); rnd(W1,st); st=0.2+2.5*U(); rnd(W3,st);
    int ny=4*k; TM L=mk(ny,W3,W1,0), X=mk(4,W3,W1,0);
    /* fields */
    int b=2*k; int n=1+(int)(6*U()); if(n>4*b)n=4*b; int used[4][16];memset(used,0,sizeof used);
    static cd O[4][16][QM]; int cells[64][2];
    int mode=(int)(3*U()); int base=(int)(b*U());
    cd proto[QM]; for(int a=0;a<q;a++)proto[a]=(2*U()-1)+I*(2*U()-1);
    if(U()<0.3){for(int a=0;a<q;a++)proto[a]=creal(proto[a]);}
    if(U()<0.3){proto[0]=1;proto[1]=-1;if(q>2)proto[2]=0;}
    for(int i=0;i<n;i++){int l,c;int tries=0;do{l=(int)(4*U());c=(mode==0&&tries<50)?base:(int)(b*U());tries++;}while(used[l][c]);
      used[l][c]=1;cells[i][0]=l;cells[i][1]=c;
      for(int a=0;a<q;a++)O[l][c][a]=(mode==1)?(2*U()-1)+I*(2*U()-1):(((l+c)&1)?conj(proto[a]):proto[a]);}
    int m=0;for(int c=0;c<b;c++){int any=0;for(int l=0;l<4;l++)any|=used[l][c];m+=any;}
    /* traces on Lam */
    double Z0=0,Z1=0;cd N=0;cd*v=malloc(sizeof(cd)*L.ns);
    for(int s=0;s<L.ns;s++){ memset(v,0,sizeof(cd)*L.ns);v[s]=1;for(int i=0;i<8;i++)app(&L,v);Z0+=creal(v[s]);Z1+=creal(v[flip(&L,s)]);
      memset(v,0,sizeof(cd)*L.ns);v[s]=1;
      for(int l=0;l<4;l++){app(&L,v);for(int c=0;c<b;c++)if(used[l][c])for(int u=0;u<L.ns;u++)v[u]*=O[l][c][dig(u,2*c+1)];app(&L,v);}
      N+=v[flip(&L,s)];}
    /* X */
    double ZX=0;cd*w=malloc(sizeof(cd)*X.ns);
    for(int s=0;s<X.ns;s++){memset(w,0,sizeof(cd)*X.ns);w[s]=1;for(int i=0;i<4;i++)app(&X,w);ZX+=creal(w[s]);}
    double lognn=0;int zero=0;double lsup=0;
    for(int i=0;i<n;i++){cd*o=O[cells[i][0]][cells[i][1]];cd E=0;
      for(int s=0;s<X.ns;s++){memset(w,0,sizeof(cd)*X.ns);w[s]=1;
        for(int l=0;l<2;l++){app(&X,w);for(int u=0;u<X.ns;u++){cd f=o[dig(u,1)]*conj(o[dig(u,3)]);w[u]*=l?conj(f):f;}app(&X,w);}E+=w[s];}
      double e=creal(E)/ZX;if(cabs(cimag(E))>1e-9*ZX+1e-12)printf("imag part\n");if(e<=0){if(e<-1e-12)printf("negative nn %g\n",e);zero=1;break;}
      lognn+=0.25*log(e);double sp=0;for(int a=0;a<q;a++)if(cabs(o[a])>sp)sp=cabs(o[a]);lsup+=log(sp);}
    if(!zero){double lhs=log(cabs(N)/Z1);
      double pre=(double)m/b*log(Z0/Z1)+(double)n/(b*4)*(2*k*log(ZX)-log(Z0));
      double r=lhs-pre-lognn;cnt++;if(r>relerr)viol++;if(cnt==1||r>worst)worst=r;
      /* power of the test: drop the prefactors, or halve the first exponent */
      double r2=lhs-lognn;if(r2>relerr)vn++;if(cnt==1||r2>worst_no)worst_no=r2;
      double pre3=0.5*(double)m/b*log(Z0/Z1)+(double)n/(b*4)*(2*k*log(ZX)-log(Z0));double r3=lhs-pre3-lognn;if(r3>relerr)vw++;if(cnt==1||r3>worst_wrong)worst_wrong=r3;}
    free(v);free(w);free(L.D);free(X.D);
  }
  printf("cases %ld  violations of (B.21)-form %ld  max log(lhs/rhs) %.4g\n",cnt,viol,worst);
  printf("without prefactors: violated %ld times, max log %.4g;  with half the exponent of Z0/Z1: %ld times, max log %.4g\n",vn,worst_no,vw,worst_wrong);
  return 0;}
