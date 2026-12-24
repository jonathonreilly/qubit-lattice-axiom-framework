/* Referee test of Lemma A.1, identity (A.2), the 15 set partitions and inequality (A.1).
   Spins in S^2 (G=SU(2) acts through SO(3), a,b,c = cross products with e1,e2,e3).
   2 free sites, 4 pinned sites with arbitrary pins, couplings of BOTH signs (frustrated).
   ns = number of spins per site (1 or 2). ns=2 has a rho_0 which is invariant under one-site rotation but not trivial. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
#define NE 7
#define NS 6
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,z1;do{double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static void act(int g,const double*v,double*o){ /* e_g x v */
  double t[3];int a=(g+1)%3,b=(g+2)%3; t[g]=0; t[a]=-v[b]; t[b]=v[a]; memcpy(o,t,sizeof t);}
static int perm4[24][4],nperm4;
static double der(int k,const int*g,const double*sx,const double*sy){ /* symmetrised derivative of sx.exp(sum t_i g_i) sy */
  double tot=0;int cnt=0;int idx[4];
  int f=1;for(int i=2;i<=k;i++)f*=i;
  for(int p=0;p<24;p++){int ok=1;for(int i=k;i<4;i++)if(perm4[p][i]!=i)ok=0;if(!ok)continue;
    double v[3]={sy[0],sy[1],sy[2]};for(int i=k-1;i>=0;i--)act(g[perm4[p][i]],v,v);
    tot+=sx[0]*v[0]+sx[1]*v[1]+sx[2]*v[2];cnt++;}
  (void)idx; if(cnt!=f){printf("perm error\n");exit(1);} return tot/cnt;}
int main(int argc,char**argv){
  int ns=argc>1?atoi(argv[1]):1,nz=argc>2?atoi(argv[2]):16,seed=argc>3?atoi(argv[3]):1;double bmax=argc>4?atof(argv[4]):1.5;
  srand48(seed);
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++)if(a!=b&&a!=c&&a!=d&&b!=c&&b!=d&&c!=d){int q[4]={a,b,c,d};memcpy(perm4[nperm4++],q,sizeof q);}
  int nph=2*nz,np=nz*nph;double *gx=malloc(nz*8),*gw=malloc(nz*8);gl(nz,gx,gw);
  double (*pt)[3]=malloc(np*24),*pw=malloc(np*8);int c=0;
  for(int i=0;i<nz;i++)for(int j=0;j<nph;j++){double ph=2*M_PI*(j+0.3)/nph,s=sqrt(1-gx[i]*gx[i]);pt[c][0]=s*cos(ph);pt[c][1]=s*sin(ph);pt[c][2]=gx[i];pw[c]=gw[i]/2/nph;c++;}
  /* edges (oriented x->y): 0,1 free ; 2..5 pins */
  int ex[NE]={0,0,2,1,1,3,4},ey[NE]={1,1,0,3,4,0,5};
  /* note: a double edge 0-1, edges in both orientations relative to pins, one pin-pin edge */
  double be[NE][2];for(int e=0;e<NE;e++)for(int s=0;s<2;s++)be[e][s]=bmax*(2*drand48()-1);
  double sg[NS][2][3];for(int v=0;v<NS;v++)for(int s=0;s<2;s++){double z=2*drand48()-1,ph=2*M_PI*drand48(),r=sqrt(1-z*z);sg[v][s][0]=r*cos(ph);sg[v][s][1]=r*sin(ph);sg[v][s][2]=z;}
  double lam=0.7,mu=-0.9;
  enum{NF=3};cd f[NF][NS];memset(f,0,sizeof f);for(int i=0;i<NF;i++)for(int v=0;v<2;v++)f[i][v]=(2*drand48()-1)+I*(2*drand48()-1);
  cd u[NF][NE];for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ey[e]]-f[i][ex[e]];
  cd S[NF][NF][NE],Si[NF][NE],Q[NE];memset(Q,0,sizeof Q);
  for(int i=0;i<NF;i++)for(int e=0;e<NE;e++){for(int j=0;j<NF;j++)S[i][j][e]=0.5*(f[i][ex[e]]*f[j][ey[e]]-f[j][ex[e]]*f[i][ey[e]]);
    Si[i][e]=0.5*(f[i][ex[e]]*conj(f[i][ey[e]])-conj(f[i][ex[e]])*f[i][ey[e]]);Q[e]+=Si[i][e];}
  /* accumulators */
  double Z=0;cd D4=0,D4part[15];memset(D4part,0,sizeof D4part);
  cd H2cc[NE],XX[NE][NE];memset(H2cc,0,sizeof H2cc);memset(XX,0,sizeof XX);double XgXg[3][NE][NE];memset(XgXg,0,sizeof XgXg);double H2gg[3][NE];memset(H2gg,0,sizeof H2gg);
  double Jmax=0;
  long nx=ns==1?np:(long)np*np;
  for(long A=0;A<nx;A++)for(long B=0;B<nx;B++){
    double w;
    if(ns==1){memcpy(sg[0][0],pt[A],24);memcpy(sg[1][0],pt[B],24);w=pw[A]*pw[B];}
    else{memcpy(sg[0][0],pt[A/np],24);memcpy(sg[0][1],pt[A%np],24);memcpy(sg[1][0],pt[B/np],24);memcpy(sg[1][1],pt[B%np],24);w=pw[A/np]*pw[A%np]*pw[B/np]*pw[B%np];
      double d0=0,d1=0;for(int k=0;k<3;k++){d0+=sg[0][0][k]*sg[0][1][k];d1+=sg[1][0][k]*sg[1][1][k];}w*=exp(lam*d0*d0+mu*d1);}
    double en=0;for(int e=0;e<NE;e++)for(int s=0;s<ns;s++){const double*p=sg[ex[e]][s],*q=sg[ey[e]][s];en+=be[e][s]*(p[0]*q[0]+p[1]*q[1]+p[2]*q[2]);}
    w*=exp(en+0.5*sg[0][0][2]);Z+=w;
    double J1[NE][3],J2[NE][3][3],J3aba[NE],J3abb[NE],J4[NE];
    memset(J1,0,sizeof J1);memset(J2,0,sizeof J2);memset(J3aba,0,sizeof J3aba);memset(J3abb,0,sizeof J3abb);memset(J4,0,sizeof J4);
    for(int e=0;e<NE;e++)for(int s=0;s<ns;s++){const double*p=sg[ex[e]][s],*q=sg[ey[e]][s];
      for(int g=0;g<3;g++){J1[e][g]+=be[e][s]*der(1,&g,p,q);for(int h=g;h<3;h++){int gg[2]={g,h};double v=be[e][s]*der(2,gg,p,q);J2[e][g][h]+=v;if(h!=g)J2[e][h][g]+=v;}}
      int g3[3]={0,1,0},g3b[3]={0,1,1},g4[4]={0,1,0,1};J3aba[e]+=be[e][s]*der(3,g3,p,q);J3abb[e]+=be[e][s]*der(3,g3b,p,q);J4[e]+=be[e][s]*der(4,g4,p,q);}
    for(int e=0;e<NE;e++){H2cc[e]+=w*J2[e][2][2];for(int g=0;g<3;g++)H2gg[g][e]+=w*J2[e][g][g];for(int l=0;l<NE;l++){XX[e][l]+=w*J1[e][2]*J1[l][2];for(int g=0;g<3;g++)XgXg[g][e][l]+=w*J1[e][g]*J1[l][g];}
      if(fabs(J1[e][0])>Jmax)Jmax=fabs(J1[e][0]);}
    for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){
      cd X1=0,X2=0,X3=0,X4=0,H12=0,H13=0,H14=0,H23=0,H24=0,H34=0,H123=0,H124=0,H134=0,H234=0,H1234=0;
      for(int e=0;e<NE;e++){cd h1=u[i][e],h2=conj(u[i][e]),h3=conj(u[j][e]),h4=u[j][e];
        X1+=J1[e][0]*h1;X2+=J1[e][1]*h2;X3+=J1[e][0]*h3;X4+=J1[e][1]*h4;
        H12+=J2[e][0][1]*h1*h2;H13+=J2[e][0][0]*h1*h3;H14+=J2[e][0][1]*h1*h4;H23+=J2[e][0][1]*h2*h3;H24+=J2[e][1][1]*h2*h4;H34+=J2[e][0][1]*h3*h4;
        H123+=J3aba[e]*h1*h2*h3;H124+=J3abb[e]*h1*h2*h4;H134+=J3aba[e]*h1*h3*h4;H234+=J3abb[e]*h2*h3*h4;H1234+=J4[e]*h1*h2*h3*h4;}
      cd P[15]={X1*X2*X3*X4,H12*X3*X4,H34*X1*X2,H12*H34,H13*X2*X4,H14*X2*X3,H23*X1*X4,H24*X1*X3,H13*H24,H14*H23,H123*X4,H124*X3,H134*X2,H234*X1,H1234};
      for(int k=0;k<15;k++){D4part[k]+=w*P[k];}}
  }
  for(int k=0;k<15;k++){D4part[k]/=Z;D4+=D4part[k];}
  for(int e=0;e<NE;e++){H2cc[e]/=Z;for(int g=0;g<3;g++)H2gg[g][e]/=Z;for(int l=0;l<NE;l++){XX[e][l]/=Z;for(int g=0;g<3;g++)XgXg[g][e][l]/=Z;}}
  #define RR(h,k) ({cd _r=0;for(int e=0;e<NE;e++){_r-=H2cc[e]*(h)[e]*(k)[e];for(int l=0;l<NE;l++)_r-=XX[e][l]*(h)[e]*(k)[l];}_r;})
  cd Qc[NE];for(int e=0;e<NE;e++)Qc[e]=conj(Q[e]);
  cd lhs=RR(Q,Qc),s1=0;
  for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){cd k[NE];for(int e=0;e<NE;e++)k[e]=conj(S[i][j][e]);s1+=RR(S[i][j],k);}
  printf("ns=%d nz=%d seed=%d bmax=%.2f  Z=%.8f\n",ns,nz,seed,bmax,Z);
  printf("(A.2)  R(Q,Q*) = %.10f %+.1ei ;  sum R(S_ij,S_ij*) - sum D^4W = %.10f %+.1ei ; diff %.2e\n",creal(lhs),cimag(lhs),creal(s1-D4),cimag(s1-D4),cabs(lhs-(s1-D4)));
  printf("       wrong-sign control: sum R + sum D^4W = %.6f\n",creal(s1+D4));
  /* (iii) R(h+df,h')=R(h,h') */
  {cd h[NE],k[NE],h2[NE],F[NS]={0};F[0]=0.3-0.8*I;F[1]=-0.6+0.1*I;for(int e=0;e<NE;e++){h[e]=drand48()+I*drand48();k[e]=drand48()-I*drand48();h2[e]=h[e]+F[ey[e]]-F[ex[e]];}
   printf("Lemma A.1(iii): |R(h+df,h')-R(h,h')| = %.2e (R=%.4f)\n",cabs(RR(h2,k)-RR(h,k)),cabs(RR(h,k)));
   /* (i): <|X_g(df)|^2> + <H_2(df g, df* g)> = 0 */
   for(int g=0;g<3;g++){cd q=0,r=0;for(int e=0;e<NE;e++){cd d=F[ey[e]]-F[ex[e]];r+=H2gg[g][e]*d*conj(d);for(int l=0;l<NE;l++)q+=XgXg[g][e][l]*d*conj(F[ey[l]]-F[ex[l]]);}
     printf("Lemma A.1(i) g=%d: <|X_g(df)|^2>=%.8f  -<H_2>=%.8f\n",g,creal(q),-creal(r));}}
  double bh=0;for(int e=0;e<NE;e++){double t=0;for(int s=0;s<ns;s++)t+=fabs(be[e][s]);if(t>bh)bh=t;}
  double T2=0;for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){cd t=0;for(int i=0;i<NF;i++)t+=u[i][e]*conj(u[i][l]);T2+=creal(t*conj(t));}
  const char*nm[15]={"XXXX","H12XX","H34XX","H12H34","H13X2X4","H14X2X3","H23X1X4","H24X1X3","H13H24","H14H23","H123X4","H124X3","H134X2","H234X1","H1234"};
  double sq=0;for(int k=0;k<4;k++)sq+=creal(D4part[k]);printf("square part (4 terms) = %.6f (must be >=0)\n",sq);
  for(int k=4;k<15;k++){double b=k<10?bh*bh:k<14?bh*sqrt(bh):bh;printf("  %-8s |.|=%.5f  claimed bound %.5f %s\n",nm[k],cabs(D4part[k]),b*T2,cabs(D4part[k])<=b*T2?"ok":"VIOLATED");}
  double mn=0;for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){double fi=0,fj=0,ui=0,uj=0;for(int v=0;v<NS;v++){fi=fmax(fi,cabs(f[i][v]));fj=fmax(fj,cabs(f[j][v]));}for(int e=0;e<NE;e++){ui+=pow(cabs(u[i][e]),2);uj+=pow(cabs(u[j][e]),2);}mn+=fmin(fi*fi*uj,fj*fj*ui);}
  double rhs=(6*bh*bh+4*pow(bh,1.5)+bh)*T2+bh*mn;printf("(A.1): %.6f <= %.6f %s\n",creal(lhs),rhs,creal(lhs)<=rhs?"ok":"VIOLATED");
  return 0;}
