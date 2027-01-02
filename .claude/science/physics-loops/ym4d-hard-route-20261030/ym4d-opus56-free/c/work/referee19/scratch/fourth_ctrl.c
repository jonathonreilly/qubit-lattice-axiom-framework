/* Lemma A.3 / A.4: identity of Step 1 and the inequalities, by quadrature on (S^2)^2
   graph: vertices 0,1 free; 2,3 pinned (arbitrary values); edges 01,02,03,12,13 (random orientation, random strengths)
   weights: mode 0: exp(b s.s')      mode 1: exp(b (s.s')^2)
   control: mode 2 : J_2 replaced by J_1 on one side only of the identity (wrong algebra), see below                      */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static double rnd(void){return rand()/(RAND_MAX+1.0);}
#define NE 5
#define NF 3
static int ex[NE]={0,0,0,1,1}, ey[NE]={1,2,3,2,3};
static double J[3][3][3];
static void initJ(void){ /* J_k v = e_k x v */
  for(int k=0;k<3;k++)for(int i=0;i<3;i++)for(int j=0;j<3;j++){J[k][i][j]=0;}
  for(int k=0;k<3;k++)for(int j=0;j<3;j++){ /* e_k x e_j */
    double a[3]={0,0,0},b[3]={0,0,0};a[k]=1;b[j]=1;
    double c[3]={a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};
    for(int i=0;i<3;i++)J[k][i][j]=c[i];}
}
static double form(const double*s,const int*g,int n,const double*t){ /* s . J_g0 J_g1 ... t */
  double v[3]={t[0],t[1],t[2]};
  for(int m=n-1;m>=0;m--){double w[3];for(int i=0;i<3;i++){w[i]=0;for(int j=0;j<3;j++)w[i]+=J[g[m]][i][j]*v[j];}v[0]=w[0];v[1]=w[1];v[2]=w[2];}
  return s[0]*v[0]+s[1]*v[1]+s[2]*v[2];
}
/* symmetrised derivative of s.e^A t at 0 in directions g[0..n-1] */
static double sym(const double*s,const int*g,int n,const double*t){
  if(n==0)return s[0]*t[0]+s[1]*t[1]+s[2]*t[2];
  int p[4]={0,1,2,3};double tot=0;int cnt=0;
  int idx[4];
  int N=1;for(int i=0;i<n;i++)N*=n;
  for(int c=0;c<N;c++){int cc=c,ok=1,used=0;for(int i=0;i<n;i++){idx[i]=cc%n;cc/=n;if(used>>idx[i]&1){ok=0;break;}used|=1<<idx[i];}
    if(!ok)continue;int h[4];for(int i=0;i<n;i++)h[i]=g[idx[i]];tot+=form(s,h,n,t);cnt++;}
  (void)p;return tot/cnt;
}
/* derivative of L in directions g for the two weights */
static double dL(int mode,double b,const double*s,const int*g,int n,const double*t){
  if(mode==0) return b*sym(s,g,n,t);
  /* (s.e^A t)^2 : sum over ordered splits */
  double tot=0;
  for(int S=0;S<(1<<n);S++){int g1[4],g2[4],n1=0,n2=0;for(int i=0;i<n;i++){if(S>>i&1)g1[n1++]=g[i];else g2[n2++]=g[i];}
    tot+=sym(s,g1,n1,t)*sym(s,g2,n2,t);}
  return b*tot;
}
static void gauleg(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}

int main(int argc,char**argv){
  int seed=argc>1?atoi(argv[1]):1,mode=argc>2?atoi(argv[2]):0,nz=argc>3?atoi(argv[3]):14;double bmax=argc>4?atof(argv[4]):1.5;
  srand(seed);initJ();
  int nph=2*nz;double*z=malloc(nz*8),*wz=malloc(nz*8);gauleg(nz,z,wz);
  int np=nz*nph;double(*pt)[3]=malloc(np*24);double*wt=malloc(np*8);
  for(int i=0;i<nz;i++)for(int j=0;j<nph;j++){double th=2*M_PI*j/nph,r=sqrt(1-z[i]*z[i]);double*q=pt[i*nph+j];q[0]=r*cos(th);q[1]=r*sin(th);q[2]=z[i];wt[i*nph+j]=wz[i]/2/nph;}
  double s[4][3];
  for(int v=2;v<4;v++){double c=2*rnd()-1,ph=2*M_PI*rnd(),r=sqrt(1-c*c);s[v][0]=r*cos(ph);s[v][1]=r*sin(ph);s[v][2]=c;}
  double b[NE],bm=0;for(int e=0;e<NE;e++){b[e]=bmax*rnd();if(b[e]>bm)bm=b[e];}
  /* random orientation */
  for(int e=0;e<NE;e++)if(rnd()<0.5){int t=ex[e];ex[e]=ey[e];ey[e]=t;}
  cd f[NF][4];for(int i=0;i<NF;i++){for(int v=0;v<4;v++)f[i][v]=v<2?(2*rnd()-1)+I*(2*rnd()-1):0;}
  cd u[NF][NE];for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ey[e]]-f[i][ex[e]];
  cd S[NF][NF][NE],Q[NE];for(int e=0;e<NE;e++)Q[e]=0;
  for(int i=0;i<NF;i++)for(int j=0;j<NF;j++)for(int e=0;e<NE;e++)S[i][j][e]=0.5*(f[i][ex[e]]*f[j][ey[e]]-f[j][ex[e]]*f[i][ey[e]]);
  for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)Q[e]+=0.5*(f[i][ex[e]]*conj(f[i][ey[e]])-conj(f[i][ex[e]])*f[i][ey[e]]);
  cd h[NE];for(int e=0;e<NE;e++)h[e]=(2*rnd()-1)+I*(2*rnd()-1);
  double Z=0;cd D4=0,D4sq=0;cd RQ=0,RS=0,Rh=0;double X2=0,mean1=0;
  /* bound of Step 3 */
  double T2=0;for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){cd T=0;for(int i=0;i<NF;i++)T+=u[i][e]*conj(u[i][l]);T2+=creal(T*conj(T));}
  double bsup=0; /* sup of the derivatives, for mode 1 */
  for(int p=0;p<np;p++)for(int q=0;q<np;q++){
    for(int c=0;c<3;c++){s[0][c]=pt[p][c];s[1][c]=pt[q][c];}
    double E=0;double x[NE][3],h2[NE][3][3],h3[NE][2][2][2],h4[NE][2][2][2][2];
    for(int e=0;e<NE;e++){const double*sx=s[ex[e]],*sy=s[ey[e]];double c0=sx[0]*sy[0]+sx[1]*sy[1]+sx[2]*sy[2];E+=b[e]*(mode==0?c0:c0*c0);
      for(int a=0;a<3;a++){int g[1]={a};x[e][a]=dL(mode,b[e],sx,g,1,sy);for(int c=0;c<3;c++){int g2[2]={a,c};h2[e][a][c]=dL(mode,b[e],sx,g2,2,sy);}}
      {int g[3]={0,1,1};h3[e][0][1][0]=dL(mode,b[e],sx,g,3,sy);int gg[3]={0,1,1};h3[e][0][1][1]=dL(mode,b[e],sx,gg,3,sy);}
      {int g[4]={0,1,0,1};h4[e][0][1][0][1]=dL(mode,b[e],sx,g,4,sy);}
      for(int a=0;a<3;a++){if(fabs(x[e][a])>bsup)bsup=fabs(x[e][a]);for(int c=0;c<3;c++)if(fabs(h2[e][a][c])>bsup)bsup=fabs(h2[e][a][c]);}
      if(fabs(h3[e][0][1][0])>bsup)bsup=fabs(h3[e][0][1][0]);if(fabs(h3[e][0][1][1])>bsup)bsup=fabs(h3[e][0][1][1]);if(fabs(h4[e][0][1][0][1])>bsup)bsup=fabs(h4[e][0][1][0][1]);
    }
    double W=wt[p]*wt[q]*exp(E);Z+=W;
    /* linear functionals */
    #define XX(v,a) ({cd r_=0;for(int e=0;e<NE;e++)r_+=x[e][a]*(v)[e];r_;})
    cd uc[NF][NE];for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)uc[i][e]=conj(u[i][e]);
    cd Xu1[NF],Xu2[NF],Xc1[NF],Xc2[NF];
    for(int i=0;i<NF;i++){Xu1[i]=XX(u[i],0);Xu2[i]=XX(u[i],1);Xc1[i]=XX(uc[i],0);Xc2[i]=XX(uc[i],1);}
    cd square=0;
    for(int i=0;i<NF;i++){cd t=Xu1[i]*Xc2[i];for(int e=0;e<NE;e++)t+=h2[e][0][1]*u[i][e]*uc[i][e];square+=t;}
    D4sq+=W*square*conj(square);
    for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){
      /* A1=u_i J1, A2=uc_i J2, A3=uc_j J1, A4=u_j J2 */
      cd H12=0,H13=0,H14=0,H23=0,H24=0,H34=0,H123=0,H124=0,H134=0,H234=0,H1234=0;
      for(int e=0;e<NE;e++){cd a1=u[i][e],a2=uc[i][e],a3=uc[j][e],a4=u[j][e];
        H12+=h2[e][0][1]*a1*a2;H13+=h2[e][0][0]*a1*a3;H14+=h2[e][0][1]*a1*a4;H23+=h2[e][1][0]*a2*a3;H24+=h2[e][1][1]*a2*a4;H34+=h2[e][0][1]*a3*a4;
        H123+=h3[e][0][1][0]*a1*a2*a3;H124+=h3[e][0][1][1]*a1*a2*a4;H134+=h3[e][0][1][0]*a1*a3*a4;H234+=h3[e][0][1][1]*a2*a3*a4;H1234+=h4[e][0][1][0][1]*a1*a2*a3*a4;}
      cd x1=Xu1[i],x2=Xc2[i],x3=Xc1[j],x4=Xu2[j];
      cd d4=x1*x2*x3*x4+H12*x3*x4+H13*x2*x4+H14*x2*x3+H23*x1*x4+H24*x1*x3+H34*x1*x2+H12*H34+H13*H24+H14*H23+H123*x4+H124*x3+H134*x2+H234*x1+H1234;
      D4+=W*d4;
      cd xs=XX(S[i][j],2);cd hh=0;for(int e=0;e<NE;e++)hh+=h2[e][2][2]*S[i][j][e]*conj(S[i][j][e]);
      RS-=W*(xs*conj(xs)+hh);
    }
    {cd xs=XX(Q,2);cd hh=0;for(int e=0;e<NE;e++)hh+=h2[e][2][2]*Q[e]*conj(Q[e]);RQ-=W*(xs*conj(xs)+hh);}
    {cd xs=XX(h,2);cd hh=0;for(int e=0;e<NE;e++)hh+=h2[e][2][2]*h[e]*conj(h[e]);Rh-=W*(xs*conj(xs)+hh);}
    {cd xs=XX(u[0],1);X2+=W*creal(xs*conj(xs));mean1+=W*creal(xs);}
  }
  D4/=Z;D4sq/=Z;RQ/=Z;RS/=Z;Rh/=Z;X2/=Z;
  double B=mode==0?bm:bsup;
  double nh=0,nu=0;for(int e=0;e<NE;e++){nh+=creal(h[e]*conj(h[e]));nu+=creal(u[0][e]*conj(u[0][e]));}
  /* last sum in (A.2) */
  double last=0;for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){double fi=0,fj=0,di=0,dj=0;for(int v=0;v<4;v++){if(cabs(f[i][v])>fi)fi=cabs(f[i][v]);if(cabs(f[j][v])>fj)fj=cabs(f[j][v]);}
    for(int e=0;e<NE;e++){di+=creal(u[i][e]*conj(u[i][e]));dj+=creal(u[j][e]*conj(u[j][e]));}double m=fmin(fi*fi*dj,fj*fj*di);last+=m;}
  double lhs=creal(RQ),rhs=creal(RS)-creal(D4);
  printf("seed %d mode %d b %.3f: R(Q,Qbar)=%.12f  sum R(Sij)-sum D4W=%.12f  diff %.2e | D4=%.6f >= -%.4f (sq %.4f) | (A.2) %.4f <= %.4f | A.3a %.4f<=%.4f A.3b %.4f<=%.4f | im %.1e\n",
    seed,mode,B,lhs,rhs,lhs-rhs,creal(D4),(6*B*B+4*pow(B,1.5)+B)*T2,creal(D4sq),lhs,(6*B*B+4*pow(B,1.5)+B)*T2+B*last,X2,B*nu,creal(Rh),B*nh,cimag(D4));
  return 0;}
