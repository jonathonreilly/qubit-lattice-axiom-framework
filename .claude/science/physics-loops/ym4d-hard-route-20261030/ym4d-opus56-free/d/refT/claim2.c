// Referee T. (B.26) and Claim 2 of B.14 on the finite twisted box (2s,2s,ks,ks),
// with a NONTRIVIAL W(q) (O(|q|) term, not a multiple of 1) and a NONTRIVIAL gauge-invariant form q_x
// normalised by q_x(A^F)=sum|F|^2.   Usage: claim2 s k T gamma alpha w
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static const double PI=3.14159265358979323846;
static int P[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static double A[6][6];   // real antisymmetric
static double vv[6];
static void inv4(cd M[4][4],cd R[4][4]){ // Hermitian pos. def., Gauss-Jordan
  cd a[4][8];for(int i=0;i<4;i++)for(int j=0;j<4;j++){a[i][j]=M[i][j];a[i][j+4]=(i==j);}
  for(int c=0;c<4;c++){int p=c;for(int i=c+1;i<4;i++)if(cabs(a[i][c])>cabs(a[p][c]))p=i;
    if(p!=c)for(int j=0;j<8;j++){cd t=a[p][j];a[p][j]=a[c][j];a[c][j]=t;}
    cd d=1/a[c][c];for(int j=0;j<8;j++)a[c][j]*=d;
    for(int i=0;i<4;i++)if(i!=c){cd f=a[i][c];if(f!=0)for(int j=0;j<8;j++)a[i][j]-=f*a[c][j];}}
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)R[i][j]=a[i][j+4];
}
#define NF 14
static int noff[NF];static int off[NF][8][4];static int pl[NF][8];static double cf[NF][8];static double eps[NF];
static double rnd(){return 2.0*rand()/RAND_MAX-1;}
int main(int argc,char**argv){
  int s=atoi(argv[1]),k=atoi(argv[2]);double Tt=atof(argv[3]);double gam=atof(argv[4]),alp=atof(argv[5]),w=atof(argv[6]);
  int rad=argc>7?atoi(argv[7]):2;
  srand(12345);
  for(int i=0;i<6;i++){vv[i]=rnd();for(int j=0;j<i;j++){A[i][j]=rnd();A[j][i]=-A[i][j];}}
  // functionals: first 6: L_p with L_p(const F)=F_p ; others vanish on constants
  for(int f=0;f<NF;f++){noff[f]=8;eps[f]=f<6?1:0.7*rnd();
    for(int m=0;m<8;m++){for(int d=0;d<4;d++)off[f][m][d]=rand()%(2*rad+1)-rad;pl[f][m]=rand()%6;cf[f][m]=rnd();}
    // enforce normalisation: sum of coefficients for each plane = target
    // use pairs: element m and m+1 same plane with opposite coefficients, element 0,1 carry the unit
    for(int m=0;m<8;m+=2){pl[f][m+1]=pl[f][m];cf[f][m+1]=-cf[f][m];}
    if(f<6){pl[f][0]=pl[f][1]=f;cf[f][0]=0.3;cf[f][1]=0.7;}
  }
  int t=(int)(Tt*s+0.5);double al[3][2]={{0,.5},{.5,0},{.5,.5}};
  int n1=2*s,n3=k*s;double vol=4.0*s*s*(double)n3*n3;
  static cd KK[3][NF][NF];static cd Kp[3][6][6];static cd Kq[3][6][6];memset(KK,0,sizeof KK);
  int zz[4]={s/10>0?s/10:1,-(s/10),0,s/10}; // a displaced pair for (B.26)
  for(int a=0;a<3;a++){
    for(int i1=0;i1<n1;i1++)for(int i2=0;i2<n1;i2++)for(int i4=0;i4<n3;i4++)for(int i3=0;i3<n3;i3++){
      double q[4]={PI/s*(i1+al[a][0]),PI/s*(i2+al[a][1]),2*PI*i3/n3,2*PI*i4/n3};
      // symmetry q->-q : keep only i4<=n3/2 with weights
      if(2*i4>n3)continue; double wt=(i4==0||2*i4==n3)?1:2;
      cd e[4],D[4];double lap=0;for(int d=0;d<4;d++){e[d]=cexp(I*q[d]);D[d]=e[d]-1;lap+=creal(D[d]*conj(D[d]));}
      cd d[6][4];memset(d,0,sizeof d);for(int p=0;p<6;p++){int m=P[p][0],n=P[p][1];d[p][n]+=D[m];d[p][m]-=D[n];}
      cd W[6][6];double s1=sin(q[0])+0.5*sin(q[2])-0.7*sin(q[3]);
      for(int p=0;p<6;p++)for(int r=0;r<6;r++)W[p][r]=(p==r?w+alp*lap:0)+I*gam*s1*A[p][r]+0.2*lap*vv[p]*vv[r];
      cd Q[4][4],dW[6][4];for(int p=0;p<6;p++)for(int m=0;m<4;m++){cd x=0;for(int r=0;r<6;r++)x+=W[p][r]*d[r][m];dW[p][m]=x;}
      for(int m=0;m<4;m++)for(int n=0;n<4;n++){cd x=D[m]*conj(D[n]);for(int p=0;p<6;p++)x+=conj(d[p][m])*dW[p][n];Q[m][n]=x;}
      cd R[4][4];inv4(Q,R);
      cd g[6][6],dR[6][4];for(int p=0;p<6;p++)for(int m=0;m<4;m++){cd x=0;for(int n=0;n<4;n++)x+=d[p][n]*R[n][m];dR[p][m]=x;}
      for(int p=0;p<6;p++)for(int r=0;r<6;r++){cd x=0;for(int m=0;m<4;m++)x+=dR[p][m]*conj(d[r][m]);g[p][r]=x;}
      cd ph=cexp(-I*q[2]*t);cd ph2=ph*cexp(I*(q[0]*zz[0]+q[1]*zz[1]+q[2]*zz[2]+q[3]*zz[3]));
      for(int p=0;p<6;p++)for(int r=0;r<6;r++){Kp[a][p][r]+=wt*creal(g[p][r]*ph);Kq[a][p][r]+=wt*creal(g[p][r]*ph2);}
      // functionals
      cd B[NF][6];memset(B,0,sizeof B);
      for(int f=0;f<NF;f++)for(int m=0;m<noff[f];m++){cd x=1;for(int dd=0;dd<4;dd++){int o=off[f][m][dd];cd y=o>=0?e[dd]:conj(e[dd]);for(int u=0;u<abs(o);u++)x*=y;}B[f][pl[f][m]]+=cf[f][m]*x;}
      cd Bg[NF][6];for(int f=0;f<NF;f++)for(int r=0;r<6;r++){cd x=0;for(int p=0;p<6;p++)x+=B[f][p]*g[p][r];Bg[f][r]=x*ph;}
      for(int f=0;f<NF;f++)for(int h=0;h<NF;h++){cd x=0;for(int r=0;r<6;r++)x+=Bg[f][r]*conj(B[h][r]);KK[a][f][h]+=wt*creal(x);}
    }
  }
  // infinite-base ff, by p3 closed form and trapezoid in p4
  static double ff[3][6][6];int N4=64*s;
  for(int a=0;a<3;a++)for(int i=0;i<n1;i++)for(int j=0;j<n1;j++){double q1=PI/s*(i+al[a][0]),q2=PI/s*(j+al[a][1]);double l=4*pow(sin(q1/2),2)+4*pow(sin(q2/2),2);
    for(int m=0;m<N4;m++){double q4=2*PI*m/N4;double x=l+4*pow(sin(q4/2),2),om=2*asinh(sqrt(x)/2);if((om-PI/(2*s))*t>45)continue;
      cd f[4];f[0]=cexp(I*q1)-1;f[1]=cexp(I*q2)-1;f[3]=cexp(I*q4)-1;double E[3];for(int n=-1;n<=1;n++)E[n+1]=exp(-om*(t-n))/(2*sinh(om));cd M[4][4];
      for(int b=0;b<4;b++)for(int c=0;c<4;c++){if(b!=2&&c!=2)M[b][c]=f[b]*conj(f[c])*E[1];else if(b==2&&c!=2)M[b][c]=conj(f[c])*(E[2]-E[1]);else if(b!=2)M[b][c]=f[b]*(E[0]-E[1]);else M[b][c]=2*E[1]-E[2]-E[0];}
      for(int p=0;p<6;p++)for(int r=0;r<6;r++){int mm=P[p][0],n=P[p][1],u=P[r][0],ww=P[r][1];cd y=0;if(n==ww)y+=M[mm][u];if(n==u)y-=M[mm][ww];if(mm==ww)y-=M[n][u];if(mm==u)y+=M[n][ww];ff[a][p][r]+=creal(y)/N4/(4.0*s*s);}}}
  double FF=0,maxd=0,maxd2=0,C=0,mf=0;
  for(int a=0;a<3;a++)for(int p=0;p<6;p++)for(int r=0;r<6;r++){double x=creal(Kp[a][p][r])/vol,y=creal(Kq[a][p][r])/vol,z=ff[a][p][r]/w;FF+=2*ff[a][p][r]*ff[a][p][r];if(fabs(x-z)>maxd)maxd=fabs(x-z);if(fabs(y-z)>maxd2)maxd2=fabs(y-z);if(fabs(z)>mf)mf=fabs(z);}
  for(int a=0;a<3;a++)for(int f=0;f<NF;f++)for(int h=0;h<NF;h++){double x=creal(KK[a][f][h])/vol;C+=2*eps[f]*eps[h]*x*x;}
  double s5=pow(s,5);
  printf("s=%d k=%d T=%.2f gam=%.2f alp=%.2f w=%.2f: max|ff|/w*s^4=%.4f  (B.26) same place: max|K-ff/w|*s^5=%.4f, displaced by %d,%d,%d,%d: *s^5/(1+dist)=%.4f\n   Cov(q,q')=%.6e  w^-2 FF=%.6e  ratio-1=%.5f  (ratio-1)*s=%.4f\n",s,k,(double)t/s,gam,alp,w,mf*pow(s,4),maxd*s5,zz[0],zz[1],zz[2],zz[3],maxd2*s5/(1+zz[0]),C,FF/w/w,C*w*w/FF-1,(C*w*w/FF-1)*s);
}
