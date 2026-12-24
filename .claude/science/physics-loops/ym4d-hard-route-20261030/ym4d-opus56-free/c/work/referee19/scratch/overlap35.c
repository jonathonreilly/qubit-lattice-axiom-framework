/* Lemma 3.2, 3.5, (3.1): one link l=(y,y') on a circle of n sites, group 2T (24 elements of SU(2)), weight w_b(U)=exp(-b(1-tr U/2)).
   Twist h=(g,g') on the bond t=0 -> 1: exp(-b(1-1/2 tr(g U(1) g'^-1 U(0)^-1))).  Omega_h = top vector of K^1/2 e^{-V_h} K^1/2.
   Claim: <Omega_h,Omega_{v h}>^2 depends on v only (through its class), up to 17 s.  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a[4];}Q;static Q G[24];static int MT[24][24],INV[24],CL[24],ncl;static double TR[24];
static Q qm(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static int id(Q q){for(int i=0;i<24;i++){double d=0;for(int k=0;k<4;k++)d+=fabs(q.a[k]-G[i].a[k]);if(d<1e-9)return i;}return -1;}
static int n;static long D;static double b;static double KM[24][24];
static void applyK(const double*x,double*y){static double*t=NULL;static long cap=0;if(cap<D){free(t);t=malloc(8*D);cap=D;}memcpy(y,x,8*D);long st=1;
 for(int s=0;s<n;s++){memset(t,0,8*D);long hi=D/(st*24);for(long h=0;h<hi;h++)for(int i=0;i<24;i++)for(int j=0;j<24;j++){double k=KM[i][j];double*o=t+(h*24+i)*st;const double*p=y+(h*24+j)*st;for(long l=0;l<st;l++)o[l]+=k*p[l];}
  memcpy(y,t,8*D);st*=24;}}
static void expV(int g,int gp,double*E){ /* e^{-V_h/2} */ int d[8];for(long z=0;z<D;z++){long r=z;for(int s=0;s<n;s++){d[s]=r%24;r/=24;}double e=0;
  for(int s=0;s<n;s++){int s1=(s+1)%n;int u;if(s==0)u=MT[MT[MT[g][d[s1]]][INV[gp]]][INV[d[s]]];else u=MT[d[s1]][INV[d[s]]];e+=1-TR[u];}E[z]=exp(-0.5*b*e);}}
static double topv(const double*E,double*w){double*x=malloc(8*D),*y=malloc(8*D);for(long i=0;i<D;i++)w[i]=1/sqrt((double)D);double l=0;
 for(int it=0;it<400;it++){for(long i=0;i<D;i++)x[i]=E[i]*w[i];applyK(x,y);double s=0;for(long i=0;i<D;i++){y[i]*=E[i];s+=y[i]*y[i];}s=sqrt(s);double df=0;for(long i=0;i<D;i++){double z=y[i]/s;df+=(z-w[i])*(z-w[i]);w[i]=z;}l=s;if(df<1e-22)break;}free(x);free(y);return l;}
int main(int argc,char**argv){int k=0;for(int c=0;c<4;c++)for(int s=-1;s<=1;s+=2){Q q={{0,0,0,0}};q.a[c]=s;G[k++]=q;}for(int m=0;m<16;m++){Q q;for(int c=0;c<4;c++)q.a[c]=(m>>c&1)?.5:-.5;G[k++]=q;}
 for(int i=0;i<24;i++){TR[i]=G[i].a[0];for(int j=0;j<24;j++)MT[i][j]=id(qm(G[i],G[j]));}int one=0;for(int i=0;i<24;i++)if(TR[i]>.99)one=i;
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)if(MT[i][j]==one)INV[i]=j;for(int i=0;i<24;i++)CL[i]=-1;for(int i=0;i<24;i++)if(CL[i]<0){for(int c=0;c<24;c++)CL[MT[MT[c][i]][INV[c]]]=ncl;ncl++;}
 int rep[8];for(int c=0;c<ncl;c++)for(int i=23;i>=0;i--)if(CL[i]==c)rep[c]=i;
 n=atoi(argv[1]);b=atof(argv[2]);int ngp=argc>3?atoi(argv[3]):ncl;D=1;for(int s=0;s<n;s++)D*=24;for(int i=0;i<24;i++)for(int j=0;j<24;j++)KM[i][j]=exp(-b*(1-TR[MT[i][INV[j]]]))/24;
 /* first g' = 1, then other classes */ int ord[8],o=0;ord[o++]=CL[one];for(int c=0;c<ncl;c++)if(c!=CL[one])ord[o++]=c;
 double mn[8],mx[8];for(int c=0;c<ncl;c++){mn[c]=9;mx[c]=-9;}double lamref=0,maxl=0,minl=9e9;double minov=9;
 double**W=malloc(24*sizeof(double*)),**E=malloc(24*sizeof(double*));double lam[24];for(int g=0;g<24;g++){W[g]=malloc(8*D);E[g]=malloc(8*D);}double*x=malloc(8*D),*y=malloc(8*D);
 for(int q=0;q<ngp;q++){int gp=rep[ord[q]];for(int g=0;g<24;g++){expV(g,gp,E[g]);lam[g]=topv(E[g],W[g]);if(q==0&&g==one)lamref=lam[g];if(lam[g]>maxl)maxl=lam[g];if(lam[g]<minl)minl=lam[g];}
  for(int g=0;g<24;g++){if(n>3&&g%5)continue;for(long i=0;i<D;i++)x[i]=E[g][i]*W[g][i];applyK(x,y);for(int v=0;v<24;v++){int h=MT[v][g];double s=0;for(long i=0;i<D;i++)s+=y[i]*E[h][i]*W[h][i];s/=sqrt(lam[g]*lam[h]);if(s<minov)minov=s;double O=s*s;int c=CL[v];if(O<mn[c])mn[c]=O;if(O>mx[c])mx[c]=O;}}}
 double sp=0;for(int c=0;c<ncl;c++)sp=fmax(sp,mx[c]-mn[c]);
 printf("n=%d b=%.2f: max over v of spread of <Om_h,Om_vh>^2 over h: %.3e ; lambda_0(h)/lambda in [%.6f, %.6f]; all overlaps > 0: %s\n",n,b,sp,minl/lamref,maxl/lamref,minov>0?"yes":"NO");
 printf("    values by class (tr v/2 : min - max):");for(int c=0;c<ncl;c++)printf(" %.1f: %.5f-%.5f",TR[rep[c]],mn[c],mx[c]);printf("\n");return 0;}
