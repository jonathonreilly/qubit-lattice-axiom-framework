// (T) for an anisotropic d=3 Wilson theory with gauge group S3 (class function chi_2/2), torus sides (2,1,2):
// same Z from the transfer operators of directions 1,2,3 and positivity (pivoted Cholesky) of T_1,T_3.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int P[6][3]={{0,1,2},{1,2,0},{2,0,1},{1,0,2},{0,2,1},{2,1,0}},M[6][6],I6[6];static double f[6];static double b12=4.0,b13=0.7,b23=0.7;
static void init(){for(int a=0;a<6;a++)for(int b=0;b<6;b++){int r[3];for(int k=0;k<3;k++)r[k]=P[a][P[b][k]];for(int c=0;c<6;c++)if(P[c][0]==r[0]&&P[c][1]==r[1]&&P[c][2]==r[2])M[a][b]=c;}
 for(int a=0;a<6;a++)for(int b=0;b<6;b++)if(M[a][b]==0)I6[a]=b;for(int a=0;a<6;a++){int t=0;for(int k=0;k<3;k++)t+=(P[a][k]==k);f[a]=(t-1)/2.0;}}
#define PL(a,b,c,d) f[M[M[a][b]][M[I6[c]][I6[d]]]]   // a b c^-1 d^-1
static double T[1296][1296];
static double chol(int n){static double A[1296][1296];double mn=1e9,mx=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=T[i][j];for(int i=0;i<n;i++)if(A[i][i]>mx)mx=A[i][i];double low=0;static int used[1296];for(int i=0;i<n;i++)used[i]=0;
 for(int s=0;s<n;s++){int p=-1;double b=-1e300;for(int i=0;i<n;i++)if(!used[i]&&A[i][i]>b){b=A[i][i];p=i;}for(int i=0;i<n;i++)if(!used[i]&&A[i][i]<low)low=A[i][i];if(b<1e-11*mx)break;used[p]=1;for(int i=0;i<n;i++)if(!used[i]){double g=A[i][p]/b;if(g==0)continue;for(int j=0;j<n;j++)if(!used[j])A[i][j]-=g*A[p][j];}}
 double asym=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){double d=fabs(T[i][j]-T[j][i]);if(d>asym)asym=d;}printf("   max |T-T^t|/max=%.1e, most negative Schur diagonal/max=%.1e\n",asym/mx,low/mx);return low;}
int main(){init();
 // direction 1, cross-section b2=1,b3=2: sites z=0,1 ; links U2(z), U3(z)
 for(int s=0;s<1296;s++)for(int t=0;t<1296;t++)T[s][t]=0;
 for(int s=0;s<1296;s++){int a[4]={s%6,s/6%6,s/36%6,s/216};double V=0;for(int z=0;z<2;z++){int y=1-z;V+=b23*PL(a[z],a[2+z],a[y],a[2+z]);} // U2(z)U3(z+2hat=z)U2(z+3)^-1U3(z)^-1
  for(int t=0;t<1296;t++){int c[4]={t%6,t/6%6,t/36%6,t/216};double W=0;for(int z=0;z<2;z++){int y=1-z;W+=b23*PL(c[z],c[2+z],c[y],c[2+z]);}
   double q=0;for(int g0=0;g0<6;g0++)for(int g1=0;g1<6;g1++){int g[2]={g0,g1};double e=0;for(int z=0;z<2;z++){int y=1-z;e+=b12*PL(g[z],c[z],g[z],a[z])+b13*PL(g[z],c[2+z],g[y],a[2+z]);}q+=exp(e)/36;}
   T[s][t]=exp((V+W)/2)*q/1296;}}
 double Z1=0;for(int s=0;s<1296;s++)for(int t=0;t<1296;t++)Z1+=T[s][t]*T[t][s];printf("direction 1: Z(2,1,2)=%.12e\n",Z1);chol(1296);
 // direction 3, cross-section b1=2,b2=1: sites x=0,1 ; links U1(x),U2(x)
 for(int s=0;s<1296;s++){int a[4]={s%6,s/6%6,s/36%6,s/216};double V=0;for(int x=0;x<2;x++){int y=1-x;V+=b12*PL(a[x],a[2+y],a[x],a[2+x]);}
  for(int t=0;t<1296;t++){int c[4]={t%6,t/6%6,t/36%6,t/216};double W=0;for(int x=0;x<2;x++){int y=1-x;W+=b12*PL(c[x],c[2+y],c[x],c[2+x]);}
   double q=0;for(int g0=0;g0<6;g0++)for(int g1=0;g1<6;g1++){int g[2]={g0,g1};double e=0;for(int x=0;x<2;x++){int y=1-x;e+=b13*PL(g[x],c[x],g[y],a[x])+b23*PL(g[x],c[2+x],g[x],a[2+x]);}q+=exp(e)/36;}
   T[s][t]=exp((V+W)/2)*q/1296;}}
 double Z3=0;for(int s=0;s<1296;s++)for(int t=0;t<1296;t++)Z3+=T[s][t]*T[t][s];printf("direction 3: Z(2,1,2)=%.12e\n",Z3);chol(1296);
 // direction 2, b2=1: Tr T_2, sites (x,z); links U1(x,z),U3(x,z); gauge fix U1(0,z)=1, U3(0,0)=1
 double Z2=0;for(int u=0;u<7776;u++){int a1[2][2]={{0,0},{u%6,u/6%6}},a3[2][2]={{0,u/36%6},{u/216%6,u/1296}};double V=0;for(int x=0;x<2;x++)for(int z=0;z<2;z++)V+=b13*PL(a1[x][z],a3[1-x][z],a1[x][1-z],a3[x][z]);
  double q=0;for(int h=0;h<1296;h++){int g[2][2]={{h%6,h/6%6},{h/36%6,h/216}};double e=0;for(int x=0;x<2;x++)for(int z=0;z<2;z++)e+=b12*PL(g[x][z],a1[x][z],g[1-x][z],a1[x][z])+b23*PL(g[x][z],a3[x][z],g[x][1-z],a3[x][z]);q+=exp(e)/1296;}
  Z2+=exp(V)*q/7776;}
 printf("direction 2: Z(2,1,2)=%.12e\n",Z2);}
