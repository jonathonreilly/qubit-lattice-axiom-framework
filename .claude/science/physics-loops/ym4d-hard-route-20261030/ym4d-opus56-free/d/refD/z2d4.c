// refD: d=4 geometry with beta_34=lambda>0, group Z_2 (so that it can be diagonalised): transverse torus 2x2, 8 edges, w columns, 2^(8w) states.
// Tests the rotated-frame statement (S2): log mu_1(U) independent of the holonomies h_x=+-1 up to an error decaying with w; also gauge covariance and mu_2/mu_1.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int w;static long dim;static float*mv,*x,*y;static double beta,lam;
static int S(int a,int b){return (a&1)+2*(b&1);} // site (x3,x4)
static int bit(int u,int al,int s){return 8*u+4*al+s;} // q_{3+al}(u, site s)
static void setm(int U[4][8]){for(long c=0;c<dim;c++){double e=0;for(int u=0;u<w;u++){int u2=(u+1)%w;for(int a=0;a<2;a++)for(int b=0;b<2;b++){int s=S(a,b);for(int al=0;al<2;al++){int s2=al==0?S(a+1,b):S(a,b+1);int p=((c>>bit(u,al,s))&1)^((c>>bit(u2,al,s))&1);int sg=(p?-1:1)*U[s][u]*U[s2][u];e+=beta*sg;}
   int p=((c>>bit(u,0,s))&1)^((c>>bit(u,1,S(a+1,b)))&1)^((c>>bit(u,0,S(a,b+1)))&1)^((c>>bit(u,1,s))&1);e+=lam*(p?-1:1);}}mv[c]=(float)exp(e/2);}}
static void appK(float*v){float A=(float)exp(beta)/2,B=(float)exp(-beta)/2;for(int j=0;j<8*w;j++){long h=1L<<j;for(long b=0;b<dim;b+=2*h)for(long i=b;i<b+h;i++){float p=v[i],q=v[i+h];v[i]=A*p+B*q;v[i+h]=B*p+A*q;}}}
static double top(int*its){double s=0;for(long i=0;i<dim;i++){x[i]=mv[i];s+=(double)x[i]*x[i];}double mu=0,old=0;for(int it=0;it<400;it++){double n=1/sqrt(s);for(long i=0;i<dim;i++)x[i]*=(float)n*mv[i];appK(x);s=0;for(long i=0;i<dim;i++){x[i]*=mv[i];s+=(double)x[i]*x[i];}mu=sqrt(s);*its=it;if(fabs(mu-old)<2e-9*mu)break;old=mu;}return mu;}
int main(int argc,char**argv){beta=atof(argv[1]);lam=atof(argv[2]);w=atoi(argv[3]);dim=1L<<(8*w);mv=malloc(dim*4);x=malloc(dim*4);int hs[7][4]={{1,1,1,1},{-1,1,1,1},{-1,-1,1,1},{-1,1,-1,1},{-1,1,1,-1},{-1,-1,-1,1},{-1,-1,-1,-1}};double m0=0;printf("Z_2, 2x2 transverse torus, beta=%g lambda=%g w=%d states=2^%d\n",beta,lam,w,8*w);
  for(int c=0;c<7;c++){int U[4][8];for(int s=0;s<4;s++)for(int u=0;u<w;u++)U[s][u]=(u==w-1)?hs[c][s]:1;setm(U);int it;double m=top(&it);if(c==0)m0=m;printf("  h=(%2d,%2d,%2d,%2d) log mu1=%.9f  minus h=1: %.3e  (its %d)\n",hs[c][0],hs[c][1],hs[c][2],hs[c][3],log(m),log(m/m0),it);fflush(stdout);}
  {int U[4][8];unsigned r=12345;int g[4][8];for(int s=0;s<4;s++)for(int u=0;u<w;u++){r=r*1103515245u+12345u;g[s][u]=(r>>16)&1?1:-1;}for(int s=0;s<4;s++)for(int u=0;u<w;u++)U[s][u]=g[s][u]*g[s][(u+1)%w]*((u==w-1)?hs[1][s]:1);setm(U);int it;double m=top(&it);printf("  random gauge copy of h=(-1,1,1,1): log mu1=%.9f\n",log(m));}
  return 0;}
