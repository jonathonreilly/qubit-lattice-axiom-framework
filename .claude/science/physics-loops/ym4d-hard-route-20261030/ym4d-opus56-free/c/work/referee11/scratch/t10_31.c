/* (3.1) and Lemma 3.2 by exact traces: G=S_3 or Q_8, Y=(1,1) or (2,1), n small, beta_T large */
#include "grp.h"
static double wM[16],wT[16]; static int M2,M3,nY;
static int ix(int t,int p,int q,int i,int n){return ((((t)%n)*M2*M3+((p)%M2)*M3+((q)%M3))*2+(i)-2);}
int main(int c,char**v){ setG(v[1][0]); double bM=atof(v[2]),bT=atof(v[3]); M2=atoi(v[4]);M3=atoi(v[5]);nY=M2*M3; int n=atoi(v[6]);
  for(int g=0;g<NG;g++){wM[g]=exp(-bM*(1-HT[g]));wT[g]=exp(-bT*(1-HT[g]));}
  int m=2*n*nY; long N=ipow(NG,m); double*M=malloc(N*N*8),*W=malloc(N*8),*X=malloc(N*N*8); int hs[6][4]={{0},{1},{3,1},{2,4%NG},{0,3},{3,3}};
  double tr1[4],lam0=0; for(int ih=0;ih<6;ih++){ int*h=hs[ih]; if(nY==1&&ih>=4)continue; int s[24],u[24];
    for(long a=0;a<N;a++){long r=a;for(int i=0;i<m;i++){s[i]=r%NG;r/=NG;} double w=1; for(int t=0;t<n;t++)for(int p=0;p<M2;p++)for(int q=0;q<M3;q++){int y=p*M3+q; for(int i=2;i<=3;i++){int U1=s[ix(t+1,p,q,i,n)],U0=s[ix(t,p,q,i,n)];int pp=i==2?(p+1)%M2:p,qq=i==3?(q+1)%M3:q; w*= t==n-1? wM[m4(h[y],U1,INV[h[pp*M3+qq]],INV[U0])]:wM[m2(U1,INV[U0])];} w*=wT[m4(s[ix(t,p,q,2,n)],s[ix(t,p+1,q,3,n)],INV[s[ix(t,p,q+1,2,n)]],INV[s[ix(t,p,q,3,n)]])];} W[a]=sqrt(w);}
    for(long a=0;a<N;a++){long r=a;for(int i=0;i<m;i++){s[i]=r%NG;r/=NG;} for(long b=0;b<N;b++){long r2=b;double w=1;for(int i=0;i<m;i++){u[i]=r2%NG;r2/=NG;w*=wM[m2(s[i],INV[u[i]])];} M[a*N+b]=W[a]*w*W[b]/N;}}
    double t1=0,t2=0,t4=0; for(long a=0;a<N;a++){t1+=M[a*N+a];for(long b=0;b<N;b++)t2+=M[a*N+b]*M[a*N+b];}
    memset(X,0,N*N*8); for(long a=0;a<N;a++)for(long k=0;k<N;k++){double q=M[a*N+k];for(long b=0;b<N;b++)X[a*N+b]+=q*M[k*N+b];} for(long a=0;a<N*N;a++)t4+=X[a]*X[a];
    double*w=malloc(N*8),*x=malloc(N*8);for(long a=0;a<N;a++)w[a]=1;double l=0;for(int it=0;it<500;it++){double nn=0;for(long a=0;a<N;a++)nn+=w[a]*w[a];nn=sqrt(nn);l=0;for(long a=0;a<N;a++)w[a]/=nn;for(long a=0;a<N;a++){double t=0;for(long b=0;b<N;b++)t+=M[a*N+b]*w[b];x[a]=t;l+=t*w[a];}memcpy(w,x,N*8);} free(w);free(x);
    if(ih==0){tr1[1]=t1;tr1[2]=t2;tr1[3]=t4;lam0=l; printf("G=%s bM=%g bT=%g Y=(%d,%d) n=%d: S(2;n)=%.4e S(4;n)=%.4e\n",v[1],bM,bT,M2,M3,n,t2/l/l-1,t4/pow(l,4)-1);}
    /* L=n: lam(L)=lam0, S(n;L)=S(n;n) */ double W22=n==1?tr1[1]:(n==2?tr1[2]:0),tn=n==1?t1:t2; double lhs=fabs(tn-pow(lam0,n)),rhs=W22-pow(lam0,n);
    double s2=tr1[2]/lam0/lam0-1,s4=tr1[3]/pow(lam0,4)-1; double sx=fmax(s2,s4);
    printf("  h#%d  (3.1) L=n: lhs %.6e <= rhs %.6e %s; Tr t_h^2<=W %s Tr t_h^4<=W %s; lam0(h)/lam=%.6f; l0^2/lam^2=%.5f vs 1-3s=%.5f; rest/lam^2=%.4e vs 4s=%.4e\n",ih,lhs,rhs,lhs<=rhs*(1+1e-12)?"ok":"FAIL",t2<=tr1[2]*(1+1e-12)?"ok":"FAIL",t4<=tr1[3]*(1+1e-12)?"ok":"FAIL",l/lam0,l*l/lam0/lam0,1-3*sx,(t2-l*l)/lam0/lam0,4*sx);
  } return 0;}
