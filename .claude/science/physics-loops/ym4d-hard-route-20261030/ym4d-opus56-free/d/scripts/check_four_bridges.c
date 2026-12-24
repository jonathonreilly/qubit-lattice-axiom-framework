// Exact test, on finite chains, of the steps of the new Proposition 7.2 (four bridges, monotone in the length).
// states n, rule o(a,b,c) on three consecutive states, reversal invariant; fragments of length wp; cube loop 2t; target loop 4t.
// usage: check_four_bridges n wp t seed spread
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 5
static int n,wp,t; static double T[N][N],K[200][N][N]; static int o[N][N][N];
static double rnd(void){return rand()/(RAND_MAX+1.0);}
#define R0 400
static double dist[2*R0+1];
// distribution of S over closed loops of length L
static double loopdist(int L,double*D){ static double A[N][N][2*R0+1],B[N][N][2*R0+1]; memset(D,0,sizeof(double)*(2*R0+1)); double Z=0;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){ memset(A,0,sizeof A); A[a][b][R0]=T[a][b];
    for(int j=2;j<=L+1;j++){ memset(B,0,sizeof B);
      for(int p=0;p<n;p++)for(int q=0;q<n;q++)for(int s=0;s<=2*R0;s++){double w=A[p][q][s]; if(w==0)continue;
        for(int r=0;r<n;r++){ if(j==L&&r!=a)continue; if(j==L+1&&r!=b)continue; double f=(j<=L)?T[q][r]:1; int k=s+o[p][q][r]; if(k<0||k>2*R0){puts("range");exit(1);} B[q][r][k]+=w*f; } }
      memcpy(A,B,sizeof A);} 
    for(int s=0;s<=2*R0;s++){D[s]+=A[a][b][s];Z+=A[a][b][s];} }
  return Z; }
int main(int c,char**v){ n=atoi(v[1]);wp=atoi(v[2]);t=atoi(v[3]);int seed=atoi(v[4]);double sp=atof(v[5]);srand(seed*131+7);rnd();
  double G[N][N];for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=(i==j?1:0)*(0.6+0.8*rnd())+sp*rnd()*rnd();
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){T[i][j]=0;for(int k=0;k<n;k++)T[i][j]+=G[i][k]*G[j][k];}
  double x[N],lam=1;for(int i=0;i<n;i++)x[i]=1;for(int it=0;it<100000;it++){double y[N],s=0;for(int i=0;i<n;i++){y[i]=0;for(int j=0;j<n;j++)y[i]+=T[i][j]*x[j];s+=y[i]*y[i];}s=sqrt(s);for(int i=0;i<n;i++)x[i]=y[i]/s;lam=s;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]/=lam;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)K[0][i][j]=(i==j);
  for(int m=1;m<200;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){K[m][i][j]=0;for(int k=0;k<n;k++)K[m][i][j]+=K[m-1][i][k]*T[k][j];}
  // rule: difference of a potential (cancels on loops) + rare local term
  int g[N][N];for(int i=0;i<n;i++)for(int j=0;j<n;j++)g[i][j]=0;
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int d=a;d<n;d++){int val=(a==b&&b==d)?0:(int)floor(3*rnd())-1; o[a][b][d]=o[d][b][a]=val;} (void)g;
  double Zt[200];for(int m=0;m<200;m++){Zt[m]=0;for(int i=0;i<n;i++)Zt[m]+=K[m][i][i];}
  double rho[N];for(int i=0;i<n;i++)rho[i]=sqrt(K[2*t][i][i]); double M=Zt[2*t];
  double Z=loopdist(2*t,dist); if(fabs(Z-M)>1e-9*M){printf("trace mismatch %g %g\n",Z,M);return 1;}
  // fragments: sequences f[0..wp-1], x->f0->...->f_{wp-1}
  int nf=1;for(int i=0;i<wp;i++)nf*=n; int fr[1024][8];for(int f=0;f<nf;f++){int q=f;for(int j=0;j<wp;j++){fr[f][j]=q%n;q/=n;}}
  static double m[N][1024];for(int a=0;a<n;a++)for(int f=0;f<nf;f++){double w=1;int y=a;for(int j=0;j<wp;j++){w*=T[y][fr[f][j]];y=fr[f][j];}m[a][f]=w;}
  // J(p,q): only the term centred at the cut reads both sides when o has range 1
  #define JJ(a,p,q) (o[fr[q][0]][a][fr[p][0]])
  // aggregate fragments by (first state, end state): weight W[a][f0][l]
  static double W[N][N][N];memset(W,0,sizeof W);for(int a=0;a<n;a++)for(int f=0;f<nf;f++)W[a][fr[f][0]][fr[f][wp-1]]+=m[a][f];
  int viol=0;
  for(int del=0;del<=3;del++){ double eps=0;for(int s=0;s<=2*R0;s++)if(abs(s-R0)>del)eps+=dist[s];eps/=Z;
    for(int rr=0;rr<3;rr++){ double Rmax=0;int ns[3]={wp,t-wp,t};for(int u=0;u<3;u++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){double q=K[ns[u]][i][j]/(rho[i]*rho[j]);if(q>Rmax)Rmax=q;}
      double R=rr==0?Rmax:(rr==1?1+0.5*(Rmax-1):1.0); double epsR=0;for(int u=0;u<3;u++){double e=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(K[ns[u]][i][j]>R*rho[i]*rho[j]*(1+1e-12))e+=K[ns[u]][i][j]*K[2*t-ns[u]][i][j];e/=M;if(e>epsR)epsR=e;}
      // four bridge functional with total length nn: J_nn(h,h), J_nn(h,1)
      double Jhh[2],Jh1=0;
      for(int which=0;which<2;which++){ int nn=which?2*t:t; double tot=0;
        // Psi_h(z1..z4)=sum_x rho^-2 sum f0's  prod W b 1{mix>2del}
        static double Psi[N][N][N][N];memset(Psi,0,sizeof Psi);
        for(int a=0;a<n;a++)for(int f1=0;f1<n;f1++)for(int f2=0;f2<n;f2++)for(int f3=0;f3<n;f3++)for(int f4=0;f4<n;f4++){
          int mx=o[f3][a][f1]-o[f4][a][f1]-o[f3][a][f2]+o[f4][a][f2]; if(mx<=2*del)continue;
          for(int l1=0;l1<n;l1++)for(int l2=0;l2<n;l2++)for(int l3=0;l3<n;l3++)for(int l4=0;l4<n;l4++){
            #define BB(l) (K[wp][a][l]<=R*rho[a]*rho[l]*(1+1e-12)?1.0:0.0)
            Psi[l1][l2][l3][l4]+=W[a][f1][l1]*W[a][f2][l2]*W[a][f3][l3]*W[a][f4][l4]*BB(l1)*BB(l2)*BB(l3)*BB(l4)/(rho[a]*rho[a]);}}
        int L=nn-2*wp; for(int i=0;i<n*n*n*n;i++){int i1=i%n,i2=i/n%n,i3=i/n/n%n,i4=i/n/n/n;double p=Psi[i1][i2][i3][i4];if(p==0)continue;
          for(int j=0;j<n*n*n*n;j++){int j1=j%n,j2=j/n%n,j3=j/n/n%n,j4=j/n/n/n;double q=Psi[j1][j2][j3][j4];if(q==0)continue;tot+=p*q*K[L][i1][j1]*K[L][i2][j2]*K[L][i3][j3]*K[L][i4][j4];}
          if(which)for(int y=0;y<n;y++)Jh1+=p*K[nn-wp][i1][y]*K[nn-wp][i2][y]*K[nn-wp][i3][y]*K[nn-wp][i4][y]/(rho[y]*rho[y]);}
        Jhh[which]=tot; }
      double b1=4*pow(R,4)*M*M*M*eps, b2=2*R*R*M*M*sqrt(eps);
      // P_{4t}(|mix|>2del) for fragments p,p2 ~ nu_xy ; q,q2 ~ nu_xz : mix(p,q2;q,p2) (all three types have the same form of law)
      double P4=0;for(int a=0;a<n;a++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){double base=K[t][a][y]*K[t][a][z]*K[2*t][y][z]/Zt[4*t];
        double ay[N],az[N];for(int f=0;f<n;f++){ay[f]=T[a][f]*K[t-1][f][y]/K[t][a][y];az[f]=T[a][f]*K[t-1][f][z]/K[t][a][z];}
        for(int p=0;p<n;p++)for(int p2=0;p2<n;p2++)for(int q=0;q<n;q++)for(int q2=0;q2<n;q2++){int mx=o[q][a][p]-o[p2][a][p]-o[q][a][q2]+o[p2][a][q2];if(abs(mx)>2*del)P4+=base*ay[p]*ay[p2]*az[q]*az[q2];}}
      double best=1e300;for(double la=1e-12;la<1;la*=1.3){double b=6*la*M+10*M*sqrt(epsR)+4*pow(R,8)*pow(M,4)*pow(la,-6)*sqrt(eps);if(b<best)best=b;}
      int ok=Jhh[0]<=b1*(1+1e-9)+1e-300&&Jhh[1]<=Jhh[0]*(1+1e-9)&&Jh1<=b2*(1+1e-9)+1e-300&&P4<=best*(1+1e-9); if(!ok)viol++;
      printf("del=%d R=%.3f epsR=%.2e eps=%.2e M=%.3f | J_t=%.3e<=%.3e  J_2t=%.3e (ratio %.2e)  J_2t(h,1)=%.3e<=%.3e | P4t=%.3e<=%.3e %s\n",del,R,epsR,eps,M,Jhh[0],b1,Jhh[1],Jhh[0]>0?Jhh[1]/Jhh[0]:0,Jh1,b2,P4,best,ok?"ok":"VIOLATED");
    }}
  printf("violations %d\n",viol); return 0; }
