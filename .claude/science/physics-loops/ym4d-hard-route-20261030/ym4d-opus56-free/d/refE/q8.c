// Finite group test (Q8) of: Z^k(M3,M4) = Tr T3^{M3} C^k, symmetry under 3<->4, C Omega = Omega, on degenerate lattices (n=1, sides 1 and 2)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int mt[8][8],iv[8];double re[8];
int enc(int*q){ // elements: 0..3 = 1,i,j,k ; +4 = minus
 for(int c=0;c<4;c++){if(q[c]==1)return c;if(q[c]==-1)return c+4;}return -1;}
void dec(int e,int*q){memset(q,0,16);q[e&3]=e<4?1:-1;}
void init(void){for(int a=0;a<8;a++){int x[4];dec(a,x);re[a]=x[0];int xi[4]={x[0],-x[1],-x[2],-x[3]};iv[a]=enc(xi);for(int b=0;b<8;b++){int y[4];dec(b,y);int z[4]={x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3],x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2],x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1],x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0]};mt[a][b]=enc(z);}}}
int M(int a,int b){return mt[a][b];}
int main(int c,char**v){init();double beta=atof(v[1]);
 // brute force on n=1, (M3,M4)
 for(int cfg=0;cfg<3;cfg++){int M3=cfg==1?2:1,M4=cfg==2?2:1;int N=M3*M4;double Z[2]={0,0};long tot=1;for(int i=0;i<4*N;i++)tot*=8;
  for(long e=0;e<tot;e++){int U[4][2];long t=e;for(int s=0;s<N;s++)for(int m=0;m<4;m++){U[m][s]=t&7;t>>=3;}
   double S0=0,S1=0;for(int s=0;s<N;s++){int x3=M3==2?s:0,x4=M4==2?s:0;int nb[4]={s,s,M3==2?1-s:s,M4==2?1-s:s};
    for(int m=0;m<4;m++)for(int q=m+1;q<4;q++){int p=M(M(U[m][s],U[q][nb[m]]),M(iv[U[m][nb[q]]],iv[U[q][s]]));double r=re[p];int eta0=(m==0&&q==1)?-1:1;int eta1=eta0;if(m==2&&q==3&&x3==M3-1&&x4==M4-1)eta1=-1;S0+=1-eta0*r;S1+=1-eta1*r;}}
   Z[0]+=exp(-beta*S0);Z[1]+=exp(-beta*S1);}
  printf("brute M3=%d M4=%d  Z0=%.12e Z1=%.12e\n",M3,M4,Z[0]/tot,Z[1]/tot);}
 // transfer matrix n=1, M4=1: states (U1,U2,U4)
 static double T[512][512];static double A[512][512];
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){int u[3]={a&7,(a>>3)&7,a>>6},w[3]={b&7,(b>>3)&7,b>>6};
  double Va=(1+re[M(M(u[0],u[1]),M(iv[u[0]],iv[u[1]]))])+(1-re[M(M(u[0],u[2]),M(iv[u[0]],iv[u[2]]))])+(1-re[M(M(u[1],u[2]),M(iv[u[1]],iv[u[2]]))]);
  double Vb=(1+re[M(M(w[0],w[1]),M(iv[w[0]],iv[w[1]]))])+(1-re[M(M(w[0],w[2]),M(iv[w[0]],iv[w[2]]))])+(1-re[M(M(w[1],w[2]),M(iv[w[1]],iv[w[2]]))]);
  double s=0;for(int g=0;g<8;g++){double d=0;for(int l=0;l<3;l++)d+=1-re[M(u[l],iv[M(M(g,w[l]),iv[g])])];s+=exp(-beta*d);}
  T[a][b]=exp(-beta*(Va+Vb)/2)*s/8/512;}
 double t1=0,t1c=0,t2=0,t2c=0;for(int a=0;a<512;a++){int ca=a^(4<<6);t1+=T[a][a];t1c+=T[a][ca];for(int b=0;b<512;b++){t2+=T[a][b]*T[b][a];t2c+=T[a][b]*T[b][ca];}}
 printf("trace M4=1: Tr T=%.12e Tr TC=%.12e  Tr T^2=%.12e Tr T^2 C=%.12e\n",t1,t1c,t2,t2c);
 // symmetry of T and commutation with C
 double as=0,cc=0;for(int a=0;a<512;a++)for(int b=0;b<512;b++){as=fmax(as,fabs(T[a][b]-T[b][a]));cc=fmax(cc,fabs(T[a^(4<<6)][b^(4<<6)]-T[a][b]));}
 printf("asymmetry %.1e, [T,C] %.1e\n",as,cc);
 // spectrum by Jacobi on flip-even sector: symmetrise states a and Ca (256 dim)
 static double B[256][256];for(int i=0;i<256;i++)for(int j=0;j<256;j++)B[i][j]=T[i][j]+T[i][j^(4<<6)];
 int n=256;for(int sw=0;sw<30;sw++){double off=0;for(int p=0;p<n;p++)for(int q=p+1;q<n;q++)off+=B[p][q]*B[p][q];if(off<1e-30*B[0][0])break;
  for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){if(fabs(B[p][q])<1e-300)continue;double th=(B[q][q]-B[p][p])/(2*B[p][q]);double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1));double cs=1/sqrt(t*t+1),sn=t*cs;for(int k=0;k<n;k++){double x=B[k][p],y=B[k][q];B[k][p]=cs*x-sn*y;B[k][q]=sn*x+cs*y;}for(int k=0;k<n;k++){double x=B[p][k],y=B[q][k];B[p][k]=cs*x-sn*y;B[q][k]=sn*x+cs*y;}}}
 double ev[256];for(int i=0;i<n;i++)ev[i]=B[i][i];for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(ev[j]>ev[i]){double t=ev[i];ev[i]=ev[j];ev[j]=t;}
 printf("flip-even spectrum M4=1 (ratio to top):");for(int i=0;i<10;i++)printf(" %.5f",ev[i]/ev[0]);printf("  min eigenvalue/top %.2e\n",ev[255]/ev[0]);
 double z1=0,z2=0,z4=0;for(int i=0;i<n;i++){z1+=ev[i];z2+=ev[i]*ev[i];z4+=pow(ev[i],4);}
 printf("(Z0+Z1)/2 (M3=1)=%.12e trace even=%.12e ; (M3=2) %.12e %.12e ;  P=%.5f  s=%.5f <= e^P-1=%.5f\n",(t1+t1c)/2,z1,(t2+t2c)/2,z2,2*log(z2)-log(z4),z2/ev[0]/ev[0]-1,z2*z2/z4-1);
 return 0;}
