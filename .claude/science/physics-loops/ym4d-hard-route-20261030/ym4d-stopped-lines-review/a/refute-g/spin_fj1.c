/* (FJ.1) and (FI.1)/(FH.2) in free MASSIVE theories with spin: scalar, Dirac, Proca.
   All helicity transitions are present here, and there is no scale invariance.
   Two-particle light-front states: x, kappa, light-front helicities. The null energy operator acts as
      E(q) psi (x,kappa) = x psi(x,kappa-(1-x)q) + (1-x) psi(x,kappa+x q),  helicities unchanged.
   Amplitude of the stress: psi_A = sum_ab A_ab T_ab(p1,l1;p2,l2)/s in the rest frame, third axis with x = 1/2 - k_z/M.
   Also checks the closed densities used in point2.py:
      scalar (1-z)^(5/2),  Dirac (1-z)^(3/2)(6+4z),  Proca (1-z)^(1/2)(13+14z+3z^2),   z=4m^2/s.            */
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
/* density sum over spins of |T_A|^2 for a unit tensor, sphere average, relative to the massless scalar value */
static double density(double y){ double kk=sqrt(y*y/4-m*m); cd B[3][3]; double S=0; Amp A;
  for(int j=0;j<1;j++){ basis(2,B); for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np; amp(kk*sn*cos(ph),kk*sn*sin(ph),x,&A);
     for(int l=0;l<A.n;l++){ cd v=ct(B,A.t[l]); S+=gw[a]/2/np*creal(v*conj(v)); } } } }
  return S*sqrt(1-4*m*m/(y*y)); }
static void column(double Q,double R,double y,cd out[3]){ /* E_{i2}(Q) f_R at output mass y, i=0,1,2 */
  double kk=sqrt(y*y/4-m*m); cd B[3][3][3]; for(int i=0;i<3;i++)basis(i,B[i]); cd S[3]={0,0,0}; double N[3]={0,0,0}; Amp O,A1,A2;
  for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np,kx=kk*sn*cos(ph),ky=kk*sn*sin(ph);
     amp(kx,ky,x,&O); amp(kx-(1-x)*Q,ky,x,&A1); amp(kx+x*Q,ky,x,&A2); double w=gw[a]/2/np;
     for(int l=0;l<O.n;l++){ cd chi=x*ct(B[2],A1.t[l])*fR(A1.M,R)+(1-x)*ct(B[2],A2.t[l])*fR(A2.M,R);
        for(int i=0;i<3;i++){ cd o=ct(B[i],O.t[l]); S[i]+=w*conj(o)*chi; N[i]+=w*creal(o*conj(o)); } } } }
  for(int i=0;i<3;i++) out[i]=S[i]/N[i]; }
static cd U(double Q,double R,double y,int sg){ cd o[3]; column(Q,R,y,o); return o[2]+sg*y/Q*o[1]+y*y/(sqrt(6.)*Q*Q)*o[0]; }
/* full matrix version */
typedef struct{cd a[3][3];} M3;
static M3 EF(double y,double qx,double qy,double rx,double ry){ double kk=sqrt(y*y/4-m*m); M3 W; memset(&W,0,sizeof W); Amp O,A[2]; double N=0; cd B[3][3]; basis(2,B);
  for(int a=0;a<nx;a++){ double c=gx[a],sn=sqrt(1-c*c),x=0.5-kk*c/y; for(int b=0;b<np;b++){ double ph=2*M_PI*(b+0.5)/np,kx=kk*sn*cos(ph),ky=kk*sn*sin(ph); double w=gw[a]/2/np;
     amp(kx,ky,x,&O); amp(kx-(1-x)*qx,ky-(1-x)*qy,x,&A[0]); amp(kx+x*qx,ky+x*qy,x,&A[1]);
     for(int l=0;l<O.n;l++){ cd chi=0; for(int h=0;h<2;h++){ double M=A[h].M,D=M*M+rx*rx+ry*ry,v[3]={rx,ry,M}; cd F[3][3]; for(int i=0;i<3;i++)for(int j=0;j<3;j++)F[i][j]=4*M*M*(v[i]*v[j]/D-(i==2&&j==2)); chi+=(h?1-x:x)*ct(F,A[h].t[l]); }
        cd tr=(O.t[l][0][0]+O.t[l][1][1]+O.t[l][2][2])/3; for(int i=0;i<3;i++)for(int j=0;j<3;j++) W.a[i][j]+=w*conj(O.t[l][i][j]-(i==j)*tr)*chi; cd o=ct(B,O.t[l]); N+=w*creal(o*conj(o)); } } }
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)W.a[i][j]/=N; return W; }
static M3 mul(M3 A,M3 B){M3 C;for(int i=0;i<3;i++)for(int j=0;j<3;j++){C.a[i][j]=0;for(int k=0;k<3;k++)C.a[i][j]+=A.a[i][k]*B.a[k][j];}return C;}
static void GG(double y,double qx,double qy,double rx,double ry,M3*L,M3*R){ double l[3]={qx+rx,qy+ry,y},D=l[0]*l[0]+l[1]*l[1]+y*y; M3 P; for(int i=0;i<3;i++)for(int j=0;j<3;j++)P.a[i][j]=D*(i==j)-2*l[i]*l[j]; *L=mul(P,EF(y,qx,qy,rx,ry)); *R=mul(EF(y,rx,ry,qx,qy),P); }
static double binom(int n,int k){double b=1;for(int i=1;i<=k;i++)b=b*(n-k+i)/i;return b;}
int main(void){ gam(); const char*nm[3]={"scalar","Dirac","Proca"}; leg(60); np=48;
  printf("densities, numerical / closed form (massless scalar = 1)\n");
  for(kind=0;kind<3;kind++) for(int t=0;t<3;t++){ m=(double[]){0.05,0.3,0.45}[t]; double y=1,z=4*m*m/(y*y),w=1-z; int k0=kind; double d=density(y);
     static double unit=0; if(unit==0){ /* unit: massless scalar */ double sm=m; m=0; unit=density(y); m=sm; }
     double cl=k0==0?pow(w,2.5):k0==1?pow(w,1.5)*(6+4*z):sqrt(w)*(13+14*z+3*z*z); printf("  %-6s z=%.4f  %.10f  %.10f\n",nm[k0],z,d/unit,cl); }
  leg(300); np=300; double qr[3][2]={{0.7,1.9},{0.3,2.5},{1.3,4.0}};
  printf("(FJ.1): U_Q f_R and U_R f_Q at output mass y=1; last column: same with the sign of the E_12 term flipped\n");
  for(kind=0;kind<3;kind++) for(int t=0;t<2;t++){ m=(double[]){0.1,0.35}[t]; for(int l=0;l<3;l++){ double Q=qr[l][0],R=qr[l][1]; cd a=U(Q,R,1,1),b=U(R,Q,1,1),c=U(Q,R,1,-1),d=U(R,Q,1,-1);
      printf("  %-6s m=%.2f Q=%.1f R=%.1f  %.12f %.12f diff %.1e | flipped %.4f %.4f\n",nm[kind],m,Q,R,creal(a),creal(b),cabs(a-b),creal(c),creal(d)); fflush(stdout);} }
  leg(80); np=96; double u[2]={0.6,0.35},r0[2]={0.35,-0.8}; double qs[3][2]={{0,0},{0.4,0.3},{1.1,-0.5}};
  printf("(FH.2)/(FI.1): order-n differences in r at fixed q; norm of LHS alone, RHS alone, and of LHS-RHS; e..ebar entry and full matrix\n");
  for(kind=1;kind<3;kind++){ m=0.3; for(int iq=0;iq<3;iq++){ int N=6; M3 L[8],R[8]; for(int t=0;t<=N;t++)GG(1.0,qs[iq][0],qs[iq][1],r0[0]+(t-N/2.)*u[0],r0[1]+(t-N/2.)*u[1],&L[t],&R[t]);
      printf(" %s q=(%.1f,%.1f)\n",nm[kind],qs[iq][0],qs[iq][1]);
      for(int n=0;n<=N;n++){ double fl=0,fr=0,fd=0; cd ee=0,el=0; cd e[3]={1,I,0},eb[3]={1,-I,0}; for(int i=0;i<3;i++)for(int j=0;j<3;j++){ cd c=0,d=0; for(int k=0;k<=n;k++){ double s=((n-k)&1?-1:1)*binom(n,k); c+=s*L[k].a[i][j]; d+=s*R[k].a[i][j]; } fl+=creal(c*conj(c)); fr+=creal(d*conj(d)); fd+=creal((c-d)*conj(c-d)); ee+=e[i]*(c-d)*eb[j]; el+=e[i]*c*eb[j]; }
        printf("   n=%d  matrix %.2e %.2e diff %.2e | e..ebar LHS %.2e diff %.2e\n",n,sqrt(fl),sqrt(fr),sqrt(fd),cabs(el),cabs(ee)); fflush(stdout);} } }
  return 0; }
