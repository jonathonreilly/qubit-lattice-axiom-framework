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
  group_init(argv[1]); bL=atof(argv[2]); bM=atof(argv[3]); int M2=atoi(argv[4]); int nr=atoi(argv[5]);
  NS=1;for(int l=0;l<9;l++){pw[l]=NS;NS*=NG;} NS=pw[8];
  double*f=malloc(NS*8),*tmp=malloc(NS*8); V2=malloc(NS*8);
  for(long u=0;u<NS;u++){int U[8];for(int l=0;l<8;l++)U[l]=(u/pw[l])%NG; double p=1; for(int x0=0;x0<2;x0++)for(int x1=0;x1<2;x1++)p*=w(bL,plaq(U,x0,x1)); V2[u]=sqrt(p);}
  int one[8]={0}; double Z1=Za(one,M2,f,tmp); printf("group %s bL=%g bM=%g M2=%d  Z(1)=%.12g\n",argv[1],bL,bM,M2,Z1);
  /* flat fields: g0 on edges x0=1->0 , g1 on edges x1=1->0 */
  double av0=0; double mn=2,mx=0;
  for(int g0=0;g0<NG;g0++)for(int g1=0;g1<NG;g1++)if(mul[g0][g1]==mul[g1][g0]){int a[8]={0}; a[lk(1,0,0)]=a[lk(1,1,0)]=g0; a[lk(0,1,1)]=a[lk(1,1,1)]=g1;
    int flat=1;for(int x0=0;x0<2;x0++)for(int x1=0;x1<2;x1++)if(plaq(a,x0,x1))flat=0; double Z=Za(a,M2,f,tmp)/Z1; if(!flat)printf("NOT FLAT\n"); if(g1==0)av0+=Z/NG; if(Z<mn)mn=Z; if(Z>mx)mx=Z;
    if(nr>=0&&NG<=6)printf("  flat (g0,g1)=(%d,%d): Z(a)/Z(1)=%.12f\n",g0,g1,Z);}
  printf("  flat fields: min ratio %.12f, max ratio %.12f ; mean over g of Z(a^(g))/Z(1) = %.14f  -> value %.14g\n",mn,mx,av0,av0*Z1);
  double m=0; for(int r=0;r<nr;r++){int a[8]; int k=1+rnd()%8; for(int l=0;l<8;l++)a[l]=(int)(rnd()%8)<k?(int)(rnd()%NG):0; int triv=1;for(int l=0;l<8;l++)if(a[l])triv=0; if(triv)continue; double Z=Za(a,M2,f,tmp)/Z1; if(Z>m)m=Z;}
  if(nr>0)printf("  %d random fields a: largest Z(a)/Z(1) = %.12f\n",nr,m);
  /* vacuum of T_2: power iteration, all a at once */
  for(long u=0;u<NS;u++)f[u]=1; double lam=0; for(int it=0;it<400;it++){T2(f,tmp);double S=0;for(long u=0;u<NS;u++)S+=f[u]*f[u];S=sqrt(S);double old=lam;lam=S;for(long u=0;u<NS;u++)f[u]/=S; if(fabs(old-lam)<1e-15*lam&&it>20)break;}
  double best=0;long cnt=0; for(long u=0;u<NS;u++)if(f[u]>best)best=f[u]; for(long u=0;u<NS;u++)if(f[u]>best*(1-1e-10))cnt++;
  printf("  vacuum of T_2: Omega(1)/max_a Omega(a) = %.14f ; number of a with Omega(a)=max: %ld\n",f[0]/best,cnt);
  if(NG<=6) for(int g0=0;g0<NG;g0++)for(int g1=0;g1<NG;g1++)if(mul[g0][g1]==mul[g1][g0]&&g0+g1){int a[8]={0}; a[lk(1,0,0)]=a[lk(1,1,0)]=g0; a[lk(0,1,1)]=a[lk(1,1,1)]=g1; long u=0;for(int l=0;l<8;l++)u+=a[l]*pw[l]; printf("  (Omega(a)/Omega(1))^2 for flat (%d,%d): %.12f\n",g0,g1,pow(f[u]/f[0],2));}
  return 0;}
