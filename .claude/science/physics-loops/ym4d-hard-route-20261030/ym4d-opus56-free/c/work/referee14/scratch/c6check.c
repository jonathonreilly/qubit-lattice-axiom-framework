// exact spectra of the Z2 d=3 gauge transfer operators (dual Ising, F-even sector, 4 twisted sectors) for arbitrary integer sides.
// checks 1.2(b),(c), (Cb), (Cc) with arbitrary N'_j, d_f(N)<= d_f(E_iN)/2 + d_i(N), and log-convexity of the odd part in non-dyadic sides
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
typedef struct{long M;double*e[2][2];double l0;int a,b;}Sp; // eigenvalues per sector; a,b = the slice directions
static Sp spec(int A,int B,double ta,double tb,double tt){Sp r;int V=A*B;long M=V>0?1L<<(V-1):1;r.M=M;r.l0=0;double lta=log(ta),ltb=log(tb);double pw[32];pw[0]=1;for(int i=1;i<=V;i++)pw[i]=pw[i-1]*tt;
  double*D=malloc(M*8),*H=malloc(M*M*8);
  for(int ba=0;ba<2;ba++)for(int bb=0;bb<2;bb++){for(long s=0;s<M;s++){int na=0,nb=0;for(int y=0;y<B;y++)for(int x=0;x<A;x++){int i=x+A*y;int si=(s>>i)&1;int j=(x+1)%A+A*y;int d=si^((s>>j)&1);if(x==A-1)d^=ba;na+=d;j=x+A*((y+1)%B);d=si^((s>>j)&1);if(y==B-1)d^=bb;nb+=d;}D[s]=exp(0.5*(na*lta+nb*ltb));}
    for(long s=0;s<M;s++)for(long q=0;q<M;q++){int d=__builtin_popcountl(s^q);H[s*M+q]=D[s]*D[q]*(pw[d]+pw[V-d]);}
    double*ev=malloc(M*8);__LAPACK_int n=M,lw=-1,info;double qq;dsyev_("N","U",&n,H,&n,ev,&qq,&lw,&info);lw=(int)qq;double*wk=malloc(lw*8L);dsyev_("N","U",&n,H,&n,ev,wk,&lw,&info);free(wk);r.e[ba][bb]=ev;if(ev[M-1]>r.l0)r.l0=ev[M-1];}
  free(D);free(H);return r;}
static void fr(Sp*s){for(int i=0;i<4;i++)free(s->e[i/2][i%2]);}
static double Ssum(const Sp*s,int n){double x=0;for(int b=0;b<4;b++)for(long i=0;i<s->M;i++){double e=s->e[b/2][b%2][i]/s->l0;if(b==0&&i==s->M-1)continue;if(e>0)x+=pow(e,n);}return x;}
static double odda(const Sp*s,int n){double x=0;for(int b=2;b<4;b++)for(long i=0;i<s->M;i++){double e=s->e[b/2][b%2][i]/s->l0;if(e>0)x+=pow(e,n);}return x/(1+Ssum(s,n));} // walls orthogonal to a odd: plane (tau,b)
static double t[3];
static Sp sp(const int*n,int tau){int a=(tau+1)%3,b=(tau+2)%3;return spec(n[a],n[b],t[a],t[b],t[tau]);}
static double Sj(const int*n,int j){Sp s=sp(n,j);double x=Ssum(&s,n[j]);fr(&s);return x;}
static double dj(const int*n,int j){Sp s=sp(n,j);double x=Ssum(&s,n[j]),y=Ssum(&s,2*n[j]);fr(&s);return 2*log1p(x)-log1p(y);}
static double rnd(){return rand()/(RAND_MAX+1.0);}
#define UP(v,x) do{double _q=(x);if(_q>v)v=_q;}while(0)
int main(int c,char**v){srand(atoi(v[1]));int ntr=atoi(v[2]);double r12b=0,r12c=0,rcb=0,rcc=0,rcd=0,rconv=0,r13=0;long used=0;
  for(int k=0;k<ntr;k++){double sc=exp(log(0.02)+rnd()*log(48.0));for(int i=0;i<3;i++){t[i]=sc*exp(1.2*(rnd()-0.5));if(t[i]>0.98)t[i]=0.98;}
    int n[3];for(;;){for(int i=0;i<3;i++)n[i]=1+rand()%3;int i=rand()%3,j=(i+1+rand()%2)%3,l=3-i-j;int jp=n[j]+rand()%(3*n[j]);
      if(2*n[i]*n[l]>8||n[l]*jp>9)continue; // slices needed
      double S=Sj(n,i),d=dj(n,i);int E[3]={n[0],n[1],n[2]};E[i]*=2;double d2=dj(E,i);if(d<=0.1&&S>1e-12){UP(r12b,S/(0.54*d));UP(r12c,d2/(0.6*d*d));}UP(rcb,d2/(d+1e-14));
      int Np[3]={n[0],n[1],n[2]};Np[j]=jp;double dN=dj(Np,i);double SjE=Sj(E,j),SjN=Sj(n,j);UP(rcc,dN/((double)jp/n[j]*(d+SjE)+2*SjN));
      // (Cd): d_j(N) <= d_j(E_i N)/2 + d_i(N)
      UP(rcd,dj(n,j)/(0.5*dj(E,j)+d+1e-14));
      { int F[3]={n[0],n[1],n[2]};F[j]*=2; if(n[l]*F[j]<=9){double lhs=dj(F,i),rhs=2*d-2*dj(n,j)+dj(E,j);UP(r13,fabs(lhs-rhs));} }
      {Sp s=sp(n,i);int n1=1+rand()%3,n2=2*n1,L=n1+rand()%(n1+1);double th=(double)(L-n1)/n1;double o1=odda(&s,n1),o2=odda(&s,n2),oL=odda(&s,L);UP(rconv,oL/(pow(o1,1-th)*pow(o2,th)*(1+Ssum(&s,n1))));fr(&s);}
      used++;break;}
  }
  printf("trials %ld max ratio lhs/rhs: 1.2b %.4f  1.2c %.4f  Cb %.4f  Cc %.4f  lowering-ineq %.4f  odd interpolation %.4f | 1.3 identity error %.1e\n",used,r12b,r12c,rcb,rcc,rcd,rconv,r13);return 0;}
