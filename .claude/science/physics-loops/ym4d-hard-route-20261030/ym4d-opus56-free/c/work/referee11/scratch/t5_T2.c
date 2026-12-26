/* Lemma 3.6 and 2.1 for a finite group: columns x in Z_2 (2a=2, I={0}), t in Z_n, Y=(M2,M3)
   direct: Z_Y[v] = Tr(t_{n,h} t_{n,1}) = <e^{-V_h}, K2 e^{-V_1}>, K2 = convolution with w^2
   reading: Tr(T_2^{M2-2} E_v^T E_v) with the slice (2,n,M3) */
#include "grp.h"
static double bM,bT; static int n,M2,M3; static double wM[16],wT[16];
/* direct */
static double direct(int v){ int m=2*n*M2*M3; long N=ipow(NG,m); double*a=malloc(N*8),*b=malloc(N*8); int s[24];
  for(long c=0;c<N;c++){ long r=c; for(int i=0;i<m;i++){s[i]=r%NG;r/=NG;} double la=0,lb=0; 
    #define SP(t,p,q,i) s[(((t)%n)*M2*M3+((p)%M2)*M3+((q)%M3))*2+(i)-2]
    for(int t=0;t<n;t++)for(int p=0;p<M2;p++)for(int q=0;q<M3;q++){
      for(int i=2;i<=3;i++){ int U1=SP(t+1,p,q,i),U0=SP(t,p,q,i); int pp=i==2?(p+1)%M2:p,qq=i==3?(q+1)%M3:q;
        double w1=log(wM[m2(U1,INV[U0])]); lb+=w1;
        if(t==n-1){int gl=(p==0&&q==0)?v:0,gr=(pp==0&&qq==0)?v:0; la+=log(wM[m4(gl,U1,INV[gr],INV[U0])]);} else la+=w1; }
      double pw=log(wT[m4(SP(t,p,q,2),SP(t,p+1,q,3),INV[SP(t,p,q+1,2)],INV[SP(t,p,q,3)])]); la+=pw; lb+=pw; }
    a[c]=exp(la); b[c]=exp(lb); }
  for(int k=0;k<m;k++){ long st=ipow(NG,k); for(long c=0;c<N;c++) if((c/st)%NG==0){ double in[16],out[16]; for(int g=0;g<NG;g++)in[g]=b[c+g*st];
      for(int g=0;g<NG;g++){out[g]=0;for(int h=0;h<NG;h++){double w=wM[m2(g,INV[h])];out[g]+=w*w*in[h];}out[g]/=NG;} for(int g=0;g<NG;g++)b[c+g*st]=out[g]; } }
  double S=0; for(long c=0;c<N;c++)S+=a[c]*b[c]; free(a);free(b); return S/N; }
/* reading in direction 2; layer spins indexed by (x,t,q) */
static int ns; 
#define IX(x,t,q) ((((x)%2)*n+((t)%n))*M3+((q)%M3))
static void dec(long c,int*s){for(int i=0;i<ns;i++){s[i]=c%NG;c/=NG;}}
static double bonds(const int*s,int v,int mode){ /* mode 0: none, 1: U3 twist (V3^[v]), 2: g twisted from the left at q=0 */
  double E=1; for(int x=0;x<2;x++)for(int t=0;t<n;t++)for(int q=0;q<M3;q++){ int U0=s[IX(x,t,q)];
    E*=wM[m2(s[IX(x+1,t,q)],INV[U0])]; int A=s[IX(x,t+1,q)];
    if(t==n-1&&x==0){ if(mode==1){int gl=q==0?v:0,gr=(q+1)%M3==0?v:0;A=m3(gl,A,INV[gr]);} if(mode==2&&q==0)A=m2(v,A);} 
    E*=wM[m2(A,INV[U0])]; } return E;}
static double*Emat(int v,long N){ double*E=calloc(N*N,8); double*Wg=malloc(N*8),*vl=malloc(N*8),*vr=malloc(N*8); int(*sp)[12]=malloc(N*sizeof(int[12]));
  for(long c=0;c<N;c++){dec(c,sp[c]);Wg[c]=bonds(sp[c],v,2);vl[c]=sqrt(bonds(sp[c],v,1));vr[c]=sqrt(bonds(sp[c],0,0));}
  for(long a=0;a<N;a++)for(long b=0;b<N;b++){ double S=0; for(long g=0;g<N;g++){ double p=Wg[g];
      for(int x=0;x<2;x++)for(int t=0;t<n;t++)for(int q=0;q<M3;q++){int i=IX(x,t,q); p*=wT[m4(sp[g][i],sp[b][i],INV[sp[g][IX(x,t,q+1)]],INV[sp[a][i]])];} S+=p;}
    E[a*N+b]=vl[a]*S/N*vr[b]; }
  free(Wg);free(vl);free(vr);free(sp); return E;}
static double mineig_chol(double*A,long N,double shift){ /* returns min pivot of LDL^T of A+shift */ double*L=malloc(N*N*8); memcpy(L,A,N*N*8); double mp=1e300;
  for(long i=0;i<N;i++)L[i*N+i]+=shift;
  for(long k=0;k<N;k++){ double d=L[k*N+k]; if(d<mp)mp=d; if(d<=0)break; for(long i=k+1;i<N;i++){double f=L[i*N+k]/d; if(f!=0)for(long j=k+1;j<=i;j++)L[i*N+j]-=f*L[j*N+k];} } free(L); return mp;}
int main(int c,char**v){ setG(v[1][0]); bM=atof(v[2]);bT=atof(v[3]);n=atoi(v[4]);M3=atoi(v[5]); int M2max=atoi(v[6]);
  for(int g=0;g<NG;g++){wM[g]=exp(-bM*(1-HT[g]));wT[g]=exp(-bT*(1-HT[g]));}
  ns=2*n*M3; long N=ipow(NG,ns); printf("G=%s bM=%g bT=%g n=%d M3=%d slice dim %ld\n",v[1],bM,bT,n,M3,N);
  double*T=Emat(0,N); double asym=0,tr=0; for(long i=0;i<N;i++){tr+=T[i*N+i]/N;for(long j=0;j<i;j++)asym=fmax(asym,fabs(T[i*N+j]-T[j*N+i]));}
  printf(" T2: trace %.6g, asymmetry %.1e, min LDL pivot of T2+1e-12*tr*N: %.3e (scale %.2e)\n",tr,asym,mineig_chol(T,N,1e-12*tr*N),tr*N/N);
  double Z1[8]; int vs[3]={0,1,NG>3?(NG==8?2:3):1};
  for(int iv=0;iv<3;iv++){ int vv=vs[iv]; double*E=iv?Emat(vv,N):T; 
    /* A=E^T E /N ; Z(M2)=Tr T^{M2-2} A */ double*A=calloc(N*N,8); for(long k=0;k<N;k++)for(long i=0;i<N;i++){double e=E[k*N+i]/N; if(e!=0)for(long j=0;j<N;j++)A[i*N+j]+=e*E[k*N+j];}
    double*B=A; for(M2=2;M2<=M2max;M2++){ double t=0; for(long i=0;i<N;i++)t+=B[i*N+i]/N; double d=direct(vv); if(iv==0)Z1[M2]=t;
      printf("  v=%d (1/2 tr=%.1f) M2=%d: reading %.12g direct %.12g rel.diff %.1e  Z[v]/Z[1]=%.6f\n",vv,HT[vv],M2,t,d,fabs(t/d-1),t/Z1[M2]);
      if(M2<M2max){ double*C=calloc(N*N,8); for(long i=0;i<N;i++)for(long k=0;k<N;k++){double e=T[i*N+k]/N; for(long j=0;j<N;j++)C[i*N+j]+=e*B[k*N+j];} if(B!=A)free(B); B=C; } }
    if(B!=A)free(B); free(A); if(iv)free(E); }
  return 0;}
