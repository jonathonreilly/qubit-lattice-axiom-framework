// (T) for the d=4 FACE model with group S3 on the torus (n1,n2,M3,M4)=(2,1,2,2): Z from direction 1 and from direction 3; positivity of T_3=w^{1/2}KA w^{1/2}.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int P[6][3]={{0,1,2},{1,2,0},{2,0,1},{1,0,2},{0,2,1},{2,1,0}},M[6][6],I6[6];static double f[6];static double B=0.8,L;
static void init(){for(int a=0;a<6;a++)for(int b=0;b<6;b++){int r[3];for(int k=0;k<3;k++)r[k]=P[a][P[b][k]];for(int c=0;c<6;c++)if(P[c][0]==r[0]&&P[c][1]==r[1]&&P[c][2]==r[2])M[a][b]=c;}
 for(int a=0;a<6;a++)for(int b=0;b<6;b++)if(M[a][b]==0)I6[a]=b;for(int a=0;a<6;a++){int t=0;for(int k=0;k<3;k++)t+=(P[a][k]==k);f[a]=(t-1)/2.0;}}
#define IP(a,b) f[M[a][I6[b]]]
static double K[1296][1296],A[1296][1296],T[1296][1296];
static double low(int n){static double X[1296][1296];static int used[1296];memcpy(X,T,sizeof X);double mx=0,lo=0;for(int i=0;i<n;i++){used[i]=0;if(X[i][i]>mx)mx=X[i][i];}
 for(int s=0;s<n;s++){int p=-1;double b=-1e300;for(int i=0;i<n;i++)if(!used[i]){if(X[i][i]>b){b=X[i][i];p=i;}if(X[i][i]<lo)lo=X[i][i];}if(b<1e-11*mx)break;used[p]=1;for(int i=0;i<n;i++)if(!used[i]){double g=X[i][p]/b;if(g!=0)for(int j=0;j<n;j++)if(!used[j])X[i][j]-=g*X[p][j];}}
 for(int i=0;i<n;i++)if(!used[i]&&X[i][i]<lo)lo=X[i][i];return lo/mx;}
int main(){init(); for(int il=0;il<3;il++){ L=il==0?0.5:il==1?0.05:-0.5;
 // direction 3: slice Q(u,x4), u=0,1 (n1=2,n2=1), x4=0,1; index = u+2*x4 ; site-bonds: mu=1: (u,1-u) twice, mu=2: self bond value 1
 static int q[1296][4];for(int s=0;s<1296;s++){q[s][0]=s%6;q[s][1]=s/6%6;q[s][2]=s/36%6;q[s][3]=s/216;}
 memset(A,0,sizeof A);double w[1296],F[1296];for(int s=0;s<1296;s++){double e=0;for(int x=0;x<2;x++)for(int u=0;u<2;u++)e+=B*(IP(q[s][u+2*x],q[s][1-u+2*x])+1);w[s]=exp(e/2);F[s]=exp(e);}
 for(int g=0;g<1296;g++)for(int s=0;s<1296;s++){int r[4];for(int x=0;x<2;x++)for(int u=0;u<2;u++)r[u+2*x]=M[M[q[g][u+2*x]][q[s][u+2*x]]][I6[q[g][u+2*(1-x)]]];A[r[0]+6*r[1]+36*r[2]+216*r[3]][s]+=F[g]/1296;}
 for(int s=0;s<1296;s++)for(int t=0;t<1296;t++){double e=0;for(int k=0;k<4;k++)e+=L*IP(q[s][k],q[t][k]);K[s][t]=exp(e)/1296;}
 for(int s=0;s<1296;s++){double r[1296];memset(r,0,sizeof r);for(int m=0;m<1296;m++){double k=K[s][m];if(A[m]!=0)for(int t=0;t<1296;t++)r[t]+=k*A[m][t];}for(int t=0;t<1296;t++)T[s][t]=w[s]*r[t]*w[t];}
 double as=0,mx=0;for(int s=0;s<1296;s++)for(int t=0;t<1296;t++){double d=fabs(T[s][t]-T[t][s]);if(d>as)as=d;if(T[s][t]>mx)mx=T[s][t];}
 double Z3=0;for(int s=0;s<1296;s++)for(int t=0;t<1296;t++)Z3+=T[s][t]*T[t][s];
 // direction 1 with n2=1: slice variables q_3(x),q_4(x), x in (Z/2)^2 : 8 variables, too many; use Monte-free check through a direct sum: Z=sum over the two rows a,b in G^8
 // rows: weight exp(2B sum <a,b> + L(P(a)+P(b)) + self bonds). Use character-free trick: Z1 = sum_a e^{L P(a)} (E e^{LP})(a), E=product of 8 one-site kernels exp(2B<.,.>)
 long N=1679616; static double v[1679616],t2[1679616],e8[1679616]; for(long i=0;i<N;i++){int c[8];long j=i;for(int k=0;k<8;k++){c[k]=j%6;j/=6;} // c[x3+2x4]=q3, c[4+x3+2x4]=q4
   double p=0;for(int x3=0;x3<2;x3++)for(int x4=0;x4<2;x4++){int x=x3+2*x4,xp3=(1-x3)+2*x4,xp4=x3+2*(1-x4);p+=f[M[M[c[x]][c[4+xp3]]][M[I6[c[xp4]]][I6[c[4+x]]]]];}e8[i]=exp(L*p);v[i]=e8[i];}
 long st=1;for(int k=0;k<8;k++){memset(t2,0,sizeof t2);for(long i=0;i<N;i++){int a=(i/st)%6;for(int b=0;b<6;b++)t2[i+(long)(b-a)*st]+=exp(2*B*IP(a,b))/6*v[i];}memcpy(v,t2,sizeof v);st*=6;}
 double Z1=0;for(long i=0;i<N;i++)Z1+=e8[i]*v[i]/N; Z1*=exp(16*B); // self bonds mu=2: 2*8 sites... 16 terms of value 1
 printf("lambda=% .2f: Z(dir 3)=%.12e  Z(dir 1)=%.12e  asym=%.1e  most negative Schur diag/max=%.2e\n",L,Z3,Z1,as/mx,low(1296));} }
