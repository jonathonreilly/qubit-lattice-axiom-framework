#include "zn3.h"
static double lZ(const int*n){int a[3]={n[1]*n[2],n[0]*n[2],n[0]*n[1]};int i=0;for(int k=1;k<3;k++)if(a[k]<a[i])i=k;int p=i==0?1:0,q=i==2?1:2;SP s=spec(i,n[p],n[q],0,0);double r=logZ(&s,n[i]);freesp(&s);return r;}
static double epsf(const int*n){double m=0;int B[3]={2*n[0],2*n[1],2*n[2]};double L=lZ(B);for(int i=0;i<3;i++){int b[3]={B[0],B[1],B[2]};b[i]=n[i];double d=2*lZ(b)-L;if(d>m)m=d;}return m;}
int main(void){N=2;int bx[][3]={{1,1,1},{1,1,2},{1,2,2},{1,1,4},{1,2,4},{1,2,8},{1,1,16},{1,2,16}};for(int k=0;k<8;k++){double lo=0,hi=1.5;for(int it=0;it<22;it++){double m=0.5*(lo+hi);setb(m,m,m);if(epsf(bx[k])>0.01)hi=m;else lo=m;}
   setb(0.66,0.66,0.66);double e1=epsf(bx[k]);setb(0.77,0.77,0.77);double e2=epsf(bx[k]);printf("n=(%d,%d,%d) passes for b<=%.4f   eps(b=0.66)=%.3f eps(b=0.77)=%.3f\n",bx[k][0],bx[k][1],bx[k][2],lo,e1,e2);fflush(stdout);}
  // anisotropic extremes: one coupling huge
  printf("extreme anisotropy, max over b01 with b02=b12=B of passing b01, n=(1,1,2):\n");for(double B=0.05;B<3;B*=2){double lo=0,hi=3;int n[3]={1,1,2};setb(1e-9,B,B);if(epsf(n)>0.01){printf("  B=%.2f: fails already at b01=0\n",B);continue;}for(int it=0;it<20;it++){double m=0.5*(lo+hi);setb(m,B,B);if(epsf(n)>0.01)hi=m;else lo=m;}printf("  B=%.2f: b01<=%.4f\n",B,lo);}}
