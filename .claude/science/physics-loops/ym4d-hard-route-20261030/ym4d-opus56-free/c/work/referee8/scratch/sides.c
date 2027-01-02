// d=3, Y={0,1}, Y_0={0}, 2x2 torus. (i) weights under one-sided rotations a_x -> g a_x (b_x fixed), resp. b_x -> b_x g^-1 (a_x fixed).
// (ii) twist inequality with independent twists uR (on a) and uL (on b).   (iii) d=4-like check: a transverse plaquette couples the links (invariance only for the diagonal rotation)
#include "group.h"
#define M(a,b) mul_[a][b]
#define I(a) inv_[a]
static double wM[MAXG],wL[MAXG];
static int nb(int x,int m){int x0=x&1,x1=x>>1; return m==0?(1-x0)+2*x1:x0+2*(1-x1);}
static double W(const int*a,const int*b,const int V[2][4],const int uR[2][4],const int uL[2][4]){ double r=1;
  for(int x=0;x<4;x++){ r*=wL[M(M(V[0][x],V[1][nb(x,0)]),M(I(V[0][nb(x,1)]),I(V[1][x])))];
    for(int m=0;m<2;m++){int y=nb(x,m); r*=wM[M(M(uR[m][x],a[y]),M(I(V[m][x]),I(a[x])))]*wM[M(M(V[m][x],b[y]),M(I(uL[m][x]),I(b[x])))];}} return r;}
int main(void){ mkS3(); double bM=1.4,bL=0.8; for(int g=0;g<nG;g++){wM[g]=exp(-bM*(1-ch_[g]));wL[g]=exp(-bL*(1-ch_[g]));}
  int one[2][4]={{0}}; double dR=0,dD=0; for(int t=0;t<20000;t++){ int a[4],b[4],V[2][4],a2[4],b2[4]; for(int x=0;x<4;x++){a[x]=(int)(rnd()*nG);b[x]=(int)(rnd()*nG);for(int m=0;m<2;m++)V[m][x]=(int)(rnd()*nG);} int g=(int)(rnd()*nG);
    for(int x=0;x<4;x++){a2[x]=M(g,a[x]);b2[x]=M(b[x],I(g));} double w=W(a,b,V,one,one); dR=fmax(dR,fabs(W(a2,b,V,one,one)/w-1)); dD=fmax(dD,fabs(W(a2,b2,V,one,one)/w-1)); }
  printf("one-sided rotation: max relative change of the weight %.1e ; two-sided: %.1e\n",dR,dD);
  // twist inequality with independent uR,uL : sum over a and b separately for each V  (exact over a,b; exact over V for Z3)
  mkZ(3); for(int g=0;g<nG;g++){wM[g]=exp(-bM*(1-ch_[g]));wL[g]=exp(-bL*(1-ch_[g]));}
  int P4=81,P8=6561; double mx=0; double Z1=0; for(int t=0;t<25;t++){ int uR[2][4],uL[2][4]; for(int m=0;m<2;m++)for(int x=0;x<4;x++){uR[m][x]=t&&rnd()<.4?(int)(rnd()*3):0;uL[m][x]=t&&rnd()<.4?(int)(rnd()*3):0;}
    double Z=0; for(int v=0;v<P8;v++){int V[2][4],q=v;for(int m=0;m<2;m++)for(int x=0;x<4;x++){V[m][x]=q%3;q/=3;} double pl=1;for(int x=0;x<4;x++)pl*=wL[M(M(V[0][x],V[1][nb(x,0)]),M(I(V[0][nb(x,1)]),I(V[1][x])))];
      double sa=0,sb=0; for(int c=0;c<P4;c++){int s[4],r=c;for(int x=0;x<4;x++){s[x]=r%3;r/=3;} double p=1,p2=1; for(int m=0;m<2;m++)for(int x=0;x<4;x++){int y=nb(x,m);p*=wM[M(M(uR[m][x],s[y]),M(I(V[m][x]),I(s[x])))];p2*=wM[M(M(V[m][x],s[y]),M(I(uL[m][x]),I(s[x])))];}sa+=p;sb+=p2;} Z+=pl*sa*sb;}
    if(t==0)Z1=Z; else mx=fmax(mx,Z/Z1); }
  printf("independent twists on the two sides (Z3, 24 random): max Z(uR,uL)/Z(1)=%.6f\n",mx);
  // U(1)-like: single frozen site: is every function invariant under rotations at y'=1 also invariant under the constant rotation at y=0 ? compose with y'-rotation by the same constant
  int ok=1; for(int t=0;t<2000;t++){int a=(int)(rnd()*3),b=(int)(rnd()*3),V=(int)(rnd()*3),g=(int)(rnd()*3); int a1=M(M(g,a),I(g)),b1=M(M(g,b),I(g)),V1=M(M(g,V),I(g)); if(a1!=a||b1!=b||V1!=V)ok=0;} printf("abelian group: rotation at y composed with the same constant gauge rotation at y' is the identity: %s\n",ok?"yes":"no"); }
