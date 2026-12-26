/* referee Y: Step 4 of the proof of Theorem 12 (a) on an exactly solvable model: 2D Ising torus (couplings K1,K2, field h), s=6, squares of side s/2=3
   (walls through sites), w a function in [0,1] of the 4 interior spins, no symmetry, w^{(q')} its mirror images.
   (i)   E_Lam[w] <= E_Lam[prod w^(q')]^{s^2/(4v)}
   (ii)  Z(Lam) E_Lam[prod w^(q')] <= ( Z(X) E_X[prod w^(q')] )^{v/s^2} <= ( Z(X) E_X[w] )^{v/s^2}
   (iii) E_Lam[w] <= ( Z(X)^{v/s^2}/Z(Lam) )^{s^2/(4v)} E_X[w]^{1/4} */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double K1,K2,h,w[16];
static double rnd(void){return (random()+.5)/2147483648.0;}
/* mode 0: no w, 1: w only in the square (0,0), 2: all squares */
static double part(int nx,int ny,int mode){ /* nx,ny = numbers of squares (even) in the two directions; row direction x (width 3nx), transfer in y */
 int W=3*nx,S=1<<W,a,b,x,r,q;double*diag=malloc(sizeof(double)*S),tr=0;double*v=malloc(sizeof(double)*S),*u=malloc(sizeof(double)*S);
 for(a=0;a<S;a++){double e=0;for(x=0;x<W;x++){int s1=(a>>x&1)?1:-1,s2=(a>>((x+1)%W)&1)?1:-1;e+=K1*s1*s2+h*s1;}diag[a]=exp(e);}
 double t[2][2];for(a=0;a<2;a++)for(b=0;b<2;b++)t[a][b]=exp(K2*(a==b?1:-1));
 for(a=0;a<S;a++){memset(v,0,sizeof(double)*S);v[a]=1;
  for(r=0;r<ny;r++){int step;for(step=0;step<3;step++){ /* rows 3r -> 3r+1 -> 3r+2 -> 3r+3 */
    for(b=0;b<S;b++)v[b]*=diag[b];
    if(step!=1){for(x=0;x<W;x++){int bit=1<<x;for(b=0;b<S;b++)if(!(b&bit)){double p=v[b],qv=v[b|bit];v[b]=t[0][0]*p+t[1][0]*qv;v[b|bit]=t[0][1]*p+t[1][1]*qv;}}}
    else for(q=0;q<nx;q++){ /* wall site 3q: plain; interior sites 3q+1,3q+2: 4x4 block with w */
      int bit=1<<(3*q);for(b=0;b<S;b++)if(!(b&bit)){double p=v[b],qv=v[b|bit];v[b]=t[0][0]*p+t[1][0]*qv;v[b|bit]=t[0][1]*p+t[1][1]*qv;}
      int sh=3*q+1,mask=3<<sh,c,d;int on=mode==2||(mode==1&&q==0&&r==0);
      for(b=0;b<S;b++)if(!(b&mask)){double in[4],out[4];for(c=0;c<4;c++)in[c]=v[b|c<<sh];
        for(d=0;d<4;d++){out[d]=0;for(c=0;c<4;c++){double m=t[c&1][d&1]*t[c>>1][d>>1];if(on){ /* spins: lower row c=(c0,c1), upper row d; mirror in x if q odd, in y if r odd */
             int lo=c,up=d;if(r&1){lo=d;up=c;}if(q&1){lo=(lo>>1)|((lo&1)<<1);up=(up>>1)|((up&1)<<1);}m*=w[lo|up<<2];}out[d]+=in[c]*m;}}
        for(d=0;d<4;d++)v[b|d<<sh]=out[d];}}
  }}
  tr+=v[a];}
 free(diag);free(v);free(u);return tr;}
int main(int c,char**v){int it,n=c>1?atoi(v[1]):200;long bad=0;double r1=-1e9,r2=-1e9,r3=-1e9,gain=0;srandom(5);
 for(it=0;it<n;it++){int i;K1=1.2*rnd();K2=1.2*rnd();h=(rnd()-.5)*(rnd()<.5?0:1);double sp=rnd();for(i=0;i<16;i++)w[i]=rnd()<sp?(rnd()<.5?1:rnd()):0;w[random()%16]=rnd();
  int nx=2,ny=2*(1+random()%3);if(it%50==0){nx=4;ny=4;}
  double ZX=part(2,2,0),X1=part(2,2,1)/ZX,X2=part(2,2,2)/ZX,Z=part(nx,ny,0),L1=part(nx,ny,1)/Z,L2=part(nx,ny,2)/Z,k=nx*ny/4.0;
  double a=log(L1)-log(L2)/(4*k),b1=log(Z*L2)-k*log(ZX*X2),b2=log(X2)-log(X1),d=log(L1)-((k*log(ZX)-log(Z))/(4*k)+log(X1)/4);
  if(a>1e-9||b1>1e-9||b2>1e-9||d>1e-9){bad++;printf("violation it=%d nx=%d ny=%d %g %g %g %g\n",it,nx,ny,a,b1,b2,d);}
  if(a>r1)r1=a;if(b1>r2)r2=b1;if(d>r3)r3=d;}
 printf("%d cases, violations %ld; largest log(lhs/rhs): (i) %.4g (ii) %.4g (iii) %.4g\n",n,bad,r1,r2,r3);(void)gain;return 0;}
