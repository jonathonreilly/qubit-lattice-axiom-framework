// refD: explicit test of the operator chain of Lemma 4.3 in the U(1) toy (one sheet, width w) on the flux basis l in Z^w, |l_u|<=L.
// S = T_0 (eps=0 operator, commutes with global shift), H = diag prod c_{l_u}. Pi = projection on the band F(U) Omega_U.
// To have an exact shift symmetry the heights are l = (m + r_u) with m in Z_M (cyclic), r normalised r_{w-1}=0, |r_u|<=R; H is taken from the representative m in (-M/2,M/2].
// Checks: S/mubar <= Pi + (1-delta) Pi' ; eigenvalues of X versus 1-nu ; form bound (4.7) with explicit kappa, kappa'.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static void bessel(double y,int nmax,double*out){int M=nmax+60+(int)(3*sqrt(40*y+1));double*f=calloc(M+2,sizeof(double));f[M]=1e-300;for(int n=M;n>0;n--){f[n-1]=f[n+1]+2.0*n/y*f[n];if(f[n-1]>1e250)for(int j=n-1;j<M+2;j++)f[j]*=1e-250;}double s=f[0];for(int j=1;j<=M;j++)s+=2*f[j];for(int j=0;j<=nmax;j++)out[j]=f[j]/s;free(f);}
static void jacobi(int n,double*A,double*V,double*ev){ // symmetric eigenproblem (cyclic Jacobi)
  if(V)for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i*n+j]=i==j; for(int sw=0;sw<60;sw++){double off=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)off+=A[i*n+j]*A[i*n+j];if(off<1e-26)break;
    for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){double a=A[p*n+q];if(fabs(a)<1e-18)continue;double th=(A[q*n+q]-A[p*n+p])/(2*a),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),s=t*c;
      for(int k=0;k<n;k++){double x=A[k*n+p],y=A[k*n+q];A[k*n+p]=c*x-s*y;A[k*n+q]=s*x+c*y;}for(int k=0;k<n;k++){double x=A[p*n+k],y=A[q*n+k];A[p*n+k]=c*x-s*y;A[q*n+k]=s*x+c*y;}
      if(V)for(int k=0;k<n;k++){double x=V[k*n+p],y=V[k*n+q];V[k*n+p]=c*x-s*y;V[k*n+q]=s*x+c*y;}}}for(int i=0;i<n;i++)ev[i]=A[i*n+i];}
static int cmpd(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?1:(x>y?-1:0);}
int main(int argc,char**argv){double beta=atof(argv[1]);int w=atoi(argv[2]),R=atoi(argv[3]),M=atoi(argv[4]);double eps=atof(argv[5]);double Ib[200],Ic[200],cl[200];bessel(beta,150,Ib);bessel(1/eps,150,Ic);for(int j=0;j<150;j++)cl[j]=Ic[j]/Ic[0];
  int B=2*R+1,nr=1;for(int u=0;u<w-1;u++)nr*=B;int n=nr*M;printf("beta=%g w=%d eps=%g dim=%d (r-states %d x %d shifts)\n",beta,w,eps,n,nr,M);
  int*l=malloc(n*w*sizeof(int));for(int m=0;m<M;m++)for(int i=0;i<nr;i++){int r=i;int mm=m<=M/2?m:m-M;for(int u=0;u<w-1;u++){l[(m*nr+i)*w+u]=mm+(r%B)-R;r/=B;}l[(m*nr+i)*w+w-1]=mm;}
  // S: block-circulant in m.  s_u = l'_u - l_u computed with cyclic shift difference summed over wraps
  double*S=calloc((long)n*n,8),*Hd=malloc(n*8);double*Kh=malloc(nr*8);for(int i=0;i<nr;i++){int*a=l+i*w;double p=1;for(int u=0;u<w;u++)p*=Ib[abs(a[(u+w-1)%w]-a[u])];Kh[i]=sqrt(p);} 
  for(int m=0;m<M;m++)for(int i=0;i<nr;i++)for(int m2=0;m2<M;m2++)for(int j=0;j<nr;j++){double s=0;int dm=m2-m;for(int wr=-1;wr<=1;wr++){int d=dm+wr*M;double p=1;for(int u=0;u<w;u++){int x=abs(d+(l[j*w+u]-l[i*w+u]));p*=x<150?Ib[x]:0;}s+=p;}S[(long)(m*nr+i)*n+(m2*nr+j)]=s*Kh[i]*Kh[j];}
  for(int i=0;i<n;i++){double p=1;for(int u=0;u<w;u++)p*=cl[abs(l[i*w+u])];Hd[i]=p;}
  // band: for each quasi-momentum p=2 pi q/M top eigenvector of S_p
  double*Pi=calloc((long)n*n,8);double mubar=0,mumin=1e9,rat=0,sav=0;cd*Om=malloc((long)M*nr*sizeof(cd));
  for(int q=0;q<M;q++){double h=2*M_PI*q/M;cd*A=calloc(nr*nr,sizeof(cd));for(int i=0;i<nr;i++)for(int j=0;j<nr;j++)for(int d=0;d<M;d++)A[i*nr+j]+=S[(long)i*n+(d*nr+j)]*cexp(I*h*d);
    cd*x=malloc(nr*sizeof(cd)),*y=malloc(nr*sizeof(cd));for(int i=0;i<nr;i++)x[i]=Kh[i];double mu=0;for(int it=0;it<3000;it++){double nn=0;for(int i=0;i<nr;i++){y[i]=0;for(int j=0;j<nr;j++)y[i]+=A[i*nr+j]*x[j];nn+=creal(y[i]*conj(y[i]));}nn=sqrt(nn);double df=0;for(int i=0;i<nr;i++){y[i]/=nn;df+=cabs(y[i]-x[i]);x[i]=y[i];}mu=nn;if(df<1e-14)break;}
    // second eigenvalue by deflation
    cd*z=malloc(nr*sizeof(cd));for(int i=0;i<nr;i++)z[i]=Kh[i]*(1+.3*sin(1.7*i))+.05*I*cos(i);double m2=0;for(int it=0;it<300;it++){cd c=0;for(int i=0;i<nr;i++)c+=conj(x[i])*z[i];for(int i=0;i<nr;i++)z[i]-=c*x[i];double nn=0;for(int i=0;i<nr;i++)nn+=creal(z[i]*conj(z[i]));nn=sqrt(nn);for(int i=0;i<nr;i++)z[i]/=nn;m2=0;for(int i=0;i<nr;i++){y[i]=0;for(int j=0;j<nr;j++)y[i]+=A[i*nr+j]*z[j];m2+=creal(y[i]*conj(y[i]));}m2=sqrt(m2);memcpy(z,y,nr*sizeof(cd));}
    if(mu>mubar)mubar=mu;if(mu<mumin)mumin=mu;if(m2/mu>rat)rat=m2/mu;for(int i=0;i<nr;i++)Om[q*nr+i]=x[i];
    for(int m=0;m<M;m++)for(int i=0;i<nr;i++)for(int k=0;k<M;k++)for(int j=0;j<nr;j++)Pi[(long)(m*nr+i)*n+(k*nr+j)]+=creal(x[i]*conj(x[j])*cexp(-I*h*(k-m)))/M; free(A);free(x);free(y);free(z);}
  double delta=1-rat;double er=0,trp=0;for(int i=0;i<n;i++){trp+=Pi[(long)i*n+i];}for(int i=0;i<n;i+=7)for(int j=0;j<n;j++){double s=0;for(int k=0;k<n;k++)s+=Pi[(long)i*n+k]*Pi[(long)k*n+j];er=fmax(er,fabs(s-Pi[(long)i*n+j]));}
  printf(" log mubar=%.10f spread=%.2e  mu2/mu1<=%.4f delta=%.4f  tr Pi=%.8f (M=%d) |Pi^2-Pi|=%.1e\n",log(mubar),log(mubar/mumin),rat,delta,trp,M,er);
  double*A=malloc((long)n*n*8),*ev=malloc(n*8);
  for(long i=0;i<(long)n*n;i++)A[i]=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[(long)i*n+j]=((i==j)*(1-delta)+delta*Pi[(long)i*n+j])-S[(long)i*n+j]/mubar;jacobi(n,A,NULL,ev);double mn=1e9;for(int i=0;i<n;i++)mn=fmin(mn,ev[i]);printf(" min eig of [Pi+(1-delta)Pi'] - S/mubar = %.3e (claimed >= 0)\n",mn);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[(long)i*n+j]=sqrt(Hd[i]*Hd[j])*S[(long)i*n+j]/mubar;double*x=malloc(n*8);jacobi(n,A,NULL,x);qsort(x,n,8,cmpd);
  double r1=sqrt(1-delta);double*Rm=malloc((long)n*n*8);for(int i=0;i<n;i++)for(int j=0;j<n;j++)Rm[(long)i*n+j]=(i==j)*r1+(1-r1)*Pi[(long)i*n+j];double*Y=calloc((long)n*n,8);for(int i=0;i<n;i++)for(int k=0;k<n;k++){double c=Rm[(long)i*n+k]*Hd[k];if(c==0)continue;for(int j=0;j<n;j++)Y[(long)i*n+j]+=c*Rm[(long)k*n+j];}
  memcpy(A,Y,(long)n*n*8);double*y=malloc(n*8);jacobi(n,A,NULL,y);qsort(y,n,8,cmpd);int bad=0;for(int i=0;i<n;i++)if(x[i]>y[i]+1e-12)bad++;printf(" x_i<=y_i violated %d times; top x: ",bad);for(int i=0;i<5;i++)printf("%.6f ",x[i]);printf(" top y: ");for(int i=0;i<5;i++)printf("%.6f ",y[i]);printf("\n");
  // s = sum over the link derivative, computed from the band: average over h of |(l_u - lbar) Omega|^2 via E_u acting: sigma_u(h)=||d_{A_u}Omega||^2; here use quantity <phi,E^2 phi> - <(E F)..>: s/2 = lim (1 - y_0)/(eps w)
  double nu[64];int c=0;for(int k=-12;k<=12;k++)nu[c++]=1-pow(cl[abs(k)],w);for(int i=0;i<c;i++)for(int j=i+1;j<c;j++)if(nu[j]<nu[i]){double t=nu[i];nu[i]=nu[j];nu[j]=t;}
  printf(" (1-y_i)/(1-c^w) for i=1..4: ");for(int i=1;i<5;i++)printf("%.4f ",(1-y[i])/nu[i]);printf("   (1-y_0)/(eps w)=%.6f\n",(1-y[0])/(eps*w));
  return 0;}
