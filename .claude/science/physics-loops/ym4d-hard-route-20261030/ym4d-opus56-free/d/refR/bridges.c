// Referee R, own test 3.  The four-bridge part of Lemma B.10 with a finer chain than the author's: h = 2 unit steps, so the halves
// keep an independent random state a between x and c (in the author's test a half is only its end state).
// s = 8 steps, w = 1. J(p,q) = [terms additive in p and q] + o_0(a_p,x,a_q); so mix depends on x and the four a's only.
// Checked for each chain, R, la:  (1) nu(|mix_x+mix_x'|>4de) <= 4R^4M^3 eps ; (2) int Psi_+^2, int Psi_-^2 <= nu(...) ;
// (3) P_ks(|mix|>2de) <= 2laM^2/Ms + 4(M/Ms)eta^{1/2} + (Ms la^2)^{-1} M (|Psi_+|+|Psi_-|) ; (4) the event K_t(x,y) < la g g ; (5) the event K_h > R g g.
// integer rules, de = 0 or 1.   usage: bridges nseeds
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 4
#define Q 40
static int n=4,m=2,sg[N];static double T[N][N],K[40][N][N];static int al[4][N][N],ra[4][N][N][N];
static double rnd(void){return rand()/(RAND_MAX+1.0);}
static int o(int j,int a,int b,int c){j=((j%4)+4)%4;return al[j][a][b]-al[(j+1)%4][b][c]+ra[j][a][b][c];}
#define MIX(x,a,b,c,d) (o(0,a,x,c)-o(0,a,x,d)-o(0,b,x,c)+o(0,b,x,d))
static double epsS(double M,int de){ // enumerate all 4^8 loops
  double e=0;int x[10];for(int w=0;w<65536;w++){int v=w;for(int i=0;i<8;i++){x[i]=v&3;v>>=2;}x[8]=x[0];x[9]=x[1];double p=1;for(int i=0;i<8;i++)p*=T[x[i]][x[i+1]];int S=0;for(int j=1;j<=8;j++)S+=o(j,x[j-1],x[j],x[j+1]);if(abs(S)>de)e+=p;}return e/M;}
int main(int argc,char**av){int ns=atoi(av[1]);long c[6]={0},b[6]={0};double q[6]={0};
 for(int seed=1;seed<=ns;seed++){srand(seed*13+5);rnd();double A0[2][2],A1[2][2],mix=pow(10,-3*rnd()),rr=pow(10,-1-5*rnd());
  for(int a=0;a<m;a++)for(int d=a;d<m;d++){double z=(a==d?1:pow(rr,rnd()))*(0.3+rnd());A0[a][d]=A0[d][a]=z;A1[a][d]=A1[d][a]=z*mix*rnd();}A0[1][1]*=pow(10,-1.0*rnd());
  double R0[N][N],E[N][N];for(int a=0;a<m;a++)for(int d=0;d<m;d++){R0[a][d]=R0[a+m][d+m]=A0[a][d];R0[a][d+m]=R0[a+m][d]=A1[a][d];}for(int i=0;i<n;i++)sg[i]=(i+m)%n;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){E[i][j]=0;for(int k=0;k<n;k++)E[i][j]+=R0[i][k]*R0[k][j];}
  double x[N],lam=1;for(int i=0;i<n;i++)x[i]=1;for(int it=0;it<50000;it++){double y[N],s=0;for(int i=0;i<n;i++){y[i]=0;for(int j=0;j<n;j++)y[i]+=E[i][j]*x[j];s+=y[i]*y[i];}s=sqrt(s);for(int i=0;i<n;i++)x[i]=y[i]/s;lam=s;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]=K[1][i][j]=E[i][j]/lam;
  for(int p=2;p<=24;p++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){K[p][i][j]=0;for(int k=0;k<n;k++)K[p][i][j]+=K[p-1][i][k]*T[k][j];}
  for(int j=0;j<4;j+=3)for(int a=0;a<n;a++)for(int d=0;d<n;d++)if(a<m){al[j][a][d]=(int)(5*rnd())-2;al[j][sg[a]][sg[d]]=al[j][a][d];}
  for(int a=0;a<n;a++)for(int d=0;d<n;d++){al[1][a][d]=-al[0][d][a];al[2][a][d]=-al[3][d][a];}
  memset(ra,0,sizeof ra);double thr=pow(10,-0.3-7*rnd());int amp=1+(seed%2)*2;
  for(int j=0;j<4;j++)for(int a=0;a<n;a++)for(int d=0;d<n;d++)for(int e=0;e<n;e++)if(T[a][d]*T[d][e]<thr&&rnd()<0.6){int z=amp*((int)(3*rnd())-1);int jj=(4-j)%4;ra[j][a][d][e]=ra[jj][e][d][a]=ra[j][sg[a]][sg[d]][sg[e]]=ra[jj][sg[e]][sg[d]][sg[a]]=z;}
  double M=0,g[N];for(int i=0;i<n;i++){M+=K[8][i][i];g[i]=sqrt(K[8][i][i]);}
  for(int de=0;de<2;de++){double eps=epsS(M,de);
   // law of mix_x given x and the ends c1..c4 : a_i has the weight T(x,a)T(a,c)/K_2(x,c)
   static double lw[N][256][2*Q+1];memset(lw,0,sizeof lw);
   for(int X=0;X<n;X++)for(int cc=0;cc<256;cc++)for(int aa=0;aa<256;aa++){double p=1;for(int i=0;i<4;i++){int C=(cc>>(2*i))&3,A=(aa>>(2*i))&3;p*=T[X][A]*T[A][C]/K[2][X][C];}int mx=MIX(X,(aa&3),((aa>>2)&3),((aa>>4)&3),((aa>>6)&3));if(abs(mx)>Q){printf("range\n");return 1;}lw[X][cc][mx+Q]+=p;}
   for(int iR=0;iR<4;iR++){double R=pow(2,iR),eta=0;for(int a=0;a<n;a++)for(int d=0;d<n;d++)if(K[2][a][d]>R*g[a]*g[d])eta+=K[2][a][d]*K[6][a][d]/M;
    double nu=0,pp=0,pm=0;for(int cc=0;cc<256;cc++){double h[2*Q+1]={0},Pp=0,Pm=0;for(int X=0;X<n;X++){double W=1/(g[X]*g[X]);for(int i=0;i<4;i++){int C=(cc>>(2*i))&3;W*=K[2][X][C]<=R*g[X]*g[C]?K[2][X][C]:0;}for(int r=0;r<=2*Q;r++){double z=W*lw[X][cc][r];h[r]+=z;if(r-Q>2*de)Pp+=z;if(r-Q<-2*de)Pm+=z;}}
      pp+=Pp*Pp;pm+=Pm*Pm;for(int r=0;r<=2*Q;r++)if(h[r]>0)for(int s=0;s<=2*Q;s++)if(abs(r+s-2*Q)>4*de)nu+=h[r]*h[s];}
    double B1=4*pow(R,4)*M*M*M*eps;c[1]++;if(nu>B1*(1+1e-9))b[1]++;if(B1>0&&nu/B1>q[1])q[1]=nu/B1; c[2]++;if(pp+pm>nu*(1+1e-9))b[2]++;if(nu>0&&(pp+pm)/nu>q[2])q[2]=(pp+pm)/nu;
    for(int k=2;k<=3;k++)for(int e=0;e<2;e++){double Ms=0;for(int i=0;i<n;i++)Ms+=K[8*k][i][e?sg[i]:i];
     // P_ks(|mix|>2de), ends y (halves 1,4) and z (halves 2,3); a given (x,y): T(x,a)K_3(a,y)/K_4(x,y)
     double P=0;for(int X=0;X<n;X++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){double p0=K[4][z][X]*K[4][X][y]*K[8*k-8][y][e?sg[z]:z]/Ms;for(int aa=0;aa<256;aa++){int A[4]={aa&3,(aa>>2)&3,(aa>>4)&3,(aa>>6)&3};if(abs(MIX(X,A[0],A[1],A[2],A[3]))>2*de){P+=p0*T[X][A[0]]*K[3][A[0]][y]/K[4][X][y]*T[X][A[3]]*K[3][A[3]][y]/K[4][X][y]*T[X][A[1]]*K[3][A[1]][z]/K[4][X][z]*T[X][A[2]]*K[3][A[2]][z]/K[4][X][z];}}}
     double Pk=0;for(int a=0;a<n;a++)for(int d=0;d<n;d++)if(K[2][a][d]>R*g[a]*g[d])Pk+=K[2][a][d]*K[8*k-2][d][e?sg[a]:a]/Ms;double B5=M/Ms*sqrt(eta);c[5]++;if(Pk>B5*(1+1e-9))b[5]++;if(B5>0&&Pk/B5>q[5])q[5]=Pk/B5;
     for(int il=0;il<6;il++){double la=0.6*pow(0.3,il);double B3=2*la*M*M/Ms+4*M/Ms*sqrt(eta)+M/(Ms*la*la)*(sqrt(pp)+sqrt(pm));c[3]++;if(P>B3*(1+1e-9))b[3]++;if(P/B3>q[3])q[3]=P/B3;
      double Pl=0;for(int X=0;X<n;X++)for(int y=0;y<n;y++)if(K[4][X][y]<la*g[X]*g[y])Pl+=K[4][X][y]*K[8*k-4][y][e?sg[X]:X]/Ms;double B4=la*M*M/Ms;c[4]++;if(Pl>B4*(1+1e-9))b[4]++;if(Pl/B4>q[4])q[4]=Pl/B4;}}}}}
 const char*nm[6]={"","nu <= 4R^4M^3eps","Psi^2 <= nu","P(|mix|>2de) <= bound","P(K_t<la gg) <= laM^2/Ms","P(K_h>Rgg) <= (M/Ms)eta^.5"};
 for(int i=1;i<6;i++)printf("%-28s cases %ld violated %ld largest quotient %.4g\n",nm[i],c[i],b[i],q[i]);return 0;}
