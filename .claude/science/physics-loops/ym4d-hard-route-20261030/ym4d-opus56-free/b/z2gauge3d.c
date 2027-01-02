// 3D Z2 lattice gauge theory on tori: twisted transfer matrices, built directly on LINK variables' electric basis.
// Slice b x c. Gauge-invariant electric states: closed loops e = e0(chi) + sum_p n_p dp, n mod global complement.
// T_B = V_B^{1/2} K V_B^{1/2}; K diagonal (cosh,sinh per link), V_B = prod_p exp(beta s_p X_p), X_p flips the 4 links of p.
// Independent check: brute-force sum over all link configurations on 3 x 3 x 3 is too large (2^81), so the twisted
// partition functions are compared between frames (crossing), which is the statement used in the proof.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
typedef struct{int n; double*w;} Sp;
static Sp spec(int b,int c,int chi1,int chi2,int B,double be){
  int np=b*c, full=1<<np, h=full/2; // representatives: n with top bit 0
  // links: h(x,y): x->x+1 id=2*(x*c+y);  v(x,y): y->y+1 id=2*(x*c+y)+1. plaquette p=(x,y): h(x,y),v(x+1,y),h(x,y+1),v(x,y)
  #define LH(x,y) (1ULL<<(2*(((x)%b)*c+((y)%c))))
  #define LV(x,y) (1ULL<<(2*(((x)%b)*c+((y)%c))+1))
  unsigned long long pl[32],e0=0;
  for(int x=0;x<b;x++)for(int y=0;y<c;y++)pl[x*c+y]=LH(x,y)^LV(x+1,y)^LH(x,y+1)^LV(x,y);
  // chi1: electric loop winding in direction 1 (odd under flipping the direction-1 links at x=0)
  if(chi1)for(int x=0;x<b;x++)e0^=LH(x,0);
  if(chi2)for(int y=0;y<c;y++)e0^=LV(0,y);
  double *k=malloc(full*sizeof(double));
  double lc=log(cosh(be))-be, ls=log(sinh(be))-be; int nl=2*b*c;
  for(int n=0;n<full;n++){unsigned long long e=e0;for(int p=0;p<np;p++)if(n>>p&1)e^=pl[p];int m=__builtin_popcountll(e);k[n]=exp(0.5*((nl-m)*lc+m*ls));}
  // V_B matrix element <n|V|n'> = prod_p (n_p==n'_p ? cosh : s_p sinh) e^{-beta}, summed over n' and its complement;
  // twisted plaquette p=0 has s=-1. (complement class carries no extra sign: prod X_p = 1 on closed electric loops)
  double cb=cosh(be)*exp(-be), sb=sinh(be)*exp(-be);
  double *v=malloc(full*sizeof(double)); for(int d=0;d<full;d++){int m=__builtin_popcount(d);v[d]=pow(cb,np-m)*pow(sb,m)*((B&&(d&1))?-1:1);}
  double*A=malloc((size_t)h*h*sizeof(double)); int all=full-1;
  for(int i=0;i<h;i++)for(int j=0;j<h;j++){int d=i^j;A[(size_t)i*h+j]=k[i]*k[j]*(v[d]+v[d^all]);}
  Sp s;s.n=h;s.w=malloc(h*sizeof(double));char jz='N',ul='U';__LAPACK_int N=h,lw=-1,info;double q;
  dsyev_(&jz,&ul,&N,A,&N,s.w,&q,&lw,&info);lw=(int)q;double*wk=malloc(lw*sizeof(double));
  dsyev_(&jz,&ul,&N,A,&N,s.w,wk,&lw,&info); if(info)printf("info %d\n",(int)info);
  free(wk);free(A);free(v);free(k);return s;}
static double tr(Sp s,int t){double r=0;for(int i=s.n-1;i>=0;i--)r+=pow(s.w[i]>0?s.w[i]:0,t);return r;}
int main(){ double bs[]={0.2,0.5,0.7,0.7614,0.9,1.3};
 for(int q=0;q<6;q++){double be=bs[q];Sp a[2][2][2],g[2][2][2];double mn=1,dom=0,cr=0;
  for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int B=0;B<2;B++){a[x][y][B]=spec(3,3,x,y,B,be);g[x][y][B]=spec(3,4,x,y,B,be);
    double top=a[0][0][0].n?1:1;(void)top;mn=fmin(mn,fmin(a[x][y][B].w[0],g[x][y][B].w[0]));}
  // sectors and twisted sums. box (3,3,4) with axes (1,2,3).
  // frame 3: time 4, slice (1,2)=(3,3).  Z[k13][k23][e12]
  // frame 1: time 3, slice (2,3)=(3,4).  Z[k12][k13][e23]
  double S3[2][2][2],S1[2][2][2];
  for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int B=0;B<2;B++){S3[x][y][B]=tr(a[x][y][B],4);S1[x][y][B]=tr(g[x][y][B],3);}
  for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int B=0;B<2;B++){dom=fmax(dom,S3[x][y][B]/S3[0][0][B]);dom=fmax(dom,S3[0][0][B]/S3[0][0][0]);
      dom=fmax(dom,S1[x][y][B]/S1[0][0][B]);dom=fmax(dom,S1[0][0][B]/S1[0][0][0]);}
  double Z3[2][2][2],Z1[2][2][2],zmin=1e300;
  for(int e12=0;e12<2;e12++)for(int e13=0;e13<2;e13++)for(int e23=0;e23<2;e23++){double u=0,v=0;
    for(int x=0;x<2;x++)for(int y=0;y<2;y++){ u+=((e13*x+e23*y)&1?-1:1)*S3[x][y][e12]; v+=((e12*x+e13*y)&1?-1:1)*S1[x][y][e23];}
    Z3[e12][e13][e23]=u;Z1[e12][e13][e23]=v; zmin=fmin(zmin,u/S3[0][0][0]); cr=fmax(cr,fabs(u-v)/S3[0][0][0]);}
  // crossing lemma: N_1 = Z^{(1)}_{0,0} = (1/2) sum over chi_1=0 sectors of frame 3 (B any)
  double N1=S1[0][0][0],c=0;for(int y=0;y<2;y++)for(int B=0;B<2;B++)c+=S3[0][y][B];
  double N3=S3[0][0][0],c3=0; // N_3 in frame 1: chi_3=0 (second spatial axis), chi_2 and e23 free
  for(int x=0;x<2;x++)for(int B=0;B<2;B++)c3+=S1[x][0][B];
  printf("beta=%.4f  min eigenvalue %.2e  crossing of all 8 twists %.1e  N1: %.1e  N3: %.1e  max domination ratio %.12f  min Z^e/N %.3e  Z^{(12)}/Z %.6f\n",
     be,mn,cr,fabs(0.5*c/N1-1),fabs(0.5*c3/N3-1),dom,zmin,Z3[1][0][0]/Z3[0][0][0]);
  for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int B=0;B<2;B++){free(a[x][y][B].w);free(g[x][y][B].w);}
 } return 0;}
