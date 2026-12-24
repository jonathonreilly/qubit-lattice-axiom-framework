// Referee R, own test 2.  Lemma B.10 (B.14) exactly, by dynamic programming over (x_0,x_1;x_j,x_{j+1};O), for k = 2,3,4, closing 1 and sig.
// s = 8 unit steps, t = 4, h = 2, w = 1 = s/8.  Rules: o_j(a,b,c), period 4 in j, o_{-j}(c,b,a)=o_j(a,b,c), sig-invariant, INTEGER valued:
// telescoping part  al_j(a,b) - al_{j+1}(b,c)  with al_{1-j}(b,a) = -al_j(a,b)  (sums to 0 on every loop) + rare terms.  de = 0.
// Also tested: (B.16) for the event of ONE arc, 2eta-type statements of Step 1 (kernel truncation), and P(|O_ks|>0) <= bound.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 6
#define RG 160
static int n,m,sg[N]; static double T[N][N],Kp[40][N][N]; static int al[4][N][N],ra[4][N][N][N];
static double rnd(void){return rand()/(RAND_MAX+1.0);}
static int o(int j,int a,int b,int c){j=((j%4)+4)%4;return al[j][a][b]-al[(j+1)%4][b][c]+ra[j][a][b][c];}
static double D[2][N][N][2*RG+1];
static double law(int L,int e,double Zs){double p0=0; // P(O=0) on the loop of length L closed by sig^e
  for(int x0=0;x0<n;x0++)for(int x1=0;x1<n;x1++){int X0=e?sg[x0]:x0,X1=e?sg[x1]:x1;memset(D,0,sizeof D);int cu=0;D[0][x0][x1][RG]=T[x0][x1];int hi=0;
    for(int j=1;j<=L;j++){int nx=1-cu;memset(D[nx],0,sizeof D[nx]);int nh=0;
      for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++){ if(j==L&&(b!=X0||c!=X1))continue; double w=j==L?1:T[b][c]; int d=o(j,a,b,c); if(abs(d)>nh)nh=abs(d);
        for(int q=RG-hi;q<=RG+hi;q++){double v=D[cu][a][b][q];if(v!=0){int r=q+d;if(r<0||r>2*RG){fprintf(stderr,"range\n");exit(1);}D[nx][b][c][r]+=v*w;}}}
      hi+=nh; if(hi>RG)hi=RG; cu=nx;}
    p0+=D[cu][X0][X1][RG];}
  return p0/Zs;}
static double lawbad(int L,int e,double Zs){ // P(O != 0) without cancellation: sum of the other bins
  double p=0; for(int x0=0;x0<n;x0++)for(int x1=0;x1<n;x1++){int X0=e?sg[x0]:x0,X1=e?sg[x1]:x1;memset(D,0,sizeof D);int cu=0;D[0][x0][x1][RG]=T[x0][x1];int hi=0;
    for(int j=1;j<=L;j++){int nx=1-cu;memset(D[nx],0,sizeof D[nx]);int nh=0;
      for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++){ if(j==L&&(b!=X0||c!=X1))continue; double w=j==L?1:T[b][c]; int d=o(j,a,b,c); if(abs(d)>nh)nh=abs(d);
        for(int q=(RG-hi>0?RG-hi:0);q<=(RG+hi<2*RG?RG+hi:2*RG);q++){double v=D[cu][a][b][q];if(v!=0){int r=q+d;if(r<0||r>2*RG){fprintf(stderr,"range\n");exit(1);}D[nx][b][c][r]+=v*w;}}}
      hi+=nh; cu=nx;}
    for(int q=0;q<=2*RG;q++)if(q!=RG)p+=D[cu][X0][X1][q];}
  return p/Zs;}
int main(int argc,char**v){int ns=atoi(v[1]);long cases=0,bad=0,nontriv=0,npos=0;double worst=0,minb=9e9,worst16=0;long c16=0,b16=0;double maxl=0;
 for(int seed=1;seed<=ns;seed++){srand(seed*7+3);rnd();m=2+(rnd()<0.4);n=2*m;double A0[3][3],A1[3][3];double mix=pow(10,-3*rnd());double rr=pow(10,-1-11*rnd());
  for(int a=0;a<m;a++)for(int b=a;b<m;b++){double q=(a==b?1:pow(rr,rnd()))*(0.3+rnd());A0[a][b]=A0[b][a]=q;A1[a][b]=A1[b][a]=q*mix*rnd();}
  for(int a=1;a<m;a++)A0[a][a]*=pow(10,-1.0*rnd());
  double R0[N][N],E[N][N];for(int a=0;a<m;a++)for(int b=0;b<m;b++){R0[a][b]=R0[a+m][b+m]=A0[a][b];R0[a][b+m]=R0[a+m][b]=A1[a][b];}for(int i=0;i<n;i++)sg[i]=(i+m)%n;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){E[i][j]=0;for(int k=0;k<n;k++)E[i][j]+=R0[i][k]*R0[k][j];}
  double x[N],lam=1;for(int i=0;i<n;i++)x[i]=1;for(int it=0;it<50000;it++){double y[N],s=0;for(int i=0;i<n;i++){y[i]=0;for(int j=0;j<n;j++)y[i]+=E[i][j]*x[j];s+=y[i]*y[i];}s=sqrt(s);for(int i=0;i<n;i++)x[i]=y[i]/s;lam=s;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){T[i][j]=E[i][j]/lam;Kp[1][i][j]=T[i][j];}
  for(int p=2;p<=32;p++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){Kp[p][i][j]=0;for(int k=0;k<n;k++)Kp[p][i][j]+=Kp[p-1][i][k]*T[k][j];}
  // telescoping part
  for(int j=0;j<4;j+=3)for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(a<m){al[j][a][b]=(int)(5*rnd())-2;al[j][sg[a]][sg[b]]=al[j][a][b];}
  for(int a=0;a<n;a++)for(int b=0;b<n;b++){al[1][a][b]=-al[0][b][a];al[2][a][b]=-al[3][b][a];}
  memset(ra,0,sizeof ra); double thr=pow(10,-2-14*rnd()); int nr=0;
  for(int j=0;j<4;j++)for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)if(T[a][b]*T[b][c]<thr&&rnd()<0.5){int e=(int)(3*rnd())-1;nr++;int jj=(4-j)%4;ra[j][a][b][c]=ra[jj][c][b][a]=ra[j][sg[a]][sg[b]][sg[c]]=ra[jj][sg[c]][sg[b]][sg[a]]=e;}
  double M=0,g[N];for(int i=0;i<n;i++){M+=Kp[8][i][i];g[i]=sqrt(Kp[8][i][i]);}
  double eps=lawbad(8,0,M);
  for(int k=2;k<=4;k++)for(int e=0;e<2;e++){double Ms=0;for(int i=0;i<n;i++)Ms+=Kp[8*k][i][e?sg[i]:i];double L=lawbad(8*k,e,Ms);if(L>maxl)maxl=L;
    double best=9e99;for(int iR=0;iR<14;iR++){double R=pow(2,iR);double eta=0;for(int a=0;a<n;a++)for(int c=0;c<n;c++)if(Kp[2][a][c]>R*g[a]*g[c])eta+=Kp[2][a][c]*Kp[6][a][c]/M;
      for(int il=0;il<40;il++){double la=0.9*pow(0.75,il);double b=6*k/Ms*(M*sqrt(eps)+2*la*M*M+4*M*sqrt(eta)+4*R*R/(la*la)*pow(M,2.5)*sqrt(eps));if(b<best)best=b;}}
    cases++;if(L>best*(1+1e-9))bad++;if(best<1){nontriv++;if(L/best>worst)worst=L/best;if(L>0&&eps>0)npos++;}if(best<minb)minb=best;
    // (B.16) for random 0/1 functions a(x,y)
    for(int q=0;q<20;q++){double Es=0,Ek=0;for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(rnd()<0.3){Es+=Kp[4][a][b]*Kp[4][b][a]/M;Ek+=Kp[4][a][b]*Kp[8*k-4][b][e?sg[a]:a]/Ms;}
      double rh=M/Ms*sqrt(Es);c16++;if(Ek>rh*(1+1e-9))b16++;if(rh>0&&Ek/rh>worst16)worst16=Ek/rh;}}
 }
 printf("final bound (B.14), k=2,3,4, closing 1 and sig: cases %ld, violated %ld, cases with bound<1: %ld, of these with eps>0: %ld, largest quotient there %.3g, smallest bound %.3g, largest P(O_ks!=0) %.3g\n",cases,bad,nontriv,npos,worst,minb,maxl);
 printf("(B.16): cases %ld, violated %ld, largest quotient %.4f\n",c16,b16,worst16);return 0;}
