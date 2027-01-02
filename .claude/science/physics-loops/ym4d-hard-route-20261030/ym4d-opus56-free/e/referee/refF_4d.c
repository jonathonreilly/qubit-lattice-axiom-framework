/* Referee F.  Theorem FL tested in FOUR dimensions, m = 1 (r=2, D=4, M=6, gamma=1/8), on the exact torus arrays
     Z(L) = prod_{0<=j_i<L_i} ( mu^2 + sum_i (2 - 2cos(pi(j_i+1/2)/L_i)) ).
   Levels on the slice B: E_k, k in the product of the three sets, cosh E = 1 + (mu^2 + sum_{i=1..3}(2-2cos))/2,
   Z(T;B) = prod_k (e^{TE_k}+e^{-TE_k}).  mu = 0 is gapless and scale invariant in the limit (one sixteenth of the
   free Weyl fermion).  mu may depend on n: arrays that change with n.
   e_2(y) is computed without cancellation:  e_2 = y_1^2 prod(1+x^2) expm1(sum log1p(2x/(1+x^2)))/2.
   cc -O2 -o refF_4d refF_4d.c -lm ; one thread, < 10 MB.                                                    */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
typedef long double R;
static R mu2;
#define MAXL 700
static double c1[MAXL], c2[MAXL], c3[MAXL];
static void set(double *c, int L){ for(int j=0;j<L;j++){ double s=sin(M_PI*(j+.5)/(2.0*L)); c[j]=4*s*s; } }
/* lnlam1(B) = sum E_k ; also S1 = sum log1p(2x/(1+x^2)), S2 = sum log1p(x^2), x = exp(-2 t E_k) */
static void slice(int A,int B,int C,double t,R *lnl,R *S1,R *S2,double *Emin){
  set(c1,A); set(c2,B); set(c3,C);
  R l=0,s1=0,s2=0; double em=1e9;
  for(int i=0;i<A;i++) for(int j=0;j<B;j++) for(int k=0;k<C;k++){
    double u=((double)mu2+c1[i]+c2[j]+c3[k])/2;        /* cosh E - 1 */
    double E=log1p(u+sqrt(u*(u+2)));
    l+=E; if(E<em) em=E;
    double q=2*t*E;
    if(q<60){ double x=exp(-q); s1+=log1p(2*x/(1+x*x)); s2+=log1p(x*x); }
  }
  *lnl=l; *S1=s1; *S2=s2; if(Emin) *Emin=em;
}
static R LC; static int LCa;   /* lnlam1(a,a,a) */
static void seta(int a){ R s1,s2; slice(a,a,a,a,&LC,&s1,&s2,0); LCa=a; }
/* list y(v) for real v = B/a : returns e_2 and -log y_1 */
static R e2v(int a,int B1,int B2,int B3,R *mlogy1){
  R l,s1,s2; slice(B1,B2,B3,a,&l,&s1,&s2,0);
  R v=(R)B1*B2*B3/((R)a*a*a);
  R ly=a*(l-LC*v);                       /* log y_1 <= 0 */
  if(mlogy1) *mlogy1=-ly;
  return expl(2*ly+s2)*expm1l(s1)/2;
}
#define M 6
static R delta(int a,R *maxml){
  seta(a); R d=0,mm=0;
  for(int i=1;i<=M;i++) for(int j=i;j<=M;j++) for(int k=j;k<=M;k++){
    R ml, e=e2v(a,a*i,a*j,a*k,&ml); if(e>d) d=e; if(ml>mm) mm=ml; }
  if(maxml) *maxml=mm; return d;
}
int main(void){
  printf("Four dimensions, m = 1.  Columns: e_2(w) on n x (2n)^3; a = 2n; delta_a; delta_2a; delta_2a/delta_a^2; (5) max(-log y_1)/delta_a^(1/8);\n");
  printf("(4) max e_2(y(h,v2,v3))/delta_a over h = 6+1/a, 7.5, 12, 24 and v2,v3 in {1,3,6}; T^4(c_T-c_2T) at T = a, 2a, 4a\n");
  int ns[4]={3,5,8,0};
  double xs[]={0,0.25,0.5,1,1.5,2,3,4,5,6,8,10};
  for(int q=0;ns[q];q++){
    int n=ns[q], a=2*n;
    for(unsigned z=0;z<sizeof xs/sizeof *xs;z++){
      double x=xs[z]; mu2=(R)(x/n)*(x/n);
      R l,s1,s2; slice(2*n,2*n,2*n,n,&l,&s1,&s2,0);
      /* w: normalise by Z: Z/lam1^n = exp(S) with S = sum log1p(x_k) ; (1+x)^2 = (1+x^2)(1+2x/(1+x^2)) */
      R S=(s1+s2)/2; R e2w=expl(s2-2*S)*expm1l(s1)/2;
      R mm,d=delta(a,&mm);
      R w4=0; int hs[4]={6*a+1,(15*a)/2,12*a,24*a}; int vv[3]={1,3,6};
      if(a<=10) for(int i=0;i<4;i++) for(int j=0;j<3;j++) for(int k=j;k<3;k++){ R e=e2v(a,hs[i],a*vv[j],a*vv[k],0)/d; if(e>w4) w4=e; }
      R d2 = a<=10 ? delta(2*a,0) : -1;
      R tp[3]; int T=a;
      for(int i=0;i<3;i++,T*=2){ if(2*T>200){tp[i]=-1;continue;} R la,lb,u1,u2; slice(T,T,T,1,&la,&u1,&u2,0); slice(2*T,2*T,2*T,1,&lb,&u1,&u2,0);
        tp[i]=(R)T*(la-lb/8); }
      printf("n=%d mu*n=%5.2f  e2(w)=%.3Le  delta_a=%.3Le  delta_2a=%.3Le  ratio=%.3Le  (5)=%.3Lf  (4)=%.3Lf  T^4 dc: %.2Le %.2Le %.2Le\n",
        n,x,e2w,d,d2,d2<0?-1:d2/(d*d),mm/powl(d,0.125L),w4,tp[0],tp[1],tp[2]);
      fflush(stdout);
    }
  }
  return 0;
}
