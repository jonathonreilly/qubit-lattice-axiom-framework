// one Whitney square with frozen gradient g: ||T_q||^2/(a_q^2) as a function of j ; claim <= C(1+log j). Also minima.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static double bmp(double t){return t>0?exp(-1/t):0;} static double stp(double t){double a=bmp(t),b=bmp(1-t);return a/(a+b);}
static double cut(double u,double a,double b){ if(u<=a)return 1; if(u>=b)return 0; return 1-stp((u-a)/(b-a)); }
static double out(double t,double j){ return t<0?-t:(t>j?t-j:0);} 
int main(int c,char**v){ double g=atof(v[1]); double prev=0; for(int kk=3;kk<=atoi(v[2]);kk++){ int j=1<<kk; int L=(int)(1.25*j)+4,x0=-(int)floor(j/8.0)-1; double*F[4];for(int t=0;t<4;t++)F[t]=calloc(L*L,sizeof(double));
  for(int a=0;a<L;a++)for(int b=0;b<L;b++){double X=x0+a,Y=x0+b; double ch=cut(out(X,j),j/16.,j/8.)*cut(out(Y,j),j/16.,j/8.); double th=0,sx=0,sy=0; for(int n=-1;n<=1;n++){sx+=cut(out(X-n*j,j),0,j/16.);sy+=cut(out(Y-n*j,j),0,j/16.);} th=cut(out(X,j),0,j/16.)*cut(out(Y,j),0,j/16.)/(sx*sy);
    for(int m=0;m<2;m++){F[2*m][a*L+b]=.5*(ch+g*th);F[2*m+1][a*L+b]=.5*(ch-g*th);} }
  int D=2*L; cd*G[2]; for(int m=0;m<2;m++)G[m]=calloc(D*D,sizeof(cd)); int P=2*j+1; cd*e1=malloc(D*P*sizeof(cd)),*tmp=malloc(D*P*sizeof(cd));
  for(int z=0;z<D;z++)for(int p=-j;p<=j;p++)e1[z*P+p+j]=cexp(_Complex_I*2*M_PI*p*(z-L)/(16.0*j));
  for(int m=0;m<2;m++){ for(int z2=0;z2<D;z2++)for(int p1=-j;p1<=j;p1++){cd t=0;for(int p2=-j;p2<=j;p2++){int r=abs(p1)>abs(p2)?abs(p1):abs(p2);if(!r)continue;int pm=m==0?p1:p2;if(pm<=0)continue;t+=e1[z2*P+p2+j]/((double)r*r*r);}tmp[z2*P+p1+j]=t;}
    for(int z1=0;z1<D;z1++)for(int z2=0;z2<D;z2++){cd t=0;for(int p1=-j;p1<=j;p1++)t+=tmp[z2*P+p1+j]*e1[z1*P+p1+j];G[m][z1*D+z2]=t;} }
  double tq=0; for(int me=0;me<2;me++)for(int a=0;a<L-1;a++)for(int b=0;b<L-1;b++){int o=a*L+b,oy=me==0?o+L:o+1; if(F[0][o]==0&&F[0][oy]==0&&F[1][o]==0&&F[1][oy]==0)continue;
    for(int ml=0;ml<2;ml++)for(int a2=0;a2<L-1;a2++)for(int b2=0;b2<L-1;b2++){int u=a2*L+b2,uy=ml==0?u+L:u+1; int z=(a-a2+L)*D+(b-b2+L); int dye=me==0?D:1,dyl=ml==0?D:1; cd t=0;
      for(int m=0;m<2;m++){cd g00=G[m][z],g10=G[m][z+dye],g01=G[m][z-dyl],g11=G[m][z+dye-dyl]; for(int sg=0;sg<2;sg++){double*p=F[2*m+sg]; cd r=p[oy]*p[uy]*g11-p[oy]*p[u]*g10-p[o]*p[uy]*g01+p[o]*p[u]*g00; t+=sg?conj(r):r;}}
      tq+=creal(t)*creal(t)+cimag(t)*cimag(t);} }
  printf("g=%.1f j=%4d  ||T_q||^2/a^2 = %.4g  increment per doubling %.4g   ratio to (1+log j) = %.4g\n",g,j,tq,tq-prev,tq/(1+log(j))); fflush(stdout); prev=tq; for(int t=0;t<4;t++)free(F[t]);for(int m=0;m<2;m++)free(G[m]);free(e1);free(tmp);} }
