/* independent test of (A.2)'s four-point identity and of inequality (A.1), O(3) spins, small graph, arbitrary pins, signed couplings.
   free sites 0,1 ; pinned 2,3,4. quadrature on S^2 x S^2. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
#define NE 6
#define NV 5
static int ex[NE]={0,2,1,3,4,0}, ey[NE]={1,0,3,0,1,1}; /* edges oriented x->y ; 0-1 twice (multi-edge) */
static double J[NE];
static double pin[NV][3];
static double G[3][3][3]; /* generators e_i x */
static double rnd(){return 2.0*rand()/RAND_MAX-1.0;}
#define NZ 14
#define NP 26
static double qz[NZ],qw[NZ];
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static void mm(double A[3][3],double B[3][3],double C[3][3]){double t[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++){t[i][j]=0;for(int k=0;k<3;k++)t[i][j]+=A[i][k]*B[k][j];}memcpy(C,t,sizeof t);}
/* symmetrised products for a list of generator indices */
static void symp(int k,int*g,double R[3][3]){ int p[4]; memset(R,0,9*sizeof(double)); int cnt=0; int idx[4];
  int tot=1; for(int i=0;i<k;i++)tot*=k;
  for(int c=0;c<tot;c++){int cc=c,ok=1;for(int i=0;i<k;i++){idx[i]=cc%k;cc/=k;}for(int i=0;i<k&&ok;i++)for(int j=i+1;j<k;j++)if(idx[i]==idx[j])ok=0; if(!ok)continue; cnt++;
    double M[3][3]={{1,0,0},{0,1,0},{0,0,1}}; for(int i=0;i<k;i++)mm(M,G[g[idx[i]]],M);
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)R[i][j]+=M[i][j];}
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)R[i][j]/=cnt; (void)p;}
static double SA[3][3],SB[3][3],SC[3][3],SAA[3][3],SAB[3][3],SBB[3][3],SCC[3][3],SAAB[3][3],SABB[3][3],SAABB[3][3];
static double bil(double*s,double M[3][3],double*t){double r=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r+=s[i]*M[i][j]*t[j];return r;}
#define NF 3
static cd f[NF][NV];
int main(){
  gl(NZ,qz,qw);
  memset(G,0,sizeof G);
  for(int a=0;a<3;a++)for(int j=0;j<3;j++){double e[3]={0,0,0},v[3]={0,0,0};e[a]=1;v[j]=1;double c[3]={e[1]*v[2]-e[2]*v[1],e[2]*v[0]-e[0]*v[2],e[0]*v[1]-e[1]*v[0]};for(int i=0;i<3;i++)G[a][i][j]=c[i];}
  int ga[1]={0},gb[1]={1},gc[1]={2},gaa[2]={0,0},gab[2]={0,1},gbb[2]={1,1},gcc[2]={2,2},gaab[3]={0,0,1},gabb[3]={0,1,1},gaabb[4]={0,0,1,1};
  symp(1,ga,SA);symp(1,gb,SB);symp(1,gc,SC);symp(2,gaa,SAA);symp(2,gab,SAB);symp(2,gbb,SBB);symp(2,gcc,SCC);symp(3,gaab,SAAB);symp(3,gabb,SABB);symp(4,gaabb,SAABB);
  for(int trial=0;trial<6;trial++){ srand(100+trial);
    double bh=0; for(int e=0;e<NE;e++){J[e]=1.5*rnd(); if(fabs(J[e])>bh)bh=fabs(J[e]);}
    for(int v=2;v<NV;v++){double n=0;for(int i=0;i<3;i++){pin[v][i]=rnd();n+=pin[v][i]*pin[v][i];}n=sqrt(n);for(int i=0;i<3;i++)pin[v][i]/=n;}
    for(int i=0;i<NF;i++)for(int v=0;v<NV;v++)f[i][v]= v<2? rnd()+I*rnd():0;
    cd u[NF][NE]; for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ey[e]]-f[i][ex[e]];
    cd Q[NE]; for(int e=0;e<NE;e++){Q[e]=0;for(int i=0;i<NF;i++)Q[e]+=0.5*(f[i][ex[e]]*conj(f[i][ey[e]])-conj(f[i][ex[e]])*f[i][ey[e]]);}
    double Z=0; cd RQ=0,RS=0,D4=0; double sq=0;
    for(int i1=0;i1<NZ;i1++)for(int j1=0;j1<NP;j1++)for(int i2=0;i2<NZ;i2++)for(int j2=0;j2<NP;j2++){
      double s[NV][3]; double r=sqrt(1-qz[i1]*qz[i1]),ph=2*M_PI*j1/NP; s[0][0]=r*cos(ph);s[0][1]=r*sin(ph);s[0][2]=qz[i1];
      r=sqrt(1-qz[i2]*qz[i2]);ph=2*M_PI*(j2+0.5)/NP; s[1][0]=r*cos(ph);s[1][1]=r*sin(ph);s[1][2]=qz[i2];
      for(int v=2;v<NV;v++)memcpy(s[v],pin[v],24);
      double en=0; for(int e=0;e<NE;e++)en+=J[e]*(s[ex[e]][0]*s[ey[e]][0]+s[ex[e]][1]*s[ey[e]][1]+s[ex[e]][2]*s[ey[e]][2]);
      double w=qw[i1]*qw[i2]*exp(en); Z+=w;
      double ja[NE],jb[NE],jc[NE],jaa[NE],jab[NE],jbb[NE],jcc[NE],jaab[NE],jabb[NE],jaabb[NE];
      for(int e=0;e<NE;e++){double*x=s[ex[e]],*y=s[ey[e]];ja[e]=J[e]*bil(x,SA,y);jb[e]=J[e]*bil(x,SB,y);jc[e]=J[e]*bil(x,SC,y);jaa[e]=J[e]*bil(x,SAA,y);jab[e]=J[e]*bil(x,SAB,y);jbb[e]=J[e]*bil(x,SBB,y);jcc[e]=J[e]*bil(x,SCC,y);jaab[e]=J[e]*bil(x,SAAB,y);jabb[e]=J[e]*bil(x,SABB,y);jaabb[e]=J[e]*bil(x,SAABB,y);}
      /* R(h,h') = -<H2(hc,h'c)+Xc(h)Xc(h')> */
      cd xq=0,xqs=0,h2=0; for(int e=0;e<NE;e++){xq+=Q[e]*jc[e];xqs+=conj(Q[e])*jc[e];h2+=Q[e]*conj(Q[e])*jcc[e];}
      RQ+=-w*(h2+xq*xqs);
      for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){
        cd x1=0,x2=0,hh=0; cd S;
        for(int e=0;e<NE;e++){S=0.5*(f[i][ex[e]]*f[j][ey[e]]-f[j][ex[e]]*f[i][ey[e]]);x1+=S*jc[e];x2+=conj(S)*jc[e];hh+=S*conj(S)*jcc[e];}
        RS+=-w*(hh+x1*x2);
        /* D4W(u_i a, u_i* b, u_j* a, u_j b): slots 1=a:u_i 2=b:u_i* 3=a:u_j* 4=b:u_j */
        cd h[4][NE]; for(int e=0;e<NE;e++){h[0][e]=u[i][e];h[1][e]=conj(u[i][e]);h[2][e]=conj(u[j][e]);h[3][e]=u[j][e];}
        cd X1=0,X2=0,X3=0,X4=0,H12=0,H13=0,H14=0,H23=0,H24=0,H34=0,H123=0,H124=0,H134=0,H234=0,H1234=0;
        for(int e=0;e<NE;e++){X1+=h[0][e]*ja[e];X2+=h[1][e]*jb[e];X3+=h[2][e]*ja[e];X4+=h[3][e]*jb[e];
          H12+=h[0][e]*h[1][e]*jab[e];H13+=h[0][e]*h[2][e]*jaa[e];H14+=h[0][e]*h[3][e]*jab[e];H23+=h[1][e]*h[2][e]*jab[e];H24+=h[1][e]*h[3][e]*jbb[e];H34+=h[2][e]*h[3][e]*jab[e];
          H123+=h[0][e]*h[1][e]*h[2][e]*jaab[e];H124+=h[0][e]*h[1][e]*h[3][e]*jabb[e];H134+=h[0][e]*h[2][e]*h[3][e]*jaab[e];H234+=h[1][e]*h[2][e]*h[3][e]*jabb[e];H1234+=h[0][e]*h[1][e]*h[2][e]*h[3][e]*jaabb[e];}
        D4+=w*(X1*X2*X3*X4+H12*X3*X4+H13*X2*X4+H14*X2*X3+H23*X1*X4+H24*X1*X3+H34*X1*X2+H12*H34+H13*H24+H14*H23+H123*X4+H124*X3+H134*X2+H234*X1+H1234);
      }
    }
    RQ/=Z;RS/=Z;D4/=Z;
    /* right side of (A.1) */
    double T2=0; for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){cd t=0;for(int i=0;i<NF;i++)t+=u[i][e]*conj(u[i][l]);T2+=creal(t*conj(t));}
    double mins=0; double nu[NF],nf[NF];for(int i=0;i<NF;i++){nu[i]=0;nf[i]=0;for(int e=0;e<NE;e++)nu[i]+=creal(u[i][e]*conj(u[i][e]));for(int v=0;v<NV;v++)if(cabs(f[i][v])>nf[i])nf[i]=cabs(f[i][v]);}
    for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){double A=nf[i]*nf[i]*nu[j],B=nf[j]*nf[j]*nu[i];mins+=A<B?A:B;}
    double rhs=(6*bh*bh+4*pow(bh,1.5)+bh)*T2+bh*mins;
    printf("trial %d: R(Q,Q*)=%.10f %+.1ei   sumR(Sij)-sumD4W=%.10f   diff %.2e   rhs(A.1)=%.3f\n",trial,creal(RQ),cimag(RQ),creal(RS-D4),cabs(RQ-RS+D4),rhs);
  }
  return 0;
}
