/* second-moment correlation length (in the plane (0,1)) of the transverse links in a state file of facev: xi = sqrt(chi/F-1)/(2 sin(pi/L)),
   chi = <|sum_x U|^2>/V, F the same at the smallest momentum, averaged over y, link direction, colour and the two directions.  usage: xi L0 L1 L2 L3 file */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){int L0=atoi(v[1]),L1=atoi(v[2]),L2=atoi(v[3]),L3=atoi(v[4]),H=L0/2,NY=L2*L3;size_t n=(size_t)NY*2*2*L1*4*H;float*U=malloc(n*4);FILE*f=fopen(v[5],"rb");if(!f||fread(U,4,n,f)!=n)return 1;fclose(f);
  double chi=0,F=0;for(int y=0;y<NY;y++)for(int k=0;k<2;k++)for(int m=0;m<4;m++){double s=0,a=0,b=0,p=0,q=0;for(int par=0;par<2;par++)for(int j=0;j<L1;j++)for(int i=0;i<H;i++){double u=U[((((size_t)(y*2+k)*2+par)*L1+j)*4+m)*H+i];int x=2*i+((par+j)&1);
        s+=u;a+=u*cos(2*M_PI*x/L0);b+=u*sin(2*M_PI*x/L0);p+=u*cos(2*M_PI*j/L1);q+=u*sin(2*M_PI*j/L1);}chi+=s*s;F+=0.5*(a*a+b*b+p*p+q*q);}
  double N=(double)NY*2*L0*L1;printf("%s chi %.2f  F %.2f  xi_2nd %.2f\n",v[5],chi/N,F/N,sqrt(chi/F-1)/(2*sin(M_PI/L0)));return 0;}
