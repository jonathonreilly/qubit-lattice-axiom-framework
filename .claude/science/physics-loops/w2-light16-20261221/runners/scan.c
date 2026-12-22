// Floating-point guide only (T1). Least eigenvalue of H_X,var^2 for models S16 and P16(X-dependent block, paper symbols, K=19).
// usage: scan model(0=S16,1=P16) K n config(0 random,1 near-antipodal checkerboard,2 uniform,3 random at each fine point,4 pairing off) seed lanczos_steps
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef float complex C; typedef double complex Z;
static int K,n,N,V; static C *F,*Fi; static double (*X)[10]; static float *Sx,*Sy,*Sz,*Mm,*Sx2,*Sy2,*Sz2; static char *hi;
static int even[16],ixe[32]; static float Nz[5][16][16],Nw[5][16][16];
static double st(double t){ if(t<=0)return 0; if(t>=1)return 1; double a=exp(-1/t),b=exp(-1/(1-t)); return a/(a+b);}
static double chi(double r1,double r2,double r){return 1-st((r*r-r1*r1)/(r2*r2-r1*r1));}
static double rnd(){return drand48();} static double gs(){return sqrt(-2*log(1-rnd()))*cos(2*M_PI*rnd());}
static int pc(int a){return __builtin_popcount(a);}
static void clif(){int k=0;for(int a=0;a<32;a++)if(!(pc(a)&1)){ixe[a]=k;even[k++]=a;}
 for(int i=0;i<5;i++)for(int b=0;b<16;b++)for(int t=0;t<2;t++){int a=even[b],has=a>>i&1; if(t==0&&!has)continue; if(t==1&&has)continue;
  double s=(pc(a&((1<<i)-1))&1)?-1:1; int c=a^(1<<i); for(int j=4;j>=0;j--){s*=(pc(c&((1<<j)-1))&1)?-1:1;c^=1<<j;}
  if(t==0)Nz[i][ixe[c]][b]=s; else Nw[i][ixe[c]][b]=s;}}
static void pole(double M[][10],int m,double*o){double G[6][7];for(int i=0;i<m;i++){for(int j=0;j<m;j++){G[i][j]=0;for(int a=0;a<10;a++)G[i][j]+=M[i][a]*M[j][a];}G[i][m]=1;}
 for(int i=0;i<m;i++){int p=i;for(int r=i;r<m;r++)if(fabs(G[r][i])>fabs(G[p][i]))p=r;for(int c=0;c<=m;c++){double t=G[i][c];G[i][c]=G[p][c];G[p][c]=t;}
  for(int r=0;r<m;r++)if(r!=i){double f=G[r][i]/G[i][i];for(int c=i;c<=m;c++)G[r][c]-=f*G[i][c];}}
 double nn=0;for(int a=0;a<10;a++){o[a]=0;for(int i=0;i<m;i++)o[a]+=M[i][a]*G[i][m]/G[i][i];nn+=o[a]*o[a];}nn=sqrt(nn);for(int a=0;a<10;a++)o[a]/=nn;}
static void interp(double (*R)[10]){int h=(K-1)/2;for(int p=0;p<V;p++){int f[3]={p/(N*N),p/N%N,p%N};int j0[3];double y[3];
  for(int a=0;a<3;a++){int q=((f[a]-h)%N+N)%N;j0[a]=q/K;y[a]=(q%K)/(double)K-.5;}   // coarse site j sits at fine index jK+h
  double c[8][10],cen[10]={0};for(int v=0;v<8;v++){int s[3];for(int a=0;a<3;a++)s[a]=(j0[a]+(v>>a&1))%n;for(int a=0;a<10;a++){c[v][a]=R[(s[0]*n+s[1])*n+s[2]][a];cen[a]+=c[v][a]/8;}}
  double a[3],as=0;for(int i=0;i<3;i++){a[i]=4*fabs(y[i]);if(a[i]>as)as=a[i];}double br[6]={0,1,a[0],a[1],a[2],as-1};for(int i=0;i<6;i++){if(br[i]<0)br[i]=0;if(br[i]>1)br[i]=1;}
  for(int i=0;i<6;i++)for(int j=0;j<5;j++)if(br[j]>br[j+1]){double t=br[j];br[j]=br[j+1];br[j+1]=t;}
  double P[10]={0};for(int i=0;i<5;i++){double w=br[i+1]-br[i];if(w<1e-12)continue;double t=(br[i]+br[i+1])/2;double L[6][10];int m=0,any=0;
   for(int k=0;k<3;k++)any|=a[k]>t; if(any)for(int v=0;v<8;v++){int ok=1;for(int k=0;k<3;k++)if(a[k]>t&&((v>>k&1)!=(y[k]>0)))ok=0;if(ok)memcpy(L[m++],c[v],80);}
   if(t>as-1)memcpy(L[m++],cen,80);double o[10];pole(L,m,o);for(int k=0;k<10;k++)P[k]+=w*o[k];}
  double nn=0;for(int k=0;k<10;k++)nn+=P[k]*P[k];nn=sqrt(nn);for(int k=0;k<10;k++)X[p][k]=P[k]/nn;}}
static C *tmp;
static void axis(C*x,int ax,C*W){int st_=ax==0?N*N:ax==1?N:1;for(int q=0;q<N*N;q++){int b=ax==0?q:ax==1?(q/N)*N*N+q%N:q*N;C in[N],ou[N];for(int i=0;i<N;i++)in[i]=x[b+i*st_];
  for(int k=0;k<N;k++){float re=0,im=0;C*w=W+k*N;for(int i=0;i<N;i++){re+=crealf(w[i])*crealf(in[i])-cimagf(w[i])*cimagf(in[i]);im+=crealf(w[i])*cimagf(in[i])+cimagf(w[i])*crealf(in[i]);}ou[k]=re+I*im;}
  for(int i=0;i<N;i++)x[b+i*st_]=ou[i];}}
static void ft(C*x,int inv){for(int a=0;a<3;a++)axis(x,a,inv?Fi:F);}
// comps: [field 0 ell,1 rho][nambu 0,1][spin 2][flavour 16]; the vector is stored in momentum space
#define CP(f,t,s,a) (((f)*2+(t))*2+(s))*16+(a)
static void H(C*x,C*y){memset(y,0,sizeof(C)*128*V);
 for(int t=0;t<2;t++){float ts=t?-1:1;for(int a=0;a<16;a++){C*u0=x+(size_t)V*(CP(0,t,0,a)),*u1=x+(size_t)V*(CP(0,t,1,a)),*v0=x+(size_t)V*(CP(1,t,0,a)),*v1=x+(size_t)V*(CP(1,t,1,a));
  C*a0=y+(size_t)V*(CP(0,t,0,a)),*a1=y+(size_t)V*(CP(0,t,1,a)),*b0=y+(size_t)V*(CP(1,t,0,a)),*b1=y+(size_t)V*(CP(1,t,1,a));
  for(int l=0;l<V;l++){C su0=Sz[l]*u0[l]+(Sx[l]-I*Sy[l])*u1[l],su1=(Sx[l]+I*Sy[l])*u0[l]-Sz[l]*u1[l];C sv0=Sz2[l]*v0[l]+(Sx2[l]-I*Sy2[l])*v1[l],sv1=(Sx2[l]+I*Sy2[l])*v0[l]-Sz2[l]*v1[l];
   if(hi[l]){a0[l]=ts*(-su0+Mm[l]*v0[l]);a1[l]=ts*(-su1+Mm[l]*v1[l]);b0[l]=ts*(Mm[l]*u0[l]);b1[l]=ts*(Mm[l]*u1[l]);}
   b0[l]+=ts*sv0;b1[l]+=ts*sv1;}}}
 memcpy(tmp,x+(size_t)V*64,sizeof(C)*64*V);for(int c=0;c<64;c++)ft(tmp+(size_t)V*c,1);
 static C*o=0;if(!o)o=malloc(sizeof(C)*64*V);
 for(int p=0;p<V;p++){C M[16][16];for(int i=0;i<16;i++)for(int j=0;j<16;j++){C z=0;for(int k=0;k<5;k++)z+=(X[p][k]+I*X[p][k+5])*Nz[k][i][j]+(X[p][k]-I*X[p][k+5])*Nw[k][i][j];M[i][j]=z;}
  for(int s=0;s<2;s++)for(int i=0;i<16;i++){C r=0,q=0;for(int j=0;j<16;j++){r+=conjf(M[j][i])*tmp[(size_t)V*((2+s)*16+j)+p];q+=M[i][j]*tmp[(size_t)V*(s*16+j)+p];}
   o[(size_t)V*(s*16+i)+p]=r;o[(size_t)V*((2+s)*16+i)+p]=q;}}
 for(int c=0;c<64;c++){ft(o+(size_t)V*c,0);C*b=y+(size_t)V*(64+c);C*oo=o+(size_t)V*c;for(int l=0;l<V;l++)b[l]+=oo[l];}}
static int sturm(int m,double*a,double*b,double x){int c=0;double d=1;for(int i=0;i<m;i++){d=a[i]-x-(i?b[i-1]*b[i-1]/d:0);if(d==0)d=1e-300;if(d<0)c++;}return c;}
int main(int ac,char**av){int model=atoi(av[1]);K=atoi(av[2]);n=atoi(av[3]);int cfg=atoi(av[4]);srand48(atoi(av[5]));int steps=atoi(av[6]);N=K*n;V=N*N*N;clif();
 F=malloc(sizeof(C)*N*N);Fi=malloc(sizeof(C)*N*N);for(int k=0;k<N;k++)for(int i=0;i<N;i++){double l=2*M_PI*(k+.5)/N;F[k*N+i]=cexp(-I*l*i)/sqrt(N);Fi[i*N+k]=cexp(I*l*i)/sqrt(N);}
 double (*R)[10]=malloc(80*n*n*n);X=malloc(80L*V);for(int j=0;j<n*n*n;j++){double q=0;for(int a=0;a<10;a++){R[j][a]=gs();if(cfg==1)R[j][a]=.02*R[j][a]+(a==0)*(((j/(n*n)+j/n+j)&1)?-1:1);if(cfg==2)R[j][a]=.0001*R[j][a]+(a==0);q+=R[j][a]*R[j][a];}for(int a=0;a<10;a++)R[j][a]/=sqrt(q);}
 interp(R);if(cfg==3)for(int p=0;p<V;p++){double q=0;for(int a=0;a<10;a++){X[p][a]=gs();q+=X[p][a]*X[p][a];}for(int a=0;a<10;a++)X[p][a]/=sqrt(q);} /* negative control */
 if(cfg==4)for(int p=0;p<V;p++)for(int a=0;a<10;a++)X[p][a]=0; /* control: pairing off */
 double md=0;for(int p=0;p<V;p++)for(int ax=0;ax<3;ax++){int st_=ax==0?N*N:ax==1?N:1,i=p/st_%N,q=p+((i+1)%N-i)*st_;double d=0;for(int a=0;a<10;a++)d+=pow(X[p][a]-X[q][a],2);if(d>md)md=d;}
 float**g[7]={&Sx,&Sy,&Sz,&Mm,&Sx2,&Sy2,&Sz2};for(int i=0;i<7;i++)*g[i]=malloc(4L*V);hi=malloc(V);long nlow=0;
 for(int p=0;p<V;p++){int k[3]={p/(N*N),p/N%N,p%N};double l[3],r=0;for(int a=0;a<3;a++){l[a]=2*M_PI*(k[a]+.5)/N;if(l[a]>M_PI)l[a]-=2*M_PI;r+=l[a]*l[a];}r=sqrt(r);double s1[3],s2[3],m;
  if(model==0){double c=chi(.5,1,r);for(int a=0;a<3;a++)s1[a]=s2[a]=c*l[a]+(1-c)*sin(l[a]);m=1-c;hi[p]=r>=.5;}
  else{double c0=cos(l[0])+cos(l[1])+cos(l[2])-2,G=c0*c0;for(int a=0;a<3;a++)G+=pow(sin(l[a]),2);G=sqrt(G);double pw=(1-c0/G)/2,z=1-chi(.34,.90,r),x=chi(.18,.34,r);
   for(int a=0;a<3;a++){s2[a]=sin(l[a])/(2*G);s1[a]=s2[a]+x*(3.61*l[a]-s2[a]);}m=z*pw*pw;hi[p]=r>.34;}
  nlow+=!hi[p];Sx[p]=s1[0];Sy[p]=s1[1];Sz[p]=s1[2];Sx2[p]=s2[0];Sy2[p]=s2[1];Sz2[p]=s2[2];Mm[p]=m;}
 size_t dim=(size_t)128*V;tmp=malloc(sizeof(C)*64*V);C*q0=calloc(dim,sizeof(C)),*q1=malloc(dim*sizeof(C)),*w=malloc(dim*sizeof(C)),*t=malloc(dim*sizeof(C));double nn=0;
 for(size_t i=0;i<dim;i++){int c=i/V,l=i%V;q1[i]=(c<64&&!hi[l])?0:gs()+I*gs();nn+=creal(q1[i])*creal(q1[i])+cimag(q1[i])*cimag(q1[i]);}nn=sqrt(nn);for(size_t i=0;i<dim;i++)q1[i]/=nn;
 double al[2000],be[2000];for(int it=0;it<steps;it++){H(q1,t);H(t,w);double a=0;for(size_t i=0;i<dim;i++)a+=creal(conj(q1[i])*w[i]);double b=0;for(size_t i=0;i<dim;i++){w[i]-=a*q1[i]+(it?be[it-1]:0)*q0[i];b+=creal(w[i])*creal(w[i])+cimag(w[i])*cimag(w[i]);}b=sqrt(b);al[it]=a;be[it]=b;
  C*z=q0;q0=q1;q1=z;for(size_t i=0;i<dim;i++)q1[i]=w[i]/b;if((it+1)%25==0||it==steps-1){double lo=-1,hi_=50;for(int k=0;k<60;k++){double mid=(lo+hi_)/2;if(sturm(it+1,al,be,mid)>0)hi_=mid;else lo=mid;}
   printf("model %d K %d n %d cfg %d seed %s step %d: min|E| ~ %.5f  (max bond chord %.4f, K*chord %.2f, low momenta %ld)\n",model,K,n,cfg,av[5],it+1,sqrt(fabs(lo)),sqrt(md),K*sqrt(md),nlow);fflush(stdout);}}
 return 0;}
