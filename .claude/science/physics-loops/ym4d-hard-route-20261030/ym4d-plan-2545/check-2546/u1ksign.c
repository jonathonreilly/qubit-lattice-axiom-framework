/* U(1) lattice gauge theory on a tiny spatial graph, periodic in time (2L steps).
   Rows: angles of the plaquettes (gauge invariant data); links carry them with incidence eps.
   Time bonds are integrated exactly by character sums.  Guide only, see PREREGISTRATION.txt */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
static int NP, NG, NL, L, n, tau; static double beta, bs, c, A0;
static int eps[64][2]; static int S;
static double *mat(int a,int b){double*p=calloc((size_t)a*b,sizeof(double)); if(!p){puts("mem");exit(1);} return p;}
static double bes(int m,double x){ m=abs(m); double t=1; for(int i=1;i<=m;i++) t*=x/2/i; double s=t; for(int k=1;k<200;k++){ t*=(x/2)*(x/2)/(k*(double)(k+m)); s+=t; if(t<1e-18*s)break;} return s; }
static void mul(double*C,const double*A,const double*B,int s,double w){ cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,s,s,s,w,A,s,B,s,0,C,s); }
static int idx(int a,int b){ return NP==1? a : a*NG+b; }
static void ang(int i,double*p){ if(NP==1){p[0]=2*M_PI*i/NG;p[1]=0;} else {p[0]=2*M_PI*(i/NG)/NG;p[1]=2*M_PI*(i%NG)/NG;} }
static int diffi(int i,int j){ if(NP==1) return ((i-j)%NG+NG)%NG; int a=((i/NG-j/NG)%NG+NG)%NG,b=((i%NG-j%NG)%NG+NG)%NG; return a*NG+b; }
/* character sum with per link coefficients: type 0:1, 1:sin, 2:cos, 3:sin^2 ; real function of delta */
static double coefabs(int type,int m,int*ph){ *ph=0; if(type==0) return bes(m,beta); if(type==1){ *ph=-1; return (m/beta)*bes(m,beta);} /* (m/(i beta)) I_m */
  if(type==2) return 0.5*(bes(m-1,beta)+bes(m+1,beta)); return 0.25*(2*bes(m,beta)-bes(m-2,beta)-bes(m+2,beta)); }
static void csum(double*out,const int*type){ int M=26; if(NP==2) M=16; for(int d=0;d<S;d++) out[d]=0;
  for(int m1=-M;m1<=M;m1++) for(int m2=(NP==2?-M:0);m2<=(NP==2?M:0);m2++){ double a=1; int ph=0,q; for(int l=0;l<NL;l++){ a*=coefabs(type[l],eps[l][0]*m1+eps[l][1]*m2,&q); ph+=q; }
    if(a==0) continue; for(int d=0;d<S;d++){ double p[2]; ang(d,p); double th=m1*p[0]+m2*p[1]+ph*M_PI/2; out[d]+=a*cos(th);} } }
int main(int argc,char**argv){
  if(argc<10){puts("usage: NP NG Nl beta L n tau c eig");return 1;}
  NP=atoi(argv[1]);NG=atoi(argv[2]);NL=atoi(argv[3]);beta=atof(argv[4]);L=atoi(argv[5]);n=atoi(argv[6]);tau=atoi(argv[7]);c=atof(argv[8]); int eig=atoi(argv[9]); int direct=argc>10?atoi(argv[10]):0; bs=argc>11?atof(argv[11]):beta;
  S=NP==1?NG:NG*NG; int nInc;
  if(NP==1){ for(int l=0;l<NL;l++){eps[l][0]=1;eps[l][1]=0;} nInc=3; }
  else { NL=7; for(int l=0;l<3;l++){eps[l][0]=1;eps[l][1]=0;eps[l+3][0]=0;eps[l+3][1]=1;} eps[6][0]=1;eps[6][1]=-1; nInc=4; }
  A0=1+2*beta+(nInc-2)*bs; double w=1.0/S;
  printf("U(1) gauge: plaquettes %d links %d grid %d beta_t %g beta_s %g 2L %d n %d mark row %d c %g allowance %g\n",NP,NL,NG,beta,bs,2*L,n,tau,c,A0);
  int type[64]; memset(type,0,sizeof type); double*k0=mat(S,1); csum(k0,type);
  /* moments of temporal angles given delta */
  double**m1=malloc(NL*sizeof*m1),**mc=malloc(NL*sizeof*mc),**m2=malloc(NL*NL*sizeof*m2);
  for(int l=0;l<NL;l++){ m1[l]=mat(S,1);mc[l]=mat(S,1); memset(type,0,sizeof type); type[l]=1; csum(m1[l],type); type[l]=2; csum(mc[l],type); for(int d=0;d<S;d++){m1[l][d]/=k0[d];mc[l][d]/=k0[d];} }
  for(int l=0;l<NL;l++) for(int q=0;q<NL;q++){ m2[l*NL+q]=mat(S,1); memset(type,0,sizeof type); if(l==q) type[l]=3; else {type[l]=1;type[q]=1;} csum(m2[l*NL+q],type); for(int d=0;d<S;d++) m2[l*NL+q][d]/=k0[d]; }
  /* transfer kernel */
  double*T=mat(S,S); double*U=mat(S,1); for(int i=0;i<S;i++){double p[2];ang(i,p);U[i]=bs*cos(p[0])+(NP==2?bs*cos(p[1]):0);} 
  for(int i=0;i<S;i++)for(int j=0;j<S;j++) T[i*S+j]=exp(0.5*(U[i]+U[j]))*k0[diffi(i,j)];
  { double tr=0,*z=mat(S,1),*z2=mat(S,1); for(int i=0;i<S;i++) z[i]=1; for(int it=0;it<400;it++){ cblas_dgemv(CblasRowMajor,CblasNoTrans,S,S,w,T,S,z,1,0,z2,1); tr=cblas_dnrm2(S,z2,1)/cblas_dnrm2(S,z,1); for(int i=0;i<S;i++) z[i]=z2[i]/tr; } for(int i=0;i<S*S;i++) T[i]/=tr; }
  double**Pw=malloc((2*L+1)*sizeof*Pw); for(int e=1;e<=2*L;e++){Pw[e]=mat(S,S); if(e==1) memcpy(Pw[1],T,sizeof(double)*S*S); else mul(Pw[e],Pw[e-1],T,S,w);} 
  double Z=0; for(int i=0;i<S;i++) Z+=w*Pw[2*L][i*S+i];
  /* derivative matrices */
  double*d1=mat(NG,NG); for(int i=0;i<NG;i++)for(int j=0;j<NG;j++) if(i!=j){ int q=i-j; d1[i*NG+j]=0.5*((q&1)?-1:1)/sin(M_PI*q/NG);} 
  double**Dl=malloc(NL*sizeof*Dl); double**Dp=malloc(2*sizeof*Dp); for(int p=0;p<NP;p++){Dp[p]=mat(S,S); for(int i=0;i<S;i++)for(int j=0;j<S;j++){ if(NP==1) Dp[p][i*S+j]=d1[i*NG+j]; else { int a=i/NG,b=i%NG,a2=j/NG,b2=j%NG; Dp[p][i*S+j]= p==0? (b==b2? d1[a*NG+a2]:0):(a==a2? d1[b*NG+b2]:0);} } }
  for(int l=0;l<NL;l++){ Dl[l]=mat(S,S); for(int p=0;p<NP;p++) cblas_daxpy(S*S,eps[l][p],Dp[p],1,Dl[l],1);} 
  /* two component mark: g1, g2 at row tau, and joint product with a second row for g2 */
  int NC=2; double*g[2]; for(int a=0;a<2;a++) g[a]=mat(S,1); for(int i=0;i<S;i++){double p[2];ang(i,p); g[0][i]=sin(p[0])+0.3*cos(2*p[0])+(NP==2?0.4*sin(p[1]-p[0]):0); g[1][i]=cos(p[0]+0.4)+(NP==2?0.5*cos(2*p[1]):0.2*sin(3*p[0])); }
  double**Q=malloc((n+2)*NC*sizeof*Q); for(int a=0;a<NC;a++){ double*X=mat(S,S),*Y=mat(S,S); for(int i=0;i<S;i++)for(int j=0;j<S;j++) X[i*S+j]=g[a][i]*Pw[L-tau][i*S+j]; if(a==1){ /* second insertion one row later: joint mark */ double*X2=mat(S,S),*X3=mat(S,S); for(int i=0;i<S;i++)for(int j=0;j<S;j++) X2[i*S+j]=(1+0.5*g[0][i])*Pw[L-tau-1][i*S+j]; mul(X3,T,X2,S,w); for(int i=0;i<S;i++)for(int j=0;j<S;j++) X[i*S+j]=g[a][i]*X3[i*S+j]; }
    mul(Y,Pw[tau],X,S,w); /* remove overall mean */ double mean=0; for(int i=0;i<S;i++)for(int j=0;j<S;j++) mean+=w*w*Y[i*S+j]*Pw[L][j*S+i]/Z; for(int i=0;i<S*S;i++) Y[i]-=mean*Pw[L][i]; Q[a]=Y; }
  for(int j=1;j<=n+1;j++) for(int a=0;a<NC;a++){ Q[j*NC+a]=mat(S,S); mul(Q[j*NC+a],T,Q[(j-1)*NC+a],S,w);} 
  double**P=malloc((n+2)*sizeof*P),**f=malloc((n+2)*NC*sizeof*f),*Sj=calloc(n+2,sizeof(double));
  for(int j=0;j<=n;j++){ P[j]=mat(S,S); for(int i=0;i<S*S;i++) P[j][i]=w*w*Pw[L+j][i]*Pw[L-j][i]/Z; for(int a=0;a<NC;a++){ f[j*NC+a]=mat(S,S); for(int i=0;i<S*S;i++){ f[j*NC+a][i]=Q[j*NC+a][i]/Pw[L+j][i]; Sj[j]+=P[j][i]*f[j*NC+a][i]*f[j*NC+a][i]; } } }
  double sumr=0,sumcost=0,sumk=0,sumdiag=0,sumcirc=0,sumG=0,sum1r=0; double e10=0,e10d=0,minD=1e300,min11=1e300,e13a=0,e13b=0,e14=0,e17=0,e9=0,worst17=1e300,worst16=1e300,worst15=1e300; double mx=0;
  double lam[4]={0.05,0.3,1.0,4.0}; double s20[4]={0,0,0,0}; double e19=0, viol20=-1e300;
  double*vv=mat(S*NL*NC,1);
  for(int j=0;j<n;j++){
    double loss=0; for(int a=0;a<NC;a++){ /* direct norm of f_j-f_{j+1} on the joint law of (X_{j+1},X_j,R) */
      for(int r=0;r<S;r++) for(int y=0;y<S;y++){ double fy=f[(j+1)*NC+a][y*S+r], o=(L-j-1>0? Pw[L-j-1][y*S+r]:0); for(int x=0;x<S;x++){ double t=f[j*NC+a][x*S+r]-fy; loss+=w*w*w*o*T[y*S+x]*Pw[L+j][x*S+r]/Z*t*t; } } }
    e9=fmax(e9,fabs(loss-(Sj[j]-Sj[j+1]))/Sj[j]);
    double rj=0,hh=0,vDv=0,kj=0,kdiag=0,circ=0,pair13=0,gG=0; double pair17=0;
    for(int r=0;r<S;r++){
      double pr=0; for(int x=0;x<S;x++) pr+=P[j][x*S+r]; if(pr<=0) continue;
      double*lp=mat(S,1),*dp=mat(S*NP,1),*hp=mat(S*NP*NP,1); for(int x=0;x<S;x++) lp[x]=log(P[j][x*S+r]);
      for(int p=0;p<NP;p++) cblas_dgemv(CblasRowMajor,CblasNoTrans,S,S,1,Dp[p],S,lp,1,0,dp+p*S,1);
      for(int p=0;p<NP;p++)for(int q=0;q<NP;q++) cblas_dgemv(CblasRowMajor,CblasNoTrans,S,S,1,Dp[q],S,dp+p*S,1,0,hp+(p*NP+q)*S,1);
      double*M=mat(S,NL*NL),*Mo=mat(S,NL*NL),*D=mat(S,NL),*bin=NULL,*mout=mat(S,NL),*min1=mat(S,NL);
      bin=mat(S*S,NL); /* b_l(x,y), inner neighbour, j>=1 */
      double*pin=mat(S,S),*pou=mat(S,S);
      for(int x=0;x<S;x++){ double ni=0,no=0; for(int y=0;y<S;y++){ pin[x*S+y]=T[x*S+y]*Pw[L+j-1][y*S+r]; pou[x*S+y]=T[x*S+y]*Pw[L-j-1][y*S+r]; ni+=pin[x*S+y]; no+=pou[x*S+y]; } for(int y=0;y<S;y++){pin[x*S+y]/=ni;pou[x*S+y]/=no;}
        double p2[2]; ang(x,p2);
        for(int l=0;l<NL;l++){ double a=0,b=0; for(int y=0;y<S;y++){int d=diffi(x,y);a+=pin[x*S+y]*m1[l][d];b+=pou[x*S+y]*m1[l][d];} min1[x*NL+l]=a;mout[x*NL+l]=b; }
        for(int l=0;l<NL;l++) for(int q=0;q<NL;q++){ double a=0,b=0,o=0; for(int y=0;y<S;y++){int d=diffi(x,y);a+=pin[x*S+y]*m2[l*NL+q][d];b+=pou[x*S+y]*m2[l*NL+q][d]; o+=pin[x*S+y]*m1[l][d]*m1[q][d];}
           M[x*NL*NL+l*NL+q]=beta*beta*(a-min1[x*NL+l]*min1[x*NL+q]+b-mout[x*NL+l]*mout[x*NL+q]); Mo[x*NL*NL+l*NL+q]=beta*beta*(o-min1[x*NL+l]*min1[x*NL+q]); }
        for(int l=0;l<NL;l++){ for(int y=0;y<S;y++) bin[(x*S+y)*NL+l]=-beta*(m1[l][diffi(x,y)]-min1[x*NL+l]);
          double H=0; for(int p=0;p<NP;p++)for(int q=0;q<NP;q++) H+=eps[l][p]*eps[l][q]*hp[(p*NP+q)*S+x]; D[x*NL+l]=A0+H; 
          double ec=0; for(int y=0;y<S;y++) ec+=(pin[x*S+y]+pou[x*S+y])*mc[l][diffi(x,y)]; double sp=0; for(int p=0;p<NP;p++) sp+=eps[l][p]*eps[l][p]*cos(p2[p]);
          double wt=P[j][x*S+r]/pr; double diff=fabs(H-(-bs*sp-beta*ec+M[x*NL*NL+l*NL+l])); if(direct) D[x*NL+l]=A0-bs*sp-beta*ec+M[x*NL*NL+l*NL+l]; if(wt>1e-9) e10d=fmax(e10d,diff); if(D[x*NL+l]<minD)minD=D[x*NL+l]; min11=fmin(min11,D[x*NL+l]-1-M[x*NL*NL+l*NL+l]);
          for(int q=0;q<NL;q++) if(q!=l){ double H2=0; for(int p=0;p<NP;p++)for(int pp=0;pp<NP;pp++) H2+=eps[l][p]*eps[q][pp]*hp[(p*NP+pp)*S+x]; double Us=0; for(int p=0;p<NP;p++) Us+=-bs*eps[l][p]*eps[q][p]*cos(p2[p]); if(wt>1e-9) e10=fmax(e10,fabs(M[x*NL*NL+l*NL+q]-(H2-Us))); mx=fmax(mx,fabs(M[x*NL*NL+l*NL+q])); } }
      }
      /* elliptic problem */
      double*K=mat(S,S),*tmp=mat(S,S),*Wm=mat(S,S); for(int l=0;l<NL;l++){ for(int x=0;x<S;x++)for(int y=0;y<S;y++) tmp[x*S+y]=Dl[l][x*S+y]*P[j][x*S+r]/D[x*NL+l]; cblas_dgemm(CblasRowMajor,CblasTrans,CblasNoTrans,S,S,S,1,Dl[l],S,tmp,S,1,K,S);} for(int x=0;x<S;x++) K[x*S+x]+=c*P[j][x*S+r];
      double*rhs=mat(S*NC,1); for(int a=0;a<NC;a++)for(int x=0;x<S;x++) rhs[a*S+x]=P[j][x*S+r]*f[j*NC+a][x*S+r];
      /* scale symmetric */ double*sc=mat(S,1); for(int x=0;x<S;x++) sc[x]=1/sqrt(K[x*S+x]); for(int x=0;x<S;x++)for(int y=0;y<S;y++) Wm[x*S+y]=K[x*S+y]*sc[x]*sc[y]; for(int a=0;a<NC;a++)for(int x=0;x<S;x++) rhs[a*S+x]*=sc[x];
      __CLPK_integer nn=S,nr=NC,info; char up='U'; dposv_(&up,&nn,&nr,Wm,&nn,rhs,&nn,&info); if(info){printf("chol %d\n",(int)info);return 1;} for(int a=0;a<NC;a++)for(int x=0;x<S;x++) rhs[a*S+x]*=sc[x];
      double rR=0, lossin=0, vMov=0, loc17=0, mg17=0;
      for(int a=0;a<NC;a++){ double*u=rhs+a*S; double*gr=mat(S,NL); for(int l=0;l<NL;l++) cblas_dgemv(CblasRowMajor,CblasNoTrans,S,S,1,Dl[l],S,u,1,0,gr+l,NL);
        double*gf=mat(S,NL),*ff=mat(S,1); for(int x=0;x<S;x++) ff[x]=f[j*NC+a][x*S+r]; for(int l=0;l<NL;l++) cblas_dgemv(CblasRowMajor,CblasNoTrans,S,S,1,Dl[l],S,ff,1,0,gf+l,NL);
        for(int x=0;x<S;x++){ double pw=P[j][x*S+r],h=ff[x]-c*u[x]; rj+=pw*ff[x]*h; rR+=pw*ff[x]*h; hh+=pw*h*h; double v[64]; for(int l=0;l<NL;l++){v[l]=gr[x*NL+l]/D[x*NL+l]; vDv+=pw*v[l]*v[l]*D[x*NL+l]; vv[(a*S+x)*NL+l]=v[l];}
          for(int l=0;l<NL;l++)for(int q=0;q<NL;q++){ double t=pw*v[l]*v[q]*M[x*NL*NL+l*NL+q]; if(l==q) kdiag+=t; else kj+=t; double t2=pw*v[l]*v[q]*Mo[x*NL*NL+l*NL+q]; circ+=t2; vMov+=t2; }
          for(int y=0;y<S;y++){ double bo=0; for(int l=0;l<NL;l++) bo+=-beta*(m1[l][diffi(x,y)]-mout[x*NL+l])*v[l]; pair13+=pw*pou[x*S+y]*(ff[x]-f[(j+1)*NC+a][y*S+r])*(h-bo); }
          if(j>=1){ for(int l=0;l<NL;l++){ double e=0; for(int y=0;y<S;y++) e+=pin[x*S+y]*(f[(j-1)*NC+a][y*S+r]-ff[x])*bin[(x*S+y)*NL+l]; if(pw/pr>1e-9){ loc17=fmax(loc17,fabs(e-gf[x*NL+l])); mg17=fmax(mg17,fabs(gf[x*NL+l])); } pair17+=pw*e*v[l]; } for(int y=0;y<S;y++){double t=f[(j-1)*NC+a][y*S+r]-ff[x]; lossin+=pw*pin[x*S+y]*t*t;} }
        }
        free(gr);free(gf);free(ff); }
      if(j>=1 && pr>1e-10){ worst17=fmin(worst17,(lossin*vMov-rR*rR)/(rR*rR)); if(mg17>0) e17=fmax(e17,loc17/mg17); }
      if(j>=1 && eig && (r%eig==0) && pr>1e-10){ /* spectral form (18)-(21) for this R, all links, all points */
        int V=S*NL; double*J=mat(V,S),*HH=mat(V,V); /* orthonormal coordinates: field*sqrt(P/pr) */
        for(int l=0;l<NL;l++)for(int x=0;x<S;x++)for(int y=0;y<S;y++) J[(x*NL+l)*S+y]=sqrt(P[j][x*S+r]/pr)/sqrt(D[x*NL+l])*Dl[l][x*S+y]/sqrt(P[j][y*S+r]/pr);
        cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasTrans,V,V,S,1,J,S,J,S,0,HH,V); for(int q=0;q<V;q++) HH[q*V+q]+=c;
        double*ev=mat(V,1); __CLPK_integer N=V,lw=-1,liw=-1,inf; double wq; __CLPK_integer iwq; char jz='V',ul='U'; dsyevd_(&jz,&ul,&N,HH,&N,ev,&wq,&lw,&iwq,&liw,&inf); lw=(int)wq;liw=iwq; double*wk=mat(lw,1); __CLPK_integer*iw=malloc(liw*sizeof*iw); dsyevd_(&jz,&ul,&N,HH,&N,ev,wk,&lw,iw,&liw,&inf); if(inf){puts("eig");return 1;}
        double*R1=mat(V,V),*Rm=mat(V,V); for(int e=0;e<V;e++)for(int q=0;q<V;q++) R1[e*V+q]=HH[e*V+q]/sqrt(fmax(ev[e],c)); cblas_dgemm(CblasRowMajor,CblasTrans,CblasNoTrans,V,V,V,1,HH,V,R1,V,0,Rm,V); /* H^{-1/2} */
        double*BM=mat(V,V); for(int x=0;x<S;x++)for(int l=0;l<NL;l++)for(int q=0;q<NL;q++) BM[(x*NL+l)*V+x*NL+q]=c*Mo[x*NL*NL+l*NL+q]/sqrt(D[x*NL+l]*D[x*NL+q]);
        double*G=mat(V,V),*t1=mat(V,V); cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,V,V,V,1,Rm,V,BM,V,0,t1,V); cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,V,V,V,1,t1,V,Rm,V,0,G,V); for(int q=0;q<V;q++)for(int s=0;s<q;s++){double z=0.5*(G[q*V+s]+G[s*V+q]);G[q*V+s]=G[s*V+q]=z;}
        double*ge=mat(V,1); double*Gsave=mat(V,V); memcpy(Gsave,G,sizeof(double)*V*V); dsyevd_(&jz,&ul,&N,G,&N,ge,wk,&lw,iw,&liw,&inf);
        double lossR=0,ny=0,yGy=0,vmax=0; double low[4]={0,0,0,0}; double nr2=0;
        for(int a=0;a<NC;a++){ double*jf=mat(V,1),*y=mat(V,1),*fs=mat(S,1); for(int x=0;x<S;x++) fs[x]=f[j*NC+a][x*S+r]*sqrt(P[j][x*S+r]/pr); cblas_dgemv(CblasRowMajor,CblasNoTrans,V,S,1,J,S,fs,1,0,jf,1); cblas_dgemv(CblasRowMajor,CblasNoTrans,V,V,1,Rm,V,jf,1,0,y,1);
          for(int q=0;q<V;q++) ny+=y[q]*y[q]; for(int e=0;e<V;e++){ double cf=cblas_ddot(V,G+(size_t)e*V,1,y,1); yGy+=ge[e]*cf*cf; for(int z=0;z<4;z++) if(ge[e]<=lam[z]) low[z]+=cf*cf; }
          double*vy=mat(V,1); cblas_dgemv(CblasRowMajor,CblasNoTrans,V,V,1,Rm,V,y,1,0,vy,1); for(int x=0;x<S;x++)for(int l=0;l<NL;l++){ double vq=vy[x*NL+l]/sqrt(D[x*NL+l]); double tr=vv[(a*S+x)*NL+l]*sqrt(P[j][x*S+r]/pr); nr2=fmax(nr2,fabs(vq-tr)); vmax=fmax(vmax,fabs(tr)); }
          free(jf);free(y);free(fs);free(vy); }
        lossR=lossin/pr; e19=fmax(e19,fmax(fabs(ny-rR/pr)/(rR/pr),nr2/vmax)); for(int z=0;z<4;z++) viol20=fmax(viol20,low[z]/(lossR*lam[z]/c)); double chk=fabs(yGy-c*vMov/pr)/(c*vMov/pr); e19=fmax(e19,chk);
        free(J);free(HH);free(ev);free(wk);free(iw);free(R1);free(Rm);free(BM);free(G);free(t1);free(ge);free(Gsave); }
      free(lp);free(dp);free(hp);free(M);free(Mo);free(D);free(bin);free(mout);free(min1);free(pin);free(pou);free(K);free(tmp);free(Wm);free(rhs);free(sc);
    }
    double WW=hh+kdiag+kj; e13a=fmax(e13a,fabs(pair13-rj)/rj); e14=fmax(e14,fabs(rj-hh-c*vDv)/rj); worst15=fmin(worst15,((1+1/c)*rj+kj-WW)/WW); worst16=fmin(worst16,(loss*WW-rj*rj)/(rj*rj));
    printf(" j=%d S=%.10f loss=%.3e r=%.6f r/S=%.4f |W|^2=%.5f diag M=%.5f k=%.5f k_rel=%.3e vDv=%.5f circ=%.5f  one-row slack loss*|W|^2/r^2=%.4f  without k: loss*(h^2+vDv)/r^2=%.4f\n",j,Sj[j],loss,rj,rj/Sj[j],WW,kdiag,kj,kj/WW,vDv,circ,loss*WW/(rj*rj),loss*(hh+vDv)/(rj*rj));
    sumr+=rj;sumcost+=WW;sumk+=kj;sumdiag+=vDv; if(j>=1){sumcirc+=circ;sum1r+=rj;}
  }
  double S0=Sj[0],Sn=Sj[n],B=sumr/(n*S0),Kr=fmax(sumk,0)/(n*S0); /* K*rho/(rho a) with a=c, rho=1 */
  double lhs=n*c*B*B, rhs5=(1-Sn/S0)*((c+1)*B+c*Kr); double lhs16=sumr*sumr, r16=(S0-Sn)*((1+1/c)*sumr+sumk);
  printf(" RELATIVE residuals, each to its own row and far value\n (9) residual %.2e | (10) diag %.2e offdiag (12) %.2e (max |M_offdiag| %.3f) | min D %.4f min(D-1-M_ii) %.3e\n",e9,e10d,e10,mx,minD,min11);
  printf(" (13) pairing residual %.2e | (14) %.2e | (15) worst slack %.3e | one-row worst slack %.3e | (17) identity %.2e, worst slack %.3e\n",e13a,e14,worst15,worst16,e17,worst17);
  printf(" (16) lhs %.6e rhs %.6e | (5) lhs %.6e rhs %.6e ratio %.4f | (17 summed) %.6e <= %.6e | (21) %.5f <= %.5f\n",lhs16,r16,lhs,rhs5,lhs/rhs5,sum1r*sum1r,(S0-Sj[n-1])*sumcirc,c*sumcirc/(n*S0),B+c*(sumk>0?sumk:0)/(n*S0));
  if(eig) printf(" (19) identities %.2e | (20) largest ratio lhs/rhs over tested R and Lambda %.4f (must be at most 1)\n",e19,viol20);
  return 0; }
