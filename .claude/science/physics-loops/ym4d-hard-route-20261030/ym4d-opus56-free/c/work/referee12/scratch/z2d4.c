// Z_2 gauge theory d=4: eps(1,1,1,1) exactly (slices 2x2x2: 2^17 closed flux states) and lower bounds of Wilson loops
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double b4[4][4],a0[4][4],a1[4][4];static unsigned long long SS=1;
static double rnd(void){SS+=0x9E3779B97F4A7C15ULL;unsigned long long z=SS;z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;z^=z>>31;return (z>>11)/9007199254740992.0;}
static void setb(const double*B){int k=0;for(int m=0;m<4;m++)for(int v=m+1;v<4;v++){double b=B[k++];b4[m][v]=b4[v][m]=b;a0[m][v]=a0[v][m]=(1+exp(-2*b))/2;a1[m][v]=a1[v][m]=-expm1(-2*b)/2;}}
static void wht(double*f,int n){for(int h=1;h<(1<<n);h*=2)for(int i=0;i<(1<<n);i+=2*h)for(int j=i;j<i+h;j++){double x=f[j],y=f[j+h];f[j]=x+y;f[j+h]=x-y;}}
// slice graph: 3 directions dir[], sizes sz[], periodic or free
typedef struct{int V,L,Lp,np;int lk[64][3];int from[64],to[64];int free_id[64];int cyc[64];int pl[64][4],pm[64],pn[64];int idx[64][3];}SL; // cyc[l]: bitmask over free links: E_l for each link as function of closed chain coords
static int sid(const int*c,const int*s){return c[0]+s[0]*(c[1]+s[1]*c[2]);}
static void mk(SL*S,const int*dir,const int*s,int per){S->V=s[0]*s[1]*s[2];S->L=0;int lid[64][3];memset(lid,-1,sizeof lid);
  for(int x=0;x<S->V;x++){int c[3]={x%s[0],(x/s[0])%s[1],x/s[0]/s[1]};for(int m=0;m<3;m++){if(!per&&c[m]==s[m]-1)continue;int e[3]={c[0],c[1],c[2]};e[m]=(e[m]+1)%s[m];lid[x][m]=S->L;S->from[S->L]=x;S->to[S->L]=sid(e,s);S->lk[S->L][0]=dir[m];S->L++;}}
  S->np=0;for(int x=0;x<S->V;x++){int c[3]={x%s[0],(x/s[0])%s[1],x/s[0]/s[1]};for(int m=0;m<3;m++)for(int v=m+1;v<3;v++){if(!per&&(c[m]==s[m]-1||c[v]==s[v]-1))continue;int e[3]={c[0],c[1],c[2]},f[3]={c[0],c[1],c[2]};e[m]=(e[m]+1)%s[m];f[v]=(f[v]+1)%s[v];int*p=S->pl[S->np];p[0]=lid[x][m];p[1]=lid[sid(e,s)][v];p[2]=lid[sid(f,s)][m];p[3]=lid[x][v];S->pm[S->np]=dir[m];S->pn[S->np]=dir[v];S->idx[S->np][0]=c[0];S->idx[S->np][1]=c[1];S->idx[S->np][2]=c[2];S->np++;}}
  // spanning tree
  int par[64],pl[64],seen[64]={0},dep[64]={0};seen[0]=1;par[0]=-1;int ch=1;int tree[64]={0};while(ch){ch=0;for(int l=0;l<S->L;l++){int a=S->from[l],b=S->to[l];if(seen[a]&&!seen[b]){seen[b]=1;par[b]=a;pl[b]=l;dep[b]=dep[a]+1;tree[l]=1;ch=1;}else if(seen[b]&&!seen[a]){seen[a]=1;par[a]=b;pl[a]=l;dep[a]=dep[b]+1;tree[l]=1;ch=1;}}}
  S->Lp=0;memset(S->cyc,0,sizeof S->cyc);for(int l=0;l<S->L;l++){S->free_id[l]=-1;if(!tree[l]){int f=S->Lp++;S->free_id[l]=f;S->cyc[l]^=1<<f;int a=S->from[l],b=S->to[l];while(a!=b){if(dep[a]>=dep[b]){S->cyc[pl[a]]^=1<<f;a=par[a];}else{S->cyc[pl[b]]^=1<<f;b=par[b];}}}}}
static void arrays(const SL*S,int i,double*c,double*ev){int n=S->Lp;for(int E=0;E<(1<<n);E++){double p=1;for(int l=0;l<S->L;l++)p*=__builtin_parity(E&S->cyc[l])?a1[i][S->lk[l][0]]:a0[i][S->lk[l][0]];c[E]=p;}
  int pm[64];for(int k=0;k<S->np;k++){pm[k]=0;for(int q=0;q<4;q++){int f=S->free_id[S->pl[k][q]];if(f>=0)pm[k]^=1<<f;}}
  for(int u=0;u<(1<<n);u++){double s=0;for(int k=0;k<S->np;k++)if(__builtin_parity(u&pm[k]))s+=2*b4[S->pm[k]][S->pn[k]];ev[u]=exp(-s);}}
static double c_[1<<17],e_[1<<17],w_[1<<17];static SL per_[4];
static double eps1111(double*cons){double L2[4],L1[4];for(int i=0;i<4;i++){int n=per_[i].Lp;int S=1<<n;arrays(&per_[i],i,c_,e_);memcpy(w_,e_,sizeof(double)*S);wht(w_,n);double v0=w_[0]/S;double sc=0;for(int E=0;E<S;E++)sc+=c_[E];L1[i]=log(sc*v0);
    for(int E=0;E<S;E++){double q=w_[E]/S;w_[E]=q*q;}wht(w_,n);wht(c_,n);double t=0;for(int u=0;u<S;u++)t+=c_[u]*c_[u]*w_[u];L2[i]=log(t/S);}
  double m=0;for(int i=0;i<4;i++){double d=2*L1[i]-L2[i];if(d>m)m=d;double e=fabs(L2[i]-L2[0]);if(cons&&e>*cons)*cons=e;}return m;}
// lower bound on W(T,R) plane (mu,nu): slab with free b.c., 2x2x1 cells in (mu,nu,rho), infinite in the 4th direction
static double wlow(int mu,int nu,int*bt,int*br,double*W,double e){double best=-1e9;int ot[2],k=0;for(int m=0;m<4;m++)if(m!=mu&&m!=nu)ot[k++]=m;
  for(int o=0;o<2;o++){int dir[3]={mu,nu,ot[o]},s[3]={3,3,2};int i=ot[1-o];static SL S;mk(&S,dir,s,0);int n=S.Lp,M=1<<n;static double c[1<<17],ev[1<<17],v[1<<17],x[1<<17];arrays(&S,i,c,ev);for(int E=0;E<M;E++){c[E]=sqrt(c[E]);v[E]=c[E];}
    double l=0,lo=-1;for(int it=0;it<3000;it++){for(int E=0;E<M;E++)x[E]=v[E]*c[E];wht(x,n);for(int u=0;u<M;u++)x[u]*=ev[u]/M;wht(x,n);double nn=0;for(int E=0;E<M;E++){x[E]*=c[E];nn+=x[E]*x[E];}l=sqrt(nn);for(int E=0;E<M;E++)v[E]=x[E]/l;if(fabs(l-lo)<1e-15*l&&it>30)break;lo=l;}
    for(int T=1;T<=2;T++)for(int R=1;R<=2;R++){int pmask=0;for(int k2=0;k2<S.np;k2++)if(S.pm[k2]==mu&&S.pn[k2]==nu&&S.idx[k2][2]==0&&S.idx[k2][0]<T&&S.idx[k2][1]<R)for(int q=0;q<4;q++){int f=S.free_id[S.pl[k2][q]];if(f>=0)pmask^=1<<f;}
      for(int E=0;E<M;E++)x[E]=v[E]*c[E];wht(x,n);double z=0;for(int u=0;u<M;u++)z+=x[u]*x[u]*ev[u]/M*(__builtin_parity(u&pmask)?-1:1);z/=l;double f=log(z)/(T*R)-log(50*e)/2;if(f>best){best=f;*bt=T;*br=R;*W=z;}}}
  return best;}
int main(int c,char**v){SS=atoi(v[1]);int samp=atoi(v[2]);double cons=0;for(int i=0;i<4;i++){int d[3],k=0;for(int m=0;m<4;m++)if(m!=i)d[k++]=m;int s[3]={2,2,2};mk(&per_[i],d,s,1);}
  printf("closed flux states 2^%d\n",per_[0].Lp);double best=-1e9,bl[6]={0},be=0,bW=0;int bT=0,bR=0;long used=0;
  for(int t=0;t<2*samp;t++){double l[6],B[6];if(t<samp)for(int i=0;i<6;i++)l[i]=log(1e-3)+rnd()*(log(1.)-log(1e-3));else for(int i=0;i<6;i++)l[i]=bl[i]+(t<1.5*samp?0.4:0.1)*(2*rnd()-1);
    double lo=0,hi=1;for(int i=0;i<6;i++)B[i]=exp(l[i]);setb(B);double e=eps1111(&cons);if(e>0.01){for(int it=0;it<9;it++){double m=0.5*(lo+hi);double C[6];for(int i=0;i<6;i++)C[i]=m*B[i];setb(C);e=eps1111(&cons);if(e>0.01)hi=m;else lo=m;}for(int i=0;i<6;i++)B[i]*=lo;setb(B);e=eps1111(&cons);}
    if(e<1e-10)continue;used++;for(int m=0;m<4;m++)for(int q=m+1;q<4;q++){int T,R;double W;double f=wlow(m,q,&T,&R,&W,e);if(f>best){best=f;for(int i=0;i<6;i++)bl[i]=log(B[i]);be=e;bW=W;bT=T;bR=R;}}}
  printf("d=4 n=(1,1,1,1): %ld couplings with eps<=0.01; max [log W_low - log bound]/area = %.4f (must be <0); at b=(%.3g %.3g %.3g %.3g %.3g %.3g) eps=%.4g W(%d,%d)>=%.4g; log Z(2^4) from 4 directions agree to %.1e\n",used,best,exp(bl[0]),exp(bl[1]),exp(bl[2]),exp(bl[3]),exp(bl[4]),exp(bl[5]),be,bT,bR,bW,cons);
  // isotropic: largest beta passing the test
  double lo=0,hi=1;for(int it=0;it<30;it++){double m=0.5*(lo+hi),B[6]={m,m,m,m,m,m};setb(B);if(eps1111(NULL)>0.01)hi=m;else lo=m;}printf("isotropic Z_2 d=4: n=(1,1,1,1) passes for b<=%.4f (self-dual point 0.4407)\n",lo);}
