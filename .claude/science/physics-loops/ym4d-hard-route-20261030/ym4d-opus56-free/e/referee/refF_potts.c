// Referee F.  Exact q=3 Potts model on n x 2n tori (2D analogue of Theorem FL; an interacting model, not free fermions).
// Tr T^t = sum over orbit representatives s of (orbit size) <T^k s, T^l s>, k+l = t; orbits under rotations, reflection and S_3.
// Output: e_2..e_5 of the weights w_i = lam_i^n/Z(n;2n) for n = 3,4,5,6 and the crossing check Z(6;8) = Z(8;6).
// Build: clang -O3 -march=native -o refF_potts refF_potts.c -lm ; run: ./refF_potts [list of K-Kc]   (about 2.5 minutes for each coupling)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int p3[20];
static void apply(double *x, const double *h, int L, double g, double c){     // x -> c * D^(1/2) (prod B) D^(1/2) x
  int N=p3[L];
  for(int i=0;i<N;i++) x[i]*=h[i];
  for(int i=0;i<L;i++){ int st=p3[i];
    for(int o=0;o<N;o+=3*st) for(int k=o;k<o+st;k++){
      double a=x[k],b=x[k+st],d=x[k+2*st],s=a+b+d; x[k]=g*a+s; x[k+st]=g*b+s; x[k+2*st]=g*d+s; } }
  for(int i=0;i<N;i++) x[i]*=h[i]*c;
}
// log of Z(t;L) exp(-t L f0), t = 1..tm (tr[t])
static void traces(double K,int L,int tm,double f0,double *tr){
  int N=p3[L]; double g=exp(K)-1, c=exp(-L*f0);
  double *h=malloc(N*sizeof(double)),*x=malloc(N*sizeof(double)),*y=malloc(N*sizeof(double));
  char *seen=calloc(N,1); int s[20];
  for(int i=0;i<N;i++){ int e=0; for(int j=0;j<L;j++) s[j]=i/p3[j]%3; for(int j=0;j<L;j++) e+= s[j]==s[(j+1)%L]; h[i]=exp(K*e/2); }
  static const int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int t=0;t<=tm;t++) tr[t]=0;
  int norb=0;
  for(int i=0;i<N;i++) if(!seen[i]){ int size=0; norb++;
    for(int j=0;j<L;j++) s[j]=i/p3[j]%3;
    for(int r=0;r<L;r++) for(int f=0;f<2;f++) for(int q=0;q<6;q++){ int v=0;
      for(int j=0;j<L;j++) v+=P[q][s[((f?L-j:j)+r)%L]]*p3[j];
      if(!seen[v]){ seen[v]=1; size++; } }
    for(int k=0;k<N;k++) x[k]=0; x[i]=1;
    for(int k=0;2*k+1<=tm;k++){            // x = T^k s ; y = T^(k+1) s
      for(int j=0;j<N;j++) y[j]=x[j];
      apply(y,h,L,g,c);
      double a=0,b=0; for(int j=0;j<N;j++){ a+=x[j]*y[j]; b+=y[j]*y[j]; }
      tr[2*k+1]+=size*a; if(2*k+2<=tm) tr[2*k+2]+=size*b;
      double *z=x; x=y; y=z; } }
  fprintf(stderr,"K=%.3f L=%d orbits %d\n",K,L,norb);
  for(int t=1;t<=tm;t++) tr[t]=log(tr[t]);
  free(h);free(x);free(y);free(seen);
}
int main(int argc,char **argv){
  p3[0]=1; for(int i=1;i<20;i++) p3[i]= i<=18? 3*p3[i-1]:0;
  double Kc=log(1+sqrt(3)), dk[20]={-.2,-.1,-.05,0,.05,.1,.2}, a[40],b[40]; int nk=7;
  if(argc>1){ nk=argc-1; for(int i=0;i<nk && i<20;i++) dk[i]=atof(argv[i+1]); }
  printf("q=3 Potts, Kc = %.6f\n",Kc);
  for(int i=0;i<nk;i++){ double K=Kc+dk[i];
    traces(K,6,8,0,a); double f0=(a[8]-a[7])/6;
    traces(K,6,8,f0,a); traces(K,8,6,f0,b);
    printf("K-Kc = %+.2f   crossing: log Z(8;6) - log Z(6;8) = %.1e\n",dk[i],a[8]-b[6]);
    for(int n=3;n<=6;n++){ traces(K,2*n,5*n,f0,a);
      double e[6]={1},p[6]; for(int j=1;j<=5;j++) p[j]=exp(a[j*n]-j*a[n]);
      for(int l=1;l<=5;l++){ e[l]=0; for(int j=1;j<=l;j++) e[l]+=(j%2?1:-1)*e[l-j]*p[j]; e[l]/=l; }
      printf("   n=%d  e_2=%.4e  e_3=%.4e  e_4=%.4e  e_5=%.4e   fold=%.5f\n",n,e[2],e[3],e[4],e[5],2*a[n]-a[2*n]); fflush(stdout); }
  }
  return 0;
}
