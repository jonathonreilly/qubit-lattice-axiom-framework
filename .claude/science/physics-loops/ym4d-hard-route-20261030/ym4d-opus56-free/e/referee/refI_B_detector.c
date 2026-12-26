/* refI test B: the detector of (1258)/(1263) at FINITE Q on free one-particle packets, exact kinematics.
   For a one-particle state the first ordering with unrestricted centre is the manifestly positive number
     I(Q) = (2pi)^2 int du || A(u) psi ||^2 ,   transfer multiplier of A : gh(k'_T - k_T) b(K-K', L'-L),
   b(p,z) = z^{-1} h(pz/Q^2) (end cuts b_0(z/Q), b_inf(z/M) are inactive for these packets once Q is large;
   the lower cut b_0 is included, the upper one is irrelevant because K' >= K'(M) region is empty for K<=2).
   (three-particle intermediate states have K_mid larger than the mean exterior K, so b vanishes on them;
    the reversed order needs mean exterior L >= Q/2: zero for these packets.)
   T_{12} matrix elements, exact in all momenta:
     Maxwell  : <k'e'| :F_{1a}F_2^a: |k e>      (gauge invariant, computed from field strengths)
     scalar   : p'_1 p_2 + p_1 p'_2  - xi-improvement 2 xi q_1 q_2
     Dirac    : (1/4) ubar'(g_1 P_2 + g_2 P_1) u, P=p+p'
   Compare with  c_h * int g^2 a ,  a(y) = int ds <psi|T_nn|psi>, T_nn matrix element at K'=K.
   Transverse frame average: the O(2) average of T_12 is done by the two frames 0 and 45 degrees
   ( T_12 -> (T_11-T_22)/2 ), which integrates the quadratic exactly.
   clang -O2 -o refI_B refI_B_detector.c -lm */
#include <stdio.h>
#include <math.h>
#include <complex.h>
#include <stdlib.h>
#include <string.h>
typedef double complex C;
static void gl(int n,double a,double b,double*x,double*w){
  for(int i=0;i<n;i++){double t=cos(M_PI*(i+0.75)/(n+0.5)),dp=1;
    for(int it=0;it<100;it++){double p0=1,p1=t;for(int k=2;k<=n;k++){double p2=((2*k-1)*t*p1-(k-1)*p0)/k;p0=p1;p1=p2;}
      dp=n*(t*p1-p0)/(t*t-1);double d=p1/dp;t-=d;if(fabs(d)<1e-15)break;}
    x[i]=0.5*(a+b)+0.5*(b-a)*t;w[i]=(b-a)/((1-t*t)*dp*dp);}
}
static double h(double q){if(q<=1||q>=2)return 0;double y=2*q-3;return exp(-1/(1-y*y));}
static double st(double x){ /* smooth step 0->1 on [1/2,1] */
  double y=2*x-1;if(y<=0)return 0;if(y>=1)return 1;double a=exp(-1/y),b=exp(-1/(1-y));return a/(a+b);}
/* four vectors: contravariant (E,1,2,3), mostly plus metric */
typedef struct{double v[4];}V;
static V mom(double K,double x,double y,double m2){ /* K=E-p3, L=E+p3=(pT^2+m2)/K */
  double L=(x*x+y*y+m2)/K;V r={{(K+L)/2,x,y,(L-K)/2}};return r;}
/* polarization with eps_T = unit vector, gauge n.eps=0 where K = -n.k : n=(1,0,0,1): eps^0-eps^3 = 0 */
static void pol(V k,int a,double e[4]){double K=k.v[0]-k.v[3];double d=k.v[1+a]; /* k_T.e_T */
  /* eps^0=eps^3=c : k.eps = -E c + p3 c + k_T.e_T=0 -> c = d/K */
  e[0]=e[3]=d/K;e[1]=(a==0);e[2]=(a==1);}
static void Fs(V k,const double e[4],double F[4][4]){ /* covariant k_mu e_nu - k_nu e_mu */
  double g[4]={-1,1,1,1};for(int m=0;m<4;m++)for(int n=0;n<4;n++)
   F[m][n]=g[m]*k.v[m]*g[n]*e[n]-g[n]*k.v[n]*g[m]*e[m];}
static double Tmax(V k,int a,V kp,int b,const double u[4],const double w[4]){ /* sym T(u,w), u.w=0 */
  double e[4],f[4],F[4][4],G[4][4];pol(k,a,e);pol(kp,b,f);Fs(k,e,F);Fs(kp,f,G);
  double g[4]={-1,1,1,1},s=0;
  for(int c=0;c<4;c++){double Fu=0,Fw=0,Gu=0,Gw=0;for(int m=0;m<4;m++){Fu+=u[m]*F[m][c];Fw+=w[m]*F[m][c];Gu+=u[m]*G[m][c];Gw+=w[m]*G[m][c];}
    s+=g[c]*(Gu*Fw+Gw*Fu);} return s;}
/* Dirac matrices */
static C gam[4][4][4];
static void initg(void){memset(gam,0,sizeof gam);C I_=I;C s[3][2][2]={{{0,1},{1,0}},{{0,-I_},{I_,0}},{{1,0},{0,-1}}};
  /* Dirac rep, metric (+,-,-,-) gammas: g0=diag(1,1,-1,-1), gi=[[0,si],[-si,0]] */
  for(int i=0;i<2;i++){gam[0][i][i]=1;gam[0][i+2][i+2]=-1;}
  for(int k=0;k<3;k++)for(int i=0;i<2;i++)for(int j=0;j<2;j++){gam[k+1][i][j+2]=s[k][i][j];gam[k+1][i+2][j]=-s[k][i][j];}}
static void spin(V p,double m,int s,C u[4]){double E=p.v[0],N=sqrt(E+m);C x[2]={s==0,s==1};
  C sp[2]={p.v[3]*x[0]+(p.v[1]-I*p.v[2])*x[1],(p.v[1]+I*p.v[2])*x[0]-p.v[3]*x[1]};
  u[0]=N*x[0];u[1]=N*x[1];u[2]=sp[0]/N;u[3]=sp[1]/N;}
static C cur(int mu,C up[4],C u[4]){C r=0;for(int i=0;i<4;i++){C t=0;for(int j=0;j<4;j++)t+=gam[mu][i][j]*u[j];r+=conj(up[i])*(i<2?1:-1)*t;}return r;}
/* packet: K in [1,2] bump, transverse gaussians with centre/chirps, two comps */
static C phi(int comp,double K,double x,double y){
  double y0=2*K-3;if(fabs(y0)>=1)return 0;double kb=exp(-1/(1-y0*y0));
  C a=cexp(-((x-0.6)*(x-0.6)+(y+0.2)*(y+0.2))*0.9+I*(0.8*x-0.5*y+0.7*x*y));
  C b=(0.6-0.5*I)*cexp(-((x+0.3)*(x+0.3)+(y-0.5)*(y-0.5))*1.1+I*(-0.4*x+0.3*(x*x-y*y)));
  return kb*(comp==0?a:b);}
/* transverse smear g(y)=exp(-y^2/(2 s^2)) (1+0.4 y1), transform  int g e^{-iqy} */
static const double sg=0.8;
static C gh(double q1,double q2){double s2=sg*sg;double G=2*M_PI*s2*exp(-0.5*s2*(q1*q1+q2*q2));return G*(1-0.4*I*s2*q1);}
static double gx(double a,double b){return exp(-(a*a+b*b)/(2*sg*sg))*(1+0.4*a);}
enum{MAX=0,SCA=1,SCI=2,DIR=3};
static C amp(int th,int fr,V k,int a,V kp,int b,double m,double xi){
  /* frame fr: 0 -> T_12 ; 1 -> (T_11-T_22)/2 */
  if(th==MAX){double e1[4]={0,1,0,0},e2[4]={0,0,1,0};
    if(fr==0)return Tmax(k,a,kp,b,e1,e2);
    double c=M_SQRT1_2,u[4]={0,c,c,0},w[4]={0,-c,c,0};return Tmax(k,a,kp,b,u,w);}
  double *p=k.v,*q=kp.v;
  if(th==SCA||th==SCI){double x=th==SCI?xi:0;double d1=q[1]-p[1],d2=q[2]-p[2];
    if(fr==0)return q[1]*p[2]+p[1]*q[2]+2*x*d1*d2;
    return (-(q[1]*p[1]-q[2]*p[2])-x*(d1*d1-d2*d2));}
  C u[4],up[4];spin(k,m,a,u);spin(kp,m,b,up);C g1=cur(1,up,u),g2=cur(2,up,u);double P1=p[1]+q[1],P2=p[2]+q[2];
  if(fr==0)return 0.5*(g1*P2+g2*P1)*0.5*1.0*1.0;
  return -0.5*(g1*P1-g2*P2)*0.5;}
/* T_nn at K'=K : N=(1,-e3) covariant contraction gives K-components */
static double Tnn(int th,V k,int a,V kp,int b){double K=k.v[0]-k.v[3];
  if(th==MAX)return a==b?2*K*K:0; if(th==DIR)return a==b?2*K*K:0; return 2*K*K;}
int main(void){initg();
  int NK=20,NT=18,NL=48,NP=22;double T=3.2;
  double kx[64],kw[64],tx[64],tw[64],lx[64],lw[64],px[64],pw[64];
  gl(NK,1,2,kx,kw);gl(NT,-T,T,tx,tw);gl(NL,1,2,lx,lw);gl(NP,-6.0,6.0,px,pw);
  double ih=0;{double x[200],w[200];gl(200,1,2,x,w);for(int i=0;i<200;i++)ih+=w[i]*h(x[i])*h(x[i])/x[i];}
  double ch=M_PI/8*ih;printf("c_h=%.10f\n",ch);
  const char*nm[4]={"Maxwell","scalar minimal","scalar improved xi=1/6","Dirac m=0.7"};
  double mass[4]={0,0.5,0.5,0.7};
  for(int th=0;th<4;th++){double m=mass[th];int nc=(th==MAX||th==DIR)?2:1;
    /* right side: int d^2y g^2 a.  One-particle: |psi>=int d^3k/((2pi)^3 2E) psi(k)|k>, d^3k/(2E)=dK d^2k/(2K).
       <k'|T(x)|k> = M e^{i..}; int ds -> 2pi delta(K'-K) with  s conj to K  => a(y)=sum int dK 2pi/((2pi)^3 2K)^2 2K^2 |psi~(K,y)|^2 */
    /* spinor basis: T_nn for Dirac is 2K^2 delta_ab only in the light-front helicity basis; use the exact matrix instead */
    double rhs=0;
    int NY=40;double yx[64],yw[64];gl(NY,-5.5,5.5,yx,yw);
    for(int iK=0;iK<NK;iK++){double K=kx[iK];
      static C tab[64][64][2];
      for(int i=0;i<NY;i++)for(int j=0;j<NY;j++)for(int c=0;c<4;c++){if(c<2)tab[i][j][c]=0;}
      for(int c=0;c<nc;c++){ /* transform in x then y */
        static C mid[64][64];for(int i=0;i<NY;i++)for(int b=0;b<NT;b++){C s=0;for(int a=0;a<NT;a++)s+=tw[a]*phi(c,K,tx[a],tx[b])*cexp(I*yx[i]*tx[a]);mid[i][b]=s;}
        for(int i=0;i<NY;i++)for(int j=0;j<NY;j++){C s=0;for(int b=0;b<NT;b++)s+=tw[b]*mid[i][b]*cexp(I*yx[j]*tx[b]);tab[i][j][c]=s;}}
      double S=0;for(int i=0;i<NY;i++)for(int j=0;j<NY;j++){double g=gx(yx[i],yx[j]);double q=0;for(int c=0;c<nc;c++)q+=creal(tab[i][j][c]*conj(tab[i][j][c]));S+=yw[i]*yw[j]*g*g*q;}
      rhs+=kw[iK]*2*M_PI*pow(1/(pow(2*M_PI,3)*2*K),2)*2*K*K*S;}
    rhs*=1.0;
    printf("%s: int g^2 a = %.8e  c_h*that = %.8e\n",nm[th],rhs,ch*rhs);
    double prev=0;
    for(double Q=4;Q<=300;Q*=2){
      double I0=0;double Q2=Q*Q;
      /* I = (2pi)^2 * 2pi * int dK sum_{k'} | int d^2k/((2pi)^3 2K) gh(k'-k) b(K-K',L'-L) M psi |^2,  dmu(k')=dL' d^2k'/((2pi)^3 2L') */
      for(int iK=0;iK<NK;iK++){double K=kx[iK];
        for(int il=0;il<NL;il++){
          double q0=lx[il];double Lp=q0*Q2/K; /* grid in L' : q0 in (1,2) then widened below */
          /* widen the range: the support in L' shifts by O(1): use map L' = Q2/K*(0.8+1.6*(q0-1)) */
          double lam=0.8+1.6*(q0-1);Lp=lam*Q2/K;double wl=lw[il]*1.6*Q2/K;
          for(int i=0;i<NP;i++)for(int j=0;j<NP;j++){
            double kpx=px[i],kpy=px[j];double Kp=(kpx*kpx+kpy*kpy+m*m)/Lp;if(Kp>=K)continue;
            V kp=mom(Kp,kpx,kpy,m*m);
            C A[2][2]={{0,0},{0,0}};
            for(int a=0;a<NT;a++)for(int b=0;b<NT;b++){
              double kX=tx[a],kY=tx[b];C G=gh(kpx-kX,kpy-kY);if(cabs(G)<1e-9)continue;
              double L=(kX*kX+kY*kY+m*m)/K;double z=Lp-L,p=K-Kp;if(z<=0)continue;
              double bb=h(p*z/Q2)/z*st(z/Q);if(bb==0)continue;
              V k=mom(K,kX,kY,m*m);C w=tw[a]*tw[b]*G*bb;
              for(int c=0;c<nc;c++){C ph=phi(c,K,kX,kY);if(ph==0)continue;
                for(int d=0;d<nc;d++)for(int f=0;f<2;f++)A[d][f]+=w*ph*amp(th,f,k,c,kp,d,m,1.0/6);}}
            double s=0;for(int d=0;d<nc;d++)for(int f=0;f<2;f++)s+=0.5*creal(A[d][f]*conj(A[d][f]));
            I0+=kw[iK]*wl*pw[i]*pw[j]/(pow(2*M_PI,3)*2*Lp)*s*pow(1/(pow(2*M_PI,3)*2*K),2);}}}
      I0*=4*M_PI*M_PI*2*M_PI;
      printf("   Q=%6.1f  I=%.8e  I/(c_h int g^2 a)=%.6f   ratio to previous Q: %.4f\n",Q,I0,I0/(ch*rhs),prev?I0/prev:0);prev=I0;fflush(stdout);}
  }
  return 0;}
