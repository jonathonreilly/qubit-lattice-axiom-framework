/* Test B: d=3 gauge theory with a finite group on Z_2 x Z_2 x Z_{M2}; links U_0,U_1 over y=0 set to a.
   Z_y(a) = kernel of T_2^{M2} at (a,a), T_2 = e^{-V/2} P K e^{-V/2}  (8 links (x,mu), x=(x0,x1) in Z_2^2). */
#include "group.h"
static long NS; static double bL,bM; static double*V2; static long pw[9];
static int lk(int x0,int x1,int mu){return 2*((x0&1)+2*(x1&1))+mu;}
static void Kstep(double*f,double*tmp){ double W[24][24]; for(int a=0;a<NG;a++)for(int b=0;b<NG;b++)W[a][b]=w(bM,mul[a][inv[b]])/NG;
  for(int l=0;l<8;l++){ long s=pw[l]; 
    for(long hi=0;hi<NS;hi+=s*NG)for(long lo=0;lo<s;lo++){ double v[24]; double*F=f+hi+lo; for(int a=0;a<NG;a++)v[a]=F[a*s];
      for(int a=0;a<NG;a++){double S=0;for(int b=0;b<NG;b++)S+=W[a][b]*v[b];F[a*s]=S;}}}
}
/* average over gauge rotations at the site x */
static void Pstep(double*f,double*tmp){
  for(int x0=0;x0<2;x0++)for(int x1=0;x1<2;x1++){
    int o0=lk(x0,x1,0),o1=lk(x0,x1,1),i0=lk(x0+1,x1,0),i1=lk(x0,x1+1,1); /* U_0(x-e0), U_1(x-e1), side 2 */
    memset(tmp,0,NS*8);
    long s1=pw[o0],s2=pw[o1],s3=pw[i0],s4=pw[i1];
    /* loop over all states; accumulate f(g U) */
    for(long u=0;u<NS;u++){ int a=(u/s1)%NG,b=(u/s2)%NG,c=(u/s3)%NG,d=(u/s4)%NG; long base=u-a*s1-b*s2-c*s3-d*s4; double S=0;
      for(int g=0;g<NG;g++){int gi=inv[g]; S+=f[base+mul[g][a]*s1+mul[g][b]*s2+mul[c][gi]*s3+mul[d][gi]*s4];} tmp[u]=S/NG;}
    memcpy(f,tmp,NS*8);
  }}
static void T2(double*f,double*tmp){ for(long u=0;u<NS;u++)f[u]*=V2[u]; Kstep(f,tmp); Pstep(f,tmp); for(long u=0;u<NS;u++)f[u]*=V2[u]; }
static int plaq(const int*U,int x0,int x1){return mul[mul[U[lk(x0,x1,0)]][U[lk(x0+1,x1,1)]]][mul[inv[U[lk(x0,x1+1,0)]]][inv[U[lk(x0,x1,1)]]]];}
static double Za(const int*a,int M2,double*f,double*tmp){ /* M2 even: |T^{M2/2} delta_a|^2 * |G|^8 */
  long u=0;for(int l=0;l<8;l++)u+=a[l]*pw[l]; memset(f,0,NS*8); f[u]=1; for(int i=0;i<M2/2;i++)T2(f,tmp); double S=0;for(long v=0;v<NS;v++)S+=f[v]*f[v]; return S*NS; }
int main(int argc,char**argv){
  group_init(argv[1]); bL=atof(argv[2]); bM=atof(argv[3]); int M2=atoi(argv[4]);
  NS=1;for(int l=0;l<9;l++){pw[l]=NS;NS*=NG;} NS=pw[8];
  double*f=malloc(NS*8),*tmp=malloc(NS*8); V2=malloc(NS*8); char*seen=calloc(NS,1);
  for(long u=0;u<NS;u++){int U[8];for(int l=0;l<8;l++)U[l]=(u/pw[l])%NG; double p=1; for(int x0=0;x0<2;x0++)for(int x1=0;x1<2;x1++)p*=w(bL,plaq(U,x0,x1)); V2[u]=sqrt(p);}
  int one[8]={0}; double Z1=Za(one,M2,f,tmp); long orb=0; double best=0,bestn=0,bestf=0; int bn[8]={0};
  long G4=NG*NG*NG*(long)NG;
  for(long u=0;u<NS;u++)if(!seen[u]){int U[8];for(int l=0;l<8;l++)U[l]=(u/pw[l])%NG; orb++;
    for(long c=0;c<G4;c++){int g[4]={(int)(c%NG),(int)(c/NG%NG),(int)(c/NG/NG%NG),(int)(c/NG/NG/NG)}; long v=0; for(int x0=0;x0<2;x0++)for(int x1=0;x1<2;x1++){int x=x0+2*x1,r=((x0+1)&1)+2*x1,t=x0+2*((x1+1)&1); v+=mul[mul[g[x]][U[2*x]]][inv[g[r]]]*pw[2*x]+mul[mul[g[x]][U[2*x+1]]][inv[g[t]]]*pw[2*x+1];} seen[v]=1;}
    int flat=1;double wp=1;for(int x0=0;x0<2;x0++)for(int x1=0;x1<2;x1++){int p=plaq(U,x0,x1);if(p)flat=0;wp*=w(bL,p);}
    if(u==0)continue; double Z=Za(U,M2,f,tmp)/Z1; if(flat){if(Z>bestf)bestf=Z;} else {if(Z>best)best=Z; if(Z/wp>bestn){bestn=Z/wp;memcpy(bn,U,sizeof bn);}} }
  printf("group %s bL=%g bM=%g M2=%d: gauge orbits of a: %ld\n  largest Z(a)/Z(1), a not flat: %.10f ; with the plaquette weights over y divided out: %.10f ; largest over nontrivial flat a: %.10f\n",argv[1],bL,bM,M2,orb,best,bestn,bestf);
  return 0;}
