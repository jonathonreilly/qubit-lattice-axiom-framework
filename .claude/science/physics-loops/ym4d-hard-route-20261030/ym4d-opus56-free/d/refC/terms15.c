/* Step 3 of Proposition A.2, term by term.  O(3) spins, two integrated sites (0,1) joined by a bond, each joined to 3 pinned sites.
   For a random complex family f_i on {0,1} all 15 set-partition terms are summed over i,j by brute force and compared with
   (1) the claimed contracted form, (2) the claimed bound. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static double G[3][3][3];
static double rnd(void){return rand()/(RAND_MAX+1.0);} static double gs(void){return sqrt(-2*log(rnd()+1e-300))*cos(2*M_PI*rnd());}
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5));for(int it=0;it<100;it++){double p0=1,p1=0;for(int j=0;j<n;j++){double p2=p1;p1=p0;p0=((2*j+1)*z*p1-j*p2)/(j+1);}double dp=n*(z*p0-p1)/(z*z-1);double dz=p0/dp;z-=dz;if(fabs(dz)<1e-15)break;}double p0=1,p1=0;for(int j=0;j<n;j++){double p2=p1;p1=p0;p0=((2*j+1)*z*p1-j*p2)/(j+1);}double dp=n*(z*p0-p1)/(z*z-1);x[i]=z;w[i]=2/((1-z*z)*dp*dp);}}
#define NE 7
static double SY[4][81][3][3]; /* symmetrised products of k generators, word index base 3 */
static void mm(double a[3][3],double b[3][3],double r[3][3]){for(int i=0;i<3;i++)for(int j=0;j<3;j++){double s=0;for(int k=0;k<3;k++)s+=a[i][k]*b[k][j];r[i][j]=s;}}
static void sym(int k,const int*g,double out[3][3]){int p[4]={0,1,2,3};memset(out,0,sizeof(double)*9);int cnt=0;
  int idx[4];for(idx[0]=0;idx[0]<k;idx[0]++)for(idx[1]=0;idx[1]<(k>1?k:1);idx[1]++)for(idx[2]=0;idx[2]<(k>2?k:1);idx[2]++)for(idx[3]=0;idx[3]<(k>3?k:1);idx[3]++){int ok=1;for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)if(idx[a]==idx[b])ok=0;if(!ok)continue;cnt++;double m[3][3]={{1,0,0},{0,1,0},{0,0,1}},t[3][3];for(int a=0;a<k;a++){mm(m,G[g[idx[a]]],t);memcpy(m,t,sizeof m);}for(int i=0;i<3;i++)for(int j=0;j<3;j++)out[i][j]+=m[i][j];}
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)out[i][j]/=cnt;(void)p;}
int main(int argc,char**argv){srand(argc>1?atoi(argv[1]):5);for(int g=0;g<3;g++){int j=(g+1)%3,k=(g+2)%3;G[g][k][j]=1;G[g][j][k]=-1;}
  int gen[4]={0,1,0,1};
  double S[16][3][3];for(int m=1;m<16;m++){int w[4],k=0;for(int i=0;i<4;i++)if(m>>i&1)w[k++]=gen[i];sym(k,w,S[m]);}
  int n=14,mph=28;double x[32],wx[32];gl(n,x,wx);int NQ=n*mph;double(*Q)[3]=malloc(sizeof(double)*3*NQ),*W=malloc(sizeof(double)*NQ);for(int i=0,q=0;i<n;i++)for(int j=0;j<mph;j++,q++){double s=sqrt(1-x[i]*x[i]);Q[q][0]=s*cos(2*M_PI*j/mph);Q[q][1]=s*sin(2*M_PI*j/mph);Q[q][2]=x[i];W[q]=wx[i]/2/mph;}
  static const char*nm[15]={"X1X2X3X4","H12 X3X4","H34 X1X2","H12 H34","H13 X2X4","H14 X2X3","H23 X1X4","H24 X1X3","H13 H24","H14 H23","H123 X4","H124 X3","H134 X2","H234 X1","H1234"};
  static const int part[15][4]={{1,2,4,8},{3,4,8,0},{12,1,2,0},{3,12,0,0},{5,2,8,0},{9,2,4,0},{6,1,8,0},{10,1,4,0},{5,10,0,0},{9,6,0,0},{7,8,0,0},{11,4,0,0},{13,2,0,0},{14,1,0,0},{15,0,0,0}};
  double worstc=0,maxr[15];for(int i=0;i<15;i++)maxr[i]=0;double minsq=1e9;
  for(int tr=0;tr<4;tr++){int NF=3+tr%2;double beta=0.5+1.5*rnd();int ex[NE],ey[NE];double b[NE],pin[6][3];/* sites 0,1 integrated, 2..7 pinned */
    for(int k=0;k<6;k++){double s=0;for(int r=0;r<3;r++){pin[k][r]=gs();s+=pin[k][r]*pin[k][r];}for(int r=0;r<3;r++)pin[k][r]/=sqrt(s);}
    ex[0]=0;ey[0]=1;for(int k=0;k<6;k++){int s=k/3;if(rand()&1){ex[k+1]=s;ey[k+1]=2+k;}else{ex[k+1]=2+k;ey[k+1]=s;}}for(int e=0;e<NE;e++)b[e]=beta*rnd();b[0]=beta;
    cd f[6][8];memset(f,0,sizeof f);for(int i=0;i<NF;i++)for(int s=0;s<2;s++)f[i][s]=gs()+I*gs();
    cd u[6][NE];for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ey[e]]-f[i][ex[e]];
    cd T[NE][NE];double T2=0,rho[NE];for(int e=0;e<NE;e++){rho[e]=0;for(int l=0;l<NE;l++){T[e][l]=0;for(int i=0;i<NF;i++)T[e][l]+=u[i][e]*conj(u[i][l]);T2+=pow(cabs(T[e][l]),2);rho[e]+=pow(cabs(T[e][l]),2);}}
    double Z=0;cd term[15],con[15];memset(term,0,sizeof term);memset(con,0,sizeof con);double sqmin=1e300;
    for(int q=0;q<NQ;q++)for(int q2=0;q2<NQ;q2++){double sp[8][3];memcpy(sp[0],Q[q],24);memcpy(sp[1],Q[q2],24);memcpy(sp[2],pin,sizeof pin);double en=0;double J[16][NE];
      for(int e=0;e<NE;e++){const double*a=sp[ex[e]],*c=sp[ey[e]];en+=b[e]*(a[0]*c[0]+a[1]*c[1]+a[2]*c[2]);for(int m=1;m<16;m++){double s=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)s+=a[i]*S[m][i][j]*c[j];J[m][e]=b[e]*s;}}
      double w=W[q]*W[q2]*exp(en);Z+=w;
      /* brute force over i,j */
      cd loc[15];memset(loc,0,sizeof loc);
      for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){cd H[16];for(int m=1;m<16;m++){cd s=0;for(int e=0;e<NE;e++){cd p=J[m][e];if(m&1)p*=u[i][e];if(m&2)p*=conj(u[i][e]);if(m&4)p*=conj(u[j][e]);if(m&8)p*=u[j][e];s+=p;}H[m]=s;}
        for(int t=0;t<15;t++){cd p=1;for(int k=0;k<4;k++)if(part[t][k])p*=H[part[t][k]];loc[t]+=p;}}
      for(int t=0;t<15;t++)term[t]+=w*loc[t];
      cd sq=loc[0]+loc[1]+loc[2]+loc[3];sqmin=fmin(sqmin,creal(sq)/(1+cabs(loc[0])));
      /* contracted forms with t_e(l) = sum_i conj(u_i(e)) u_i(l) */
      cd Xa[NE],Xb[NE],Xac[NE],Xbc[NE];for(int e=0;e<NE;e++){Xa[e]=Xb[e]=Xac[e]=Xbc[e]=0;for(int l=0;l<NE;l++){cd t=T[l][e];Xa[e]+=J[1][l]*t;Xb[e]+=J[2][l]*t;Xac[e]+=J[1][l]*conj(t);Xbc[e]+=J[2][l]*conj(t);}}
      cd c[15];memset(c,0,sizeof c);for(int e=0;e<NE;e++){double te=creal(T[e][e]);c[4]+=J[5][e]*Xbc[e]*Xb[e];c[5]+=J[9][e]*Xbc[e]*Xac[e];c[6]+=J[6][e]*Xa[e]*Xb[e];c[7]+=J[10][e]*Xa[e]*Xac[e];
        for(int l=0;l<NE;l++){c[8]+=J[5][e]*J[10][l]*pow(cabs(T[e][l]),2);c[9]+=J[9][e]*J[6][l]*T[e][l]*T[e][l];}
        c[10]+=J[7][e]*te*Xb[e];c[11]+=J[11][e]*te*Xac[e];c[12]+=J[13][e]*te*Xbc[e];c[13]+=J[14][e]*te*Xa[e];c[14]+=J[15][e]*te*te;}
      for(int t=4;t<15;t++)con[t]+=w*c[t];}
    double bh=0;for(int e=0;e<NE;e++)bh=fmax(bh,b[e]);
    for(int t=4;t<15;t++){worstc=fmax(worstc,cabs(term[t]-con[t])/Z/(1+cabs(con[t]/Z)));double bd=(t<10?bh*bh:(t<14?pow(bh,1.5):bh))*T2;maxr[t]=fmax(maxr[t],cabs(term[t])/Z/bd);}
    minsq=fmin(minsq,sqmin);}
  printf("worst relative mismatch brute force vs contracted form: %.1e ; min of the pointwise square (scaled): %.2e\n",worstc,minsq);
  for(int t=4;t<15;t++)printf("  %-9s max |sum_ij E| / claimed bound = %.4f\n",nm[t],maxr[t]);
  return 0;}
