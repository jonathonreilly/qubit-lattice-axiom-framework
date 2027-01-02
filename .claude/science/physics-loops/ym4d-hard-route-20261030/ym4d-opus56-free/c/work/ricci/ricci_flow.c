/* One-loop (Ricci) flow of the double face: target SU(2)^Y / SU(2), Y = (Z/M)^D, metric L = 1/2 Q(dphi,dphi), g = exp(i phi.sigma).
   Ric(a,a) = 4 [ sum a^2 - sum Q_yy' P_yy' a a' + 1/2 sum (Qa)(Qa)' P_yy'^2 ], P = pseudo-inverse of Q (constants removed).
   dQ/dt = -(1/2pi) Ric, start Q = lattice Laplacian (beta = 1); by scaling t* = c1 * beta.   usage: ricci_flow D M dt */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int ac,char**av){ int D=atoi(av[1]),M=atoi(av[2]); double dt=atof(av[3]); int V=1; for(int i=0;i<D;i++)V*=M;
 double *C=malloc(sizeof(double)*V*V),*Qk=malloc(8*V),*Pk=malloc(8*V),*Qz=malloc(8*V),*Pz=malloc(8*V),*r=malloc(8*V),*A=malloc(8*V),*B=malloc(8*V);
 for(int k=0;k<V;k++){ double lam=0; int kk=k; for(int i=0;i<D;i++){ lam+=2-2*cos(2*M_PI*(kk%M)/M); kk/=M; } Qk[k]=lam;
  for(int z=0;z<V;z++){ int a=k,b=z,s=0; for(int i=0;i<D;i++){ s+=(a%M)*(b%M); a/=M;b/=M; } C[k*V+z]=cos(2*M_PI*(s%M)/M); } }
 double Q0k1=Qk[1], t=0; int kmax=0; for(int k=0;k<V;k++) if(Qk[k]>Qk[kmax]) kmax=k; double Qmax0=Qk[kmax];
 double nextp=0;
 for(;;){ for(int k=0;k<V;k++) Pk[k]= k? 1/Qk[k]:0;
  for(int z=0;z<V;z++){ double q=0,p=0; for(int k=0;k<V;k++){ q+=C[k*V+z]*Qk[k]; p+=C[k*V+z]*Pk[k]; } Qz[z]=q/V; Pz[z]=p/V; }
  for(int k=0;k<V;k++){ double s1=0,s2=0; for(int z=0;z<V;z++){ s1+=Qz[z]*Pz[z]*C[k*V+z]; s2+=Pz[z]*Pz[z]*C[k*V+z]; } r[k]= k? 1-s1+0.5*Qk[k]*Qk[k]*s2 : 0; }
  if(t>=nextp){ printf("t=%.4f  Q(k_min)/Q0=%.4f  Q(k_max)/Q0=%.4f  ric(kmin)=%.4f ric(kmax)=%.4f\n",t,Qk[1]/Q0k1,Qk[kmax]/Qmax0,r[1],r[kmax]); nextp+=1; }
  /* adaptive step: relative change at most dt */
  double h=1e9; int bad=0; for(int k=1;k<V;k++){ double v=fabs((2/M_PI)*r[k])/Qk[k]; if(v>0 && dt/v<h) h=dt/v; }
  double mx=0; for(int k=1;k<V;k++){ Qk[k]-= h*(2/M_PI)*r[k]; if(Qk[k]<=0) bad=1; if(Qk[k]>mx) mx=Qk[k]; }
  t+=h; if(bad||mx<1e-4*Qmax0||t>100) break; }
 double mx=0; for(int k=1;k<V;k++) if(Qk[k]>mx) mx=Qk[k];
 printf("D=%d M=%d  end t*=%.5f  max Q left (rel) %.2e\n",D,M,t,mx/Qmax0); return 0; }
