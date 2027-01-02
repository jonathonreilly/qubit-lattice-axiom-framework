/* Test C: the operator T in direction 0 of Theorem 5 for d=3, n_1=2, M_2=2, Y_0={0}, finite group.
   variables: U_1(x1,1) (2 links), U_2(x1,0), U_2(x1,1) (4 links). T=P' e^{-V/2} K e^{-V/2}.
   Prints Tr T^{n0}, Tr T^{n0} P_y for n0=2,4,6,8 and the largest eigenvalues in both sectors. */
#include "group.h"
static long NS,pw[7]; static double bL,bM;
/* link numbering: 0,1: U1(x1=0,1 ; y=1) ; 2,3: U2(x1=0,1 ; y=0) ; 4,5: U2(x1=0,1 ; y=1) */
static long act(long u,int g0,int g1,int h){ /* gauge rotations g_{x1} at (x1,1), h at (x1,0) for both x1 */
  int U[6];for(int l=0;l<6;l++)U[l]=(u/pw[l])%NG; int g[2]={g0,g1}; int W[6];
  for(int x=0;x<2;x++){ W[x]=mul[mul[g[x]][U[x]]][inv[g[(x+1)&1]]]; W[2+x]=mul[mul[h][U[2+x]]][inv[g[x]]]; W[4+x]=mul[mul[g[x]][U[4+x]]][inv[h]]; }
  long v=0;for(int l=0;l<6;l++)v+=W[l]*pw[l]; return v; }
int main(int argc,char**argv){
  group_init(argv[1]); bL=atof(argv[2]); bM=atof(argv[3]);
  NS=1;for(int l=0;l<7;l++){pw[l]=NS;NS*=NG;} NS=pw[6];
  double*V=malloc(NS*8),*f=malloc(NS*8),*h=malloc(NS*8);
  for(long u=0;u<NS;u++){int U[6];for(int l=0;l<6;l++)U[l]=(u/pw[l])%NG; double p=1;
    for(int x=0;x<2;x++){int xp=(x+1)&1; /* y=0: U1(x,0)=1: U2(x+1,0) U1(x,1)^-1 U2(x,0)^-1 ; y=1: U1(x,1) U2(x+1,1) U1(x,0)^-1 U2(x,1)^-1 */
      p*=w(bM,mul[mul[U[2+xp]][inv[U[x]]]][inv[U[2+x]]]); p*=w(bM,mul[mul[U[x]][U[4+xp]]][inv[U[4+x]]]);} V[u]=sqrt(p);}
  int*orb=malloc(NS*sizeof(int)); for(long u=0;u<NS;u++)orb[u]=-1; int no=0; long*rep=malloc(NS*sizeof(long)); int*sz=calloc(NS,sizeof(int));
  for(long u=0;u<NS;u++)if(orb[u]<0){rep[no]=u; for(int a=0;a<NG;a++)for(int b=0;b<NG;b++){long v=act(u,a,b,0); if(orb[v]<0){orb[v]=no;sz[no]++;}} no++;}
  printf("group %s bL=%g bM=%g: states %ld, P'-orbits %d\n",argv[1],bL,bM,NS,no);
  double*M=malloc((size_t)no*no*8);
  double WL[24][24],WM[24][24]; for(int a=0;a<NG;a++)for(int b=0;b<NG;b++){WL[a][b]=w(bL,mul[a][inv[b]])/NG;WM[a][b]=w(bM,mul[a][inv[b]])/NG;}
  double maxdev=0;
  for(int j=0;j<no;j++){ memset(f,0,NS*8); for(int a=0;a<NG;a++)for(int b=0;b<NG;b++)f[act(rep[j],a,b,0)]=1.0/sqrt(sz[j]);
    for(long u=0;u<NS;u++)f[u]*=V[u];
    for(int l=0;l<6;l++){long s=pw[l]; for(long hi=0;hi<NS;hi+=s*NG)for(long lo=0;lo<s;lo++){double v[24];double*F=f+hi+lo;for(int a=0;a<NG;a++)v[a]=F[a*s];for(int a=0;a<NG;a++){double S=0;for(int b=0;b<NG;b++)S+=(l<2?WL:WM)[a][b]*v[b];F[a*s]=S;}}}
    for(long u=0;u<NS;u++)f[u]*=V[u];
    /* f must be P'-invariant: check, then project */
    memset(h,0,no*8); for(long u=0;u<NS;u++)h[orb[u]]+=f[u]; for(int i=0;i<no;i++){ double d=fabs(h[i]/sz[i]-f[rep[i]]); if(d>maxdev)maxdev=d; M[(size_t)i*no+j]=h[i]/sqrt(sz[i]); } }
  printf("  largest deviation from P'-invariance of T phi: %.2e\n",maxdev);
  double as=0,cm=0; int*R=malloc((size_t)no*NG*sizeof(int)); for(int g=0;g<NG;g++)for(int i=0;i<no;i++)R[g*no+i]=orb[act(rep[i],0,0,g)];
  for(int i=0;i<no;i++)for(int j=0;j<no;j++){double d=fabs(M[(size_t)i*no+j]-M[(size_t)j*no+i]);if(d>as)as=d; for(int g=0;g<NG;g++){d=fabs(M[(size_t)R[g*no+i]*no+R[g*no+j]]-M[(size_t)i*no+j]);if(d>cm)cm=d;}}
  printf("  max |T-T^t| = %.2e, max |[T,R(h)]| = %.2e, largest entry %.3e\n",as,cm,M[0]);
  /* powers */
  double*A=malloc((size_t)no*no*8),*B=malloc((size_t)no*no*8); memcpy(A,M,(size_t)no*no*8);
  for(int n0=2;n0<=4;n0+=2){ /* Tr T^{n0}R(h) = sum_ij (T^{n0/2})_{ij} (T^{n0/2})_{j,h i} */
    double t1=0,tp=0; for(int g=0;g<NG;g++){double S=0;for(int i=0;i<no;i++){int gi=R[g*no+i];for(int j=0;j<no;j++)S+=A[(size_t)i*no+j]*A[(size_t)gi*no+j];} if(g==0)t1=S; tp+=S/NG; printf("    n0=%d h=%d Tr T^n0 R(h)/Tr T^n0 = %.12f\n",n0,g,S/t1);}
    printf("  n0=%d: Tr T^n0 = %.14g , Tr T^n0 P_y = %.14g , charged fraction = %.6e\n",n0,t1,tp,1-tp/t1);
    if(n0<4){ memset(B,0,(size_t)no*no*8); for(int i=0;i<no;i++)for(int k=0;k<no;k++){double a=A[(size_t)i*no+k];for(int j=0;j<no;j++)B[(size_t)i*no+j]+=a*M[(size_t)k*no+j];} double*t=A;A=B;B=t; } }
  /* top eigenvalue in the invariant and charged sector by power iteration */
  double*x=malloc(no*8),*y=malloc(no*8); double l0[2];
  for(int sec=0;sec<2;sec++){ for(int i=0;i<no;i++)x[i]=(rnd()%1000)/1000.0+0.01; double lam=0; for(int it=0;it<3000;it++){
      for(int i=0;i<no;i++){double S=0;for(int g=0;g<NG;g++)S+=x[R[g*no+i]];y[i]=S/NG;} if(sec)for(int i=0;i<no;i++)y[i]=x[i]-y[i];
      double S=0;for(int i=0;i<no;i++)S+=y[i]*y[i];S=sqrt(S);for(int i=0;i<no;i++)y[i]/=S;
      double e=0;for(int i=0;i<no;i++){S=0;for(int j=0;j<no;j++)S+=M[(size_t)i*no+j]*y[j];x[i]=S;e+=S*y[i];} if(fabs(e-lam)<1e-14*e){lam=e;break;} lam=e;} l0[sec]=lam;}
  printf("  top eigenvalue invariant %.12g, charged %.12g, ratio %.10f\n",l0[0],l0[1],l0[1]/l0[0]);
  return 0;}
