/* SU(2), only the couplings beta_{0,nu} (nu=1..d-1) non-zero: V=0 on the slices orthogonal to 0, T_0 = P K is
   diagonal in the spin-network basis:  Z(n)/a_0^(..) = sum over spins on the links of the slice
        prod_links r_{j}^{n0} * prod_sites dim Inv(spins at the site),
   and the twist in the plane (0,1) is the factor prod_y (-1)^{2 j_1(x_1*,y)}.
   This is an interacting (d-1)-dimensional vertex model, solved by a transfer matrix t in the last direction.
   Spins 2j <= J (the truncated weight is checked to be positive, so it is a legitimate weight for all proofs).   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXM 700
typedef struct { int dim, Mmax; double lam0; double *ev; double *lnZ, *o; } Ring;
static int J=2;
static double besselratio(int a,double b){ /* I_{a+1}(b)/I_1(b) */
  double s[2]; int nu[2]={a+1,1};
  for(int q=0;q<2;q++){ double t=1; for(int i=1;i<=nu[q];i++) t*=b/2/i; double S=0; for(int k=1;k<80;k++){S+=t; t*=b*b/4/(k*(double)(k+nu[q]));} s[q]=S; }
  return s[0]/s[1]; }
static double wmin(double b){ /* minimum of the truncated weight */
  double m=1e9; for(int i=0;i<=400;i++){ double th=M_PI*i/400, f=0; for(int a=0;a<=J;a++){ double chi; if(i==0) chi=a+1; else if(i==400) chi=(a%2?-1:1)*(a+1.0); else chi=sin((a+1)*th)/sin(th); f+=(a+1)*(b>0||a==0?besselratio(a,b>0?b:1e-30):0)*chi; } if(f<m)m=f; } return m; }
/* number of invariants in a product of spins (2j's) */
static int inv(int n,const int*a){ int m[64]={0}; m[0]=1; int top=0;
  for(int q=0;q<n;q++){ int r[64]={0}; for(int s=0;s<=top;s++) if(m[s]) for(int x=abs(s-a[q]);x<=s+a[q];x+=2) r[x]+=m[s]; top+=a[q]; memcpy(m,r,sizeof m);} return m[0]; }
static void jacobi(double*A,int n,double*ev){
  for(int sw=0;sw<40;sw++){ double off=0,dg=0; for(int i=0;i<n;i++){dg+=A[i*n+i]*A[i*n+i]; for(int j=0;j<i;j++) off+=A[i*n+j]*A[i*n+j];}
    if(off<1e-34*dg) break;
    for(int p=0;p<n;p++) for(int q=p+1;q<n;q++){ double apq=A[p*n+q]; if(fabs(apq)<1e-300) continue;
      double th=(A[q*n+q]-A[p*n+p])/(2*apq), t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)), c=1/sqrt(t*t+1), s=t*c;
      for(int i=0;i<n;i++){ double x=A[i*n+p],y=A[i*n+q]; A[i*n+p]=c*x-s*y; A[i*n+q]=s*x+c*y; }
      for(int i=0;i<n;i++){ double x=A[p*n+i],y=A[q*n+i]; A[p*n+i]=c*x-s*y; A[q*n+i]=s*x+c*y; } } }
  for(int i=0;i<n;i++) ev[i]=A[i*n+i]; }
static void mm(int n,const double*A,const double*B,double*C){ /* C += A B */
  for(int i=0;i<n;i++) for(int k=0;k<n;k++){ double a=A[i*n+k]; if(a==0) continue; const double*b=B+k*n; double*c=C+i*n; for(int j=0;j<n;j++) c[j]+=a*b[j]; } }
/* ring of L composite sites; site tensors W[par][a][b][c][c'], H horizontal, V vertical states; signs on all sites or on site 0 only */
static Ring solve(int L,int H,int V,const double*W,int allsites,int Mmax){
  int dim=1; for(int i=0;i<L;i++) dim*=V; double*T[2]; for(int p=0;p<2;p++) T[p]=calloc((size_t)dim*dim,8);
  int HH=H*H; double*X=malloc(8*4*HH);
#define w(p,a,b,c,d) W[(((((p)*H+(a))*H+(b))*V+(c))*V+(d))]
  for(int C=0;C<dim;C++) for(int D=0;D<dim;D++){ double*A=X,*B=X+HH,*A2=X+2*HH,*B2=X+3*HH; memset(X,0,8*2*HH); for(int i=0;i<H;i++) A[i*H+i]=1;
      int cc=C,dd=D; for(int x=0;x<L;x++){ int c=cc%V,d=dd%V; cc/=V; dd/=V; memset(A2,0,8*HH); memset(B2,0,8*HH);
        for(int i=0;i<H;i++) for(int k=0;k<H;k++){ double u=A[i*H+k],v=B[i*H+k]; if(u==0&&v==0) continue; for(int j=0;j<H;j++){ double wp=w(0,k,j,c,d),wm=w(1,k,j,c,d); if(!allsites&&x>0){wp+=wm;wm=0;} A2[i*H+j]+=u*wp+v*wm; B2[i*H+j]+=u*wm+v*wp; } }
        double*t=A;A=A2;A2=t;t=B;B=B2;B2=t; }
      for(int i=0;i<H;i++){ T[0][C*dim+D]+=A[i*H+i]; T[1][C*dim+D]+=B[i*H+i]; } }
  free(X);
  Ring R; R.dim=dim; R.Mmax=Mmax; R.ev=malloc(8*dim); R.lnZ=calloc(Mmax+1,8); R.o=calloc(Mmax+1,8);
  double*S=malloc(8*(size_t)dim*dim); for(int i=0;i<dim*dim;i++) S[i]=T[0][i]+T[1][i];
  double asym=0; for(int i=0;i<dim;i++) for(int j=0;j<dim;j++) asym=fmax(asym,fabs(S[i*dim+j]-S[j*dim+i])); if(asym>1e-12) printf("ASYMMETRIC %g\n",asym);
  jacobi(S,dim,R.ev); R.lam0=0; double mn=0; for(int i=0;i<dim;i++){ if(R.ev[i]>R.lam0) R.lam0=R.ev[i]; if(R.ev[i]<mn) mn=R.ev[i]; } if(mn<-1e-13*R.lam0) printf("NEGATIVE EIGENVALUE %g\n",mn);
  double*A=malloc(8*(size_t)dim*dim),*B=malloc(8*(size_t)dim*dim),*A2=malloc(8*(size_t)dim*dim),*B2=malloc(8*(size_t)dim*dim); memcpy(A,T[0],8*(size_t)dim*dim); memcpy(B,T[1],8*(size_t)dim*dim);
  for(int M=1;M<=Mmax;M++){ double a=0,b=0; for(int i=0;i<dim;i++){a+=A[i*dim+i];b+=B[i*dim+i];} R.lnZ[M]=log(a+b); R.o[M]=b/(a+b);
    if(M==Mmax) break; memset(A2,0,8*(size_t)dim*dim); memset(B2,0,8*(size_t)dim*dim); mm(dim,A,T[0],A2); mm(dim,B,T[1],A2); mm(dim,A,T[1],B2); mm(dim,B,T[0],B2); double*t=A;A=A2;A2=t;t=B;B=B2;B2=t; }
  free(A);free(B);free(A2);free(B2);free(S);free(T[0]);free(T[1]); return R; }
static void fr(Ring R){ free(R.ev);free(R.lnZ);free(R.o);}
static double Sof(const Ring*R,int M){ double s=0; int top=-1; for(int i=0;i<R->dim;i++) if(R->ev[i]==R->lam0&&top<0) top=i; for(int i=0;i<R->dim;i++) if(i!=top&&R->ev[i]>0) s+=pow(R->ev[i]/R->lam0,M); return s; }
static double dof(const Ring*R,int M){ return 2*log1p(Sof(R,M))-log1p(Sof(R,2*M)); }
static double gof(const Ring*R,int M){ return -log1p(-2*R->o[M]); }
/* d=3: box (N0,N1,*), ring in direction 1, transfer in direction 2 */
static Ring ring3(double b1,double b2,int N0,int N1,int Mmax){ int N=J+1; double*W=calloc(2*N*N*N*N,8); double u1[8],u2[8]; for(int a=0;a<N;a++){u1[a]=pow(besselratio(a,b1),N0);u2[a]=pow(besselratio(a,b2),N0);}
  for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int c=0;c<N;c++)for(int d=0;d<N;d++){ int s[4]={a,b,c,d}; W[((((b&1)*N+a)*N+b)*N+c)*N+d]=inv(4,s)*u1[b]*sqrt(u2[c]*u2[d]); }
  Ring R=solve(N1,N,N,W,0,Mmax); free(W); return R; }
/* d=4: box (N0,N1,N2,*), N1=1 or 2, ring in direction 2, transfer in direction 3; signs of the j_1 link at x_1* for every y */
static Ring ring4(double b1,double b2,double b3,int N0,int N1,int N2,int Mmax){ int N=J+1; int H=N1==1?N:N*N; double u1[8],u2[8],u3[8]; for(int a=0;a<N;a++){u1[a]=pow(besselratio(a,b1),N0);u2[a]=pow(besselratio(a,b2),N0);u3[a]=pow(besselratio(a,b3),N0);}
  double*W=calloc(2*(size_t)H*H*H*H,8);
  for(int a=0;a<H;a++)for(int b=0;b<H;b++)for(int c=0;c<H;c++)for(int d=0;d<H;d++){ double z[2]={0,0};
    if(N1==1){ for(int e=0;e<N;e++){ int s[6]={e,e,a,b,c,d}; z[e&1]+=u1[e]*inv(6,s);} double f=u2[b]*sqrt(u3[c]*u3[d]); z[0]*=f;z[1]*=f; }
    else { for(int e=0;e<N;e++)for(int f=0;f<N;f++){ int s[6]={e,f,a%N,b%N,c%N,d%N},t[6]={e,f,a/N,b/N,c/N,d/N}; int i=inv(6,s); if(!i) continue; z[e&1]+=u1[e]*u1[f]*i*inv(6,t);} double f=u2[b%N]*u2[b/N]*sqrt(u3[c%N]*u3[c/N]*u3[d%N]*u3[d/N]); z[0]*=f;z[1]*=f; }
    for(int p=0;p<2;p++) W[(((p*(size_t)H+a)*H+b)*H+c)*H+d]=z[p]; }
  Ring R=solve(N2,H,H,W,1,Mmax); free(W); return R; }
/* bookkeeping */
typedef struct { const char*nm; long n,bad; double mx; char at[160]; } Tab; static Tab tab[60]; static int nt=0;
static void ck(const char*nm,double lhs,double rhs,const char*at){ int i; for(i=0;i<nt;i++) if(!strcmp(tab[i].nm,nm)) break; if(i==nt){tab[nt].nm=nm;tab[nt].mx=-1;tab[nt].n=tab[nt].bad=0;nt++;} tab[i].n++; double r=rhs>0?lhs/rhs:(lhs<=0?0:1e300); if(r>1+1e-9) tab[i].bad++; if(r>tab[i].mx){tab[i].mx=r;strncpy(tab[i].at,at,159);} }
static void report(const char*t){ printf("%s\n",t); for(int i=0;i<nt;i++) printf("  %-44s tests %7ld  violations %6ld  max lhs/rhs %.4g   %s\n",tab[i].nm,tab[i].n,tab[i].bad,tab[i].mx,tab[i].at); nt=0; }
static double U(double a,double b){ return a+(b-a)*(rand()/(RAND_MAX+1.0)); }
static char at[200];

static void selfcheck(void){ J=2; double b1=.7,b2=.5; double mx=0;
  /* the same box from the two transfer directions; and the factorised case */
  for(int N0=1;N0<=3;N0++)for(int N1=1;N1<=3;N1++)for(int N2=1;N2<=3;N2++){ Ring A=ring3(b1,b2,N0,N1,4),B=ring3(b2,b1,N0,N2,4); mx=fmax(mx,fabs(A.lnZ[N2]-B.lnZ[N1])); fr(A);fr(B);} printf("d=3 Z from direction 1 and 2 agree up to %.1e\n",mx); mx=0;
  double mo=0; for(int N1=1;N1<=2;N1++)for(int N2=1;N2<=3;N2++)for(int N3=1;N3<=3;N3++){ if(N1==2){J=1;} else J=2; Ring A=ring4(.7,.5,.3,1,N1,N2,4),B=ring4(.7,.3,.5,1,N1,N3,4); mx=fmax(mx,fabs(A.lnZ[N3]-B.lnZ[N2])); mo=fmax(mo,fabs(A.o[N3]/B.o[N2]-1)); fr(A);fr(B);} printf("d=4 Z, o from direction 2 and 3 agree up to %.1e, %.1e\n",mx,mo); J=2;
  /* beta_02 -> 0: Z=(sum_j r_j^{N0N1})^{N2} */
  Ring A=ring3(.7,1e-9,2,2,3); double z=0,zt=0; for(int a=0;a<=J;a++){ double x=pow(besselratio(a,.7),4); z+=x; zt+=(a&1?-1:1)*x; } printf("factorised case: lnZ err %.1e, g err %.1e\n",fabs(A.lnZ[3]-3*log(z)),fabs(gof(&A,3)/(3*log(z/zt))-1)); fr(A);
  J=2; printf("truncated weight, minimum: J=2: b=1.0 %.3f, b=1.3 %.3f; ",wmin(1.0),wmin(1.3)); J=1; printf("J=1: b=1.0 %.3f\n",wmin(1.0)); J=2; }

/* general inequalities, any coupling */
static void general3(int T){ J=2; for(int t=0;t<T;t++){ double b1=exp(U(log(.02),log(1.2))),b2=exp(U(log(.02),log(1.2))); int N0=1+rand()%4; if(wmin(b1)<=0||wmin(b2)<=0) continue; int Mm=24;
   Ring R[5],X[5]; for(int L=1;L<=4;L++){ R[L]=ring3(b1,b2,N0,L,Mm); X[L]=ring3(b2,b1,N0,L,Mm);}
   for(int L=1;L<=4;L++){ for(int M=1;2*M<=Mm;M++){ double S=Sof(&R[L],M); snprintf(at,200,"b=(%.3f,%.3f) N0=%d N1=%d M=%d S=%.2g",b1,b2,N0,L,M,S);
        ck("log(1+S_2)<=d_2",log1p(S),dof(&R[L],M),at);
        if(4*M<=Mm){ ck("C.1(d) i=2",gof(&R[L],4*M),3*gof(&R[L],2*M)+dof(&R[L],M),at); ck("CONTROL C.1(d) with 3->1.9",gof(&R[L],4*M),1.9*gof(&R[L],2*M)+dof(&R[L],M),at); }
        for(int Mp=2*M;Mp<=Mm;Mp++){ double f=(double)Mp/M-1; ck("(Ch)",gof(&R[L],Mp),f*(gof(&R[L],2*M)+log1p(S)),at); ck("CONTROL (Ch) with half the factor",gof(&R[L],Mp),f/2*(gof(&R[L],2*M)+log1p(S)),at); } }
     if(L<=2) for(int M=1;M<=4;M++){ double o=R[L].o[M],o2=R[2*L].o[M],d1=dof(&X[M],L); snprintf(at,200,"b=(%.3f,%.3f) N0=%d N1=%d N2=%d",b1,b2,N0,L,M); ck("C.1(b) o<=S_1",o,Sof(&X[M],L),at); ck("C.1(c) i=1",o2,o*o*exp(d1),at); }
     /* (Cc) i=1,j=2 : N=(N0,L,N2), N2' arbitrary */
     if(L<=2) for(int N2=1;N2<=4;N2++) for(int Np=N2;Np<=Mm;Np++){ double lhs=2*R[L].lnZ[Np]-R[2*L].lnZ[Np]; double d1=dof(&X[N2],L); snprintf(at,200,"b=(%.3f,%.3f) N0=%d N1=%d N2=%d->%d",b1,b2,N0,L,N2,Np); if(lhs>1e-11){ if(getenv("DUMP")){ double rr=(double)Np/N2*(d1+Sof(&R[2*L],N2))+2*Sof(&R[L],N2); if(lhs/rr>1+1e-9) fprintf(stderr,"%.17g %.17g %d %d %d %d %.3e %.3e\n",b1,b2,N0,L,N2,Np,lhs,lhs-rr); } ck("(Cc) i=1,j=2",lhs,(double)Np/N2*(d1+Sof(&R[2*L],N2))+2*Sof(&R[L],N2),at); ck("CONTROL (Cc) without N'/N",lhs,(d1+Sof(&R[2*L],N2))+2*Sof(&R[L],N2),at);} } }
   for(int L=1;L<=4;L++){fr(R[L]);fr(X[L]);} }
  report("GENERAL INEQUALITIES, d=3 (no smallness assumed)"); }

static double eps3(double b1,double b2,int n0,int n1,int n2){ /* max of d_0(n0;2n1,2n2), d_1(2n0;n1,2n2), d_2(2n0,2n1;n2) */
  Ring A=ring3(b1,b2,n0,2*n1,2*n2),B=ring3(b1,b2,2*n0,2*n1,2*n2),C=ring3(b2,b1,2*n0,2*n2,1); double d0=2*A.lnZ[2*n2]-B.lnZ[2*n2],d1=dof(&C,n1),d2=dof(&B,n2); fr(A);fr(B);fr(C); return fmax(d0,fmax(d1,d2)); }

static void remark3(int T){ J=2; int used=0; double emin=1,emax=0; while(used<T){ double b1=exp(U(log(.003),log(1.2))),b2=exp(U(log(.003),log(1.2))); int n0=1+rand()%3,n1=1+rand()%2,n2=1+rand()%2; if(wmin(b1)<=0||wmin(b2)<=0) continue; double e=eps3(b1,b2,n0,n1,n2); if(e>.01||e<1e-9) continue; used++; emin=fmin(emin,e);emax=fmax(emax,e); double lq=log(50*e);
   for(int m=1;(n1<<m)<=4;m++) for(int k=1;k+m<=5;k++){ int P=k+m, M2=(1<<P)*n2, lo=k>m?m:k, hi=k>m?k:m; (void)lo; double X=ldexp(1,P-1)*lq; /* log */ Ring R=ring3(b1,b2,n0<<k,n1<<m,5*M2);
      #define LQ(p) (ldexp(1,(p))*lq)
      for(int p=hi-1;p<=P;p++){ snprintf(at,200,"b=(%.3f,%.3f) n=(%d,%d,%d) eps=%.1e k=%d m=%d p=%d",b1,b2,n0,n1,n2,e,k,m,p); double c=p==hi-1?.02:p==hi?.001:3e-6; double y=dof(&R,n2<<p); if(y>0) ck("C.3(b), k<=m or k>m",exp(log(y)-log(c)-LQ(p)),1,at); }
      for(int p=hi;p<=P+1;p++) { double o=R.o[n2<<p]; snprintf(at,200,"b=(%.3f,%.3f) n=(%d,%d,%d) eps=%.1e k=%d m=%d p=%d",b1,b2,n0,n1,n2,e,k,m,p); ck("C.4",exp(log(o)-log(.01)-X),1,at); if(k==m&&p==P+1) ck("(Ce)",exp(log(R.o[n2<<(P+2)])-log(.036)-X),1,at); }
      for(int p=1;p<=P+1;p++){ ck("(Cg), d=3",gof(&R,n2<<(p+1)),3*gof(&R,n2<<p)+dof(&R,n2<<(p-1)),at); }
      for(int s=M2;s<=5*M2;s++){ double g=gof(&R,s),l=log(.023)+X+log((double)s/M2); snprintf(at,200,"b=(%.3f,%.3f) n=(%d,%d,%d) eps=%.1e k=%d m=%d M2'=%d",b1,b2,n0,n1,n2,e,k,m,s); if(s>=2*M2){ ck(k<=m?"(Ci) k<=m":"(Ci) k>m",exp(log(g)-l),1,at); ck("CONTROL (Ci) with exponent 2 sigma A",exp(fmin(600,log(g)-l-X)),1,at);} else ck("(Ci) for M_i<=M_i'<2M_i",exp(log(g)-l),1,at); }
      fr(R); } }
  char h[200]; snprintf(h,200,"REMARK AND C.4, d=3, %d couplings/boxes, eps(n) from %.1e to %.1e",used,emin,emax); report(h); }

static void general4(int T,int N1){ J=N1==1?2:1; for(int t=0;t<T;t++){ double b[4]; int ok=1; for(int i=1;i<4;i++){ b[i]=exp(U(log(.02),log(N1==1?1.2:1.0))); if(wmin(b[i])<=0) ok=0; } if(!ok) continue; int N0=1+rand()%3; int Mm=12;
   Ring R[5],X[5]; for(int L=1;L<=4;L++){ R[L]=ring4(b[1],b[2],b[3],N0,N1,L,Mm); X[L]=ring4(b[1],b[3],b[2],N0,N1,L,Mm);} /* R: transfer in dir 3, ring N2=L; X: transfer in dir 2, ring N3=L */
   char hd[100]; snprintf(hd,100,"b=(%.3f,%.3f,%.3f) N0=%d N1=%d",b[1],b[2],b[3],N0,N1);
   for(int L=1;L<=4;L++) for(int M=1;2*M<=Mm;M++){ double S=Sof(&R[L],M); for(int Mp=2*M;Mp<=Mm;Mp++){ double f=(double)Mp/M-1; snprintf(at,200,"%s N2=%d M3=%d->%d",hd,L,M,Mp); ck("(Ch) i=3",gof(&R[L],Mp),f*(gof(&R[L],2*M)+log1p(S)),at); ck("CONTROL (Ch) i=3 with half the factor",gof(&R[L],Mp),f/2*(gof(&R[L],2*M)+log1p(S)),at);} }
   /* (Cc) i=3,j=2: N=(N2,N3) -> N2' (also 3) */
   for(int N3=1;N3<=2;N3++) for(int N2=1;N2<=4;N2++) for(int Np=N2;Np<=4;Np++){ snprintf(at,200,"%s N3=%d N2=%d->%d",hd,N3,N2,Np); ck("(Cc) i=3,j=2",dof(&R[Np],N3),(double)Np/N2*(dof(&R[N2],N3)+Sof(&X[2*N3],N2))+2*Sof(&X[N3],N2),at); }
   /* the two steps of the remark with small M_2, M_3 */
   for(int M2=1;M2<=2;M2++) for(int M3=1;M3<=2;M3++) for(int a=2*M2;a<=4;a++) for(int c=2*M3;c<=Mm;c++){ double g1=((double)a/M2-1)*(gof(&R[2*M2],2*M3)+log1p(Sof(&X[2*M3],M2))); snprintf(at,200,"%s M=(%d,%d) M'=(%d,%d)",hd,M2,M3,a,c); ck("remark, both steps, d=4",gof(&R[a],c),((double)c/M3-1)*(g1+log1p(Sof(&R[a],M3))),at); }
   /* (Cg) for p=1: n2=n3=1 */
   double y0=fmax(dof(&X[2],1),dof(&R[2],1)); snprintf(at,200,"%s y_0=%.2g",hd,y0); double g11=gof(&R[2],2),g21=gof(&R[4],2),g22=gof(&R[4],4); if(y0<=.01){ ck("(Cg) p=1",g22,9*g11+5.006*y0,at); ck("(Cg) first half g(2,1)",g21,3*g11+y0,at); ck("C.2: d_3(2,0)<=2.006 y_0",dof(&R[4],1),2.006*y0,at); }
   for(int L=1;L<=4;L++){fr(R[L]);fr(X[L]);} }
  char h[100]; snprintf(h,100,"GENERAL INEQUALITIES AND (Cg), d=4, N1=%d, 2j<=%d",N1,J); report(h); }
int main(void){ srand(7); selfcheck(); general3(60); remark3(40); general4(40,1); general4(6,2); return 0; }
