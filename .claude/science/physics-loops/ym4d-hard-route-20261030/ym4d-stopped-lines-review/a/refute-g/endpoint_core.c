/* Reconstruction of the endpoint argument (missing sections GE-GK, GR-GT), tested in free massive theories.
   u2 = "constant 1" of helicity 2 = T_2/S applied to the vacuum, p+=1, p_perp=0; r = transverse separation,
   lambda^2 = h = mu r^2 (mu=x(1-x)), y1=(1-x)r with energy fraction x, y2=-x r with fraction 1-x.
   P(t) = energy-weighted weight of u2 at |y|>t,   N(t) = weight of u2 at lambda>t.
   (E1)   P(t) = int m(t sqrt s) d rho_2(s),  m(z)=z K_1(z)
   (POS)  e(t) = int g(t sqrt s)^2 d rho_2 - N(t) >= 0,  g(z)=2J_1(z)/z   (finite propagation: u2 = g(tM)u2 outside lambda<=t)
   (TOT)  (1/2) int_0^inf t e(t) dt = a_UV   (gapped theory)
   (MONO) A(t) = a_UV - (1/2) int_0^t t' e(t') dt' decreases; compare with cbar(t) = int Q^2/(s+Q^2)^2 d rho_2, Q=1/t.
   units: massless scalar c=1, a=1/3; Dirac 6, 11/3; Proca 13, 21 (UV: Maxwell 12, 62/3 = 12*31/18, plus scalar). */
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


static cd BB[3][3][3];
static double K(int n,double z){ double h=0.04,S=0.5*exp(-z); if(z>700)return 0; for(int i=1;;i++){ double t=i*h,a=z*cosh(t); if(a>740&&i>5)break; double v=exp(-a)*cosh(n*t); S+=v; if(v<1e-18*S&&a>z+30)break; if(i>2000)break; } return S*h; }
/* int_z^inf x K_n(x)^2 dx */
static double KK(int n,double z){ if(z>300)return 0; double a=K(n,z),b=K(abs(n-1),z),c=K(n+1,z); return 0.5*z*z*(b*c-a*a); }
#define NX 80
static double X[NX],W[NX]; static int ncomp; static double Al2[NX][8]; /* sum over spin states of mu |A_n|^2 for angular order n=idx-3, m=1 */
static double unit;
/* T_2 is a polynomial in k; the part e^{i n th} k^|n| (c0+c1 k^2+c2 k^4)/(k^2+1) has for r>0 the Fourier transform  A K_|n|(r) e^{i n th}/(2 pi), A = value at k^2=-1 */
static void prepare(void){ ncomp=kind==0?1:kind==1?4:9; for(int ix=0;ix<NX;ix++){ double x=X[ix],mu=x*(1-x); Amp A; cd v[3][9][16]; double ks[3]={0.7,1.1,1.6}; double s;
    for(int ik=0;ik<3;ik++) for(int t=0;t<16;t++){ double th=2*M_PI*t/16; amp(ks[ik]*cos(th),ks[ik]*sin(th),x,&A); s=A.M*A.M; for(int l=0;l<ncomp;l++) v[ik][l][t]=ct(BB[2],A.t[l])*s; }
    double q[3]={ks[0]*ks[0],ks[1]*ks[1],ks[2]*ks[2]};
    for(int j=0;j<8;j++){ int n=j-3; Al2[ix][j]=0; for(int l=0;l<ncomp;l++){ cd co[3]; for(int ik=0;ik<3;ik++){ co[ik]=0; for(int t=0;t<16;t++)co[ik]+=v[ik][l][t]*cexp(-I*n*2*M_PI*t/16)/16; co[ik]/=pow(ks[ik],abs(n)); }
        cd val=0; for(int i=0;i<3;i++){ double L=1; for(int jj=0;jj<3;jj++)if(jj!=i)L*=(-1-q[jj])/(q[i]-q[jj]); val+=co[i]*L; } double w=mu*creal(val*conj(val)); if(w>1e-22) Al2[ix][j]+=w; } } } }
static double Ntail(double t){ double S=0; for(int ix=0;ix<NX;ix++){ double x=X[ix],mu=x*(1-x); for(int j=0;j<8;j++) if(Al2[ix][j]>0) S+=W[ix]*Al2[ix][j]*2*M_PI*KK(abs(j-3),t/sqrt(mu)); } return S*unit; }
static double Ptail(double t){ double S=0; for(int ix=0;ix<NX;ix++){ double x=X[ix]; for(int j=0;j<8;j++) if(Al2[ix][j]>0) S+=W[ix]*Al2[ix][j]*2*M_PI*(x*KK(abs(j-3),t/(1-x))+(1-x)*KK(abs(j-3),t/x)); } return S*unit; }
static double dens(double s){ double z=4/s; if(z>=1)return 0; double w=1-z; return kind==0?pow(w,2.5):kind==1?pow(w,1.5)*(6+4*z):sqrt(w)*(13+14*z+3*z*z); }
static double g2(double z){ double v=z<1e-6?1:2*j1(z)/z; return v*v; }
static double mm(double z){ return z>700?0:z*K(1,z); }
/* int f(t sqrt s) d rho_2 : substitute M from 2 upward, fine steps in z=tM; oscillating tail g^2 ~ 4/(pi z^3)(1-sin 2z..) */
static double rhoint(double t,double(*f)(double),int osc){ double S=0; double cuv=dens(1e18);
  /* M=2+u^2 near threshold, Gauss-Legendre panels; dρ=dens 2M dM */
  double M0=2,step; int panels=0; double Mmax=osc?fmax(2+200/t,60):fmax(2,45/t)+2; double a=0,b=sqrt(Mmax-2); double du=fmin(0.25,b/40);
  /* panel in u with at most ~1 oscillation each */
  while(a<b){ double Mloc=2+a*a; double d=du; if(osc){ double lim=1.0/(t*(2*a+0.3)); if(d>lim)d=lim; } if(a+d>b)d=b-a; for(int i=0;i<nx;i++){ double u=a+d*(gx[i]+1)/2,M=M0+u*u; S+=gw[i]/2*d*f(t*M)*dens(M*M)*2*M*2*u; } a+=d; if(++panels>2000000)break; }
  if(osc){ /* tail M>Mmax: average of 4J1^2/z^2 = 4/(pi z^3)(1+3/(8z^2)) - oscillating part, integrate by one correction */ double z=t*Mmax; double av=2/(t*t)*cuv*(4/(M_PI))*(1/z+3./(8*3*z*z*z)); double osci=2/(t*t)*cuv*(4/M_PI)*( cos(2*z)/(2*z*z) ); S+=av+ 0*osci - (2/(t*t))*cuv*(4/M_PI)*(-(-cos(2*z))/(2*z*z))*(-1)*0; 
     /* explicit: J1^2 ~ (1/(pi z))(1 - sin 2z + ...) => int_z 4J1^2/z^2 2z dz /t^2 ; int_z sin(2z')/z'^2 dz' ~ cos(2z)/(2z^2) */ S-=2/(t*t)*cuv*(4/M_PI)*cos(2*z)/(2*z*z); }
  return S; }
static double cb(double Q){ double S=0; for(int p=0;p<60;p++){ double a=p*0.5,b=a+0.5; for(int i=0;i<nx;i++){ double v=(a+(b-a)*(gx[i]+1)/2); double s=4+4*(exp(v)-1)*(exp(v)-1); double ds=8*(exp(v)-1)*exp(v)*(b-a)*gw[i]/2; S+=dens(s)*Q*Q/((s+Q*Q)*(s+Q*Q))*ds; } } return S; }

/* (LOC)  4A(t) = J(t) - int Omega(t sqrt s) d rho_2/s,  Omega(z)=2 z^2 K_2(z) - 4J_0(z)^2 - 4J_1(z)^2,
   J(t) = < u2 | min(lambda^2,t^2) - sum_i energy_i min(|y_i|^2,t^2) | u2 >  >= 0 by Jensen (mean of |y|^2 at given lambda is lambda^2) */
static double Jfun(double t){ double S=0; for(int ix=0;ix<NX;ix++){ double x=X[ix],mu=x*(1-x),xm=x>0.5?x:1-x,xl=1-xm; /* breakpoints in r: t/xm, t/sqrt mu, t/xl */
    double bp[5]={t/xm,t/sqrt(mu),t/xl,0,0}; bp[3]=bp[2]+0; double Sr=0;
    for(int seg=0;seg<3;seg++){ double a=bp[seg],b=seg<2?bp[seg+1]:fmax(bp[2]*1.0,0)+45; if(a>45)break; if(b>a+45)b=a+45; int np2=1+(int)((b-a)/0.5); if(np2>200)np2=200; if(a<0.2){ /* log panels */ np2=40; } double la=log(a),lb=log(b); for(int p=0;p<np2;p++){ double c,d; if(a<0.2){ c=exp(la+(lb-la)*p/np2); d=exp(la+(lb-la)*(p+1)/np2);} else { c=a+(b-a)*p/np2; d=a+(b-a)*(p+1)/np2; }
        for(int i=0;i<nx;i++){ double r=c+(d-c)*(gx[i]+1)/2,f=fmin(mu*r*r,t*t)-x*fmin((1-x)*(1-x)*r*r,t*t)-(1-x)*fmin(x*x*r*r,t*t); double k=0; for(int j=0;j<8;j++) if(Al2[ix][j]>0){ double v=K(abs(j-3),r); k+=Al2[ix][j]*v*v; } Sr+=gw[i]/2*(d-c)*r*f*k; } } }
    S+=W[ix]*2*M_PI*Sr; } return S*unit; }
static double tglob;
static double omg(double z){ if(z<1e-3){ return z*z*(-0.5*0+0) + (2*z*z*K(2,z)-4*j0(z)*j0(z)-4*j1(z)*j1(z)); } double k=z>700?0:2*z*z*K(2,z); return k-4*j0(z)*j0(z)-4*j1(z)*j1(z); }
/* int Omega(t M) dens 2M dM/M^2 : tail Omega ~ -8/(pi z)(1+...) */
static double omint(double t){ double S=0,M0=2,Mmax=fmax(2+400/t,60),a=0,b=sqrt(Mmax-2); double cuv=dens(1e18); while(a<b){ double Mloc=2+a*a,d=0.1*fmax(a,0.3); double lim=1.0/(t*(2*a+0.3)); if(d>lim)d=lim; if(a+d>b)d=b-a; for(int i=0;i<nx;i++){ double u=a+d*(gx[i]+1)/2,M=M0+u*u; S+=gw[i]/2*d*omg(t*M)*dens(M*M)*2/M*2*u; } a+=d; (void)Mloc; }
  double z=t*Mmax; /* 4(J0^2+J1^2) = (8/(pi z)) (1 + 1/(8 z^2)... - cos(2z)/(2z)...) */ S-=2*cuv*8/M_PI*(1/z)-2*cuv*(8/M_PI)*( -sin(2*z)/(4*z*z*z)*0 ); return S; }
int main(void){ gam(); for(int i=0;i<3;i++)basis(i,BB[i]); const char*nm[3]={"scalar","Dirac","Proca"}; double cuv[3]={1,6,13},auv[3]={1./3,11./3,21.}; m=1;
  leg(NX); for(int i=0;i<NX;i++){ double p=(gx[i]+1)/2; X[i]=p*p*(3-2*p); W[i]=gw[i]/2*6*p*(1-p); } leg(16);
  for(kind=0;kind<3;kind++){ unit=1; prepare(); 
    /* normalise with the UV value of N: massless N(t)=4c/t^2 */ double t0=1e-5; unit=4*cuv[kind]/(t0*t0)/Ntail(t0);
    { int ix=0; while(X[ix]<0.3&&ix<NX-1)ix++; printf("%s: angular orders present at x=0.3:",nm[kind]); for(int jj=0;jj<8;jj++) if(Al2[ix][jj]>1e-14) printf(" %d",jj-3); } printf("  unit %.6f\n",unit);
    for(int i=0;i<4;i++){ double t=(double[]){0.05,0.3,1.0,2.5}[i]; double P=Ptail(t),R=rhoint(t,mm,0); printf("  (E1) t=%.2f: P(|y|>t) = %.8g, int m d rho = %.8g, ratio-1 = %.1e\n",t,P,R,P/R-1); }
    /* total */ double tot=0,prev=0; double la=log(2e-4),lb=log(60.); int n=600; double dl=(lb-la)/n; double emin=1e9; printf("   t      e(t)*t^2     A(t)      cbar(t)    A/cbar\n");
    for(int i=0;i<=n;i++){ double t=exp(la+i*dl); double e=rhoint(t,g2,1)-Ntail(t); double v=0.5*t*t*e; if(t*t*e<emin)emin=t*t*e; if(i)tot+=0.5*(v+prev)*dl; prev=v; if(i%60==0){ double c=cb(1/t); printf("  %8.4f %11.6f %10.6f %10.6f %8.4f\n",t,t*t*e,auv[kind]-tot,c,(auv[kind]-tot)/c); } }
    /* tail t>60: e ~ int g^2 d rho dominates like C/t^3 */ double tail=0.5*prev*2; tail=prev/1.0; printf("  (TOT) (1/2)int t e dt = %.6f + tail %.6f = %.6f   a_UV = %.6f   smallest t^2 e = %.2e\n",tot,tail,tot+tail,auv[kind],emin); 
    printf("  (LOC) t, J(t), -int Omega d rho/s, sum/4, a_UV - loss(t)\n"); { double tt[7]={0.003,0.05,0.2,0.6,1.2,2.5,5.0}; double acc=0,pv=0,la=log(2e-4); int done=0; double dl=0.01; double tcur=la; for(int q=0;q<7;q++){ double target=log(tt[q]); int n=(int)ceil((target-tcur)/dl); double h=(target-tcur)/n; for(int i=0;i<n;i++){ double tm=exp(tcur+(i+0.5)*h); double e=rhoint(tm,g2,1)-Ntail(tm); acc+=0.5*tm*tm*e*h; } tcur=target; double J=Jfun(tt[q]),O=-omint(tt[q]); printf("   %6.3f %11.6f %11.6f %11.6f %11.6f   J/(4cbar)=%.4f\n",tt[q],J,O,(J+O)/4,auv[kind]-acc,J/4/cb(1/tt[q])); } (void)pv;(void)done; }
    fflush(stdout);
  } return 0; }
