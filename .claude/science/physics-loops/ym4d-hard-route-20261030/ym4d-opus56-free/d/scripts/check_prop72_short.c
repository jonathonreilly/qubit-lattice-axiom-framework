// Exact test, on finite chains, of every inequality in the proof of Proposition 7.2 (four bridges of equal length, monotone in the length).
// T: n x n, positive entries, positive semidefinite, largest eigenvalue 1, commuting with a permutation sig.
// rule o(a,b,c) on three consecutive states, reversal invariant, sig invariant (w = 2: distance <= 1 on each side).
// rho = K_t(x,x)^{1/2}, M = Z_t.  usage: check_prop72_short n t seed spread
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 4
static int n,t; static const int w=2; static double T[N][N],K[400][N][N]; static int o[N][N][N], sig[N];
static double rnd(void){return rand()/(RAND_MAX+1.0);}
#define R0 60
static double dist[2*R0+1];
// distribution of S over loops of length L with closing sg (sg = identity or sig): states a=x_0,b=x_1,...; x_{L}=sg x_0
static double loopdist(int L,const int*sg,double*D){ static double A[N][N][2*R0+1],B[N][N][2*R0+1]; for(int s=0;s<=2*R0;s++)D[s]=0; double Z=0;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){ memset(A,0,sizeof A); A[a][b][R0]=T[a][b];
    for(int j=2;j<=L+1;j++){ memset(B,0,sizeof B);
      for(int p=0;p<n;p++)for(int q=0;q<n;q++)for(int s=0;s<=2*R0;s++){double x=A[p][q][s]; if(x==0)continue;
        for(int r=0;r<n;r++){ if(j==L&&r!=sg[a])continue; if(j==L+1&&r!=sg[b])continue; double f=(j<=L)?T[q][r]:1; int k=s+o[p][q][r]; if(k<0||k>2*R0){puts("range");exit(1);} B[q][r][k]+=x*f; } }
      memcpy(A,B,sizeof A);}
    for(int p=0;p<n;p++)for(int q=0;q<n;q++)for(int s=0;s<=2*R0;s++){D[s]+=A[p][q][s];Z+=A[p][q][s];} }
  return Z; }
int main(int c,char**v){ (void)c; n=atoi(v[1]);t=atoi(v[2]);int seed=atoi(v[3]);double sp=atof(v[4]);srand(seed*131+7);rnd();
  int id[N];for(int i=0;i<n;i++)id[i]=i; for(int i=0;i<n;i++)sig[i]=(i^1)<n?(i^1):i;
  double G[N][N],H[N][N];for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=(i==j?1:0)*(0.6+0.8*rnd())+sp*rnd()*rnd();
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i][j]=0.5*(G[i][j]+G[sig[i]][sig[j]]);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){T[i][j]=0;for(int k=0;k<n;k++)T[i][j]+=H[i][k]*H[j][k];}
  double x[N],lam=1;for(int i=0;i<n;i++)x[i]=1+0.1*i;for(int it=0;it<200000;it++){double y[N],s=0;for(int i=0;i<n;i++){y[i]=0;for(int j=0;j<n;j++)y[i]+=T[i][j]*x[j];s+=y[i]*y[i];}s=sqrt(s);for(int i=0;i<n;i++)x[i]=y[i]/s;lam=s;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]/=lam;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)K[0][i][j]=(i==j);
  for(int m=1;m<400;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){K[m][i][j]=0;for(int k=0;k<n;k++)K[m][i][j]+=K[m-1][i][k]*T[k][j];}
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int d=0;d<n;d++)o[a][b][d]=99;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int d=0;d<n;d++)if(o[a][b][d]==99){int val=(a==b&&b==d)?0:(int)floor(3*rnd())-1;
    o[a][b][d]=o[d][b][a]=o[sig[a]][sig[b]][sig[d]]=o[sig[d]][sig[b]][sig[a]]=val;}
  double Zt[400],Zs[400];for(int m=0;m<400;m++){Zt[m]=Zs[m]=0;for(int i=0;i<n;i++){Zt[m]+=K[m][i][i];Zs[m]+=K[m][i][sig[i]];}}
  double rho[N];for(int i=0;i<n;i++)rho[i]=sqrt(K[t][i][i]); double M=Zt[t];
  double Z=loopdist(2*t,id,dist); if(fabs(Z-Zt[2*t])>1e-9*M){printf("trace mismatch %g %g\n",Z,Zt[2*t]);return 1;}
  static double dl[2*R0+1]; int kk=2; double ZL=loopdist(2*kk*t,sig,dl); if(fabs(ZL-Zs[2*kk*t])>1e-9*M){printf("sig trace mismatch %g %g\n",ZL,Zs[2*kk*t]);return 1;}
  int viol=0; double kmax=0; for(int m=t;m<=6*t;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){double q=K[m][i][j]/(rho[i]*rho[j]);if(q>kmax)kmax=q;}
  if(kmax>1+1e-10){viol++;printf("k_n > 1: %g\n",kmax);}
  { double g[N];for(int i=0;i<n;i++){g[i]=0;for(int j=0;j<n;j++)g[i]+=K[w][i][j]*rho[j]/rho[i];} for(int m=1;m<4*t;m++){double q=0,q1=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){q+=K[m][i][j]*rho[i]*rho[j];q1+=g[i]*K[m][i][j]*rho[i]*rho[j];} if(q>M*(1+1e-10)||q1>M*(1+1e-10)){viol++;printf("int k or int g k > M\n");}}}
  static double W[N][N][N];memset(W,0,sizeof W);for(int a=0;a<n;a++)for(int f=0;f<n;f++)for(int l=0;l<n;l++)W[a][f][l]=T[a][f]*T[f][l];
  for(int del=0;del<=3;del++){ double eps=0;for(int s=0;s<=2*R0;s++)if(abs(s-R0)>del)eps+=dist[s];eps/=Z;
    static double Psi[N*N*N*N];memset(Psi,0,sizeof Psi);
    for(int a=0;a<n;a++)for(int f1=0;f1<n;f1++)for(int f2=0;f2<n;f2++)for(int f3=0;f3<n;f3++)for(int f4=0;f4<n;f4++){
      int mx=o[f3][a][f1]-o[f4][a][f1]-o[f3][a][f2]+o[f4][a][f2]; if(mx<=2*del)continue;
      for(int l1=0;l1<n;l1++)for(int l2=0;l2<n;l2++)for(int l3=0;l3<n;l3++)for(int l4=0;l4<n;l4++)
        Psi[l1+n*(l2+n*(l3+n*l4))]+=W[a][f1][l1]*W[a][f2][l2]*W[a][f3][l3]*W[a][f4][l4]/(rho[a]*rho[a]);}
    double prev=1e300,Ihh_t=0,Ih1_2t=0,Ih1w=0; int n4=n*n*n*n;
    for(int m=t;m<=2*t;m++){ int L=m-2*w; double tot=0,one=0;
      for(int i=0;i<n4;i++){double p=Psi[i];if(p==0)continue;int i1=i%n,i2=i/n%n,i3=i/n/n%n,i4=i/n/n/n;
        for(int j=0;j<n4;j++){double q=Psi[j];if(q==0)continue;int j1=j%n,j2=j/n%n,j3=j/n/n%n,j4=j/n/n/n;tot+=p*q*K[L][i1][j1]*K[L][i2][j2]*K[L][i3][j3]*K[L][i4][j4];}
        for(int y=0;y<n;y++)one+=p*K[m-w][i1][y]*K[m-w][i2][y]*K[m-w][i3][y]*K[m-w][i4][y]/(rho[y]*rho[y]);}
      if(m==t){Ihh_t=tot; if(tot>4*M*eps*(1+1e-9)+1e-300){viol++;printf("I_t(E,E) > 4 M eps: %g %g\n",tot,4*M*eps);} }
      if(tot>prev*(1+1e-9)){viol++;printf("I_n(E,E) not decreasing at n=%d: %g %g\n",m,tot,prev);} prev=tot;
      double b=2*M*sqrt(eps); if(one>b*(1+1e-9)+1e-300){viol++;printf("I_n(E) > 2 M eps^1/2\n");} if(b>0&&one/b>Ih1w)Ih1w=one/b; if(m==2*t)Ih1_2t=one; }
    double P4=0;for(int a=0;a<n;a++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){double base=K[t][a][y]*K[t][a][z]*K[2*t][y][z]/Zt[4*t];
      double ay[N],az[N];for(int f=0;f<n;f++){ay[f]=T[a][f]*K[t-1][f][y]/K[t][a][y];az[f]=T[a][f]*K[t-1][f][z]/K[t][a][z];}
      for(int p=0;p<n;p++)for(int p2=0;p2<n;p2++)for(int q=0;q<n;q++)for(int q2=0;q2<n;q2++){int mx=o[q][a][p]-o[p2][a][p]-o[q][a][q2]+o[p2][a][q2];if(abs(mx)>2*del)P4+=base*ay[p]*ay[p2]*az[q]*az[q2];}}
    double best=1e300,la0=0;for(double la=1e-8;la<=1;la*=1.1){double b=6*la*M+4*M*sqrt(eps)*pow(la,-6);if(b<best){best=b;la0=la;}}
    if(P4>best*(1+1e-9)){viol++;printf("P_4t(|mix|>2del) too large: %g %g\n",P4,best);}
    double Pl=0;for(int s=0;s<=2*R0;s++)if(abs(s-R0)>9*kk*del)Pl+=dl[s];Pl/=ZL; double ze=ZL<1?ZL:1,fin=30*kk*pow(M,1.5)/ze*pow(eps,1.0/28); if(Pl>fin*(1+1e-9)){viol++;printf("final bound violated\n");}
    printf("del=%d eps=%.2e M=%.4f Zsig=%.3f | I_t(E,E)=%.2e <= 4Meps=%.2e | max I_n(E)/(2M eps^.5)=%.2e | P4t(mix)=%.2e <= %.2e (la=%.2g) | P_long=%.2e\n",del,eps,M,ZL,Ihh_t,4*M*eps,Ih1w,P4,best,la0,Pl); (void)Ih1_2t; }
  printf("violations %d\n",viol); return viol!=0; }
