/* I_s for a free massless scalar on Z^3 x Z_T, opposite time slices (or two-layer bands), cube of side s. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
#define NX 32
static double G[64][NX][NX][NX]; /* G[n]: 3d massive propagator, mass index n */
static double C[64][NX][NX][NX]; /* C[j]: time separation j */
static void bess(double z,double*b){ /* e^{-z} I_n(z), n<NX */
  if(z>2e4){double p=1/sqrt(2*M_PI*z);for(int n=0;n<NX;n++){double t=1,s=1,mu=4.*n*n;for(int k=1;k<40;k++){double o=t;t*=-(mu-(2*k-1.)*(2*k-1.))/(k*8*z);if(fabs(t)>fabs(o)&&k>2)break;s+=t;if(fabs(t)<1e-18)break;}b[n]=p*s;}return;}
  if(z<1e-300){for(int n=0;n<NX;n++)b[n]=n==0;return;}
  int N=NX+40+(int)(9*sqrt(z)); if(N<2*NX)N=2*NX; static double w[4000]; if(N>3990){fprintf(stderr,"N\n");exit(1);}
  double hi=0,cu=1e-280,sum=0; for(int n=N;n>=1;n--){double lo=hi+2*n/z*cu; if(n<4000)w[n]=cu; sum+=2*cu; hi=cu;cu=lo; if(fabs(cu)>1e250){cu*=1e-250;hi*=1e-250;sum*=1e-250;for(int m=n;m<=N;m++)w[m]*=1e-250;}}
  w[0]=cu;sum+=cu; for(int n=0;n<NX;n++)b[n]=w[n]/sum;}
static void prop(int T,int S){
  int nm=T/2+1; memset(G,0,sizeof G); double h=0.05;
  for(double u=-45;u<=75;u+=h){double s=exp(u),b[NX];bess(2*s,b);
    for(int n=0;n<nm;n++){double m2=4*pow(sin(M_PI*n/T),2);double e=exp(-m2*s)*s*h;if(e<1e-40)continue;
      for(int x=0;x<S;x++)for(int y=0;y<=x;y++)for(int z=0;z<=y;z++)G[n][x][y][z]+=e*b[x]*b[y]*b[z];}}
  for(int j=0;j<=T/2;j++)for(int x=0;x<S;x++)for(int y=0;y<=x;y++)for(int z=0;z<=y;z++){double v=0;for(int n=0;n<nm;n++){double w=(n==0||2*n==T)?1:2;v+=w*cos(2*M_PI*n*j/T)*G[n][x][y][z];}v/=T;
    C[j][x][y][z]=C[j][x][z][y]=C[j][y][x][z]=C[j][y][z][x]=C[j][z][x][y]=C[j][z][y][x]=v;}}
/* linear combination table F = sum c_j C[j] */
static double F[NX][NX][NX];
static double logdet(int s){ /* log det of F over cube s^3, by parity blocks */
  if(s==1)return log(F[0][0][0]);
  int h=s/2,n=h*h*h;double*M=malloc(sizeof(double)*(size_t)n*n),tot=0;
  for(int p=0;p<8;p++){
    if(p==3||p==5||p==6||p==2||p==4)continue; /* use permutation symmetry: p=0 (x1), 1 (x3), 3->7? handled below */
    }
  int reps[4]={0,1,3,7},mult[4]={1,3,3,1};
  for(int q=0;q<4;q++){int p=reps[q];double sg[3]={p&1?-1:1,p&2?-1:1,p&4?-1:1};
    for(int a=0;a<n;a++){int a0=a%h,a1=a/h%h,a2=a/h/h;for(int b=0;b<=a;b++){int b0=b%h,b1=b/h%h,b2=b/h/h;double v=0;
      for(int e=0;e<8;e++){int d0=e&1?s-1-b0-a0:abs(a0-b0),d1=e&2?s-1-b1-a1:abs(a1-b1),d2=e&4?s-1-b2-a2:abs(a2-b2);
        v+=(e&1?sg[0]:1)*(e&2?sg[1]:1)*(e&4?sg[2]:1)*F[abs(d0)][abs(d1)][abs(d2)];}
      M[(size_t)b*n+a]=v;}}
    char U='L';__CLPK_integer N=n,info=0;dpotrf_(&U,&N,M,&N,&info);if(info){printf("chol fail s=%d p=%d info=%d\n",s,p,(int)info);exit(2);}
    double l=0;for(int a=0;a<n;a++)l+=2*log(M[(size_t)a*n+a]);tot+=mult[q]*l;}
  free(M);return tot;}
static void lin(int S,int k,const int*j,const double*c){for(int x=0;x<S;x++)for(int y=0;y<S;y++)for(int z=0;z<S;z++){double v=0;for(int i=0;i<k;i++)v+=c[i]*C[j[i]][x][y][z];F[x][y][z]=v;}}
static double info2(int s,int k,const int*ja,const double*ca,int l,const int*jb,const double*cb){ /* self A, cross B */
  int j[8];double c[8];double r=0;lin(s,k,ja,ca);r+=2*logdet(s);
  for(int sg=-1;sg<=1;sg+=2){for(int i=0;i<k;i++){j[i]=ja[i];c[i]=ca[i];}for(int i=0;i<l;i++){j[k+i]=jb[i];c[k+i]=sg*cb[i];}lin(s,k+l,j,c);r-=logdet(s);}
  return .5*r;}
int main(int argc,char**v){int T=atoi(v[1]),S=atoi(v[2]);prop(T,S);
  /* residual of the lattice equation at the origin */
  if(S>1){double r=8*C[0][0][0][0]-6*C[0][1][0][0]-2*C[1][0][0][0];printf("T=%d check(=1): %.12f  C0=%.10f Ch=%.10f\n",T,r,C[0][0][0][0],C[T/2][0][0][0]);}
  double pi=0,pb=0;for(int s=1;s<=S;s*=2){int a0[1]={0},b0[1]={T/2};double one[1]={1};double I=info2(s,1,a0,one,1,b0,one),B=NAN;
    if(T>=4){int ja[2]={0,1},jb[2]={T/2,T/2-1};double p[2]={2,2},m[2]={2,-2};B=info2(s,2,ja,p,2,jb,p)+info2(s,2,ja,m,2,jb,m);}
    printf("T=%d s=%d s/T=%.4f  I_slice=%.10f I_band=%.10f",T,s,(double)s/T,I,B);
    if(s>1){double u=(double)(s/2)/T,E=I-8*pi,Eb=B-8*pb;printf("  | at s/2: E_slice=%.8f E/(s/T)^2=%.6f  E_band=%.8f Eb/(s/T)^2=%.6f",E,E/u/u,Eb,Eb/u/u);}
    printf("\n");fflush(stdout);pi=I;pb=B;}}
