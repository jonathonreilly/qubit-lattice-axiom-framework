// (S2),(S4) for ONE SU(2) sheet on a ring of w=2,3 sites with random background U_-(u),U_+(u).
// L^2(S^3) is discretised by the binary icosahedral group (spherical 11-design), K^{1/2} truncated at j<=5.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;}qt;
static qt mul(qt x,qt y){qt r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static qt inv(qt x){qt r={x.a,-x.b,-x.c,-x.d};return r;} static double ip(qt x,qt y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
static qt G[200];static int n=0; static double KH[120][120]; static int w; static long dim; static double beta;
static double bes(int m,double x){double s=0,t=1;for(int k=1;k<=m;k++)t*=x/2/k;for(int k=0;k<60;k++){s+=t;t*=x*x/4/((k+1.0)*(k+1.0+m));}return s;}
static void add(qt q){for(int i=0;i<n;i++)if(ip(G[i],q)>1-1e-9)return;G[n++]=q;}
static qt rq(){double v[4],s=0;for(int i=0;i<4;i++){double u1=(rand()+1.0)/(RAND_MAX+2.0),u2=(rand()+1.0)/(RAND_MAX+2.0);v[i]=sqrt(-2*log(u1))*cos(2*M_PI*u2);s+=v[i]*v[i];}s=sqrt(s);qt r={v[0]/s,v[1]/s,v[2]/s,v[3]/s};return r;}
static void kapply(double*v,double*t){ long st=1; for(int u=0;u<w;u++){ memset(t,0,dim*sizeof(double));
   long hi=dim/(st*120); for(long h=0;h<hi;h++)for(int j=0;j<120;j++){double*src=v+(h*120+j)*st;for(int i=0;i<120;i++){double k=KH[i][j];double*d=t+(h*120+i)*st;for(long l=0;l<st;l++)d[l]+=k*src[l];}}
   memcpy(v,t,dim*sizeof(double)); st*=120; } }
static double W[3][120][120];
static void setU(qt*Um,qt*Up){for(int u=0;u<w;u++)for(int i=0;i<120;i++)for(int j=0;j<120;j++)W[u][i][j]=exp(beta*ip(G[i],mul(Um[u],mul(G[j],inv(Up[u])))));}
static double solve(double*v,double*t){for(long i=0;i<dim;i++)v[i]=1/sqrt((double)dim);double mu=0;for(int it=0;it<200;it++){kapply(v,t);
   for(long i=0;i<dim;i++){int a=i%120,b=(i/120)%120,c=(i/14400)%120; v[i]*= (w==2)? W[0][a][b]*W[1][b][a] : W[0][a][b]*W[1][b][c]*W[2][c][a];}
   kapply(v,t);double s=0;for(long i=0;i<dim;i++)s+=v[i]*v[i];s=sqrt(s);for(long i=0;i<dim;i++)v[i]/=s;if(fabs(s-mu)<1e-13*s&&it>12){mu=s;break;}mu=s;}
   double o=0;for(long i=0;i<dim;i++)o+=v[i];if(o<0)for(long i=0;i<dim;i++)v[i]*=-1;return mu;}
int main(int argc,char**argv){beta=atof(argv[1]);w=atoi(argv[2]);int nr=atoi(argv[3]);double ph=(1+sqrt(5))/2;
  for(int s=-1;s<=1;s+=2){qt e[4]={{s,0,0,0},{0,s,0,0},{0,0,s,0},{0,0,0,s}};for(int k=0;k<4;k++)add(e[k]);}
  for(int m=0;m<16;m++){qt q={(m&1?.5:-.5),(m&2?.5:-.5),(m&4?.5:-.5),(m&8?.5:-.5)};add(q);}
  int ev[12][4]={{0,1,2,3},{0,2,3,1},{0,3,1,2},{1,0,3,2},{1,2,0,3},{1,3,2,0},{2,0,1,3},{2,1,3,0},{2,3,0,1},{3,0,2,1},{3,1,0,2},{3,2,1,0}};
  for(int p=0;p<12;p++)for(int m=0;m<8;m++){double b[4]={(m&1?1:-1)*ph/2,(m&2?1:-1)*.5,(m&4?1:-1)/(2*ph),0},r[4];for(int k=0;k<4;k++)r[ev[p][k]]=b[k];qt q={r[0],r[1],r[2],r[3]};add(q);}
  if(n!=120){printf("group size %d\n",n);return 1;}
  for(int i=0;i<120;i++)for(int j=0;j<120;j++){double c=ip(G[i],G[j]);if(c>1)c=1;if(c<-1)c=-1;double f=acos(c),s=0;for(int l=0;l<=5;l++){double chi=(fabs(sin(f))<1e-9)?(l+1)*(c>0?1:(l%2?-1:1)):sin((l+1)*f)/sin(f);s+=(l+1)*sqrt(2*bes(l+1,beta)/beta)*chi;}KH[i][j]=s/120;}
  dim=1;for(int k=0;k<w;k++)dim*=120; double*v0=malloc(dim*8),*v1=malloc(dim*8),*t=malloc(dim*8); srand(3);
  double mref=0,sref=0; for(int r=0;r<nr;r++){qt Um[3],Up[3];for(int u=0;u<w;u++){qt one={1,0,0,0};Um[u]=Up[u]=one;if(r>0){Um[u]=rq();Up[u]=rq();}}
    if(r==1){qt one={1,0,0,0};Um[1]=inv(Um[0]);Up[1]=inv(Up[0]);if(w==3)Um[2]=Up[2]=one;} // pure gauge
    if(r==2){qt one={1,0,0,0},m1={-1,0,0,0};for(int u=0;u<w;u++)Um[u]=Up[u]=one;Um[0]=m1;}
    setU(Um,Up);double mu=solve(v0,t);double d=2e-3,sm=0,sp=0;qt U0=Um[1],P0=Up[1];
    for(int a=0;a<3;a++){qt e1={cos(d),a==0?sin(d):0,a==1?sin(d):0,a==2?sin(d):0};
      Um[1]=mul(e1,U0);setU(Um,Up);solve(v0,t);Um[1]=mul(inv(e1),U0);setU(Um,Up);solve(v1,t);double s=0;for(long i=0;i<dim;i++){double z=(v0[i]-v1[i])/(2*d);s+=z*z;}sm+=s;Um[1]=U0;
      if(w==2){Up[1]=mul(e1,P0);setU(Um,Up);solve(v0,t);Up[1]=mul(inv(e1),P0);setU(Um,Up);solve(v1,t);s=0;for(long i=0;i<dim;i++){double z=(v0[i]-v1[i])/(2*d);s+=z*z;}sp+=s;Up[1]=P0;}}
    if(r==0){mref=mu;sref=sm;} qt hm={1,0,0,0},hp=hm;for(int u=0;u<w;u++){hm=mul(hm,Um[u]);hp=mul(hp,Up[u]);}
    printf("w=%d %-10s (1/2)tr h_-=% .3f (1/2)tr h_+=% .3f  mu1=%.10f log ratio=% .2e  sigma_-=%.8f (rel. dev % .2e) sigma_+=%.8f\n",w,r==0?"U=1":r==1?"pure gauge":r==2?"h_-=-1":"random",hm.a,hp.a,mu,log(mu/mref),sm,sm/sref-1,sp);fflush(stdout);}
}
