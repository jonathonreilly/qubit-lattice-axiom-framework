// Guide check of one point only: a steep one-well weight exp(J*((1+x)/2)^q) for O(4) spins in 2D (x = s.s')
// compared with the 4D SU(2) gauge theory with the same plaquette weight (x = half trace).
// Mixed starts: does the energy settle at a cold or a hot value? The two transition couplings are bracketed.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s0,s1; static inline uint64_t nx(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
static inline double U(void){return (nx()>>11)*(1.0/9007199254740992.0);}
static void rnd(double*q){double r;do{r=0;for(int i=0;i<4;i++){q[i]=2*U()-1;r+=q[i]*q[i];}}while(r>1||r<1e-6);r=1/sqrt(r);for(int i=0;i<4;i++)q[i]*=r;}
static inline void mul(const double*a,const double*b,double*c){c[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];c[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];c[2]=a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1];c[3]=a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0];}
static inline void cj(const double*a,double*c){c[0]=a[0];c[1]=-a[1];c[2]=-a[2];c[3]=-a[3];}
static int Q; static inline double w(double x){return pow((1+x)*0.5,Q);}
static void small(double eps,double*g){double v[4];rnd(v);double a=eps*U();double n=sqrt(v[1]*v[1]+v[2]*v[2]+v[3]*v[3])+1e-300;g[0]=cos(a);for(int i=1;i<4;i++)g[i]=sin(a)*v[i]/n;}
static double S[1<<16][4];
static void run2(int L,double J,int sw,int start){int N=L*L;for(int i=0;i<N;i++){if(start==0||(start==2&&i<N/2)){S[i][0]=1;S[i][1]=S[i][2]=S[i][3]=0;}else rnd(S[i]);}
 double eps=1.0/sqrt(J*Q/2.0+1),ac=0,e=0;int c=0;for(int t=0;t<sw;t++){for(int k=0;k<N;k++){int x=k%L,y=k/L;int nb[4]={y*L+(x+1)%L,y*L+(x+L-1)%L,((y+1)%L)*L+x,((y+L-1)%L)*L+x};double p[4],g[4];if(nx()&1){small(3*eps*(U()<0.5?1:0.4),g);mul(g,S[k],p);}else rnd(p);double d=0;for(int j=0;j<4;j++){double a=0,b=0;for(int m=0;m<4;m++){a+=S[k][m]*S[nb[j]][m];b+=p[m]*S[nb[j]][m];}d+=w(b)-w(a);}if(d>=0||U()<exp(J*d)){for(int m=0;m<4;m++)S[k][m]=p[m];ac++;}}
 if(t>=sw/2){double s=0;for(int k=0;k<N;k++){int x=k%L,y=k/L,a=y*L+(x+1)%L,b=((y+1)%L)*L+x;double u=0,v=0;for(int m=0;m<4;m++){u+=S[k][m]*S[a][m];v+=S[k][m]*S[b][m];}s+=w(u)+w(v);}e+=s/(2*N);c++;}}
 printf("2D q=%d L=%d J=%.3f start=%d  <w>=%.4f\n",Q,L,J,start,e/c);fflush(stdout);}
static double (*V)[4][4];
static void run4(int L,double J,int sw,int start){int N=L*L*L*L;int st[4]={1,L,L*L,L*L*L};V=realloc(V,sizeof(double)*16*N);
 for(int i=0;i<N;i++)for(int m=0;m<4;m++){int t=i/(L*L*L);if(start==0||(start==2&&t<L/2)){V[i][m][0]=1;V[i][m][1]=V[i][m][2]=V[i][m][3]=0;}else rnd(V[i][m]);}
 #define UP(i,m) (((i)/st[m])%L==L-1?(i)-(L-1)*st[m]:(i)+st[m])
 #define DN(i,m) (((i)/st[m])%L==0?(i)+(L-1)*st[m]:(i)-st[m])
 double eps=1.0/sqrt(1.5*J*Q/2.0+1),e=0;int c=0;for(int t=0;t<sw;t++){for(int i=0;i<N;i++)for(int m=0;m<4;m++){double st6[6][4];int k=0;int im=UP(i,m);for(int n=0;n<4;n++)if(n!=m){double a[4],b[4],x[4],y[4];int in=UP(i,n);cj(V[in][m],a);mul(V[im][n],a,x);cj(V[i][n],b);mul(x,b,st6[k++]);int jn=DN(i,n),jm=UP(jn,m);cj(V[jm][n],a);cj(V[jn][m],b);mul(a,b,x);mul(x,V[jn][n],y);for(int z=0;z<4;z++)st6[k][z]=y[z];k++;}
   for(int h=0;h<2;h++){double p[4],g[4];if(nx()&1){small(3*eps*(U()<0.5?1:0.4),g);mul(g,V[i][m],p);}else rnd(p);double d=0;for(int j=0;j<6;j++){double a[4],b[4];mul(V[i][m],st6[j],a);mul(p,st6[j],b);d+=w(b[0])-w(a[0]);}if(d>=0||U()<exp(J*d))for(int z=0;z<4;z++)V[i][m][z]=p[z];}}
  if(t>=sw/2){double s=0;for(int i=0;i<N;i++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){double a[4],b[4],x[4],y[4];mul(V[i][m],V[UP(i,m)][n],x);cj(V[UP(i,n)][m],a);mul(x,a,y);cj(V[i][n],b);mul(y,b,x);s+=w(x[0]);}e+=s/(6*N);c++;}
  if(t%50==49)for(int i=0;i<N;i++)for(int m=0;m<4;m++){double r=0;for(int z=0;z<4;z++)r+=V[i][m][z]*V[i][m][z];r=1/sqrt(r);for(int z=0;z<4;z++)V[i][m][z]*=r;}}
 printf("4D q=%d L=%d J=%.3f start=%d  <w>=%.4f\n",Q,L,J,start,e/c);fflush(stdout);}
int main(int c,char**v){s0=88172645463325252ull;s1=1181783497276652981ull;int d=atoi(v[1]);Q=atoi(v[2]);int L=atoi(v[3]);int sw=atoi(v[4]);for(int i=5;i<c;i++){double J=atof(v[i]);for(int st=0;st<2;st++){if(d==2)run2(L,J,sw,st);else run4(L,J,sw,st);}}}
