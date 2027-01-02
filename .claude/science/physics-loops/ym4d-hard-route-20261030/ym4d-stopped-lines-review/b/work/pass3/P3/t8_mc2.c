/* Own check of T8, s = 2: H_b(2) = <K> - <J^2>, K = b S''(0), J = b S'(0) by central differences in the total angle alpha.
   Slab 2^3 x 2, trivial walls at t=0,2, Kennedy-Pendleton heat bath, 3 directions x 3 colours averaged. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a[4];} Q;
static uint64_t st; static inline double rnd(void){ uint64_t z=(st+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; z^=z>>31; return ((z>>11)+0.5)/9007199254740992.0;}
static inline Q mul(Q x,Q y){Q r;double*a=x.a,*b=y.a;
 r.a[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3]; r.a[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];
 r.a[2]=a[0]*b[2]+a[2]*b[0]+a[3]*b[1]-a[1]*b[3]; r.a[3]=a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1]; return r;}
static inline Q inv(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
#define SS 2
static Q U[SS+1][SS*SS*SS][4]; static int up[SS*SS*SS][4],dn[SS*SS*SS][4]; static double b;
static double act(int m0,int c,double al){ double S=0; Q g[SS+1]; for(int t=0;t<=SS;t++){double th=al*t/(SS*SS); Q q={{cos(th),0,0,0}}; q.a[1+c]=sin(th); g[t]=q;}
 #define LK(t,x,m) ((m)==m0? mul(g[t],U[t][x][m]):U[t][x][m])
 for(int t=0;t<SS;t++)for(int x=0;x<SS*SS*SS;x++)for(int k=1;k<4;k++){ if(k!=m0&&0)continue;
   Q p=mul(mul(U[t][x][0],LK(t+1,x,k)),mul(inv(U[t][up[x][k]][0]),inv(LK(t,x,k)))); S+=1-p.a[0];}
 for(int t=1;t<SS;t++)for(int x=0;x<SS*SS*SS;x++)for(int m=1;m<4;m++)for(int k=m+1;k<4;k++){
   Q p=mul(mul(LK(t,x,m),LK(t,up[x][m],k)),mul(inv(LK(t,up[x][k],m)),inv(LK(t,x,k)))); S+=1-p.a[0];}
 return S;}
static void upd(int t,int x,int m){ Q A={{0,0,0,0}};
 #define AD(q) {Q w=q;for(int i=0;i<4;i++)A.a[i]+=w.a[i];}
 if(m==0){ for(int k=1;k<4;k++){int xp=up[x][k],xm=dn[x][k];
   AD(mul(mul(U[t+1][x][k],inv(U[t][xp][0])),inv(U[t][x][k])));
   AD(mul(mul(inv(U[t+1][xm][k]),inv(U[t][xm][0])),U[t][xm][k])); } }
 else { int xm1=up[x][m]; for(int k=1;k<4;k++)if(k!=m){int xp=up[x][k],xd=dn[x][k];
   AD(mul(mul(U[t][xm1][k],inv(U[t][xp][m])),inv(U[t][x][k])));
   AD(mul(mul(inv(U[t][up[xd][m]][k]),inv(U[t][xd][m])),U[t][xd][k])); }
   AD(mul(mul(U[t][xm1][0],inv(U[t+1][x][m])),inv(U[t][x][0])));
   AD(mul(mul(inv(U[t-1][xm1][0]),inv(U[t-1][x][m])),U[t-1][x][0])); }
 double k=sqrt(A.a[0]*A.a[0]+A.a[1]*A.a[1]+A.a[2]*A.a[2]+A.a[3]*A.a[3]),bk=b*k,x0;
 for(;;){double r1=rnd(),r2=rnd(),r3=rnd(),r4=rnd();double c=cos(2*M_PI*r2);double d=-(log(r1)+c*c*log(r3))/bk; if(r4*r4<=1-0.5*d&&d<=2){x0=1-d;break;}}
 double r=sqrt(fmax(0,1-x0*x0)),ct=2*rnd()-1,sn=sqrt(1-ct*ct),ph=2*M_PI*rnd(); Q g={{x0,r*sn*cos(ph),r*sn*sin(ph),r*ct}};
 for(int i=0;i<4;i++)A.a[i]/=k; Q w=mul(g,inv(A)); double n=0; for(int i=0;i<4;i++)n+=w.a[i]*w.a[i]; n=1/sqrt(n); for(int i=0;i<4;i++)w.a[i]*=n; U[t][x][m]=w; }
int main(int ac,char**av){ b=atof(av[1]); long N=atol(av[2]); st=atol(av[3])*7919+13; double F=-0.219940; int V=SS*SS*SS;
 for(int x=0;x<V;x++){int c[3]={x%SS,(x/SS)%SS,x/SS/SS};for(int m=1;m<4;m++){int y[3]={c[0],c[1],c[2]};y[m-1]=(c[m-1]+1)%SS;up[x][m]=y[0]+SS*(y[1]+SS*y[2]);y[m-1]=(c[m-1]+SS-1)%SS;dn[x][m]=y[0]+SS*(y[1]+SS*y[2]);}}
 for(int t=0;t<=SS;t++)for(int x=0;x<V;x++)for(int m=0;m<4;m++)U[t][x][m]=(Q){{1,0,0,0}};
 int nb=50; double s1=0,s2=0,h=0.02; long per=N/nb;
 for(int bl=-2;bl<nb;bl++){ double acc=0; for(long i=0;i<per;i++){ for(int t=0;t<SS;t++)for(int x=0;x<V;x++){upd(t,x,0); if(t>0)for(int m=1;m<4;m++)upd(t,x,m);}
   for(int t=SS-1;t>=1;t--){ static Q G[SS*SS*SS]; for(int x=0;x<V;x++)G[x]=inv(U[t][x][0]);
     for(int x=0;x<V;x++){ U[t][x][0]=mul(G[x],U[t][x][0]); U[t-1][x][0]=mul(U[t-1][x][0],inv(G[x])); for(int m=1;m<4;m++)U[t][x][m]=mul(mul(G[x],U[t][x][m]),inv(G[up[x][m]])); } }
   if(bl<0)continue; double S0=act(1,0,0),e=0; for(int m=1;m<4;m++)for(int c=0;c<3;c++){double p=act(m,c,h),q=act(m,c,-h);double J=b*(p-q)/(2*h),K=b*(p+q-2*S0)/(h*h);e+=K-J*J;} acc+=e/9; }
  if(bl>=0){acc/=per;s1+=acc;s2+=acc*acc;} }
 double H=s1/nb,er=sqrt((s2/nb-H*H)/(nb-1)); printf("s=2 b=%g N=%ld H=%.5f +- %.5f  c=b(H-b-F)= %.4f +- %.4f\n",b,N,H,er,b*(H-b-F),b*er); return 0;}
