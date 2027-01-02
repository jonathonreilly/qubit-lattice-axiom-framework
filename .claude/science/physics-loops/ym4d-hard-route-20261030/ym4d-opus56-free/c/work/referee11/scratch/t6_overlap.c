/* Lemma 3.2 / 3.5 for a finite group, Y=(M2,M3), n in {a,2a}; Omega_h by power iteration */
#include "grp.h"
static double bM,bT; static int M2,M3,nY; static double wM[16],wT[16];
static int spidx(int t,int p,int q,int i,int n){return ((((t)%n)*M2*M3+((p)%M2)*M3+((q)%M3))*2+(i)-2);}
/* half weight e^{-V_h/2} on circle n */
static double*halfw(int n,const int*h){ int m=2*n*nY; long N=ipow(NG,m); double*a=malloc(N*8); int s[24]; double lM[16],lT[16];
  for(int g=0;g<NG;g++){lM[g]=log(wM[g]);lT[g]=log(wT[g]);}
  for(long c=0;c<N;c++){ long r=c; for(int i=0;i<m;i++){s[i]=r%NG;r/=NG;} double la=0;
    for(int t=0;t<n;t++)for(int p=0;p<M2;p++)for(int q=0;q<M3;q++){ int y=p*M3+q;
      for(int i=2;i<=3;i++){ int U1=s[spidx(t+1,p,q,i,n)],U0=s[spidx(t,p,q,i,n)]; int pp=i==2?(p+1)%M2:p,qq=i==3?(q+1)%M3:q;
        if(t==n-1) la+=lM[m4(h[y],U1,INV[h[pp*M3+qq]],INV[U0])]; else la+=lM[m2(U1,INV[U0])]; }
      la+=lT[m4(s[spidx(t,p,q,2,n)],s[spidx(t,p+1,q,3,n)],INV[s[spidx(t,p,q+1,2,n)]],INV[s[spidx(t,p,q,3,n)]])]; }
    a[c]=exp(la/2); } return a; }
static void conv(double*b,int m){ long N=ipow(NG,m); for(int k=0;k<m;k++){ long st=ipow(NG,k); for(long c0=0;c0<N;c0+=st*NG)for(long c=c0;c<c0+st;c++){
   double in[16],out[16]; for(int g=0;g<NG;g++)in[g]=b[c+g*st]; for(int g=0;g<NG;g++){double o=0;for(int hh=0;hh<NG;hh++)o+=wM[m2(g,INV[hh])]*in[hh];out[g]=o/NG;} for(int g=0;g<NG;g++)b[c+g*st]=out[g]; }}}
/* returns u = e^{-V_h/2} omega_h (so that Omega_h = lam^{-1/2} K^{1/2} u), *lam */
static double*vac(int n,const int*h,double*lam){ int m=2*n*nY; long N=ipow(NG,m); double*W=halfw(n,h),*w=malloc(N*8),*x=malloc(N*8); for(long c=0;c<N;c++)w[c]=1; double l=0,lo=-1;
  for(int it=0;it<400;it++){ double nn=0; for(long c=0;c<N;c++)nn+=w[c]*w[c]; nn=sqrt(nn/N); for(long c=0;c<N;c++){w[c]/=nn;x[c]=W[c]*w[c];} conv(x,m); double r=0; for(long c=0;c<N;c++){x[c]*=W[c]; r+=x[c]*w[c];} r/=N; memcpy(w,x,N*8); l=r; if(fabs(l-lo)<1e-15*l&&it>5)break; lo=l; }
  double nn=0; for(long c=0;c<N;c++)nn+=w[c]*w[c]; nn=sqrt(nn/N); for(long c=0;c<N;c++)w[c]*=W[c]/nn; *lam=l; free(W);free(x); return w; }
static double ovl(double*u,double*v,double lu,double lv,int m){ long N=ipow(NG,m); double*x=malloc(N*8); memcpy(x,v,N*8); conv(x,m); double r=0; for(long c=0;c<N;c++)r+=u[c]*x[c]; free(x); return r/N/sqrt(lu*lv);}
/* rotate: (R f)(U)=f(c^{-1}U c') for sites t in [0,cnt) with c given by h */
static double*rot(double*f,int n,const int*h,int cnt){ int m=2*n*nY; long N=ipow(NG,m); double*r=malloc(N*8); long st[24]; for(int i=0;i<m;i++)st[i]=ipow(NG,i);
  for(long c=0;c<N;c++){ long d=0; long rr=c; int s[24]; for(int i=0;i<m;i++){s[i]=rr%NG;rr/=NG;}
    for(int t=0;t<n;t++)for(int p=0;p<M2;p++)for(int q=0;q<M3;q++)for(int i=2;i<=3;i++){int k=spidx(t,p,q,i,n); int g=s[k]; if(t<cnt){int pp=i==2?(p+1)%M2:p,qq=i==3?(q+1)%M3:q; g=m3(INV[h[p*M3+q]],g,h[pp*M3+qq]);} d+=g*st[k];}
    r[c]=f[d]; } return r; }
int main(int c,char**v){ setG(v[1][0]); bM=atof(v[2]);bT=atof(v[3]);M2=atoi(v[4]);M3=atoi(v[5]);nY=M2*M3; int a=atoi(v[6]);
  for(int g=0;g<NG;g++){wM[g]=exp(-bM*(1-HT[g]));wT[g]=exp(-bT*(1-HT[g]));}
  printf("G=%s bM=%g bT=%g Y=(%d,%d) a=%d\n",v[1],bM,bT,M2,M3,a);
  int zero[9]={0}; double l0[3]; int nset[2]={a,2*a}; double*u0[2];
  for(int j=0;j<2;j++)u0[j]=vac(nset[j],zero,&l0[j]);
  /* G_Y(v) from 2a circle, interval of a sites */
  double GY[16]; int m=2*2*a*nY; for(int g=0;g<NG;g++){int h[9]={0};h[0]=g; double*r=rot(u0[1],2*a,h,a); GY[g]=ovl(u0[1],r,l0[1],l0[1],m); free(r);}
  /* full rotation fixes vacuum */ {int h[9]; for(int i=0;i<nY;i++)h[i]=(i*2+1)%NG; double*r=rot(u0[1],2*a,h,2*a); printf(" <O*,R(h)O*> = %.14f\n",ovl(u0[1],r,l0[1],l0[1],m)); free(r);}
  printf(" G_Y(v):"); for(int g=0;g<NG;g++)printf(" %.6f",GY[g]); printf("\n");
  /* s-type numbers: S(L;n) small-circle via traces of t_a if feasible */
  int hs[5][9]={{0},{1},{3},{0},{0}}; if(nY>1){hs[1][1]=NG>3?3:1;hs[2][0]=2%NG;hs[2][1]=NG>4?4:0;hs[3][1]=1;hs[4][0]=1;hs[4][1]=1;} else {hs[3][0]=NG>4?4:2%NG;hs[4][0]=2%NG;}
  for(int j=0;j<2;j++){ int n=nset[j]; int mm=2*n*nY; double maxdev=0; for(int ih=0;ih<5;ih++){ double lh; double*uh=vac(n,hs[ih],&lh); printf("  n=%d h#%d lam_0(h)/lam=%.10f  devs <Oh,Ovh>^2-G(v):",n,ih,lh/l0[j]);
      for(int g=1;g<NG;g+= (NG==8?1:2)){ int h2[9]; memcpy(h2,hs[ih],sizeof h2); h2[0]=m2(g,h2[0]); double l2; double*u2=vac(n,h2,&l2); double o=ovl(uh,u2,lh,l2,mm); double d=o*o-GY[g]; printf(" %+.2e",d); if(fabs(d)>maxdev)maxdev=fabs(d); if(o<=0)printf("(NEG!)"); free(u2);} printf("\n"); free(uh);} printf("  n=%d max dev %.3e\n",n,maxdev);}
  /* S numbers for n=a by dense trace if small */
  long N=ipow(NG,2*a*nY); if(N<=1296){ double*W=halfw(a,zero); double*M=malloc(N*N*8); for(long i=0;i<N;i++){double*e=calloc(N,8);e[i]=1; conv(e,2*a*nY); for(long k=0;k<N;k++)M[k*N+i]=W[k]*e[k]*W[i]; free(e);} 
     double t2=0; double*M2_=calloc(N*N,8); for(long i=0;i<N;i++)for(long k=0;k<N;k++){double q=M[i*N+k];t2+=q*q; for(long j=0;j<N;j++)M2_[i*N+j]+=q*M[k*N+j];} double t1=0,t4=0; for(long i=0;i<N;i++){t1+=M[i*N+i];for(long j=0;j<N;j++)t4+=M2_[i*N+j]*M2_[i*N+j];}
     printf(" S(1;a)=%.3e S(2;a)=%.3e S(4;a)=%.3e  S(a;2a)=Tr t_{2a}^a/lam^a-1: from W: ",t1/l0[0]-1,t2/pow(l0[0],2)-1,t4/pow(l0[0],4)-1);
     double Wv=a==1?t2:(a==2?t4:0); if(Wv>0)printf("%.3e",Wv/pow(l0[1],a)-1); printf("\n"); }
  return 0;}
