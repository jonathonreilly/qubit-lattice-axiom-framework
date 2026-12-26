/* Tests of the algebraic core of the MISSING sections (GE-GK, GS, IS, JA) in free massive theories,
   from my own derivation (the text of these sections is not in the record).
   Vectors at p+=1, p_perp=0:  u_a = T_a/S (constant 1 in light-front helicity a), a=2,0;  S = mass squared.
   E(q) psi(x,k) = x psi(x,k-(1-x)q) + (1-x) psi(x,k+xq);   h = -mu lap_k,  D+ = -mu (d_x+i d_y)^2,  mu=x(1-x).
   (REC)  <g_R u2,(1-E(Q))u2> = <g_Q u2,(1-E(R))u2>,   g_R = R^2/(S+R^2)
   (E2)   lim_L Q^-2 [ <g_L u2,(1-E(Q))u2> - int g_L g_Q d rho_2 ] = (c-a)_UV  for every Q
   (JA)   at every output mass:  [h u2 + sqrt(3/2) D+ u0]_2 = 4/s
   (SUM)  <u2,(h-4/S)u2> = 4(c-a)_UV
   (IS)   (1/4)|sqrt(S)(h-4/S)u2|^2 and (1/4)|sqrt(S) sqrt(3/2) D+ u0|^2 against 4 a_UV
   units: massless scalar c=1; a = 1/3, 11/3, 62/3 for scalar, Dirac, Maxwell; Proca = Maxwell + scalar in the UV. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static int nx,np; static double *gx,*gw; static double m; static int kind; /* 0 scalar 1 dirac 2 proca */
static void leg(int n){ nx=n; gx=malloc(n*sizeof(double)); gw=malloc(n*sizeof(double));
  for(int i=0;i<n;i++){ double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,p1,p2,p3,z1;
    do{p1=1;p2=0;for(int k=0;k<n;k++){p3=p2;p2=p1;p1=((2*k+1)*z*p2-k*p3)/(k+1);} pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);
    gx[i]=z;gw[i]=2/((1-z*z)*pp*pp);} }
typedef struct{ int n; cd t[9][3][3]; double M; } Amp;   /* spin states, tensor T_ab/s */
/* gamma matrices, Dirac representation */
static cd G[4][4][4];
static void gam(void){ memset(G,0,sizeof G); G[0][0][0]=G[0][1][1]=1; G[0][2][2]=G[0][3][3]=-1;
  cd s[3][2][2]={{{0,1},{1,0}},{{0,-I},{I,0}},{{1,0},{0,-1}}};
  for(int i=0;i<3;i++)for(int a=0;a<2;a++)for(int b=0;b<2;b++){ G[i+1][a][b+2]=s[i][a][b]; G[i+1][a+2][b]=-s[i][a][b]; } }
/* eta0: (gamma^0-gamma^3) eta=0, two solutions, norm 1: eta=(chi, sigma3 chi)/sqrt2 */
static void eta(int l,cd*e){ for(int i=0;i<4;i++)e[i]=0; if(l==0){e[0]=1/sqrt(2.);e[2]=1/sqrt(2.);} else {e[1]=1/sqrt(2.);e[3]=-1/sqrt(2.);} }
static void slashm(const double*p,double mm,const cd*in,cd*out){ /* (p-slash + mm) in, p=(p0,p1,p2,p3) contravariant */
  for(int a=0;a<4;a++){ cd v=mm*in[a]; for(int b=0;b<4;b++) v+=(p[0]*G[0][a][b]-p[1]*G[1][a][b]-p[2]*G[2][a][b]-p[3]*G[3][a][b])*in[b]; out[a]=v; } }
static void amp(double kx,double ky,double x,Amp*A){
  double s=(kx*kx+ky*ky+m*m)/(x*(1-x)),M=sqrt(s),kz=(0.5-x)*M,E=M/2; A->M=M;
  double p1[4]={E,kx,ky,kz},p2[4]={E,-kx,-ky,-kz};
  if(kind==0){ A->n=1; for(int a=0;a<3;a++)for(int b=0;b<3;b++)A->t[0][a][b]=2*p1[a+1]*p1[b+1]/s; return; }
  if(kind==1){ A->n=4; int c=0; for(int l1=0;l1<2;l1++)for(int l2=0;l2<2;l2++,c++){ cd e1[4],e2[4],u[4],v[4]; eta(l1,e1);eta(l2,e2);
      slashm(p1,m,e1,u); slashm(p2,-m,e2,v); double n1=1/sqrt(M*x),n2=1/sqrt(M*(1-x)); cd j[3];
      for(int i=0;i<3;i++){ cd w=0; for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int d=0;d<4;d++) w+=conj(u[a])*G[0][a][b]*G[i+1][b][d]*v[d]; j[i]=w*n1*n2; }
      for(int a=0;a<3;a++)for(int b=0;b<3;b++)A->t[c][a][b]=(j[a]*p1[b+1]+j[b]*p1[a+1])/2/s*2; } return; }
  /* Proca, real light-front polarisations: e_i + (k_i/b) n, and p/m-(m/b) n, n=(1,0,0,1)/M */
  A->n=9; int c=0; double e[2][3][4]; for(int w=0;w<2;w++){ double*p=w?p2:p1; double b=w?1-x:x;
     for(int l=0;l<3;l++){ double n[4]={1/M,0,0,1/M}; double v[4]={0,0,0,0};
       if(l<2){ v[l+1]=1; for(int q=0;q<4;q++) v[q]+=p[l+1]/b*n[q]; } else for(int q=0;q<4;q++) v[q]=p[q]/m-(m/b)*n[q];
       memcpy(e[w][l],v,sizeof v);} }
  for(int l1=0;l1<3;l1++)for(int l2=0;l2<3;l2++,c++){ double*f=e[0][l1],*g=e[1][l2]; cd E1[3],E2[3],B1[3],B2[3];
     for(int i=0;i<3;i++){ E1[i]=I*(p1[i+1]*f[0]-E*f[i+1]); E2[i]=I*(p2[i+1]*g[0]-E*g[i+1]);
       int j=(i+1)%3,k=(i+2)%3; B1[i]=-I*(p1[j+1]*f[k+1]-p1[k+1]*f[j+1]); B2[i]=-I*(p2[j+1]*g[k+1]-p2[k+1]*g[j+1]); }
     for(int a=0;a<3;a++)for(int b=0;b<3;b++) A->t[c][a][b]=(-(E1[a]*E2[b]+E2[a]*E1[b]+B1[a]*B2[b]+B2[a]*B1[b])+m*m*(f[a+1]*g[b+1]+g[a+1]*f[b+1]))/s; } }
/* basis tensors B_j, j=2,1,0 (outgoing/incoming weights), e=(1,i,0) */
static void basis(int j,cd B[3][3]){ memset(B,0,9*sizeof(cd)); cd e[3]={1,I,0};
  if(j==2) for(int a=0;a<3;a++)for(int b=0;b<3;b++)B[a][b]=e[a]*e[b]/2;
  if(j==1) for(int a=0;a<3;a++){ B[a][2]+=e[a]/2; B[2][a]+=e[a]/2; }
  if(j==0){ B[0][0]=B[1][1]=-1/sqrt(6.); B[2][2]=2/sqrt(6.);} }
static cd ct(cd B[3][3],cd T[3][3]){ cd v=0; for(int a=0;a<3;a++)for(int b=0;b<3;b++)v+=B[a][b]*T[a][b]; return v; }

static double fR(double M,double R){return M*M/(M*M+R*R);}
static double density(double y){ double kk=sqrt(y*y/4-m*m); cd B[3][3]; double S=0; Amp A; basis(2,B);
  for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np; amp(kk*sn*cos(ph),kk*sn*sin(ph),x,&A);
     for(int l=0;l<A.n;l++){ cd v=ct(B,A.t[l]); S+=gw[a]/2/np*creal(v*conj(v)); } } }
  return S*sqrt(1-4*m*m/(y*y)); }
static cd BB[3][3][3];
static double *kx_,*kw_; static int nk;
static double *lgx,*lgw; static int nl;
static void setk(int n,double kmax_unused){ /* k = m*sinh-like map covering 0..infinity: k=c t/(1-t)^2 */
  leg(n); nk=n; kx_=malloc(n*sizeof(double)); kw_=malloc(n*sizeof(double)); double c=0.6;
  for(int i=0;i<n;i++){ double t=(gx[i]+1)/2,w=gw[i]/2; double p=3; double u=1-t; kx_[i]=c*t/pow(u,p); kw_[i]=w*c*(1/pow(u,p)+p*t/pow(u,p+1)); } }
static int comp(double x,double kx,double ky,int a,cd*o,double*M){ Amp A; amp(kx,ky,x,&A); *M=A.M; for(int l=0;l<A.n;l++)o[l]=ct(BB[a],A.t[l]); return A.n; }
/* <g_R u2,(1-E(Q))u2> */
static double KQR(double Q,double R,int nxx,int nth){ double S=0; for(int ix=0;ix<nl;ix++){ double x=(lgx[ix]+1)/2,mu=x*(1-x),wx=lgw[ix]/2/mu;
   for(int ik=0;ik<nk;ik++){ double k=kx_[ik]; cd o[9],p1[9],p2[9]; double M,M1,M2; double sth=0; 
     for(int t=0;t<nth;t++){ double th=2*M_PI*(t+0.5)/nth,kx=k*cos(th),ky=k*sin(th); int n=comp(x,kx,ky,2,o,&M); comp(x,kx-(1-x)*Q,ky,2,p1,&M1); comp(x,kx+x*Q,ky,2,p2,&M2);
        cd v=0; for(int l=0;l<n;l++) v+=conj(o[l])*(o[l]-x*p1[l]-(1-x)*p2[l]); sth+=creal(v)*(1-fR(M,R)); }
     S+=wx*kw_[ik]*k*sth*2*M_PI/nth; } } return S; }

/* (COL) the constant output function: X u1, X^2 u0, X^2 u2 are the local vectors T_{+i}(0), T_zz(0), T_ij(0) on the vacuum.
   Expected with a decaying weight-two input f u2:  <X u1,E(Q) f u2> = 0, <X^2 u0,E(Q) f u2> = 0, <X^2 u2,E(Q) f u2> = int s f d rho_2 */
static void COL(double Q,int nth,double out[4]){ out[0]=out[1]=out[2]=out[3]=0; for(int ix=0;ix<nl;ix++){ double x=(lgx[ix]+1)/2,mu=x*(1-x),wx=lgw[ix]/2/mu;
   for(int ik=0;ik<nk;ik++){ double k=kx_[ik]; cd o[9],p1[9],p2[9]; double M,M1,M2; double st[4]={0,0,0,0};
     for(int t=0;t<nth;t++){ double th=2*M_PI*(t+0.5)/nth,kx=k*cos(th),ky=k*sin(th); int n=comp(x,kx-(1-x)*Q,ky,2,p1,&M1); comp(x,kx+x*Q,ky,2,p2,&M2); double f1=pow(4+M1*M1,-3.5),f2=pow(4+M2*M2,-3.5);
        for(int a=0;a<3;a++){ comp(x,kx,ky,a,o,&M); cd v=0; for(int l=0;l<n;l++) v+=conj(o[l])*(x*f1*p1[l]+(1-x)*f2*p2[l]); st[a]+=creal(v)*(a==1?M:M*M); if(a==2){ double w=0; for(int l=0;l<n;l++) w+=creal(o[l]*conj(o[l])); st[3]+=w*M*M*pow(4+M*M,-3.5); } } }
     for(int a=0;a<4;a++) out[a]+=wx*kw_[ik]*k*st[a]*2*M_PI/nth; } } }
/* int w(s) d rho_2 : rho_2 integrals from the same quadrature */
static double RHO(double Q,double L,int mode){ double S=0; for(int ix=0;ix<nl;ix++){ double x=(lgx[ix]+1)/2,mu=x*(1-x),wx=lgw[ix]/2/mu;
   for(int ik=0;ik<nk;ik++){ double k=kx_[ik]; cd o[9]; double M; int n=comp(x,k,0,2,o,&M); double v=0; for(int l=0;l<n;l++)v+=creal(o[l]*conj(o[l]));
     double g=mode==0?(1-fR(M,Q))*(1-fR(M,L)):1/(M*M)*(1-fR(M,L)); S+=wx*kw_[ik]*k*2*M_PI*v*g; } } return S; }
/* second derivatives by 4th-order central differences */
static void second(double x,double kx,double ky,int a,cd*lap,cd*dpp,cd*o,double*M){ double e=2e-3*(1+hypot(kx,ky)); Amp A; amp(kx,ky,x,&A); *M=A.M; int n=A.n; for(int l=0;l<n;l++)o[l]=ct(BB[a],A.t[l]);
  cd xx[9],yy[9],xy[9]; for(int l=0;l<9;l++)xx[l]=yy[l]=xy[l]=0; double c1[5]={-1./12,4./3,-5./2,4./3,-1./12};
  for(int i=-2;i<=2;i++){ cd p[9]; double MM; comp(x,kx+i*e,ky,a,p,&MM); for(int l=0;l<n;l++)xx[l]+=c1[i+2]*p[l]; comp(x,kx,ky+i*e,a,p,&MM); for(int l=0;l<n;l++)yy[l]+=c1[i+2]*p[l]; }
  double c2[5]={1./12,-2./3,0,2./3,-1./12}; for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++){ if(!i||!j)continue; cd p[9]; double MM; comp(x,kx+i*e,ky+j*e,a,p,&MM); for(int l=0;l<n;l++)xy[l]+=c2[i+2]*c2[j+2]*p[l]; }
  for(int l=0;l<n;l++){ lap[l]=(xx[l]+yy[l])/(e*e); dpp[l]=(xx[l]-yy[l]+2*I*xy[l])/(e*e); } }
int main(int argc,char**argv){ gam(); for(int i=0;i<3;i++)basis(i,BB[i]); const char*nm[3]={"scalar","Dirac","Proca"}; double cuv[3]={1,6,13},auv[3]={1./3,11./3,21.};
  int NX=argc>1?atoi(argv[1]):40,NK=argc>2?atoi(argv[2]):120,NT=argc>3?atoi(argv[3]):64;
  leg(NX); nl=NX; lgx=gx; lgw=gw; setk(NK,0);
  for(kind=0;kind<3;kind++){ m=1; 
    /* normalisation: UV density */
    double raw; { m=1e-3; int sx=nx; double *sgx=gx,*sgw=gw; int snp=np; leg(60); np=16; raw=density(1.0); gx=sgx;gw=sgw;nx=sx;np=snp; m=1; }
    /* density() averages |T|^2 over the sphere; the measure dx d2k/mu at fixed s gives pi * average * ds */
    double unit=cuv[kind]/(M_PI*raw);
    printf("%s  (raw UV density %.8f)\n",nm[kind],raw);
    double qr[4][2]={{0.7,1.9},{1.5,4.0},{3.0,0.4},{6.0,2.0}};
    for(int t=0;t<4;t++){ double Q=qr[t][0],R=qr[t][1],a=KQR(Q,R,0,NT)*unit,b=KQR(R,Q,0,NT)*unit; printf("  (REC) Q=%.1f R=%.1f: %.8f  %.8f  diff %.1e\n",Q,R,a,b,a-b); fflush(stdout); }
    for(int t=0;t<3;t++){ double Q=(double[]){0.5,1.5,4.0}[t]; for(int j=0;j<3;j++){ double L=(double[]){40,400,4000}[j]; double a=KQR(Q,L,0,NT)*unit,b=RHO(Q,L,0)*unit; printf("  (E2) Q=%.1f L=%g: %.6f   expected %.6f\n",Q,L,(a-b)/(Q*Q),cuv[kind]-auv[kind]); fflush(stdout);} }
    for(int t=0;t<2;t++){ double Q=(double[]){0.8,2.5}[t],o[4]; COL(Q,NT,o); printf("  (COL) Q=%.1f: weight1 %.2e, weight0 %.2e, weight2 %.10f against %.10f\n",Q,o[1]*unit,o[0]*unit,o[2]*unit,o[3]*unit); fflush(stdout);}
    /* JA */
    for(int t=0;t<3;t++){ double y=(double[]){2.3,3.0,6.0}[t],kk=sqrt(y*y/4-m*m); double N=0; cd H=0,D=0; for(int ix=0;ix<nl;ix++){ double c=lgx[ix],x=0.5-kk*c/y,kx=kk*sqrt(1-c*c),mu=x*(1-x),M; cd lap[9],dpp[9],o[9],o0[9],l0[9],d0[9]; second(x,kx,0,2,lap,dpp,o,&M); int n=kind==0?1:kind==1?4:9; second(x,kx,0,0,l0,d0,o0,&M);
         for(int l=0;l<n;l++){ N+=lgw[ix]*creal(o[l]*conj(o[l])); H+=lgw[ix]*conj(o[l])*(-mu*lap[l]); D+=lgw[ix]*conj(o[l])*(-mu*d0[l]); } }
       printf("  (JA) y=%.1f: h part %.8f, D+ part %.8f, sum %.8f, 4/s = %.8f\n",y,creal(H)/N,sqrt(1.5)*creal(D)/N,creal(H)/N+sqrt(1.5)*creal(D)/N,4/(y*y)); }
    /* SUM and IS */
    double s1=0,s2=0,n1=0,n2=0,defect=0; for(int ix=0;ix<nl;ix++){ double x=(lgx[ix]+1)/2,mu=x*(1-x),wx=lgw[ix]/2/mu; for(int ik=0;ik<nk;ik++){ double k=kx_[ik]; if(k>400)continue; double w=wx*kw_[ik]*k*2*M_PI,M; cd lap[9],dpp[9],o[9],o0[9],l0[9],d0[9]; int n=kind==0?1:kind==1?4:9; second(x,k,0,2,lap,dpp,o,&M); second(x,k,0,0,l0,d0,o0,&M);
         for(int l=0;l<n;l++){ cd g=-mu*lap[l]-4/(M*M)*o[l], d=-mu*d0[l]*sqrt(1.5); s1+=w*creal(conj(o[l])*g); s2-=w*creal(conj(o[l])*d); n1+=w*M*M*creal(g*conj(g)); n2+=w*M*M*creal(d*conj(d)); defect+=w*M*M*creal((g+d)*conj(g+d)); } } }
    printf("  (SUM) <u2,(h-4/S)u2> = %.6f,  -sqrt(3/2)<u2,D+u0> = %.6f,  4(c-a) = %.6f\n",s1*unit,s2*unit,4*(cuv[kind]-auv[kind]));
    printf("  (IS)  |sqrtS(h-4/S)u2|^2/4 = %.6f,  |sqrtS sqrt(3/2)D+u0|^2/4 = %.6f,  4a = %.6f,  full-vector defect |sqrtS(...)|^2/4 = %.6f\n",n1*unit/4,n2*unit/4,4*auv[kind],defect*unit/4); fflush(stdout);
  }
  return 0; }
