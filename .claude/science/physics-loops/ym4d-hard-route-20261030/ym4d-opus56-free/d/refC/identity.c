/* Exact test of Lemma A.1, identity (A.2) and inequality (A.1) of Appendix A.
   Graph: a star.  One integrated centre y, L integrated leaves x_1..x_L, every integrated site also joined to several pinned sites.
   Case E1: spins in S^2, su(2) acts by cross products (dimension 3).
   Case E2: spins in S^3, su(2) acts by left multiplication with i/2, j/2, k/2 (dimension 4).
   The leaves are integrated in closed form, the centre by product quadrature. Derivatives are exact: numbers are
   polynomials in nilpotent t1..t4 (t_i^2=0) with complex coefficients.
   Nothing here is taken from the authors' scripts. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
typedef struct { cd c[16]; } P;            /* subset-indexed coefficients */
static int DIM;                             /* 3 or 4 */
static P pz(void){P r; memset(&r,0,sizeof r); return r;}
static P pc(cd a){P r=pz(); r.c[0]=a; return r;}
static P padd(P a,P b){for(int i=0;i<16;i++)a.c[i]+=b.c[i];return a;}
static P pscale(P a,cd s){for(int i=0;i<16;i++)a.c[i]*=s;return a;}
static P pmul(const P*a,const P*b){P r=pz();for(int s=0;s<16;s++){cd v=0;for(int q=s;;q=(q-1)&s){v+=a->c[q]*b->c[s^q];if(!q)break;}r.c[s]=v;}return r;}
typedef struct { P m[4][4]; } M;
static double G[3][4][4];                   /* generators a,b,c in the representation */
static void setgen(int dim){
  DIM=dim; memset(G,0,sizeof G);
  if(dim==3){ /* cross products e_i x */
    for(int g=0;g<3;g++){int j=(g+1)%3,k=(g+2)%3; G[g][k][j]=1; G[g][j][k]=-1;} /* e_g x e_j = e_k */
  } else { /* left multiplication by i/2,j/2,k/2 on quaternions (1,i,j,k) */
    int mul[4][4][2]={{{0,1},{1,1},{2,1},{3,1}},{{1,1},{0,-1},{3,1},{2,-1}},{{2,1},{3,-1},{0,-1},{1,1}},{{3,1},{2,1},{1,-1},{0,-1}}};
    for(int g=0;g<3;g++)for(int col=0;col<4;col++){int r=mul[g+1][col][0]; G[g][r][col]=0.5*mul[g+1][col][1];}
  }
}
/* exp(sum_i t_i coef[i] G[gen[i]]) with nilpotent t: terms up to order 4 */
static M mexp(const cd coef[4], const int gen[4]){
  M A; for(int r=0;r<DIM;r++)for(int c=0;c<DIM;c++){A.m[r][c]=pz();for(int i=0;i<4;i++)A.m[r][c].c[1<<i]+=coef[i]*G[gen[i]][r][c];}
  M R; for(int r=0;r<DIM;r++)for(int c=0;c<DIM;c++)R.m[r][c]=pc(r==c);
  M T=R; double f=1;
  for(int k=1;k<=4;k++){ M U; for(int r=0;r<DIM;r++)for(int c=0;c<DIM;c++){U.m[r][c]=pz();for(int l=0;l<DIM;l++){P q=pmul(&T.m[r][l],&A.m[l][c]);U.m[r][c]=padd(U.m[r][c],q);}} T=U; f/=k;
    for(int r=0;r<DIM;r++)for(int c=0;c<DIM;c++)R.m[r][c]=padd(R.m[r][c],pscale(T.m[r][c],f)); }
  return R;
}
/* single-site integral I(z)=int exp(w.s) ds, z=w.w ; derivatives d^k/dz^k.
   S^{n-1}: I(z)=sum_m (z/4)^m Gamma(n/2)/(m! Gamma(m+n/2)) */
static void sitefun(cd z,cd out[5]){
  double n2=DIM/2.0; for(int k=0;k<5;k++)out[k]=0;
  double coef=1; cd zp[80]; zp[0]=1; for(int m=1;m<80;m++)zp[m]=zp[m-1]*z;
  for(int m=0;m<80;m++){ if(m>0)coef/= (4.0*m*(m-1+n2)); double ff=1; for(int k=0;k<5&&k<=m;k++){ out[k]+=coef*ff*zp[m-k]; ff*=(m-k);} }
}
static P compose(P z){ cd d[5]; sitefun(z.c[0],d); P e=z; e.c[0]=0; P r=pc(d[0]); P pw=pc(1); double f=1; for(int k=1;k<=4;k++){pw=pmul(&pw,&e); f/=k; r=padd(r,pscale(pw,d[k]*f));} return r; }
static P pexp(P z){ cd e0=cexp(z.c[0]); P e=z; e.c[0]=0; P r=pc(1); P pw=pc(1); double f=1; for(int k=1;k<=4;k++){pw=pmul(&pw,&e); f/=k; r=padd(r,pscale(pw,f));} return pscale(r,e0); }
static double rnd(void){return rand()/(RAND_MAX+1.0);}
static double gauss(void){return sqrt(-2*log(rnd()+1e-300))*cos(2*M_PI*rnd());}
/* graph data */
#define ML 3
#define MP 3
static int L=3,NP=3;                         /* leaves, pinned neighbours per integrated site */
static double b0[ML]; static int or0[ML];    /* centre-leaf bonds, orientation 1: (y,x_l), 0: (x_l,y) */
static double bp[ML+1][MP]; static int orp[ML+1][MP]; static double pin[ML+1][MP][4];
static int NE; /* edge numbering: 0..L-1 centre-leaf; then (site,k) */
static int eidx(int site,int k){return L+site*NP+k;}
/* site index: 0..L-1 leaves, L centre */
static double (*QN)[4]; static double*QW; static int NQ;
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5));for(int it=0;it<100;it++){double p0=1,p1=0;for(int j=0;j<n;j++){double p2=p1;p1=p0;p0=((2*j+1)*z*p1-j*p2)/(j+1);}double dp=n*(z*p0-p1)/(z*z-1);double dz=p0/dp;z-=dz;if(fabs(dz)<1e-15){break;}}double p0=1,p1=0;for(int j=0;j<n;j++){double p2=p1;p1=p0;p0=((2*j+1)*z*p1-j*p2)/(j+1);}double dp=n*(z*p0-p1)/(z*z-1);x[i]=z;w[i]=2/((1-z*z)*dp*dp);}}
static void quad(void){
  if(DIM==3){int n=22,m=44;double x[64],w[64];gl(n,x,w);NQ=n*m;QN=malloc(sizeof(double)*4*NQ);QW=malloc(sizeof(double)*NQ);int q=0;for(int i=0;i<n;i++)for(int j=0;j<m;j++){double ph=2*M_PI*j/m,s=sqrt(1-x[i]*x[i]);QN[q][0]=s*cos(ph);QN[q][1]=s*sin(ph);QN[q][2]=x[i];QN[q][3]=0;QW[q]=w[i]/2/m;q++;}}
  else {int n=12,m=22;double x[64],w[64];gl(n,x,w);NQ=n*m*m;QN=malloc(sizeof(double)*4*NQ);QW=malloc(sizeof(double)*NQ);int q=0;
    /* q=(cos al e^{i th}, sin al e^{i ph}); measure d(sin^2 al) dth dph */
    for(int i=0;i<n;i++)for(int j=0;j<m;j++)for(int k=0;k<m;k++){double u=(x[i]+1)/2,ca=sqrt(1-u),sa=sqrt(u);double th=2*M_PI*j/m,ph=2*M_PI*k/m;QN[q][0]=ca*cos(th);QN[q][1]=ca*sin(th);QN[q][2]=sa*cos(ph);QN[q][3]=sa*sin(ph);QW[q]=w[i]/2/m/m;q++;}}
}
/* partition function with edge field: coef[i][e], generator gen[i], i=0..3 */
static P Zpart(cd (*coef)[64], const int gen[4]){
  static M E[64]; for(int e=0;e<NE;e++){cd c4[4]={coef[0][e],coef[1][e],coef[2][e],coef[3][e]};E[e]=mexp(c4,gen);}
  /* fields from pinned sites */
  static P V[ML+1][4];
  for(int s=0;s<=L;s++)for(int r=0;r<DIM;r++){V[s][r]=pz();for(int k=0;k<NP;k++){int e=eidx(s,k);for(int c=0;c<DIM;c++){ /* orientation 1: (site,pin): s.(E pin); 0: (pin,site): pin.(E s) = s.(E^T pin) */
        P*en= orp[s][k]? &E[e].m[r][c] : &E[e].m[c][r]; V[s][r]=padd(V[s][r],pscale(*en,bp[s][k]*pin[s][k][c]));}}}
  P tot=pz();
  for(int q=0;q<NQ;q++){
    P ex=pz(); for(int r=0;r<DIM;r++)ex=padd(ex,pscale(V[L][r],QN[q][r]));
    P val=pexp(ex);
    for(int l=0;l<L;l++){ P z=pz(); for(int r=0;r<DIM;r++){P w=V[l][r];for(int c=0;c<DIM;c++){P*en= or0[l]? &E[l].m[c][r] : &E[l].m[r][c]; /* or0=1: y.(E x) = x.(E^T y) */ w=padd(w,pscale(*en,b0[l]*QN[q][c]));} P w2=pmul(&w,&w); z=padd(z,w2);} P s=compose(z); val=pmul(&val,&s);}
    tot=padd(tot,pscale(val,QW[q]));
  }
  return tot;
}
static cd Z0; static const cd zero64[64];
static cd Rform(const cd*h,const cd*h2){ cd co[4][64]; memset(co,0,sizeof co); memcpy(co[0],h,sizeof(cd)*NE); memcpy(co[1],h2,sizeof(cd)*NE); int g[4]={2,2,2,2}; P z=Zpart(co,g); return -z.c[3]/Z0; }
static cd D4(const cd*u1,const cd*u2,const cd*u3,const cd*u4){ cd co[4][64]; memcpy(co[0],u1,sizeof(cd)*64);memcpy(co[1],u2,sizeof(cd)*64);memcpy(co[2],u3,sizeof(cd)*64);memcpy(co[3],u4,sizeof(cd)*64);int g[4]={0,1,0,1}; P z=Zpart(co,g); return z.c[15]/Z0; }
/* second moment <X_g(u) X_g(v)> + <H2> = D2W(u g, v g) */
static cd D2(const cd*u,const cd*v,int gg){ cd co[4][64]; memset(co,0,sizeof co); memcpy(co[0],u,sizeof(cd)*64);memcpy(co[1],v,sizeof(cd)*64);int g[4]={gg,gg,gg,gg}; P z=Zpart(co,g); return z.c[3]/Z0; }
static void edgeends(int e,int*x,int*y){ /* site index or -1 for pinned */
  if(e<L){ if(or0[e]){*x=L;*y=e;} else {*x=e;*y=L;} } else { int s=(e-L)/NP,k=(e-L)%NP; if(orp[s][k]){*x=s;*y=-1;} else {*x=-1;*y=s;} } }
static cd val(const cd*f,int s){return s<0?0:f[s];}
static void dform(const cd*f,cd*u){memset(u,0,sizeof(cd)*64);for(int e=0;e<NE;e++){int x,y;edgeends(e,&x,&y);u[e]=val(f,y)-val(f,x);}}
static void Sform(const cd*f,const cd*g,cd*u){memset(u,0,sizeof(cd)*64);for(int e=0;e<NE;e++){int x,y;edgeends(e,&x,&y);u[e]=0.5*(val(f,x)*val(g,y)-val(g,x)*val(f,y));}}
int main(int argc,char**argv){
  int seed=argc>1?atoi(argv[1]):1; int trials=argc>2?atoi(argv[2]):6; int NF=argc>3?atoi(argv[3]):3; double bmax=argc>4?atof(argv[4]):2.0;
  srand(seed);
  for(int dim=3;dim<=4;dim++){ setgen(dim); quad();
    /* structure constants: [a,b]=c etc. */
    double err=0; for(int g=0;g<3;g++){int h=(g+1)%3,k=(g+2)%3;for(int r=0;r<dim;r++)for(int c=0;c<dim;c++){double s=0;for(int l=0;l<dim;l++)s+=G[g][r][l]*G[h][l][c]-G[h][r][l]*G[g][l][c];err=fmax(err,fabs(s-G[k][r][c]));}}
    printf("dimension %d: [a,b]=c check %.1e\n",dim,err);
    double worst_id=0,worst_lem=0,minratio=1e9,maxratio=-1e9;
    for(int tr=0;tr<trials;tr++){
      NE=L+(L+1)*NP; double bm=bmax*(0.3+0.7*rnd());
      for(int l=0;l<L;l++){b0[l]=bm*rnd();or0[l]=rand()&1;}
      for(int s=0;s<=L;s++)for(int k=0;k<NP;k++){bp[s][k]=bm*rnd()*(rnd()<0.8);orp[s][k]=rand()&1;double n=0;for(int r=0;r<4;r++){pin[s][k][r]=r<dim?gauss():0;n+=pin[s][k][r]*pin[s][k][r];}for(int r=0;r<4;r++)pin[s][k][r]/=sqrt(n);}
      double bh=0; for(int l=0;l<L;l++)bh=fmax(bh,b0[l]); for(int s=0;s<=L;s++)for(int k=0;k<NP;k++)bh=fmax(bh,bp[s][k]);
      double bhat= dim==3? bh : bh/2;       /* E1: |J|<=b ; one S^3 sheet: |J| <= b/2 for k>=1 */
      { cd co[4][64]; memset(co,0,sizeof co); int g[4]={0,0,0,0}; P z=Zpart(co,g); Z0=z.c[0]; }
      cd f[8][8]; static cd u[8][64],uc[8][64];
      for(int i=0;i<NF;i++){cd fc[8];for(int s=0;s<=L;s++){f[i][s]=gauss()+I*gauss();fc[s]=conj(f[i][s]);}dform(f[i],u[i]);dform(fc,uc[i]);}
      /* Lemma A.1 (i): <H2(u,u*)>+<|X|^2>=0 for u=df, and (iii) R(h+df,h')=R(h,h') */
      cd hh1[64],hh2[64],hh3[64]; memset(hh1,0,sizeof hh1);memset(hh2,0,sizeof hh2);memset(hh3,0,sizeof hh3); for(int e=0;e<NE;e++){hh1[e]=gauss()+I*gauss();hh2[e]=gauss()+I*gauss();hh3[e]=hh1[e]+u[0][e];}
      for(int g=0;g<3;g++)worst_lem=fmax(worst_lem,cabs(D2(u[0],uc[0],g)));
      worst_lem=fmax(worst_lem,cabs(Rform(hh3,hh2)-Rform(hh1,hh2)));
      /* identity (A.2) */
      cd Q[64],Qc[64];memset(Q,0,sizeof Q);memset(Qc,0,sizeof Qc);
      cd sumR=0,sumD=0;
      for(int i=0;i<NF;i++){cd fc[8],s1[64];for(int s=0;s<=L;s++)fc[s]=conj(f[i][s]);Sform(f[i],fc,s1);for(int e=0;e<NE;e++)Q[e]+=s1[e];}
      for(int e=0;e<NE;e++)Qc[e]=conj(Q[e]);
      double mins=0; for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){cd s1[64],s1c[64];Sform(f[i],f[j],s1);memset(s1c,0,sizeof s1c);for(int e=0;e<NE;e++)s1c[e]=conj(s1[e]);sumR+=Rform(s1,s1c);sumD+=D4(u[i],uc[i],uc[j],u[j]);
        double fi=0,fj=0,ui=0,uj=0;for(int s=0;s<=L;s++){fi=fmax(fi,cabs(f[i][s]));fj=fmax(fj,cabs(f[j][s]));}for(int e=0;e<NE;e++){ui+=pow(cabs(u[i][e]),2);uj+=pow(cabs(u[j][e]),2);}mins+=fmin(fi*fi*uj,fj*fj*ui);}
      cd lhs=Rform(Q,Qc);
      worst_id=fmax(worst_id,cabs(lhs-(sumR-sumD))/(1+cabs(lhs)));
      double T2=0;for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){cd t=0;for(int i=0;i<NF;i++)t+=u[i][e]*uc[i][l];T2+=pow(cabs(t),2);}
      double rhs=(6*bhat*bhat+4*pow(bhat,1.5)+bhat)*T2+bhat*mins;
      double lowD=-(6*bhat*bhat+4*pow(bhat,1.5)+bhat)*T2;
      if(creal(lhs)>rhs||creal(sumD)<lowD)printf("   VIOLATION lhs %g rhs %g sumD %g low %g\n",creal(lhs),rhs,creal(sumD),lowD);
      minratio=fmin(minratio,creal(lhs)/rhs);maxratio=fmax(maxratio,creal(lhs)/rhs);
      if(tr<3)printf("   trial %d: R(Q,Q*)=%.8f  sumR-sumD4=%.8f (imag %.1e)  bound (A.1)=%.3f  sumD4=%.4f >= %.3f\n",tr,creal(lhs),creal(sumR-sumD),cimag(sumR-sumD),rhs,creal(sumD),lowD);
    }
    printf("   worst relative error of (A.2): %.2e ; worst error of Lemma A.1 (i),(iii): %.2e ; R(Q,Q*)/bound in [%.4f, %.4f]\n",worst_id,worst_lem,minratio,maxratio);
  }
  return 0;
}
