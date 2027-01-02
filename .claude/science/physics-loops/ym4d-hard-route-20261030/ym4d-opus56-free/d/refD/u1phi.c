// refD: exact abelian toy for Section 4.  2D U(1) gauge field (weight rho_eps) + one XY matter sheet q(u) of charge 1.
// Slice operator S_h (paper: S_U in the seam gauge) and full operator H^{1/2} S H^{1/2} in the height (electric flux) basis.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static void bessel(double y,int nmax,double*out){ // e^{-y} I_n(y)
  int M=nmax+60+(int)(3*sqrt(40*y+1)); double*f=calloc(M+2,sizeof(double)); f[M]=1e-300;
  for(int n=M;n>0;n--){ f[n-1]=f[n+1]+2.0*n/y*f[n]; if(f[n-1]>1e250) for(int j=n-1;j<M+2;j++) f[j]*=1e-250; }
  double s=f[0]; for(int j=1;j<=M;j++) s+=2*f[j]; for(int j=0;j<=nmax;j++) out[j]=f[j]/s; free(f);}
static double beta; static int w,L; static double Ib[200]; // Ib includes factor e^{-beta}
static long dimS; static double*Kh; // sqrt of K weights on normalised heights
static double Iab(int s){ s=abs(s); return s<200?Ib[s]:0; }
static void setupS(){ int B=2*L+1; dimS=1; for(int u=0;u<w-1;u++) dimS*=B; Kh=malloc(dimS*sizeof(double));
  for(long i=0;i<dimS;i++){ int l[16]; long r=i; for(int u=0;u<w-1;u++){ l[u]=(int)(r%B)-L; r/=B; } l[w-1]=0;
    double p=1; for(int u=0;u<w;u++) p*=Iab(l[(u+w-1)%w]-l[u]); Kh[i]=sqrt(p);} }
static void conv(cd*x,cd*y,int u,int m,int dv,long dim){ // coordinate u: y(l')=sum_l ker(l-l'+m) x(l), ker(s)=I_s*( -i s if dv)
  int B=2*L+1; long st=1; for(int j=0;j<u;j++) st*=B; cd ker[400];
  for(int a=0;a<B;a++)for(int b=0;b<B;b++){ int s=(a-b)+m; ker[a*B+b]=Iab(s)*(dv?-I*s:1.0);} 
  for(long base=0;base<dim;base+=st*B) for(long o=0;o<st;o++){ cd t[40]; for(int a=0;a<B;a++) t[a]=x[base+o+a*st];
    for(int b=0;b<B;b++){ cd s=0; for(int a=0;a<B;a++) s+=ker[a*B+b]*t[a]; y[base+o+b*st]=s; } } }
static void applyS(const cd*x,cd*y,double h,int v){ // v<0: S_h ; v>=0: derivative along link v
  int M=2*L+2; cd*a=malloc(dimS*sizeof(cd)),*b=malloc(dimS*sizeof(cd)); for(long i=0;i<dimS;i++) y[i]=0;
  for(int m=-M;m<=M;m++){ cd f=Iab(m)*cexp(-I*m*h); if(v==w-1) f*=-I*m; if(cabs(f)<1e-18) continue;
    for(long i=0;i<dimS;i++) a[i]=x[i]*Kh[i];
    for(int u=0;u<w-1;u++){ conv(a,b,u,m,v==u,dimS); cd*t=a;a=b;b=t; }
    for(long i=0;i<dimS;i++) y[i]+=f*a[i]*Kh[i]; }
  free(a);free(b);}
static double nrm(const cd*x){ double s=0; for(long i=0;i<dimS;i++) s+=creal(x[i]*conj(x[i])); return sqrt(s);} 
static cd dotc(const cd*x,const cd*y){ cd s=0; for(long i=0;i<dimS;i++) s+=conj(x[i])*y[i]; return s;}
static double topS(double h,cd*om,double*mu2,double*sig){ cd*y=malloc(dimS*sizeof(cd)); for(long i=0;i<dimS;i++) om[i]=Kh[i]; double mu=0;
  for(int it=0;it<4000;it++){ applyS(om,y,h,-1); double n=nrm(y); for(long i=0;i<dimS;i++) y[i]/=n; double d=0; for(long i=0;i<dimS;i++) d+=cabs(y[i]-om[i]); memcpy(om,y,dimS*sizeof(cd)); mu=n; if(d<1e-13) break; }
  cd*z=malloc(dimS*sizeof(cd)); for(long i=0;i<dimS;i++) z[i]=Kh[i]*(1+0.3*sin(1.7*i+0.3))+0.1*I*cos(2.1*i); double m2=0;
  for(int it=0;it<400;it++){ cd c=dotc(om,z); for(long i=0;i<dimS;i++) z[i]-=c*om[i]; double n=nrm(z); if(n<1e-200) break; for(long i=0;i<dimS;i++) z[i]/=n; applyS(z,y,h,-1); m2=nrm(y); memcpy(z,y,dimS*sizeof(cd)); }
  *mu2=m2;
  if(sig) for(int v=0;v<w;v++){ cd*bv=malloc(dimS*sizeof(cd)),*xv=calloc(dimS,sizeof(cd)); applyS(om,bv,h,v); cd c=dotc(om,bv); for(long i=0;i<dimS;i++) bv[i]-=c*om[i];
    for(int it=0;it<3000;it++){ applyS(xv,y,h,-1); double d=0; for(long i=0;i<dimS;i++){ cd nx=(bv[i]+y[i])/mu; d+=cabs(nx-xv[i]); xv[i]=nx;} cd cc=dotc(om,xv); for(long i=0;i<dimS;i++) xv[i]-=cc*om[i]; if(d<1e-14) break; }
    sig[v]=nrm(xv)*nrm(xv); free(bv);free(xv);} 
  free(y);free(z); return mu; }
// full operator on heights
static long dimT; static double*Dh; static double cl[200];
static void setupT(double eps){ int B=2*L+1; dimT=1; for(int u=0;u<w;u++) dimT*=B; if(!Dh) Dh=malloc(dimT*sizeof(double)); double I0[200]; bessel(1/eps,150,I0); for(int j=0;j<=150;j++) cl[j]=I0[j]/I0[0];
  for(long i=0;i<dimT;i++){ int l[16]; long r=i; for(int u=0;u<w;u++){ l[u]=(int)(r%B)-L; r/=B; } double p=1; for(int u=0;u<w;u++) p*=Iab(l[(u+w-1)%w]-l[u])*cl[abs(l[u])]; Dh[i]=sqrt(p);} }
static void applyT(const double*x,double*y){ int B=2*L+1; double ker[1600]; for(int a=0;a<B;a++)for(int b=0;b<B;b++) ker[a*B+b]=Iab(a-b);
  for(long i=0;i<dimT;i++) y[i]=x[i]*Dh[i]; long st=1; for(int u=0;u<w;u++){ for(long base=0;base<dimT;base+=st*B) for(long o=0;o<st;o++){ double t[40]; for(int a=0;a<B;a++) t[a]=y[base+o+a*st]; for(int b=0;b<B;b++){ double s=0; for(int a=0;a<B;a++) s+=ker[a*B+b]*t[a]; y[base+o+b*st]=s; } } st*=B; }
  for(long i=0;i<dimT;i++) y[i]*=Dh[i]; }
static int lanczos(int m,double*ev){ // full reorthogonalisation; returns eigenvalues of tridiagonal, decreasing
  double**V=malloc((m+1)*sizeof(double*)); double*al=calloc(m+1,sizeof(double)),*be=calloc(m+1,sizeof(double)); V[0]=malloc(dimT*sizeof(double)); double s=0; for(long i=0;i<dimT;i++){ V[0][i]=Dh[i]*(1+0.2*sin(0.37*i+1)); s+=V[0][i]*V[0][i]; } s=sqrt(s); for(long i=0;i<dimT;i++) V[0][i]/=s; int k; 
  for(k=0;k<m;k++){ V[k+1]=malloc(dimT*sizeof(double)); applyT(V[k],V[k+1]); double a=0; for(long i=0;i<dimT;i++) a+=V[k][i]*V[k+1][i]; al[k]=a; for(int rep=0;rep<2;rep++) for(int j=0;j<=k;j++){ double d=0; for(long i=0;i<dimT;i++) d+=V[j][i]*V[k+1][i]; for(long i=0;i<dimT;i++) V[k+1][i]-=d*V[j][i]; } double b=0; for(long i=0;i<dimT;i++) b+=V[k+1][i]*V[k+1][i]; b=sqrt(b); be[k]=b; if(b<1e-15){k++;break;} for(long i=0;i<dimT;i++) V[k+1][i]/=b; }
  int n=k; // bisection (Sturm)
  double lo=-0.1,hi=0; for(int i=0;i<n;i++){ double g=fabs(al[i])+(i?be[i-1]:0)+be[i]; if(g>hi)hi=g; }
  for(int j=0;j<n&&j<12;j++){ double a=lo,b=hi; for(int it=0;it<200;it++){ double x=(a+b)/2; int c=0; double d=1; for(int i=0;i<n;i++){ double e=i?be[i-1]*be[i-1]:0; d=al[i]-x-(i?e/d:0); if(d==0) d=1e-300; if(d>0) c++; } if(c>j) a=x; else b=x; } ev[j]=(a+b)/2; }
  for(int i=0;i<=k&&i<=m;i++) free(V[i]); free(V);free(al);free(be); return n<12?n:12; }
int main_old(int argc,char**argv){ beta=atof(argv[1]); w=atoi(argv[2]); L=atoi(argv[3]); int neps=argc-4; bessel(beta,150,Ib);
  setupS(); cd*om=malloc(dimS*sizeof(cd)); double hs[4]={0,M_PI/3,2*M_PI/3,M_PI}; double mu0=0,s0=0,avlog=0,avs=0;
  printf("beta=%g w=%d L=%d dimS=%ld (weights carry e^{-beta} per bond)\n",beta,w,L,dimS);
  for(int j=0;j<4;j++){ double m2,sig[16]; double mu=topS(hs[j],om,&m2,sig); if(j==0){mu0=mu;s0=sig[0];} double wt=(j==0||j==3)?1.0/6:1.0/3; avlog+=wt*log(mu); avs+=wt*sig[0]; printf(" h=%.4f log mu1=%.12f mu2/mu1(neutral)=%.6f sigma_l=",hs[j],log(mu),m2/mu); for(int v=0;v<w;v++) printf(" %.9f",sig[v]); printf("\n"); }
  printf(" average over h: log mu1 %.12f, sigma %.9f\n",avlog,avs);
  for(int e=0;e<neps;e++){ double eps=atof(argv[4+e]); setupT(eps); double ev[12]; int m=dimT<60?(int)dimT:60; int n=lanczos(m,ev); double slope=(log(mu0)-log(ev[0]))/(eps*w); 
    printf(" eps=%.5g top: %.14f  [log mu1(0)-log top]/(eps w)=%.8f  [avg log mu1 - log top]/(eps w)=%.8f  (s/2=%.8f)  gaps/(eps w):",eps,ev[0],slope,(avlog-log(ev[0]))/(eps*w),s0/2); for(int j=1;j<5&&j<n;j++) printf(" %.5f",(log(ev[0])-log(fabs(ev[j])))/(eps*w)); printf("\n"); }
  return 0; }
static double logsum(double*ev,int n,double N){ double s=0; for(int j=1;j<n;j++) if(ev[j]>0) s+=exp(N*(log(ev[j])-log(ev[0]))); return N*log(ev[0])+log1p(s);} 
int main(int argc,char**argv){ // beta w L1 L2 t eps...
  beta=atof(argv[1]); int w1=atoi(argv[2]); int L1=atoi(argv[3]),L2=atoi(argv[4]); double t=atof(argv[5]); bessel(beta,150,Ib);
  double mu[2],s[2]; for(int lev=0;lev<2;lev++){ w=w1<<lev; L=lev?L2:L1; setupS(); cd*om=malloc(dimS*sizeof(cd)); double m2,sig[16]; mu[lev]=log(topS(0,om,&m2,sig)); s[lev]=sig[0]; free(om); double mm; cd*o2=malloc(dimS*sizeof(cd)); double lpi=log(topS(M_PI,o2,&mm,NULL)); free(o2); printf(" level w=%d L=%d: log mubar=%.12f  spread over h=%.3e  mu2/mu1=%.4f  s=%.9f\n",w,L,mu[lev],mu[lev]-lpi,m2/exp(mu[lev]),s[lev]); free(Kh); }
  printf(" n(4 log mu_k - 2 log mu_k+1) per n: %.3e\n",4*mu[0]-2*mu[1]);
  for(int e=6;e<argc;e++){ double eps=atof(argv[e]); long n=lround(t/(eps*w1)); double T=n*eps*w1; double ev1[12],ev2[12]; free(Dh);Dh=NULL; w=w1;L=L1; setupT(eps); int k1=lanczos(dimT<40?(int)dimT:40,ev1); free(Dh);Dh=NULL; w=2*w1;L=L2; setupT(eps); int k2=lanczos(dimT>200000?26:40,ev2);
    double Fa=logsum(ev1,k1,n),F2=logsum(ev2,k2,2.0*n); 
    printf(" eps=%.4g n=%ld t=%.3f | logZ(a)-[n log mu - t s/2]=%.6f | logZ(2a)-[2n log mu' - 2 t s']=%.6f | Phi=4F(a)-F(2a)=%.6f | pure 2D YM value %.6f\n",eps,n,T,Fa-(n*mu[0]-T*s[0]/2),F2-(2*n*mu[1]-2*T*s[1]),4*Fa-F2, 4*log(1+2*exp(-T/2)+2*exp(-2*T))-log(1+2*exp(-2*T))); fflush(stdout);} 
  return 0; }
