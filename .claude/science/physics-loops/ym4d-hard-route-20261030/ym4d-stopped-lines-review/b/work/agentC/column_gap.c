/* Guide only (floating point). Free-boundary spatial cube of side h (lattice sites per edge h),
   coexact spectrum of d^* d on 1-cochains; harmonic one-step frequencies cosh(w)=1+mu/2.
   Checks (i) b1=0: number of zero modes of d^*d on 1-cochains equals |V|-1 (pure gauge only);
   (ii) smallest nonzero mu > 0, so the beta->infinity gap at fixed h is positive. Jacobi eigenvalues. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int h; static int vid(int x,int y,int z){return (x*h+y)*h+z;}
int main(int argc,char**argv){ int hs[]={2,3,4,5}; for(int q=0;q<4;q++){ h=hs[q];
  int V=h*h*h; int *eid=malloc(sizeof(int)*3*V); int E=0;
  for(int x=0;x<h;x++)for(int y=0;y<h;y++)for(int z=0;z<h;z++){int c[3]={x,y,z};for(int d=0;d<3;d++)eid[3*vid(x,y,z)+d]=(c[d]+1<h)?E++:-1;}
  double*A=calloc((size_t)E*E,sizeof(double));int P=0;
  for(int x=0;x<h;x++)for(int y=0;y<h;y++)for(int z=0;z<h;z++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
    int c[3]={x,y,z}; if(c[i]+1>=h||c[j]+1>=h)continue; int ci[3]={x,y,z},cj[3]={x,y,z};ci[i]++;cj[j]++;
    int e[4]={eid[3*vid(x,y,z)+i],eid[3*vid(ci[0],ci[1],ci[2])+j],eid[3*vid(cj[0],cj[1],cj[2])+i],eid[3*vid(x,y,z)+j]};double s[4]={1,1,-1,-1};P++;
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)A[(size_t)e[a]*E+e[b]]+=s[a]*s[b];}
  for(int sweep=0;sweep<60;sweep++){double off=0;for(int p=0;p<E;p++)for(int r=p+1;r<E;r++){double apr=A[(size_t)p*E+r];off+=apr*apr;if(fabs(apr)<1e-14)continue;
      double th=(A[(size_t)r*E+r]-A[(size_t)p*E+p])/(2*apr),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),s=t*c;
      for(int k=0;k<E;k++){double u=A[(size_t)k*E+p],v=A[(size_t)k*E+r];A[(size_t)k*E+p]=c*u-s*v;A[(size_t)k*E+r]=s*u+c*v;}
      for(int k=0;k<E;k++){double u=A[(size_t)p*E+k],v=A[(size_t)r*E+k];A[(size_t)p*E+k]=c*u-s*v;A[(size_t)r*E+k]=s*u+c*v;}}
    if(off<1e-20)break;}
  int zero=0;double mn=1e9;for(int k=0;k<E;k++){double m=A[(size_t)k*E+k];if(m<1e-8)zero++;else if(m<mn)mn=m;}
  double w=acosh(1+mn/2);printf("h=%d V=%d E=%d P=%d zero=%d (V-1=%d) mu_min=%.6f omega_min=%.6f 2*omega_min=%.6f\n",h,V,E,P,zero,V-1,mn,w,2*w);
  free(A);free(eid);} return 0;}
