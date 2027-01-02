/* Referee test of (6.3): E[F] = sum_{b in dU} E[F_b], F_b = int dg int_0^1 dt F(R_U(e^{tX_g})s) J_b^{X_g}(s),
   |X_g|<2pi, Haar on SU(2): theta in [0,2pi], density sin^2(theta/2)/pi, axis uniform. O(3) spins.
   U={0,1}; sites 2..6 pinned with arbitrary pins; mixed-sign couplings; also int F_b(R_V(k)s)dk = 0 for V = U + {y}. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,z1;do{double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void cr(const double*a,const double*b,double*o){double t[3]={a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};memcpy(o,t,24);}
static void rot(const double*n,double th,const double*v,double*o){double c=cos(th),s=sin(th),d=dot(n,v)*(1-c),x[3];cr(n,v,x);double t[3];for(int k=0;k<3;k++)t[k]=c*v[k]+s*x[k]+d*n[k];memcpy(o,t,24);}
static double Al[3]={0.7,-0.2,0.4},Be[3]={0.3,0.9,-0.5},Ga[3]={-0.6,0.1,0.8};
static double F(const double*s0,const double*s1){ /* zero average under joint rotation; spin 1 and spin 2 parts, not even in s */
  double c[3];cr(s0,s1,c);double p=dot(s0,s1);return dot(Al,s0)+dot(Be,c)+0.8*p*dot(Ga,s1)+1.3*(s0[0]*s1[1]+s0[1]*s1[0])+0.9*(s1[2]*s1[2]-1.0/3);}
int main(){srand48(5);int nz=8,nph=16,np=nz*nph;double gx[64],gw[64];gl(nz,gx,gw);double pt[4096][3],pw[4096];int c=0;
  for(int i=0;i<nz;i++)for(int j=0;j<nph;j++){double ph=2*M_PI*(j+0.3)/nph,s=sqrt(1-gx[i]*gx[i]);pt[c][0]=s*cos(ph);pt[c][1]=s*sin(ph);pt[c][2]=gx[i];pw[c]=gw[i]/2/nph;c++;}
  /* group quadrature */
  int nt=16,nn=6,nm=12,ns=10;double tx[64],tw[64],nx[64],nw[64],sx[64],sw[64];gl(nt,tx,tw);gl(nn,nx,nw);gl(ns,sx,sw);
  static double GX[200000][3],GW[200000],GT[200000];int ng=0;double tot=0;
  for(int a=0;a<nt;a++){double th=M_PI*(tx[a]+1);double wt=M_PI*tw[a]*sin(th/2)*sin(th/2)/M_PI;for(int i=0;i<nn;i++)for(int j=0;j<nm;j++){double ph=2*M_PI*(j+0.1)/nm,s=sqrt(1-nx[i]*nx[i]);for(int b=0;b<ns;b++){GX[ng][0]=th*s*cos(ph);GX[ng][1]=th*s*sin(ph);GX[ng][2]=th*nx[i];GT[ng]=0.5*(sx[b]+1);GW[ng]=wt*nw[i]/2/nm*0.5*sw[b];tot+=GW[ng];ng++;}}}
  printf("group nodes %d, total mass %.12f\n",ng,tot);
  int ex[8]={0,0,0,0,1,1,1,1},ey[8]={1,2,3,4,1,5,6,2};double be[8]={0.9,-0.7,0.5,0.3,0,0.8,-0.4,0.6};
  double pin[7][3];for(int v=2;v<7;v++){double z=2*drand48()-1,ph=2*M_PI*drand48(),r=sqrt(1-z*z);pin[v][0]=r*cos(ph);pin[v][1]=r*sin(ph);pin[v][2]=z;}
  /* F(R sigma) for all group nodes is the slow part; F is a polynomial, so per sigma loop over nodes */
  double Z=0,EF=0,sum[8]={0};
  for(int A=0;A<np;A++)for(int B=0;B<np;B++){const double*s0=pt[A],*s1=pt[B];double en=be[0]*dot(s0,s1);for(int e=1;e<8;e++)if(e!=4)en+=be[e]*dot(ex[e]==0?s0:s1,pin[ey[e]]);double w=pw[A]*pw[B]*exp(en);Z+=w;EF+=w*F(s0,s1);
    double V[3]={0,0,0}; /* V = int dg dt F(R_U(e^{tX})s) X */
    for(int q=0;q<ng;q++){double th=sqrt(dot(GX[q],GX[q]));double n[3]={GX[q][0]/th,GX[q][1]/th,GX[q][2]/th};double a[3],b[3];rot(n,th*GT[q],s0,a);rot(n,th*GT[q],s1,b);double f=F(a,b)*GW[q];V[0]+=f*GX[q][0];V[1]+=f*GX[q][1];V[2]+=f*GX[q][2];}
    for(int e=1;e<8;e++)if(e!=4){const double*sx_=ex[e]==0?s0:s1;double x[3];cr(sx_,pin[ey[e]],x); /* J_b^X = beta (X x s_x).s_y = beta X.(s_x x s_y) */ sum[e]+=w*be[e]*dot(V,x);}}
  double tot2=0;for(int e=0;e<8;e++)tot2+=sum[e];
  printf("E[F] = %.10f   sum_b E[F_b] = %.10f   diff %.2e\n",EF/Z,tot2/Z,fabs(EF-tot2)/Z);
  /* zero average of F_b under R_V(k), V = U + y, y = site 2 (treated as a variable) */
  double s0[3],s1[3],y[3];double *vv[3]={s0,s1,y};for(int v=0;v<3;v++){double z=2*drand48()-1,ph=2*M_PI*drand48(),r=sqrt(1-z*z);vv[v][0]=r*cos(ph);vv[v][1]=r*sin(ph);vv[v][2]=z;}
  double av=0,ab=0;for(int a=0;a<nt;a++)for(int i=0;i<nn;i++)for(int j=0;j<nm;j++){double th=M_PI*(tx[a]+1);double ph=2*M_PI*(j+0.1)/nm,s=sqrt(1-nx[i]*nx[i]);double n[3]={s*cos(ph),s*sin(ph),nx[i]};double wk=M_PI*tw[a]*sin(th/2)*sin(th/2)/M_PI*nw[i]/2/nm;
    double a0[3],a1[3],ay[3];rot(n,th,s0,a0);rot(n,th,s1,a1);rot(n,th,y,ay);double V[3]={0,0,0};for(int q=0;q<ng;q++){double t2=sqrt(dot(GX[q],GX[q]));double m[3]={GX[q][0]/t2,GX[q][1]/t2,GX[q][2]/t2};double p0[3],p1[3];rot(m,t2*GT[q],a0,p0);rot(m,t2*GT[q],a1,p1);double f=F(p0,p1)*GW[q];for(int k=0;k<3;k++)V[k]+=f*GX[q][k];}
    double x[3];cr(a0,ay,x);double fb=dot(V,x);av+=wk*fb;ab+=wk*fabs(fb);}
  printf("int F_b(R_V(k) s) dk = %.2e   (int |F_b(R_V(k) s)| dk = %.4f)\n",av,ab);
  return 0;}
