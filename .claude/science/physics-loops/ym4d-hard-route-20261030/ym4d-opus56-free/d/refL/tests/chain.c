// Exact test of the ingredients of Proposition 7.2 on finite-state chains.
// states n (n=4 or 2), rule o depends on 2h+1 consecutive states, w=2h, integer valued, reversal and sig invariant.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXS 6000
static int n,h,w; static double T[8][8]; static int sg[8];
static double Pw[400][8][8];
static double rnd(){return rand()/(RAND_MAX+1.0);}
static int ipow(int a,int b){int r=1;while(b--)r*=a;return r;}
static int *o; // table n^(2h+1), index: digits path[0..2h], path[0] least significant
static int oval(const int*p){int r=0,m=1;for(int i=0;i<=2*h;i++){r+=p[i]*m;m*=n;}return o[r];}
// distribution of S for loops of length N with closing permutation g (x_{j+N}=g x_j); returns unnormalised masses in D[-R..R]
static int R;
static void loopdist(int N,const int*g,double*D){
  int ns=ipow(n,2*h); int W=2*R+1; double*A=malloc(sizeof(double)*ns*W),*B=malloc(sizeof(double)*ns*W);
  for(int i=0;i<W;i++)D[i]=0;
  for(int st=0;st<ns;st++){ // start states x_0..x_{2h-1}
    int x0[16];int t=st;for(int i=0;i<2*h;i++){x0[i]=t%n;t/=n;}
    memset(A,0,sizeof(double)*ns*W); double wt=1;for(int i=0;i+1<2*h;i++)wt*=T[x0[i]][x0[i+1]];
    A[st*W+R]=wt;
    // add x_{2h}, ..., x_{N+2h-1}, last 2h are g x_0..; each new state y closes window centred at time (j-h)
    for(int j=2*h;j<N+2*h;j++){ memset(B,0,sizeof(double)*ns*W);
      for(int a=0;a<ns;a++){int p[16];int t=a;for(int i=0;i<2*h;i++){p[i]=t%n;t/=n;}
        int any=0;for(int k=0;k<W;k++)if(A[a*W+k]!=0){any=1;break;} if(!any)continue;
        for(int y=0;y<n;y++){ if(j>=N&&y!=g[x0[j-N]])continue; p[2*h]=y; int ov=oval(p); double f=T[p[2*h-1]][y]; 
          // links beyond N-1 -> weights: link (j-1,j) for j-1>=N are repeats of the first links: do not count
          if(j-1>=N)f=1; int b=0,m=1;for(int i=0;i<2*h;i++){b+=p[i+1]*m;m*=n;}
          for(int k=0;k<W;k++){double e=A[a*W+k];if(e!=0){int kk=k+ov;if(kk<0||kk>=W){fprintf(stderr,"range\n");exit(1);}B[b*W+kk]+=e*f;}}}}
      double*tt=A;A=B;B=tt;}
    for(int a=0;a<ns;a++)for(int k=0;k<W;k++)D[k]+=A[a*W+k];
  }
  free(A);free(B);}
static double tail(double*D,int del){double t=0,z=0;for(int k=0;k<2*R+1;k++){z+=D[k];if(abs(k-R)>del)t+=D[k];}return t/z;}
int main(int c,char**a){ n=atoi(a[1]);h=atoi(a[2]);int seed=atoi(a[3]);double fl=atof(a[4]);int t=c>5?atoi(a[5]):32;int ov=c>6?atoi(a[6]):2; w=2*h;srand(seed*7919+13);rand();
  // T = PSD positive, sig symmetric : T = A A^T-like, sig swaps 0<->1, 2<->3
  for(int i=0;i<n;i++)sg[i]=i^1; double G[8][8];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=(i==j?1:0)+fl*rnd();
  // symmetrise under sig : G -> (G + sg G sg)/2, then T = G G^T (commutes with sig, positive entries)
  double G2[8][8];for(int i=0;i<n;i++)for(int j=0;j<n;j++)G2[i][j]=(G[i][j]+G[sg[i]][sg[j]])/2;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){T[i][j]=0;for(int k=0;k<n;k++)T[i][j]+=G2[i][k]*G2[j][k];}
  double v[8];for(int i=0;i<n;i++)v[i]=1;double lam=1;for(int it=0;it<200000;it++){double u[8],s=0;for(int i=0;i<n;i++){u[i]=0;for(int j=0;j<n;j++)u[i]+=T[i][j]*v[j];s+=u[i]*u[i];}s=sqrt(s);for(int i=0;i<n;i++)v[i]=u[i]/s;lam=s;}
  double nn=0;for(int i=0;i<n;i++)nn+=v[i]*v[i]; (void)nn; for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]/=lam;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)Pw[0][i][j]=i==j;
  for(int m=1;m<400;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){Pw[m][i][j]=0;for(int k=0;k<n;k++)Pw[m][i][j]+=Pw[m-1][i][k]*T[k][j];}
  int no=ipow(n,2*h+1);o=malloc(sizeof(int)*no);char*set=calloc(no,1);
  int k=2; 
  for(int i=0;i<no;i++)if(!set[i]){int p[16],t2=i;for(int j=0;j<=2*h;j++){p[j]=t2%n;t2/=n;}int same=1;for(int j=1;j<=2*h;j++)if(p[j]!=p[0])same=0;
     int val=same?0:(int)floor((2*ov+1)*rnd())-ov;
     int idx[4];for(int r=0;r<2;r++)for(int g=0;g<2;g++){int q=0,m=1;for(int j=0;j<=2*h;j++){int e=r?p[2*h-j]:p[j];if(g)e=sg[e];q+=e*m;m*=n;}idx[2*r+g]=q;}
     for(int j=0;j<4;j++){o[idx[j]]=val;set[idx[j]]=1;}}
  int id[8];for(int i=0;i<n;i++)id[i]=i;
  R=2*k*t*ov+4;double*D2=malloc(sizeof(double)*(2*R+1)),*DL=malloc(sizeof(double)*(2*R+1));
  loopdist(2*t,id,D2);double Z2=0;for(int i=0;i<2*R+1;i++)Z2+=D2[i]; 
  loopdist(2*k*t,sg,DL);double ZL=0;for(int i=0;i<2*R+1;i++)ZL+=DL[i];
  double Zc=0;for(int i=0;i<n;i++)Zc+=Pw[2*t][i][i]; double Zs=0;for(int i=0;i<n;i++)Zs+=Pw[2*k*t][i][sg[i]];
  int s0=2*(t/32);double M=0;for(int i=0;i<n;i++)M+=Pw[s0][i][i];double ze=ZL<1?ZL:1;
  // fragments
  int nf=ipow(n,w); int*fr=malloc(sizeof(int)*nf*w);for(int f=0;f<nf;f++){int t2=f;for(int j=0;j<w;j++){fr[f*w+j]=t2%n;t2/=n;}}
  static double kk[400][8][8];for(int m=s0;m<400;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)kk[m][i][j]=Pw[m][i][j]/sqrt(Pw[s0][i][i]*Pw[s0][j][j]);
  double mxk=0;for(int m=s0;m<400;m++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(kk[m][i][j]>mxk)mxk=kk[m][i][j];
  double*mx=malloc(sizeof(double)*n*nf);double g2=0;for(int x=0;x<n;x++){double g=0;for(int f=0;f<nf;f++){double wt=1;int y=x;for(int j=0;j<w;j++){wt*=T[y][fr[f*w+j]];y=fr[f*w+j];}mx[x*nf+f]=wt*sqrt(Pw[s0][y][y]/Pw[s0][x][x]);g+=mx[x*nf+f];}g2+=g*g*Pw[s0][x][x];}
  int*J=malloc(sizeof(int)*n*nf*nf);for(int x=0;x<n;x++)for(int p=0;p<nf;p++)for(int q=0;q<nf;q++){int P[64];P[w]=x;for(int j=0;j<w;j++){P[w+1+j]=fr[p*w+j];P[w-1-j]=fr[q*w+j];}int s=0;for(int j=-h;j<=h;j++)s+=oval(P+w+j-h);J[(x*nf+p)*nf+q]=s;}
  printf("n=%d w=%d t=%d fl=%.3g | Z2t=%.6f(%.6f) Zsig=%.6f(%.6f) M=%.4f ze=%.4f  max k=%.6f int g^2=%.4f<=M\n",n,w,t,fl,Z2,Zc,ZL,Zs,M,ze,mxk,g2);
  for(int del=0;del<=6;del++){ double eps=tail(D2,del); 
    double worst=0;int u0=(int)ceil(0.95*t-1e-9),u1=(int)floor(1.05*t+1e-9);double Iavg=0;double P4=0;
    // aggregated over end states : for each x and (p1,p2,p3,p4)
    double Z4=0;for(int i=0;i<n;i++)Z4+=Pw[4*t][i][i];
    for(int u=u0;u<=u1;u++){double I=0;
      for(int x=0;x<n;x++){double mux=Pw[s0][x][x];for(int y=0;y<n;y++){double muy=Pw[s0][y][y];
       for(int p1=0;p1<nf;p1++){double a1=mx[x*nf+p1]*kk[u-w][fr[p1*w+w-1]][y];for(int p2=0;p2<nf;p2++){double a2=a1*mx[x*nf+p2]*kk[u-w][fr[p2*w+w-1]][y];
        for(int p3=0;p3<nf;p3++){double a3=a2*mx[x*nf+p3]*kk[2*t-u-w][fr[p3*w+w-1]][y];int j1=J[(x*nf+p1)*nf+p3]-J[(x*nf+p2)*nf+p3];for(int p4=0;p4<nf;p4++){int mm=j1-J[(x*nf+p1)*nf+p4]+J[(x*nf+p2)*nf+p4];if(abs(mm)>4*del)I+=mux*muy*a3*mx[x*nf+p4]*kk[2*t-u-w][fr[p4*w+w-1]][y];}}}}}}
      if(I>worst)worst=I;Iavg+=I;}
    // P_{4t}(|mix|>4del) : worst over the three assignments: fragments p,p',p'' to y ; q,q',q'' to z
    for(int as=0;as<1;as++){ // mix(p,q'';q,p')
      for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){double b=Pw[s0][x][x]*Pw[s0][y][y]*Pw[s0][z][z]*kk[t][x][y]*kk[t][x][z]*kk[2*t][y][z]/Z4;
       for(int p=0;p<nf;p++){double a1=b*mx[x*nf+p]*kk[t-w][fr[p*w+w-1]][y]/kk[t][x][y];for(int q2=0;q2<nf;q2++){double a2=a1*mx[x*nf+q2]*kk[t-w][fr[q2*w+w-1]][z]/kk[t][x][z];
        for(int q=0;q<nf;q++){double a3=a2*mx[x*nf+q]*kk[t-w][fr[q*w+w-1]][z]/kk[t][x][z];for(int p1=0;p1<nf;p1++){int mm=J[(x*nf+p)*nf+q]-J[(x*nf+p)*nf+p1]-J[(x*nf+q2)*nf+q]+J[(x*nf+q2)*nf+p1];if(abs(mm)>4*del)P4+=a3*mx[x*nf+p1]*kk[t-w][fr[p1*w+w-1]][y]/kk[t][x][y];}}}}}}
    double L=tail(DL,15*k*del),bd=6*k*(M/ze)*(sqrt(eps)+sqrt(P4));
    printf("  del=%d eps=%.3e | max_u I_u(|mix|>4del)=%.3e <= 4M eps^.5=%.3e %s | P4t(mix)=%.3e | Psig(|S|>15k del)=%.3e <= %.3e %s\n",del,eps,worst,4*M*sqrt(eps),worst<=4*M*sqrt(eps)*(1+1e-9)?"ok":"VIOLATED",P4,L,bd,L<=bd*(1+1e-9)?"ok":"VIOLATED");
  }
}
