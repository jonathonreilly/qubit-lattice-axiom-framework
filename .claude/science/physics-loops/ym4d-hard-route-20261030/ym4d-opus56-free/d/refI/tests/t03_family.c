// Referee I. Independent exact-quadrature test of Appendix A.2 for O(3) spins:
//  - gauge identity (A.2), Lemma A.1 (i),(ii),(iii), inequality (A.1) with random search for violations.
// Graph: free sites x,y; pins p1,p2 (attached to x), p3,p4 (attached to y); edges
//  e0:x->y, e1:p1->x, e2:x->p2, e3:y->p3, e4:p4->y.  Couplings of either sign.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
#define NE 5
#define NV 6
typedef double complex cd;
static int ex[NE]={0,2,0,1,5}, ey[NE]={1,0,3,4,1}; // vertices: 0=x,1=y,2=p1,3=p2,4=p3,5=p4
static double rnd(){return (random()+0.5)/2147483648.0;}
static double gs(){return sqrt(-2*log(rnd()))*cos(2*M_PI*rnd());}
static void cross(const double*a,const double*b,double*c){c[0]=a[1]*b[2]-a[2]*b[1];c[1]=a[2]*b[0]-a[0]*b[2];c[2]=a[0]*b[1]-a[1]*b[0];}
static double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static double G[3][3]; // orthonormal generators a,b,c (cross product vectors, right handed)
// symmetrised derivative: product over permutation of cross products
static double Dk(int k,const int*g,const double*sx,const double*sy){ // <sx, sym(g1..gk) sy>
  if(k==0) return dot(sx,sy);
  int perm[4]; for(int i=0;i<k;i++)perm[i]=i; double sum=0; int cnt=0;
  // iterate permutations
  int idx[4]={0,0,0,0};
  int total=1; for(int i=2;i<=k;i++) total*=i;
  for(int t=0;t<total;t++){ // factorial number system
    int avail[4]={0,1,2,3}; int m=k, tt=t; int p[4];
    for(int i=0;i<k;i++){int f=1; for(int q=2;q<m;q++) f*=q; int d=(m>1)?tt/f:0; if(m>1) tt%=f; p[i]=avail[d]; for(int q=d;q<m-1;q++) avail[q]=avail[q+1]; m--; }
    double v[3]={sy[0],sy[1],sy[2]},w[3];
    for(int i=k-1;i>=0;i--){cross(G[g[p[i]]],v,w); memcpy(v,w,sizeof v);}
    sum+=dot(sx,v); cnt++;
  }
  (void)idx;(void)perm;
  return sum/cnt;
}
static double b[NE];
static double M[3][3][NE][NE];  // <X_g(e) X_g'(l)>
static double J2[3][3][NE];     // <H2_e(g,g')>
static double T4[NE][NE][NE][NE]; // <D^4 e^H> kernel for generator pattern (a,b,a,b)
int main(int argc,char**argv){
  long seed=argc>1?atol(argv[1]):1; double beta=argc>2?atof(argv[2]):2.0; int nz=argc>3?atoi(argv[3]):14, nph=argc>4?atoi(argv[4]):20; int sgn=argc>5?atoi(argv[5]):1;
  srandom(seed);
  // random orthonormal frame
  double q[4]; double n=0; for(int i=0;i<4;i++){q[i]=gs(); n+=q[i]*q[i];} n=sqrt(n); for(int i=0;i<4;i++)q[i]/=n;
  double Rm[3][3]={{1-2*(q[2]*q[2]+q[3]*q[3]),2*(q[1]*q[2]-q[0]*q[3]),2*(q[1]*q[3]+q[0]*q[2])},{2*(q[1]*q[2]+q[0]*q[3]),1-2*(q[1]*q[1]+q[3]*q[3]),2*(q[2]*q[3]-q[0]*q[1])},{2*(q[1]*q[3]-q[0]*q[2]),2*(q[2]*q[3]+q[0]*q[1]),1-2*(q[1]*q[1]+q[2]*q[2])}};
  for(int g=0;g<3;g++) for(int i=0;i<3;i++) G[g][i]=Rm[i][g];
  double chk[3]; cross(G[0],G[1],chk); if(fabs(dot(chk,G[2])-1)>1e-12){printf("frame!\n");return 1;}
  double S[NV][3]; for(int v=2;v<NV;v++){double r=0;for(int i=0;i<3;i++){S[v][i]=gs();r+=S[v][i]*S[v][i];}r=sqrt(r);for(int i=0;i<3;i++)S[v][i]/=r;}
  double bh=0; for(int e=0;e<NE;e++){b[e]=beta*rnd(); if(sgn<0 && rnd()<0.5)b[e]=-b[e]; if(fabs(b[e])>bh)bh=fabs(b[e]);}
  double z[200],w[200]; gl(nz,z,w);
  int np=nz*nph; double (*P)[3]=malloc(np*sizeof *P); double*Wt=malloc(np*sizeof(double));
  for(int i=0;i<nz;i++)for(int j=0;j<nph;j++){double s=sqrt(1-z[i]*z[i]),ph=2*M_PI*(j+0.31)/nph; int k=i*nph+j; P[k][0]=s*cos(ph);P[k][1]=s*sin(ph);P[k][2]=z[i];Wt[k]=w[i]/2/nph;}
  double Z=0; memset(M,0,sizeof M);memset(J2,0,sizeof J2);memset(T4,0,sizeof T4);
  int pat[4]={0,1,0,1};
  for(int ix=0;ix<np;ix++)for(int iy=0;iy<np;iy++){
    memcpy(S[0],P[ix],24);memcpy(S[1],P[iy],24);
    double en=0; for(int e=0;e<NE;e++) en+=b[e]*dot(S[ex[e]],S[ey[e]]);
    double wt=Wt[ix]*Wt[iy]*exp(en); Z+=wt;
    double X[3][NE],H2[3][3][NE],H3[2][NE],H4[NE];
    for(int e=0;e<NE;e++){double*sx=S[ex[e]],*sy=S[ey[e]];
      for(int g=0;g<3;g++){int gg[1]={g};X[g][e]=b[e]*Dk(1,gg,sx,sy);}
      for(int g=0;g<3;g++)for(int h=0;h<3;h++){int gg[2]={g,h};H2[g][h][e]=b[e]*Dk(2,gg,sx,sy);}
      int g3a[3]={0,1,0}, g3b[3]={0,1,1}; H3[0][e]=b[e]*Dk(3,g3a,sx,sy); H3[1][e]=b[e]*Dk(3,g3b,sx,sy); // types aab, abb
      int g4[4]={0,1,0,1}; H4[e]=b[e]*Dk(4,g4,sx,sy);
    }
    for(int g=0;g<3;g++)for(int h=0;h<3;h++){for(int e=0;e<NE;e++){J2[g][h][e]+=wt*H2[g][h][e];for(int l=0;l<NE;l++)M[g][h][e][l]+=wt*X[g][e]*X[h][l];}}
    for(int i=0;i<NE;i++)for(int j=0;j<NE;j++)for(int k=0;k<NE;k++)for(int l=0;l<NE;l++){
      int E[4]={i,j,k,l}; double t=X[0][i]*X[1][j]*X[0][k]*X[1][l];
      #define H2p(p,q) ((E[p]==E[q])?H2[pat[p]][pat[q]][E[p]]:0.0)
      #define Xp(p) X[pat[p]][E[p]]
      t+=H2p(0,1)*Xp(2)*Xp(3)+H2p(0,2)*Xp(1)*Xp(3)+H2p(0,3)*Xp(1)*Xp(2)+H2p(1,2)*Xp(0)*Xp(3)+H2p(1,3)*Xp(0)*Xp(2)+H2p(2,3)*Xp(0)*Xp(1);
      t+=H2p(0,1)*H2p(2,3)+H2p(0,2)*H2p(1,3)+H2p(0,3)*H2p(1,2);
      if(i==j&&j==k) t+=H3[0][i]*Xp(3);   // a b a
      if(i==j&&j==l) t+=H3[1][i]*Xp(2);   // a b b
      if(i==k&&k==l) t+=H3[0][i]*Xp(1);   // a a b
      if(j==k&&k==l) t+=H3[1][j]*Xp(0);   // b a b
      if(i==j&&j==k&&k==l) t+=H4[i];
      T4[i][j][k][l]+=wt*t;
    }
  }
  for(int g=0;g<3;g++)for(int h=0;h<3;h++)for(int e=0;e<NE;e++){J2[g][h][e]/=Z;for(int l=0;l<NE;l++)M[g][h][e][l]/=Z;}
  for(int i=0;i<NE*NE*NE*NE;i++)((double*)T4)[i]/=Z;
  #define RR(h,hp) ({cd s_=0;for(int e_=0;e_<NE;e_++){s_-=J2[2][2][e_]*(h)[e_]*(hp)[e_];for(int l_=0;l_<NE;l_++)s_-=M[2][2][e_][l_]*(h)[e_]*(hp)[l_];}s_;})
  double maxid=0, worst=-1e300, worst_i=-1e300, worst_ii=-1e300, worst_iii=0; double bestratio=0;
  for(int trial=0;trial<200000;trial++){
    int nf=1+(int)(4*rnd()); cd f[4][NV]; memset(f,0,sizeof f);
    int corr=rnd()<0.5;
    for(int i=0;i<nf;i++){ for(int v=0;v<2;v++) f[i][v]=gs()+I*gs(); if(corr) f[i][1]=f[i][0]*cexp(I*(M_PI/2+0.3*gs())); }
    cd u[4][NE]; for(int i=0;i<nf;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ey[e]]-f[i][ex[e]];
    cd Q[NE]={0},Qc[NE]; for(int e=0;e<NE;e++){for(int i=0;i<nf;i++)Q[e]+=0.5*(f[i][ex[e]]*conj(f[i][ey[e]])-conj(f[i][ex[e]])*f[i][ey[e]]);Qc[e]=conj(Q[e]);}
    double lhs=creal(RR(Q,Qc));
    double T2=0; for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){cd t=0;for(int i=0;i<nf;i++)t+=u[i][e]*conj(u[i][l]);T2+=creal(t*conj(t));}
    double mn=0; for(int i=0;i<nf;i++)for(int j=0;j<nf;j++){double fi=0,fj=0,ui=0,uj=0;for(int v=0;v<NV;v++){double a=cabs(f[i][v]);if(a>fi)fi=a;a=cabs(f[j][v]);if(a>fj)fj=a;}for(int e=0;e<NE;e++){ui+=creal(u[i][e]*conj(u[i][e]));uj+=creal(u[j][e]*conj(u[j][e]));}mn+=fmin(fi*fi*uj,fj*fj*ui);}
    double rhs=(6*bh*bh+4*pow(bh,1.5)+bh)*T2+bh*mn;
    if(lhs-rhs>worst)worst=lhs-rhs; if(lhs/rhs>bestratio)bestratio=lhs/rhs;
    // Lemma A.1
    for(int i=0;i<nf;i++){double uu=0;for(int e=0;e<NE;e++)uu+=creal(u[i][e]*conj(u[i][e]));for(int g=0;g<3;g++){cd s=0;for(int e=0;e<NE;e++)for(int l=0;l<NE;l++)s+=M[g][g][e][l]*u[i][e]*conj(u[i][l]);double d=creal(s)-bh*uu;if(d>worst_i)worst_i=d;}
      cd h[NE],hc[NE];double hh=0;for(int e=0;e<NE;e++){h[e]=gs()+I*gs();hc[e]=conj(h[e]);hh+=creal(h[e]*hc[e]);}double d=creal(RR(h,hc))-bh*hh;if(d>worst_ii)worst_ii=d;
      cd k=RR(u[i],h); if(cabs(k)>worst_iii)worst_iii=cabs(k);}
    if(trial<300){ // identity (A.2)
      cd r=0; for(int i=0;i<nf;i++)for(int j=0;j<nf;j++){cd s[NE],sc[NE];for(int e=0;e<NE;e++){s[e]=0.5*(f[i][ex[e]]*f[j][ey[e]]-f[j][ex[e]]*f[i][ey[e]]);sc[e]=conj(s[e]);}r+=RR(s,sc);
        cd d4=0;for(int a=0;a<NE;a++)for(int bb=0;bb<NE;bb++)for(int c=0;c<NE;c++)for(int d=0;d<NE;d++)d4+=T4[a][bb][c][d]*u[i][a]*conj(u[i][bb])*conj(u[j][c])*u[j][d];
        r-=d4;}
      double dd=cabs(r-lhs)/(1+fabs(lhs)); if(dd>maxid)maxid=dd;}
  }
  printf("seed %ld beta %.2f sgn %d: identity(A.2) max rel err %.2e | A.1(i) max viol %.3e (ii) %.3e (iii) |R(df,h)|max %.2e | (A.1): max(lhs-rhs) %.3e, max lhs/rhs %.4f\n",seed,beta,sgn,maxid,worst_i,worst_ii,worst_iii,worst,bestratio);
  return 0;
}
