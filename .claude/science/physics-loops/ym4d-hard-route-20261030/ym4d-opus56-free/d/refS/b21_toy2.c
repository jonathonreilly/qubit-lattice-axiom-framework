/* Referee S. Second test for (B.21) and Step 3 (ii), with power for the exponents.
   Same two-dimensional model as b21_toy.c (ell = 2, s = 4, X = 4x4, Lam = 8 x 4k,
   direction 1 closed with the flip), but a field may depend on the spin at the
   wall below the centre and on the central spin: O(a,b), a = wall, b = centre
   (functions on the closed cell; the argument is the same). In a low temperature
   Ising model O = 1(a != b) along a straight wall nearly saturates the factor Z0/Z1.
   Part A: |E_tw[prod O_i]| <= (Z0/Z1)^{m/b} (Z(X)^{2k}/Z0)^{n/(4b)} prod nn(O_i).
   Part B: operator bound (ii): for F = prod O_i in the slab of one layer (t = ell),
           |F^| <= (lam0/lam1)^{ell m} (Z(X)^2/lam0^4)^{n/8} prod nn(O_i),
           lam0, lam1 = top eigenvalues per lattice step in direction 3 without / with
           the flip, F^ normalised by lam1^ell; m = 1 if F != 1.                     */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static unsigned long long S=88172645463325252ULL;
static double U(void){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
#define QM 3
static int q; static double W1[QM][QM],W3[QM][QM]; static int piv[QM];
static int ipow(int a,int b){int r=1;while(b--)r*=a;return r;}
static void rnd(double W[QM][QM],double st,int ising){double A[QM][QM];
  if(ising){for(int a=0;a<q;a++)for(int b=0;b<q;b++)W[a][b]=a==b?1:exp(-2*st);return;}
  for(int a=0;a<q;a++)for(int b=0;b<=a;b++)A[a][b]=A[b][a]=exp(st*(2*U()-1));
  for(int a=0;a<q;a++)for(int b=0;b<q;b++)W[a][b]=0.5*(A[a][b]+A[piv[a]][piv[b]]);}
typedef cd M[QM][QM];
static int dig(int s,int i){while(i--)s/=q;return s%q;}
static double *ringw(int n,double R[QM][QM],int tw){int ns=ipow(q,n);double*D=malloc(sizeof(double)*ns);int d[16];
  for(int s=0;s<ns;s++){int x=s;for(int i=0;i<n;i++){d[i]=x%q;x/=q;}double w=1;for(int i=0;i<n;i++){int b=d[(i+1)%n];if(i==n-1&&tw)b=piv[b];w*=R[d[i]][b];}D[s]=w;}return D;}
/* v(new) = prod_i m_i[new_i][old_i] v(old) */
static void step(int n,int ns,M*m,cd*v){int st=1;for(int i=0;i<n;i++){for(int s=0;s<ns;s++){if((s/st)%q)continue;cd in[QM],o[QM];
      for(int a=0;a<q;a++)in[a]=v[s+a*st];for(int a=0;a<q;a++){o[a]=0;for(int b=0;b<q;b++)o[a]+=m[i][a][b]*in[b];}for(int a=0;a<q;a++)v[s+a*st]=o[a];}st*=q;}}
static void plain(int n,double K[QM][QM],M*m){for(int i=0;i<n;i++)for(int a=0;a<q;a++)for(int b=0;b<q;b++)m[i][a][b]=K[a][b];}
static void mul(int ns,double*D,cd*v){for(int s=0;s<ns;s++)v[s]*=D[s];}
static int flip(int n,int s){int r=0,st=1;for(int i=0;i<n;i++){r+=piv[s%q]*st;s/=q;st*=q;}return r;}
static double ZX;
static double nn4(cd O[QM][QM]){/* (E_X[4 reflected copies])^{1/4} */
  int ns=ipow(q,4);double*D=ringw(4,W3,0);cd*v=malloc(sizeof(cd)*ns);M m[4];cd E=0;double Z=0;
  for(int s=0;s<ns;s++){memset(v,0,sizeof(cd)*ns);v[s]=1;plain(4,W1,m);for(int i=0;i<4;i++){mul(ns,D,v);step(4,ns,m,v);}Z+=creal(v[s]);
    memset(v,0,sizeof(cd)*ns);v[s]=1;
    mul(ns,D,v);plain(4,W1,m);for(int a=0;a<q;a++)for(int b=0;b<q;b++){m[1][b][a]*=O[a][b];m[3][b][a]*=conj(O[a][b]);}step(4,ns,m,v);
    mul(ns,D,v);plain(4,W1,m);step(4,ns,m,v);
    mul(ns,D,v);step(4,ns,m,v);
    mul(ns,D,v);for(int a=0;a<q;a++)for(int b=0;b<q;b++){m[1][a][b]*=conj(O[a][b]);m[3][a][b]*=O[a][b];}step(4,ns,m,v);
    E+=v[s];}
  ZX=Z;free(D);free(v);double e=creal(E)/Z;if(fabs(cimag(E))>1e-8*Z)printf("imag\n");return e<=0?0:pow(e,0.25);}
static double topeig(int n,int tw){int ns=ipow(q,n);double*D=ringw(n,W1,tw);cd*v=malloc(sizeof(cd)*ns);for(int s=0;s<ns;s++)v[s]=1+0.1*U();M m[16];plain(n,W3,m);double l=0;
  for(int it=0;it<3000;it++){for(int s=0;s<ns;s++)v[s]*=sqrt(D[s]);step(n,ns,m,v);double t=0;for(int s=0;s<ns;s++){v[s]*=sqrt(D[s]);t+=creal(v[s]*conj(v[s]));}t=sqrt(t);for(int s=0;s<ns;s++)v[s]/=t;if(it>50&&fabs(t-l)<1e-15*t){l=t;break;}l=t;}
  free(D);free(v);return l;}
int main(int argc,char**argv){
  int trials=argc>1?atoi(argv[1]):500; if(argc>2)S^=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL;
  long cA=0,vA=0,hA=0,nA=0,cB=0,vB=0,hB=0,nB=0;double wA=-1e9,wB=-1e9,wh=-1e9,whB=-1e9;
  for(int tr=0;tr<trials;tr++){
    q=U()<0.75?2:3;int ising=U()<0.6;int k=(q==2&&U()<0.6)?2:1;if(q==2&&U()<0.05)k=3;
    for(int a=0;a<q;a++)piv[a]=a;piv[0]=1;piv[1]=0;
    rnd(W1,ising?0.1+1.6*U():0.2+2.5*U(),ising);rnd(W3,ising?0.1+1.6*U():0.2+2.5*U(),ising);
    int ny=4*k,b=2*k,ns=ipow(q,ny);static cd O[4][8][QM][QM];int used[4][8];memset(used,0,sizeof used);
    int mode=(int)(3*U());int l0=(int)(4*U());cd proto[QM][QM];int kind=(int)(3*U());
    for(int a=0;a<q;a++)for(int c=0;c<q;c++)proto[a][c]=kind==0?(a!=c):kind==1?(a==c?0.05*U():1):(2*U()-1)+I*(2*U()-1);
    int n=0,m=0;double lognn=0;int zero=0;
    for(int c=0;c<b;c++){int any=0;for(int l=0;l<4;l++){int on=mode==0?(l==l0):mode==1?(l==l0&&U()<0.6):(U()<0.4);if(!on)continue;used[l][c]=1;any=1;n++;
        for(int a=0;a<q;a++)for(int e=0;e<q;e++)O[l][c][a][e]=mode==2&&U()<0.5?(2*U()-1)+I*(2*U()-1):proto[a][e];
        double x=nn4(O[l][c]);if(x<=0)zero=1;else lognn+=log(x);}m+=any;}
    if(n&&!zero){double*D=ringw(ny,W3,0);cd*v=malloc(sizeof(cd)*ns);double Z0=0,Z1=0;cd N=0;M mm[16];
      for(int s=0;s<ns;s++){memset(v,0,sizeof(cd)*ns);v[s]=1;plain(ny,W1,mm);for(int i=0;i<8;i++){mul(ns,D,v);step(ny,ns,mm,v);}Z0+=creal(v[s]);Z1+=creal(v[flip(ny,s)]);
        memset(v,0,sizeof(cd)*ns);v[s]=1;for(int l=0;l<4;l++){mul(ns,D,v);plain(ny,W1,mm);for(int c=0;c<b;c++)if(used[l][c])for(int a=0;a<q;a++)for(int e=0;e<q;e++)mm[2*c+1][e][a]*=O[l][c][a][e];step(ny,ns,mm,v);
          mul(ns,D,v);plain(ny,W1,mm);step(ny,ns,mm,v);}N+=v[flip(ny,s)];}
      if(cabs(N)>1e-11*Z1){double lhs=log(cabs(N)/Z1),p1=(double)m/b*log(Z0/Z1),p2=(double)n/(4*b)*(2*k*log(ZX)-log(Z0));cA++;double r=lhs-p1-p2-lognn;if(r>1e-9)vA++;if(r>wA)wA=r;
        r=lhs-0.8*p1-p2-lognn;if(r>1e-9)hA++;if(r>wh)wh=r;r=lhs-lognn;if(r>1e-9)nA++;}
      free(D);free(v);}
    /* Part B: one layer in direction 3, cross-section 8 sites closed with the flip */
    if(q==2||U()<0.1){int nc=8,nS=ipow(q,nc);double lam0=topeig(nc,0),lam1=topeig(nc,1);double*D=ringw(nc,W1,1);
      double lnn=0;int nf=0,z=0;int us[4]={0};cd P[4][QM][QM];for(int l=0;l<4;l++)if(U()<0.45){us[l]=1;nf++;for(int a=0;a<q;a++)for(int e=0;e<q;e++)P[l][a][e]=U()<0.5?proto[a][e]:(2*U()-1)+I*(2*U()-1);double x=nn4(P[l]);if(x<=0)z=1;else lnn+=log(x);}
      if(nf&&!z){cd*ins=malloc(sizeof(cd)*nS);for(int s=0;s<nS;s++){cd f=1;for(int l=0;l<4;l++)if(us[l])f*=P[l][dig(s,2*l)][dig(s,2*l+1)];ins[s]=f;}
        cd*v=malloc(sizeof(cd)*nS);for(int s=0;s<nS;s++)v[s]=(2*U()-1)+I*(2*U()-1);M mm[16];plain(nc,W3,mm);double l=0;
        for(int it=0;it<4000;it++){for(int dag=0;dag<2;dag++){for(int s=0;s<nS;s++)v[s]*=sqrt(D[s]);step(nc,nS,mm,v);for(int s=0;s<nS;s++)v[s]*=D[s]*(dag?conj(ins[s]):ins[s]);step(nc,nS,mm,v);for(int s=0;s<nS;s++)v[s]*=sqrt(D[s]);}
          double t=0;for(int s=0;s<nS;s++)t+=creal(v[s]*conj(v[s]));t=sqrt(t);for(int s=0;s<nS;s++)v[s]/=t;if(it>50&&fabs(t-l)<1e-14*t){l=t;break;}l=t;}
        double norm=0.5*log(l)-2*log(lam1);double p1=2*log(lam0/lam1),p2=nf/8.0*(2*log(ZX)-4*log(lam0*0+topeig(4,0)*0+1));
        /* Z0(8 x L) ~ lam0^L; in (Z(X)^{2k}/Z0)^{n/(4b)}: length 4k = L, b = 2k */
        p2=nf/8.0*(2*log(ZX)-4*log(lam0));cB++;double r=norm-p1-p2-lnn;if(r>1e-9)vB++;if(r>wB)wB=r;r=norm-0.8*p1-p2-lnn;if(r>1e-9)hB++;if(r>whB)whB=r;r=norm-lnn;if(r>1e-9)nB++;
        free(ins);free(v);}
      free(D);}
  }
  printf("A: cases %ld, violations %ld, max log(lhs/rhs) %.4g | exponent of Z0/Z1 times 0.8: violated %ld, max %.4g | no prefactors: violated %ld\n",cA,vA,wA,hA,wh,nA);
  printf("B: cases %ld, violations %ld, max log(lhs/rhs) %.4g | exponent of lam0/lam1 times 0.8: violated %ld, max %.4g | no prefactors: violated %ld\n",cB,vB,wB,hB,whB,nB);
  return 0;}
