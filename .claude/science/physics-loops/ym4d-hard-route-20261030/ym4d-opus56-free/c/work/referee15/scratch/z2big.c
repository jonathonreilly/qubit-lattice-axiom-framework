/* Z2, d=3, slice 4x4 (sector dimension 2^15), times 1,2,3,4; XOR-convolution by Walsh-Hadamard transforms, double precision.
   normalisation: weights 1, tanh b.  Usage: z2big b01 b02 b12
   (1) O(4,4,4) from time direction 0 (odd flux sectors) and from time direction 2 (twisted V'), Z from both
   (2) C.1(c): o(4,4,4)<=o(4,2,4)^2 e^{d_1(4,2,4)} ; C.1(d): g(4,4,4)<=3g(4,4,2)+d_2(4,4,1)
   (3) d_1(4,2,4)=2logZ(4,2,4)-logZ(4,4,4)   (C.3(c), k=2,m=1,p=2 for n=(1,1,1))                                   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int A,Bs,Vs,r;static unsigned bas[16];static int piv[16];
static int st(int x,int m){int a=x%A,b=x/A;if(m==0)a=(a+1)%A;else b=(b+1)%Bs;return a+A*b;}
static void wht(double*v,int n){for(int h=1;h<n;h<<=1)for(int i=0;i<n;i+=2*h)for(int j=i;j<i+h;j++){double a=v[j],b=v[j+h];v[j]=a+b;v[j+h]=a-b;}}
/* traces of (k f)^L, L=1..4 per flux sector s=(w0,w1); link weights t0 (first slice dir), t1; plaquette tV; twist: sign at plaquette 0 */
static void run(int a,int b,double t0,double t1,double tV,int twist,double tr[4][5]){
  A=a;Bs=b;Vs=A*Bs;unsigned pm[16];
  for(int x=0;x<Vs;x++){unsigned m=0;m^=1u<<x;m^=1u<<(Vs+st(x,0));m^=1u<<st(x,1);m^=1u<<(Vs+x);pm[x]=m;}
  r=0;for(int k=0;k<Vs;k++){unsigned m=pm[k];for(int i=0;i<r;i++)if(m>>piv[i]&1)m^=bas[i];if(!m)continue;int p=__builtin_ctz(m);for(int i=0;i<r;i++)if(bas[i]>>p&1)bas[i]^=m;bas[r]=m;piv[r++]=p;}
  int N=1<<r;double*f=calloc(N,8),*F=malloc(8*N),*k=malloc(8*N),*u=malloc(8*N);
  f[0]=1;for(int q=0;q<Vs;q++){unsigned c=0;for(int i=0;i<r;i++)if(pm[q]>>piv[i]&1)c|=1u<<i;double B=(twist&&q==0)?-tV:tV;
     if(!c){for(int i=0;i<N;i++)f[i]*=1+B;continue;}
     for(int i=0;i<N;i++){int j=i^c;if(j>i){double x=f[i],y=f[j];f[i]=x+B*y;f[j]=y+B*x;}}}
  memcpy(F,f,8*N);wht(F,N);
  for(int s=0;s<4;s++){unsigned hom=0;if(s&1){int x=0;for(int i=0;i<A;i++){hom^=1u<<x;x=st(x,0);}}if(s&2){int x=0;for(int i=0;i<Bs;i++){hom^=1u<<(Vs+x);x=st(x,1);}}
    unsigned m0=(1u<<Vs)-1;
    for(int i=0;i<N;i++){unsigned m=hom;for(int q=0;q<r;q++)if(i>>q&1)m^=bas[q];k[i]=pow(t0,__builtin_popcount(m&m0))*pow(t1,__builtin_popcount(m>>Vs));}
    double T1=0,T2=0,T3=0,T4=0;
    for(int i=0;i<N;i++)T1+=k[i]*f[0];
    for(int i=0;i<N;i++){ if(k[i]==0)continue;
      for(int l=0;l<N;l++)u[l]=f[i^l]*k[l];
      double s2=0,s3=0,s4=0;for(int l=0;l<N;l++)s2+=u[l]*f[i^l];T2+=k[i]*s2;
      wht(u,N);for(int l=0;l<N;l++)u[l]*=F[l];wht(u,N);
      for(int j=0;j<N;j++){double z=u[j]/N;s3+=k[j]*z*f[i^j];s4+=k[j]*z*z;}
      T3+=k[i]*s3;T4+=k[i]*s4;}
    tr[s][1]=T1;tr[s][2]=T2;tr[s][3]=T3;tr[s][4]=T4;}
  free(f);free(F);free(k);free(u);}
int main(int c,char**v){double b01=atof(v[1]),b02=atof(v[2]),b12=atof(v[3]);double t01=tanh(b01),t02=tanh(b02),t12=tanh(b12);
  double a[4][5],w[4][5],p[4][5],q[4][5],qt[4][5];
  /* time 0, slice (n1,n2)=(4,4): links dir1 weight t01, dir2 weight t02, plaquette t12. flux in direction 1 odd = s&1 */
  run(4,4,t01,t02,t12,0,a);
  double Z=0,O=0;for(int s=0;s<4;s++){Z+=a[s][4];if(s&1)O+=a[s][4];}
  double o444=O/Z; 
  /* (4,2,4): time 0, slice (n1,n2)=(2,4) */
  run(2,4,t01,t02,t12,0,w);double Z2=0,O2=0;for(int s=0;s<4;s++){Z2+=w[s][4];if(s&1)O2+=w[s][4];}double o424=O2/Z2;
  double d1=2*log(Z2)-log(Z);
  printf("b=(%g,%g,%g)\n dir 0: Z444=%.13g o444=%.8g   o424=%.8g d_1(4,2,4)=%.6g\n",b01,b02,b12,Z,o444,o424,d1);
  printf(" C.1(c): o444=%.6g <= o424^2 e^{d1}=%.6g  %s\n",o444,o424*o424*exp(d1),o444<=o424*o424*exp(d1)*(1+1e-10)?"ok":"VIOLATION");
  /* eps(n) for n=(1,1,1): boxes (1;2,2) etc. from slices (2,2) */
  double e=0;{double ts[3][3]={{t01,t02,t12},{t01,t12,t02},{t02,t12,t01}};for(int m=0;m<3;m++){run(2,2,ts[m][0],ts[m][1],ts[m][2],0,p);double z1=0,z2=0;for(int s=0;s<4;s++){z1+=p[s][1];z2+=p[s][2];}double d=2*log(z1)-log(z2);if(d>e)e=d;}}
  double Q=50*e;printf(" eps(1,1,1)=%.6g  q=50 eps=%.4g\n",e,Q);
  if(Q<=.5+1e-9){printf(" C.3(c) k=2,m=1,p=2: d_1=%.4g <= .0201 q_1=%.4g %s\n",d1,.0201*Q*Q,d1<=.0201*Q*Q?"ok":"VIOLATION");
    printf(" C.4 [2,2;2]: o=%.4g <= .01 q^8=%.4g %s\n",o444,.01*pow(Q,8),o444<=.01*pow(Q,8)?"ok":"VIOLATION");
    printf(" C.4 [2,1;2]: o=%.4g <= .01 q^4=%.4g %s\n",o424,.01*pow(Q,4),o424<=.01*pow(Q,4)?"ok":"VIOLATION");}
  else { /* time 2, slice (n0,n1)=(4,4), links dir0 weight t02, dir1 t12, plaquette t01, twisted */
    run(4,4,t02,t12,t01,0,q);run(4,4,t02,t12,t01,1,qt);double z[5]={0},zt[5]={0};for(int L=1;L<5;L++)for(int s=0;s<4;s++){z[L]+=q[s][L];zt[L]+=qt[s][L];}
    printf(" dir 2: Z444=%.13g o444=%.8g\n",z[4],(1-zt[4]/z[4])/2);
    double g4=log(z[4]/zt[4]),g2=log(z[2]/zt[2]),dd=2*log(z[1])-log(z[2]);
    printf(" C.1(d): g(4,4,4)=%.8g <= 3 g(4,4,2)+d_2(4,4,1)=%.8g + %.8g  %s\n",g4,3*g2,dd,g4<=3*g2+dd?"ok":"VIOLATION");}
}
