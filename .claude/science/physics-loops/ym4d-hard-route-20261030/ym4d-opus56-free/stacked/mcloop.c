// Monte Carlo for -S = beta sum_P c_P + kappa sum_{<P,Q>} 2[h(cP)cQ + cP h(cQ)], h = 4c^3-3c, SU(2) links, periodic L0 x L^3.
// usage: mcloop L0 L beta kappa sweeps seed        (Metropolis; E(t), B(0) on the axis, all sites; time = direction 0 and, if L0==L, all four)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q inv(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static unsigned long long s[2];
static inline unsigned long long rn(){unsigned long long a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double u(){return (rn()>>11)*(1.0/9007199254740992.0);}
static Q rq(){double x,y,z,w,r;do{x=2*u()-1;y=2*u()-1;z=2*u()-1;w=2*u()-1;r=x*x+y*y+z*z+w*w;}while(r>1||r<1e-9);r=1/sqrt(r);Q q={x*r,y*r,z*r,w*r};return q;}
int L[4],V; int *up,*dn; Q *U; double *c,*hh; int *nb; // plaquette index: 6*site+k
static const int pl[4][4]={{-1,0,1,2},{0,-1,3,4},{1,3,-1,5},{2,4,5,-1}};
static int M[6]={0,0,0,1,1,2},N[6]={1,2,3,2,3,3};
static double plaq(int x,int k){int m=M[k],n=N[k];Q a=mul(U[4*x+m],U[4*up[4*x+m]+n]);Q b=mul(U[4*x+n],U[4*up[4*x+n]+m]);return a.a*b.a+a.b*b.b+a.c*b.c+a.d*b.d;}
static double h(double x){return x*(4*x*x-3);}
int main(int ac,char**av){
 L[0]=atoi(av[1]);L[1]=L[2]=L[3]=atoi(av[2]);double beta=atof(av[3]),kap=atof(av[4]);long sw=atol(av[5]);s[0]=atoi(av[6])*7919ULL+12345;s[1]=987654321ULL*atoi(av[6])+1;for(int i=0;i<50;i++)rn();
 V=L[0]*L[1]*L[2]*L[3];up=malloc(16*V);dn=malloc(16*V);U=malloc(4*V*sizeof(Q));c=malloc(6*V*8);hh=malloc(6*V*8);nb=malloc(6*V*16*sizeof(int));
 for(int x=0;x<V;x++){int y[4],r=x;for(int m=3;m>=0;m--){y[m]=r%L[m];r/=L[m];}for(int m=0;m<4;m++){int z[4];memcpy(z,y,16);z[m]=(y[m]+1)%L[m];up[4*x+m]=((z[0]*L[1]+z[1])*L[2]+z[2])*L[3]+z[3];z[m]=(y[m]+L[m]-1)%L[m];dn[4*x+m]=((z[0]*L[1]+z[1])*L[2]+z[2])*L[3]+z[3];}}
 for(int x=0;x<V;x++)for(int k=0;k<6;k++){int m=M[k],n=N[k],cnt=0;for(int r=0;r<4;r++)if(r!=m&&r!=n)for(int d=0;d<2;d++){int y=d?dn[4*x+r]:x;int*o=nb+16*(6*x+k)+cnt;o[0]=6*y+pl[m][r];o[1]=6*up[4*y+n]+pl[m][r];o[2]=6*y+pl[n][r];o[3]=6*up[4*y+m]+pl[n][r];cnt+=4;}}
 Q one={1,0,0,0};for(int i=0;i<4*V;i++)U[i]=rq();for(int x=0;x<V;x++)for(int k=0;k<6;k++){c[6*x+k]=plaq(x,k);hh[6*x+k]=h(c[6*x+k]);}
 int nd=(L[0]==L[1])?4:1,T=L[0]/2;double *sE=calloc(T,8),*bs=calloc(T*64,8);double mE=0,mB=0;long acc=0,tot=0;double *bE=calloc(64,8),*bB=calloc(64,8);long nm=0;long th=sw/20;if(th<200)th=200;
 for(long it=0;it<sw+th;it++){
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){int id[6],q=0;for(int n=0;n<4;n++)if(n!=m){id[q++]=6*x+pl[m][n];id[q++]=6*dn[4*x+n]+pl[m][n];}
   double oc[6],oh[6],S0=0,S1=0;Q old=U[4*x+m];
   for(int i=0;i<6;i++){oc[i]=c[id[i]];oh[i]=hh[id[i]];S0+=beta*oc[i];int*o=nb+16*id[i];double a=0,b=0;for(int j=0;j<16;j++){int p=o[j],in=0;for(int l=0;l<i;l++)if(id[l]==p)in=1;if(!in){a+=c[p];b+=hh[p];}}S0+=2*kap*(oh[i]*a+oc[i]*b);}
   U[4*x+m]=rq();for(int i=0;i<6;i++){double z=plaq(id[i]/6,id[i]%6);c[id[i]]=z;hh[id[i]]=h(z);}
   for(int i=0;i<6;i++){S1+=beta*c[id[i]];int*o=nb+16*id[i];double a=0,b=0;for(int j=0;j<16;j++){int p=o[j],in=0;for(int l=0;l<i;l++)if(id[l]==p)in=1;if(!in){a+=c[p];b+=hh[p];}}S1+=2*kap*(hh[id[i]]*a+c[id[i]]*b);}
   tot++;if(S1>=S0||u()<exp(S1-S0))acc++;else{U[4*x+m]=old;for(int i=0;i<6;i++){c[id[i]]=oc[i];hh[id[i]]=oh[i];}}}
  if(it<th)continue;int bl=(int)((it-th)*64/sw);nm++;
  for(int d=0;d<nd;d++){double e=0,b=0;static double *Ev=0,*Bv=0;if(!Ev){Ev=malloc(V*8);Bv=malloc(V*8);}
   for(int x=0;x<V;x++){Ev[x]=0;Bv[x]=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){double z=1-c[6*x+pl[m][n]];if(m==d||n==d)Ev[x]+=z;else Bv[x]+=z;}e+=Ev[x];b+=Bv[x];}
   bE[bl]+=e/V/nd;bB[bl]+=b/V/nd;
   for(int x=0;x<V;x++){int y=x,z=dn[4*x+d];for(int t=0;t<T;t++){bs[64*t+bl]+=.5*(Ev[y]+Ev[z])*Bv[x]/V/nd;y=up[4*y+d];z=dn[4*z+d];}}}
 }
 double per=(double)nm/64;printf("L0=%d L=%d beta=%g kappa=%g sweeps=%ld acc=%.3f",L[0],L[1],beta,kap,sw,(double)acc/tot);
 double me=0,mb=0;for(int i=0;i<64;i++){me+=bE[i]/nm;mb+=bB[i]/nm;}printf("  <E>=%.5f <B>=%.5f\n",me,mb);
 for(int t=0;t<T;t++){double m=0;for(int i=0;i<64;i++)m+=bs[64*t+i]/nm;double cv=m-me*mb,v=0;for(int i=0;i<64;i++){double mj=(m*64-bs[64*t+i]/per)/63,ej=(me*64-bE[i]/per)/63,bj=(mb*64-bB[i]/per)/63;double z=mj-ej*bj-cv;v+=z*z;}printf("  t=%d  Cov(E,B) = %+.6f +- %.6f\n",t,cv,sqrt(v*63/64));}
}
