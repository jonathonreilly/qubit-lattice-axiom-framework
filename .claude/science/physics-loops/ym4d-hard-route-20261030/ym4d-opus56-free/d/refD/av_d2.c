// refD: direct sampling check of (4.5): Av_U ||Omega_U - Omega_U'||^2 = eps * sum_l sigma_l + ..., SU(2) ring, w=2, both ends gauged (ell = 2w = 4 links).
#define main main_old
#include "su2sigma.c"
#undef main
static double rnd(){return (random()+0.5)/2147483648.0;}
static double gauss(){return sqrt(-2*log(rnd()))*cos(2*M_PI*rnd());}
static Q sample(double eps){ // density exp((cos phi -1)/eps) sin^2 phi : propose Gaussian in R^3 with variance eps', accept
  while(1){double sc=1.08; double x=gauss()*sqrt(sc*eps),y=gauss()*sqrt(sc*eps),z=gauss()*sqrt(sc*eps);double p=sqrt(x*x+y*y+z*z);if(p>=M_PI)continue;
    double lr=(cos(p)-1)/eps+p*p/(2*sc*eps)+2*log(sin(p)/p); if(log(rnd())<lr-0.0) return ex(p,x,y,z);} }
int main(int argc,char**argv){beta=atof(argv[1]);w=2;int ns=atoi(argv[2]);gen();dim=120*120;kern();mU=malloc(dim*8);tmp=malloc(dim*8);double*psi=malloc(dim*8),*o=malloc(dim*8),*o2=malloc(dim*8);srandom(7);
  Q Um[8],Up[8],Vm[8],Vp[8];Q one={1,0,0,0};
  for(int c=0;c<2;c++){ for(int u=0;u<2;u++){Um[u]=c?ex(0.7+u,1,u+0.5,-1):one;Up[u]=c?ex(1.9-0.6*u,u-1.0,1,0.3):one;}
    setm(Um,Up);double mu=top(psi);double J[3];double st=0;for(int u=0;u<2;u++)st+=sigma(psi,mu,Um,Up,u,J);
    // links U_+ : by symmetry q -> q^* the derivative along U_+ has the same sum; compute through the swapped ring
    {Q a[8],b[8];for(int u=0;u<2;u++){a[u]=Up[u];b[u]=Um[u];}double*psi2=malloc(dim*8);setm(a,b);double m2=top(psi2);for(int u=0;u<2;u++)st+=sigma(psi2,m2,a,b,u,J);free(psi2);setm(Um,Up);}
    omega(psi,mu,o);
    double epss[3]={0.05,0.02,0.005};for(int ie=0;ie<3;ie++){double eps=epss[ie],s1=0,s2=0,s4=0;for(int n=0;n<ns;n++){for(int u=0;u<2;u++){Vm[u]=mul(sample(eps),Um[u]);Vp[u]=mul(sample(eps),Up[u]);}setm(Vm,Vp);double m=top(psi);omega(psi,m,o2);double d=0;for(long i=0;i<dim;i++)d+=(o2[i]-o[i])*(o2[i]-o[i]);s1+=d;s2+=d*d;}s1/=ns;s4=s2/ns;double err=sqrt((s4-s1*s1)/ns);printf("beta=%g cfg=%d eps=%.3f  Av d^2/(eps sum_l sigma_l)=%.4f +- %.4f   Av d^4/eps^2=%.3e  (sum_l sigma_l=%.6f)\n",beta,c,eps,s1/(eps*st),err/(eps*st),s4/eps/eps,st);fflush(stdout);} }
  return 0;}
