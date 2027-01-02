// (5.6) with a non-trivial W on the one-site box with twist (1,0): annealed importance sampling over SU(2)^4
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
#include <stdint.h>
typedef struct{double a,x,y,z;}Q; typedef double complex cd;
static uint64_t st[2]={88172645463325252ULL,362436069ULL};
static double U(){uint64_t a=st[0],b=st[1];st[0]=b;a^=a<<23;st[1]=a^b^(a>>17)^(b>>26);return ((st[1]+b)>>11)*(1.0/9007199254740992.0);}
static double N(){double u=U(),v=U();return sqrt(-2*log(u+1e-300))*cos(2*M_PI*v);}
static Q mul(Q p,Q q){Q r={p.a*q.a-p.x*q.x-p.y*q.y-p.z*q.z,p.a*q.x+p.x*q.a+p.y*q.z-p.z*q.y,p.a*q.y+p.y*q.a+p.z*q.x-p.x*q.z,p.a*q.z+p.z*q.a+p.x*q.y-p.y*q.x};return r;}
static Q inv(Q p){Q r={p.a,-p.x,-p.y,-p.z};return r;}
static Q haar(){Q r={N(),N(),N(),N()};double n=sqrt(r.a*r.a+r.x*r.x+r.y*r.y+r.z*r.z);r.a/=n;r.x/=n;r.y/=n;r.z/=n;return r;}
static double M[5][6][6];
static double E(Q*u,double c){double y[6][3],ty[4][6][3];int k=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++,k++){Q p=mul(mul(u[m],u[n]),mul(inv(u[m]),inv(u[n])));if(k==0){p.a=-p.a;p.x=-p.x;p.y=-p.y;p.z=-p.z;}
   double s=sqrt(p.x*p.x+p.y*p.y+p.z*p.z),ph=atan2(s,p.a),f=s>1e-14?ph/s:1;y[k][0]=f*p.x;y[k][1]=f*p.y;y[k][2]=f*p.z;}
  for(int m=0;m<4;m++)for(int j=0;j<6;j++){Q q={0,y[j][0],y[j][1],y[j][2]};q=mul(mul(u[m],q),inv(u[m]));ty[m][j][0]=q.x-y[j][0];ty[m][j][1]=q.y-y[j][1];ty[m][j][2]=q.z-y[j][2];}
  double t=0;for(int i=0;i<6;i++)for(int a=0;a<3;a++){double g=0;for(int j=0;j<6;j++){g+=M[4][i][j]*y[j][a];for(int m=0;m<4;m++)g+=M[m][i][j]*ty[m][j][a];}t+=g*g+c*y[i][a]*y[i][a];}
  return t/2;}
static double ldet4(cd A[4][4]){double L=0;for(int j=0;j<4;j++){double d=creal(A[j][j]);for(int k=0;k<j;k++)d-=creal(A[j][k]*conj(A[j][k]));L+=log(d);double r=sqrt(d);A[j][j]=r;for(int i=j+1;i<4;i++){cd t=A[i][j];for(int k=0;k<j;k++)t-=A[i][k]*conj(A[j][k]);A[i][j]=t/r;}}return L;}
int main(int argc,char**argv){double beta=atof(argv[1]),amp=atof(argv[2]);int runs=atoi(argv[3]),steps=atoi(argv[4]);double c=0.3;
  srand(5);for(int m=0;m<5;m++)for(int i=0;i<6;i++)for(int j=0;j<6;j++)M[m][i][j]=m==4?(i==j?1.0:0.0):amp*(2*(rand()/(RAND_MAX+1.0))-1);
  double lQ=0,lL=0;int e[3][2]={{0,1},{1,0},{1,1}};
  for(int col=0;col<3;col++){double k[4]={M_PI*e[col][0],M_PI*e[col][1],0,0};cd D[4];double lap=0;for(int m=0;m<4;m++){D[m]=cexp(I*k[m])-1;lap+=creal(D[m]*conj(D[m]));}
    cd d[6][4];memset(d,0,sizeof d);int q=0;for(int m=0;m<4;m++)for(int n=m+1;n<4;n++,q++){d[q][n]+=D[m];d[q][m]-=D[n];}
    cd Bq[6][6];for(int i=0;i<6;i++)for(int j=0;j<6;j++){Bq[i][j]=M[4][i][j];for(int m=0;m<4;m++)Bq[i][j]+=M[m][i][j]*D[m];}
    cd Bd[6][4];for(int i=0;i<6;i++)for(int j=0;j<4;j++){Bd[i][j]=0;for(int l=0;l<6;l++)Bd[i][j]+=Bq[i][l]*d[l][j];}
    cd A[4][4];for(int i=0;i<4;i++)for(int j=0;j<4;j++){A[i][j]=D[i]*conj(D[j]);for(int l=0;l<6;l++)A[i][j]+=conj(Bd[l][i])*Bd[l][j]+c*conj(d[l][i])*d[l][j];}
    lQ+=ldet4(A);lL+=log(lap);}
  double lk=-3*log(2*M_PI*M_PI)+4.5*log(2*M_PI/beta);double pred=log(2)+lk+lL-0.5*lQ;
  double*lw=malloc(8*runs);double mx=-1e99;
  for(int r=0;r<runs;r++){Q u[4];for(int m=0;m<4;m++)u[m]=haar();double en=E(u,c),w=0,b=0;
    for(int s=1;s<=steps;s++){double x=(double)s/steps;double nb=beta*pow(x,3.0)*0.999+beta*0.001*x;w-=(nb-b)*en;b=nb;double sg=fmin(1.0,0.75/sqrt(1+b));
      for(int m=0;m<4;m++){Q old=u[m];double vx=sg*N(),vy=sg*N(),vz=sg*N(),n=sqrt(vx*vx+vy*vy+vz*vz),f=n>1e-14?sin(n)/n:1;Q h={cos(n),f*vx,f*vy,f*vz};u[m]=mul(h,u[m]);double e2=E(u,c);if(e2<=en||U()<exp(-b*(e2-en)))en=e2;else u[m]=old;}
      if(s%4==0){ // global move : conjugation leaves E invariant, sign flips of u3,u4 too ; joint move
        Q o2[4];memcpy(o2,u,sizeof o2);for(int m=0;m<4;m++){double vx=.5*sg*N(),vy=.5*sg*N(),vz=.5*sg*N(),n=sqrt(vx*vx+vy*vy+vz*vz),f=n>1e-14?sin(n)/n:1;Q h={cos(n),f*vx,f*vy,f*vz};u[m]=mul(h,u[m]);}double e2=E(u,c);if(e2<=en||U()<exp(-b*(e2-en)))en=e2;else memcpy(u,o2,sizeof o2);} }
    lw[r]=w;if(w>mx)mx=w;}
  double s=0,s2=0;for(int r=0;r<runs;r++){double t=exp(lw[r]-mx);s+=t;s2+=t*t;}
  double est=mx+log(s/runs),err=sqrt((s2/runs-(s/runs)*(s/runs))/runs)/(s/runs);
  printf("beta=%g amp=%g : log Z* (AIS)=%.4f +- %.4f   log main term (5.6)=%.4f   diff=%.4f  beta*diff=%.2f   [det L0=%.1f, logdet Q=%.4f]\n",beta,amp,est,err,pred,est-pred,beta*(est-pred),exp(lL),lQ);
}
