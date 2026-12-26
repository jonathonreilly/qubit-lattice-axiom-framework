/* GUIDE. 2D O(4) model, periodic n x n, single-cluster updates; prints mean bond energy e(b,n) with batch error. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t S[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static double U(void){uint64_t r=rl(S[1]*5,7)*9,u=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=u;S[3]=rl(S[3],45);return(r>>11)*0x1p-53;}
static void sph(double*v){double n;do{n=0;for(int i=0;i<4;i++){v[i]=2*U()-1;n+=v[i]*v[i];}}while(n>1||n<1e-9);n=1/sqrt(n);for(int i=0;i<4;i++)v[i]*=n;}
static double s[256][4];static int nb[256][4],n,V,st[256];static char in[256];
static double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];}
static double en(void){double e=0;for(int x=0;x<V;x++)e+=dot(s[x],s[nb[x][0]])+dot(s[x],s[nb[x][1]]);return e/(2*V);}
static int wolff(double b){double r[4];sph(r);int x=U()*V,k=0,c=0;for(int i=0;i<V;i++)in[i]=0;in[x]=1;st[k++]=x;
 double p=dot(s[x],r);for(int i=0;i<4;i++)s[x][i]-=2*p*r[i];
 while(k){int y=st[--k];c++;double py=dot(s[y],r);for(int d=0;d<4;d++){int z=nb[y][d];if(in[z])continue;double pz=dot(s[z],r);double a=2*b*py*pz; /* y already flipped */
   if(a<0&&U()<1-exp(a)){in[z]=1;for(int i=0;i<4;i++)s[z][i]-=2*pz*r[i];st[k++]=z;}}}return c;}
int main(int c,char**v){n=atoi(v[1]);V=n*n;double b=atof(v[2]);long N=atol(v[3]);S[0]=atol(v[4])*0x9E3779B97F4A7C15ull+1;S[1]=S[0]*31+7;S[2]=S[1]^0xABCDEF;S[3]=99;for(int i=0;i<50;i++)U();
 for(int x=0;x<V;x++){int i=x%n,j=x/n;nb[x][0]=(i+1)%n+n*j;nb[x][1]=i+n*((j+1)%n);nb[x][2]=(i+n-1)%n+n*j;nb[x][3]=i+n*((j+n-1)%n);sph(s[x]);}
 double sz=0;int m=0;for(int i=0;i<4000;i++){int q=wolff(b);if(i>1000){sz+=q;m++;}}int per=(int)(V/(sz/m))+1;int B=50;double a=0,q=0;
 for(int k=0;k<B;k++){double z=0;for(long i=0;i<N/B;i++){for(int j=0;j<per;j++)wolff(b);z+=en();}z/=N/B;a+=z;q+=z*z;}a/=B;printf("%d %.4f %.8f %.8f\n",n,b,a,sqrt((q/B-a*a)/(B-1)));}
