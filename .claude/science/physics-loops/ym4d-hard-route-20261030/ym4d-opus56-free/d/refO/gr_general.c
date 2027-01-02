/* G(R) for a general W: W(q) = c_d + mean over the 384 signed permutations of R(q)* R(q),
   R = random finite-range rows (as in B.9 (e)). Test of
   G(R) = 1/(w pi^2 R^4) + O(R^-5 (1+log R)), W(0) = w.1, on an L^4 grid (q = 0 left out). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static int A[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static int idx[4][4];
#define NS 3
static double a_[6][6][NS]; static int del[6][6][NS][4];
static int perm[24][4];
static double cdiag=1.0, amp;
static unsigned long long st=88172645463325252ULL;
static double rnd(void){ st^=st<<13; st^=st>>7; st^=st<<17; return (double)(st>>11)/9007199254740992.0; }
static void Mq(const double*q, cd M[6][6]){
  cd R[6][6];
  for(int p=0;p<6;p++)for(int r=0;r<6;r++){ cd z=0; double off=0;
    off=0.5*(q[A[r][0]]+q[A[r][1]]-q[A[p][0]]-q[A[p][1]]);
    for(int j=0;j<NS;j++){ double ph=off; for(int m=0;m<4;m++) ph+=q[m]*del[p][r][j][m]; z+=a_[p][r][j]*cexp(I*ph);} R[p][r]=z; }
  for(int i=0;i<6;i++)for(int j=0;j<6;j++){ cd z=0; for(int k=0;k<6;k++) z+=conj(R[k][i])*R[k][j]; M[i][j]=z; }
}
static void Wq(const double*q, cd W[6][6]){
  for(int i=0;i<6;i++)for(int j=0;j<6;j++)W[i][j]=0;
  for(int ip=0;ip<24;ip++)for(int e=0;e<16;e++){
    double sq[4]; int eps[4]; for(int m=0;m<4;m++)eps[m]=(e>>m&1)?-1:1;
    for(int m=0;m<4;m++) sq[perm[ip][m]]=eps[m]*q[m];
    cd M[6][6]; Mq(sq,M);
    int im[6]; double sg[6];
    for(int k=0;k<6;k++){ int u=perm[ip][A[k][0]],v=perm[ip][A[k][1]]; double s=eps[A[k][0]]*eps[A[k][1]]; if(u<v){im[k]=idx[u][v];}else{im[k]=idx[v][u];s=-s;} sg[k]=s; }
    for(int i=0;i<6;i++)for(int j=0;j<6;j++) W[i][j]+=sg[i]*sg[j]*M[im[i]][im[j]]/384.0;
  }
  for(int i=0;i<6;i++)W[i][i]+=cdiag;
}
static void inv4(cd Q[4][4], cd X[4][4]){
  cd B[4][8]; for(int i=0;i<4;i++)for(int j=0;j<8;j++)B[i][j]= j<4?Q[i][j]:(j-4==i);
  for(int c=0;c<4;c++){ int p=c; for(int r=c+1;r<4;r++) if(cabs(B[r][c])>cabs(B[p][c]))p=r;
    if(p!=c)for(int j=0;j<8;j++){cd t=B[c][j];B[c][j]=B[p][j];B[p][j]=t;}
    cd d=B[c][c]; for(int j=0;j<8;j++)B[c][j]/=d;
    for(int r=0;r<4;r++)if(r!=c){cd f=B[r][c]; for(int j=0;j<8;j++)B[r][j]-=f*B[c][j];}}
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)X[i][j]=B[i][j+4];
}
int main(int argc,char**argv){
  int L=atoi(argv[1]); amp=atof(argv[2]); if(argc>3) st^=strtoull(argv[3],0,10)*0x9E3779B97F4A7C15ULL;
  for(int k=0;k<6;k++)idx[A[k][0]][A[k][1]]=k;
  int n=0; for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++) if(a!=b&&a!=c&&a!=d&&b!=c&&b!=d&&c!=d){perm[n][0]=a;perm[n][1]=b;perm[n][2]=c;perm[n][3]=d;n++;}
  for(int p=0;p<6;p++)for(int r=0;r<6;r++)for(int j=0;j<NS;j++){ a_[p][r][j]=amp*(2*rnd()-1); for(int m=0;m<4;m++)del[p][r][j][m]=(int)(3*rnd())-1; }
  double z[4]={0,0,0,0}; cd W0[6][6]; Wq(z,W0);
  double w=creal(W0[0][0]), od=0; for(int i=0;i<6;i++)for(int j=0;j<6;j++) od=fmax(od,cabs(W0[i][j]-(i==j?w:0)));
  printf("L=%d w=%.6f, |W(0)-w.1|=%.2e\n",L,w,od);
  { /* size of W(q)-W(0) at small q */ double q[4]={0.01,0.02,-0.015,0.005}; cd W[6][6]; Wq(q,W); double m=0; for(int i=0;i<6;i++)for(int j=0;j<6;j++)m=fmax(m,cabs(W[i][j]-W0[i][j])); printf("|W(q)-W(0)| at |q|~0.027: %.3e\n",m); }
  int H=L/2; double *C=calloc((H+1),sizeof(double)); /* C[k] = sum over q with q_3 = 2pi k/L of F_{12,12} */
  double wmin=1e9;
  for(int a=0;a<=H;a++)for(int b=a;b<=H;b++)for(int c=b;c<=H;c++)for(int d=c;d<=H;d++){
    if(d==0)continue; int k[4]={a,b,c,d}; double q[4]; for(int m=0;m<4;m++)q[m]=2*M_PI*k[m]/L;
    cd W[6][6]; Wq(q,W);
    double s[4]; for(int m=0;m<4;m++)s[m]=2*sin(q[m]/2);
    double D2[6][4]={{0}}; for(int p=0;p<6;p++){D2[p][A[p][1]]=s[A[p][0]];D2[p][A[p][0]]=-s[A[p][1]];} /* times i */
    cd Q[4][4],X[4][4]; for(int i=0;i<4;i++)for(int j=0;j<4;j++){cd t=s[i]*s[j]; for(int p=0;p<6;p++)for(int r=0;r<6;r++)t+=D2[p][i]*W[p][r]*D2[r][j]; Q[i][j]=t;}
    inv4(Q,X);
    double F[6]; for(int p=0;p<6;p++){cd t=0; for(int i=0;i<4;i++)for(int j=0;j<4;j++)t+=D2[p][i]*X[i][j]*D2[p][j]; F[p]=creal(t);}
    /* orbit: all distinct signed permutations */
    /* sum over the orbit of F_{12,12}(sq) as function of (sq)_3 : average over the 384 elements times orbit size */
    int mult[4]; for(int m=0;m<4;m++)mult[m]=(k[m]==0||k[m]==H)?1:2; double sg=1; for(int m=0;m<4;m++)sg*=mult[m];
    /* number of distinct permutations */
    int cnt=0; int seen[24][4];
    for(int ip=0;ip<24;ip++){ int v[4]; for(int m=0;m<4;m++)v[perm[ip][m]]=k[m]; int f=0; for(int t=0;t<cnt;t++) if(seen[t][0]==v[0]&&seen[t][1]==v[1]&&seen[t][2]==v[2]&&seen[t][3]==v[3]){f=1;break;} if(!f){for(int m=0;m<4;m++)seen[cnt][m]=v[m];cnt++;} }
    for(int ip=0;ip<24;ip++){ int in[4]; for(int m=0;m<4;m++)in[perm[ip][m]]=m; int u=in[0],v=in[1]; int p=u<v?idx[u][v]:idx[v][u]; C[k[in[2]]]+=F[p]*sg*cnt/24.0; }
  }
  double V=pow(L,4);
  for(int R=0;R<=L/4;R++){ double G=0; for(int k=0;k<=H;k++)G+=C[k]*cos(2*M_PI*k*R/L); G/=V; if(R<=12||R%4==0)printf("R=%2d G=%.6e  w pi^2 R^4 G = %.5f\n",R,G,w*M_PI*M_PI*pow(R,4)*G); }
  return 0;
}
