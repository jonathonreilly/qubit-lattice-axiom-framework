/* Two-step iteration of (6.3) with regions depending on the first bond. O(3), free sites 0..3, pins 4..8, mixed-sign couplings.
   f = alpha.s_0 (spin 1). For a spin-1 F = alpha.v(s): F_b = -(beta_b/2)(alpha x v).(s_x x s_y)  [exact g,t integral, derived by hand, and checked in test_ward for general F]
   U_0={0}; b1=(0,1): U_1={0,1}; b1=(0,2): U_1={0,2,3}  (contains an extra site) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,z1;do{double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void cr(const double*a,const double*b,double*o){double t[3]={a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};memcpy(o,t,24);}
#define NE 10
int main(int argc,char**argv){int nz=argc>1?atoi(argv[1]):5;srand48(3);int nph=2*nz,np=nz*nph;double gx[64],gw[64];gl(nz,gx,gw);double pt[1000][3],pw[1000];int c=0;
  for(int i=0;i<nz;i++)for(int j=0;j<nph;j++){double ph=2*M_PI*(j+0.3)/nph,s=sqrt(1-gx[i]*gx[i]);pt[c][0]=s*cos(ph);pt[c][1]=s*sin(ph);pt[c][2]=gx[i];pw[c]=gw[i]/2/nph;c++;}
  int A[NE]={0,0,1,1,2,1,1,2,3,3},B[NE]={1,2,2,3,3,4,5,6,7,8};double be[NE]={0.6,-0.5,0.4,0.5,0.55,0.5,-0.3,0.6,0.5,-0.4};
  double s[9][3];for(int v=4;v<9;v++){double z=2*drand48()-1,ph=2*M_PI*drand48(),r=sqrt(1-z*z);s[v][0]=r*cos(ph);s[v][1]=r*sin(ph);s[v][2]=z;}
  int U0[9]={1},U1a[9]={1,1},U1b[9]={1,0,1,1};double al[3]={0.3,-0.8,0.52};
  double Z=0,E0=0,E1=0,E2=0;
  for(int a=0;a<np;a++)for(int b=0;b<np;b++)for(int d=0;d<np;d++)for(int e=0;e<np;e++){memcpy(s[0],pt[a],24);memcpy(s[1],pt[b],24);memcpy(s[2],pt[d],24);memcpy(s[3],pt[e],24);
    double en=0;for(int k=0;k<NE;k++)en+=be[k]*dot(s[A[k]],s[B[k]]);double w=pw[a]*pw[b]*pw[d]*pw[e]*exp(en);Z+=w;E0+=w*dot(al,s[0]);
    for(int k=0;k<NE;k++){int x=A[k],y=B[k];if(U0[x]==U0[y])continue;if(!U0[x]){int t=x;x=y;y=t;}
      double j[3],v1[3];cr(s[x],s[y],j); /* F_b1 = -(be/2)(al x s0).j = al . v1 , v1 = -(be/2) s0 x j */ cr(s[0],j,v1);for(int q=0;q<3;q++)v1[q]*=-be[k]/2;E1+=w*dot(al,v1);
      int*U1=(y==1)?U1a:U1b;
      for(int l=0;l<NE;l++){int x2=A[l],y2=B[l];if(U1[x2]==U1[y2])continue;if(!U1[x2]){int t=x2;x2=y2;y2=t;}double j2[3],v2[3];cr(s[x2],s[y2],j2);cr(v1,j2,v2);E2+=w*(-be[l]/2)*dot(al,v2);}}}
  printf("nz=%d  E[f]=%.9f  one step: %.9f  two steps (b1-dependent regions): %.9f\n",nz,E0/Z,E1/Z,E2/Z);return 0;}
