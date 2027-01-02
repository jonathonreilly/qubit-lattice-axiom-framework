// adversarial search on abstract positive matrices: C.6(a) constant, C.1(c), C.1(d), (Cb), remark on long sides.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double rnd(){return rand()/(RAND_MAX+1.0);}
static double gs(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307179586*rnd());}
#define D 6
static void mul(int n,double A[D][D],double B[D][D],double C[D][D]){double R[D][D];for(int i=0;i<n;i++)for(int j=0;j<n;j++){double s=0;for(int k=0;k<n;k++)s+=A[i][k]*B[k][j];R[i][j]=s;}memcpy(C,R,sizeof(R));}
static void powm(int n,double A[D][D],int m,double C[D][D]){double R[D][D]={{0}};for(int i=0;i<n;i++)R[i][i]=1;double B[D][D];memcpy(B,A,sizeof(R));while(m){if(m&1)mul(n,R,B,R);mul(n,B,B,B);m>>=1;}memcpy(C,R,sizeof(R));}
static double tr(int n,double A[D][D]){double s=0;for(int i=0;i<n;i++)s+=A[i][i];return s;}
static double topev(int n,double A[D][D]){double v[D],u[D];for(int i=0;i<n;i++)v[i]=1;double l=0;for(int it=0;it<3000;it++){double nn=0;for(int i=0;i<n;i++){u[i]=0;for(int j=0;j<n;j++)u[i]+=A[i][j]*v[j];nn+=u[i]*u[i];}nn=sqrt(nn);double lo=l;l=nn;for(int i=0;i<n;i++)v[i]=u[i]/nn;if(fabs(l-lo)<1e-15*l&&it>10)break;}return l;}
// T = G G^T with G>=0 -> psd with nonnegative entries (add small positive part)
static double ratio(int n,double G[D][D],int t,int M){double T[D][D];for(int i=0;i<n;i++)for(int j=0;j<n;j++){double s=1e-12;for(int k=0;k<n;k++)s+=G[i][k]*G[j][k];T[i][j]=s;}double l=topev(n,T);for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]/=l;double X[D][D],Y[D][D];powm(n,T,t,X);powm(n,T,M-t,Y);double s=tr(n,X)-1;if(s<1e-7)return 0;double z1=0,z2=0,d=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){z1+=X[i][j]*X[j][i];z2+=X[i][j]*Y[j][i];}for(int i=0;i<n;i++)for(int j=0;j<n;j++)d+=fabs(X[i][j]*X[j][i]/z1-X[i][j]*Y[j][i]/z2);return d/s;}
int main(int c,char**v){srand(c>1?atoi(v[1]):1);double best=0;long cnt=0;for(int rs=0;rs<60;rs++){int n=2+rand()%5,t=1+rand()%3,M=2*t+(rnd()<0.5?1000:rand()%6);double G[D][D];for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=fabs(gs());double r=ratio(n,G,t,M);double st=1;for(int it=0;it<20000;it++){double H[D][D];memcpy(H,G,sizeof(H));int i=rand()%n,j=rand()%n;H[i][j]=fabs(H[i][j]*exp(st*gs())+(rnd()<0.2?st*0.1*gs():0));double q=ratio(n,H,t,M);cnt++;if(q>r){r=q;memcpy(G,H,sizeof(H));st*=1.3;}else st*=0.997;if(st<1e-4)st=1;if(st>3)st=3;}if(r>best){best=r;printf("n=%d t=%d M=%d sup|dF|/S(N-) = %.5f\n",n,t,M,r);}}
 printf("C.6(a): %ld evaluations, max ratio %.5f (claim <= 4)\n",cnt,best);
 // C.1(c),(d) type: T commuting with involution C: T=[[a,b],[b,a]] blocks (a+b even, a-b odd), both psd
 double w1=0,w2=0,w3=0;long q=0;for(int it=0;it<300000;it++){int n=1+rand()%6;double e[D],o[D];double sc=pow(10,-3*rnd());e[0]=1;for(int i=1;i<n;i++)e[i]=sc*rnd();for(int i=0;i<n;i++)o[i]=sc*rnd();int m=1+rand()%4;double E1=0,O1=0,E2=0,O2=0;for(int i=0;i<n;i++){E1+=pow(e[i],m);O1+=pow(o[i],m);E2+=pow(e[i],2*m);O2+=pow(o[i],2*m);}double Z1=E1+O1,Z2=E2+O2,o1=O1/Z1,o2=O2/Z2,d=2*log(Z1)-log(Z2);double r=o2/(o1*o1*exp(d));if(r>w1)w1=r;
   // (d): Z^tw=Tr X^k, Z=Tr Y^k with Z^tw<=Z at the needed k: random spectra close to each other
   double y[D],x[D];y[0]=1;x[0]=exp(-sc*rnd());for(int i=1;i<n;i++){y[i]=rnd();x[i]=y[i]*exp((rnd()-0.7)*sc);}int k=1+rand()%4;double tk[5],sk[5];for(int j=0;j<5;j++){tk[j]=sk[j]=0;for(int i=0;i<n;i++){tk[j]+=pow(y[i],k<<j);sk[j]+=pow(x[i],k<<j);}}
   if(sk[0]<=tk[0]&&sk[1]<=tk[1]&&sk[2]<=tk[2]){double g1=log(tk[1]/sk[1]),g2=log(tk[2]/sk[2]),d0=2*log(tk[0])-log(tk[1]);double rr=g2/(3*g1+d0);if(rr>w2)w2=rr;q++;}
   int Mp=2*k+rand()%(30*k);double a=0,b=0;for(int i=0;i<n;i++){a+=pow(y[i],Mp);b+=pow(x[i],Mp);}double S=tk[0]-1;if(sk[0]<=tk[0]&&sk[1]<=tk[1]){double rr=log(a/b)/(((double)Mp/k-1)*(log(tk[1]/sk[1])+S));if(tk[0]>1+1e-9&&rr>w3)w3=rr;}}
 printf("C.1(c) worst %.6f, C.1(d) worst %.6f (%ld), long side remark worst %.6f (all claims <=1)\n",w1,w2,q,w3);}
