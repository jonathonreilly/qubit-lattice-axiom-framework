// Independent test of (5.8) and of the bound log det H >= v h_0 + 2 v I - C log s (one colour, phases th).
// torus side s in 4 dimensions, one colour with flat phases th_mu.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static int s,v; static double th[4];
static int idx(int*x){return x[0]+s*(x[1]+s*(x[2]+s*x[3]));}
static void crd(int i,int*x){for(int m=0;m<4;m++){x[m]=i%s;i/=s;}}
static int up(int i,int m){int x[4];crd(i,x);x[m]=(x[m]+1)%s;return idx(x);}
static cd ph(int i,int m){int x[4];crd(i,x);return x[m]==s-1?cexp(I*th[m]):1.0;}
static int pl[4][4];
// log det of a hermitian positive matrix by Cholesky, destroys A
static double ldet(cd*A,int n){double L=0;for(int j=0;j<n;j++){
  cd*Aj=A+(size_t)j*n; double d=creal(Aj[j]);for(int k=0;k<j;k++)d-=creal(Aj[k])*creal(Aj[k])+cimag(Aj[k])*cimag(Aj[k]);
  if(!(d>0)){return NAN;} L+=log(d);double r=sqrt(d);Aj[j]=r;
  for(int i=j+1;i<n;i++){cd*Ai=A+(size_t)i*n;cd t=Ai[j];for(int k=0;k<j;k++)t-=Ai[k]*conj(Aj[k]);Ai[j]=t/r;}}
  return L;}
static double rnd(){return rand()/(RAND_MAX+1.0);}
int main(int c,char**a){ s=atoi(a[1]); double al=atof(a[2]),ga=atof(a[3]); int seed=atoi(a[4]); int mode=c>5?atoi(a[5]):0; srand(seed);
 v=s*s*s*s; for(int m=0;m<4;m++)th[m]= mode==0? 2*M_PI*rnd() : mode==1?0.0: mode==2? 1e-3*rnd(): M_PI*(m%2);
 int q=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)pl[m][n]=q++;
 int NL=4*v,NP=6*v;
 // sparse rows of dhat : NP x NL ; Dhat : NL x v
 cd*dh=calloc((size_t)NP*NL,sizeof(cd)); 
 for(int x=0;x<v;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){int p=6*x+pl[m][n];
   dh[(size_t)p*NL+4*up(x,m)+n]+=ph(x,m); dh[(size_t)p*NL+4*x+n]-=1; dh[(size_t)p*NL+4*up(x,n)+m]-=ph(x,n); dh[(size_t)p*NL+4*x+m]+=1;}
 cd*Dh=calloc((size_t)NL*v,sizeof(cd));
 for(int x=0;x<v;x++)for(int m=0;m<4;m++){Dh[(size_t)(4*x+m)*v+up(x,m)]+=ph(x,m);Dh[(size_t)(4*x+m)*v+x]-=1;}
 // check d D = 0
 double mx=0;for(int p=0;p<NP;p++){for(int y=0;y<v;y++){cd t=0;for(int l=0;l<NL;l++){cd e=dh[(size_t)p*NL+l];if(e!=0)t+=e*Dh[(size_t)l*v+y];}if(cabs(t)>mx)mx=cabs(t);} if(p>60)break;}
 // W^ = 1 + al*L^ + G*G , G = sum_j ga*M_j tau^{e_j} (random real 6x6), applied to dhat columns: form A = dh^* W dh = dh^*dh + al sum_mu |(tau_mu-1)dh|^2 + |G dh|^2
 cd*A=calloc((size_t)NL*NL,sizeof(cd));
 #define ADD(X,NR,w) for(int p=0;p<(NR);p++){int nz=0;static int ix[4096];cd*row=(X)+(size_t)p*NL;for(int l=0;l<NL;l++)if(row[l]!=0)ix[nz++]=l;for(int i=0;i<nz;i++)for(int j=0;j<nz;j++)A[(size_t)ix[i]*NL+ix[j]]+=(w)*conj(row[ix[i]])*row[ix[j]];}
 ADD(dh,NP,1.0)
 cd*T=calloc((size_t)NP*NL,sizeof(cd));
 if(al!=0)for(int m=0;m<4;m++){memset(T,0,sizeof(cd)*(size_t)NP*NL);for(int x=0;x<v;x++)for(int k=0;k<6;k++){int p=6*x+k,p2=6*up(x,m)+k;for(int l=0;l<NL;l++)T[(size_t)p*NL+l]=ph(x,m)*dh[(size_t)p2*NL+l]-dh[(size_t)p*NL+l];}ADD(T,NP,al)}
 if(ga!=0){double M[5][6][6];for(int j=0;j<5;j++)for(int i=0;i<6;i++)for(int k=0;k<6;k++)M[j][i][k]=ga*(2*rnd()-1);
   memset(T,0,sizeof(cd)*(size_t)NP*NL);
   for(int x=0;x<v;x++)for(int i=0;i<6;i++){int p=6*x+i;for(int k=0;k<6;k++){for(int l=0;l<NL;l++){cd t=M[4][i][k]*dh[(size_t)(6*x+k)*NL+l];T[(size_t)p*NL+l]+=t;}
      for(int m=0;m<4;m++){int y=up(x,m);cd f=ph(x,m)*M[m][i][k];for(int l=0;l<NL;l++){cd e=dh[(size_t)(6*y+k)*NL+l];if(e!=0)T[(size_t)p*NL+l]+=f*e;}}}}
   ADD(T,NP,1.0)}
 // tree and axis links
 char*kill=calloc(NL,1);int nt=0;int X[4];
 for(int x=0;x<v;x++){crd(x,X);for(int m=0;m<4;m++){int ok=X[m]<s-1;for(int n=m+1;n<4;n++)if(X[n])ok=0; if(ok){kill[4*x+m]=1;nt++;}
    int ax=X[m]==s-1;for(int n=0;n<4;n++)if(n!=m&&X[n])ax=0; if(ax)kill[4*x+m]=2;}}
 int nf=0;int*fr=malloc(sizeof(int)*NL);for(int l=0;l<NL;l++)if(!kill[l])fr[nf++]=l;
 cd*H=malloc(sizeof(cd)*(size_t)nf*nf);for(int i=0;i<nf;i++)for(int j=0;j<nf;j++)H[(size_t)i*nf+j]=A[(size_t)fr[i]*NL+fr[j]];
 double lH=ldet(H,nf);
 // D0* D0
 int n0=v-1;cd*L=calloc((size_t)n0*n0,sizeof(cd));for(int l=0;l<NL;l++){for(int i=1;i<v;i++){cd e=Dh[(size_t)l*v+i];if(e!=0)for(int j=1;j<v;j++){cd f=Dh[(size_t)l*v+j];if(f!=0)L[(size_t)(i-1)*n0+j-1]+=conj(e)*f;}}}
 double lL=ldet(L,n0);
 // Q0 = A + D0 D0^*
 for(int l=0;l<NL;l++)for(int k=0;k<NL;k++){cd t=0;for(int i=1;i<v;i++){cd e=Dh[(size_t)l*v+i];if(e!=0)t+=e*conj(Dh[(size_t)k*v+i]);}A[(size_t)l*NL+k]+=t;}
 // Householder for the four axis cycles : u_m = (1,..,1)/sqrt s  on links (k e_m , m)
 int*dr=calloc(NL,sizeof(int));
 for(int m=0;m<4;m++){int*ln=malloc(sizeof(int)*s);for(int k=0;k<s;k++){int y[4]={0,0,0,0};y[m]=k;ln[k]=4*idx(y)+m;}
   double*w=malloc(sizeof(double)*s);double nn=0;for(int k=0;k<s;k++)w[k]=1/sqrt(s);w[0]+=1;for(int k=0;k<s;k++)nn+=w[k]*w[k];
   for(int j=0;j<NL;j++){cd t=0;for(int k=0;k<s;k++)t+=w[k]*A[(size_t)ln[k]*NL+j];t*=2/nn;for(int k=0;k<s;k++)A[(size_t)ln[k]*NL+j]-=w[k]*t;}
   for(int j=0;j<NL;j++){cd t=0;for(int k=0;k<s;k++)t+=w[k]*A[(size_t)j*NL+ln[k]];t*=2/nn;for(int k=0;k<s;k++)A[(size_t)j*NL+ln[k]]-=w[k]*t;}
   dr[ln[0]]=1;}
 int nk=0;int*kr=malloc(sizeof(int)*NL);for(int l=0;l<NL;l++)if(!dr[l])kr[nk++]=l;
 cd*Q=malloc(sizeof(cd)*(size_t)nk*nk);for(int i=0;i<nk;i++)for(int j=0;j<nk;j++)Q[(size_t)i*nk+j]=A[(size_t)kr[i]*NL+kr[j]];
 double lQ=ldet(Q,nk);
 double I0=0; // mean of log lap by heat-kernel integral
 { double sum=0;int N=400000;double lo=-40,hi=12;for(int i=0;i<N;i++){double u=lo+(hi-lo)*(i+0.5)/N;double aa=exp(u);// I0e(2a)
     double z=2*aa,b; if(z<30){double t=1,ss=1;for(int k=1;k<200;k++){t*=z*z/4/(k*(double)k);ss+=t;if(t<1e-18*ss)break;}b=ss*exp(-z);}else{double r=1/(8*z);b=(1+r*(1+r*(4.5+r*(37.5+r*459.375))))/sqrt(2*M_PI*z);}
     sum+=(exp(-aa)-b*b*b*b);} I0=sum*(hi-lo)/N; }
 printf("s=%d tree=%d free=%d dD=%.1e | logdet H=%.10f  rhs(5.8)=%.10f diff=%.2e",s,nt,nf,mx,lH,4*log(s)+lQ-2*lL,lH-(4*log(s)+lQ-2*lL));
 if(al==0&&ga==0)printf(" | I=%.8f logdetH-2vI=%.5f  /log s=%.4f",I0,lH-2*v*I0,(lH-2*v*I0)/log(s));
 printf("  th=%.3f %.3f %.3f %.3f\n",th[0],th[1],th[2],th[3]);
}
