// refD: SU(2) matter ring q(u), u in Z/w, one transverse edge, background U_-(u), U_+(u) in SU(2).
// S_U = K^{1/2} m_U^2 K^{1/2}; q integrated with the 120-point quadrature 2I (exact to degree 11), U continuous.
// computes mu_1(U), mu_2/mu_1, <J_a>, sigma_l(U) = sum_a ||D_a Omega_U||^2 (series and finite difference).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;} Q;
static Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static double ip(Q x,Q y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
static Q ex(double t,double n1,double n2,double n3){double n=sqrt(n1*n1+n2*n2+n3*n3);Q r={cos(t),sin(t)*n1/n,sin(t)*n2/n,sin(t)*n3/n};return r;}
static Q G[120];static int NG=0;
static void addq(Q x){for(int i=0;i<NG;i++){Q y=G[i];if(fabs(x.a-y.a)+fabs(x.b-y.b)+fabs(x.c-y.c)+fabs(x.d-y.d)<1e-9)return;}G[NG++]=x;}
static void gen(){Q one={1,0,0,0};double p=(1+sqrt(5))/2;Q s={.5,.5,.5,.5},t={p/2,1/(2*p),.5,0};addq(one);addq(s);addq(t);int ch=1;while(ch){ch=0;int n=NG;for(int i=0;i<n&&NG<120;i++)for(int j=0;j<n&&NG<120;j++){int o=NG;addq(mul(G[i],G[j]));if(NG>o)ch=1;}}}
static double beta;static int w;static long dim;static double*Kmat,*Khalf;
static double lam(int l,double y){ // (2/y) I_{l+1}(y) by series = int e^{y cos} chi_l/(l+1)
  double s=0,term=1;for(int k=1;k<=l+1;k++)term*=(y/2)/k; for(int k=0;k<40;k++){s+=term;term*=(y/2)*(y/2)/((k+1.0)*(k+1+l+1));}return y>0?2/y*s:(l==0);}
static void kern(){Kmat=malloc(120*120*8);Khalf=malloc(120*120*8);for(int i=0;i<120;i++)for(int j=0;j<120;j++){double c=ip(G[i],G[j]);Kmat[i*120+j]=exp(beta*c)/120;double s=0,U0=1,U1=2*c;for(int l=0;l<=11;l++){double ch=(l==0)?1:U1;if(l>=2){double U2=2*c*U1-U0;U0=U1;U1=U2;ch=U2;}s+=(l+1)*sqrt(lam(l,beta))*ch; if(l==1){} }Khalf[i*120+j]=s/120;}}
static double*tmp;
static void applyK(const double*M,double*x){ // in place
  long st=1;for(int u=0;u<w;u++){for(long b=0;b<dim;b+=st*120){ // block matrix multiply
      for(long o=0;o<st;o+=256){long n=st-o<256?st-o:256;static double t[120*256];memset(t,0,sizeof t);
        for(int i=0;i<120;i++)for(int j=0;j<120;j++){double k=M[i*120+j];double*r=x+b+o+j*st;double*q=t+i*256;for(long z=0;z<n;z++)q[z]+=k*r[z];}
        for(int i=0;i<120;i++)memcpy(x+b+o+i*st,t+i*256,n*8);}}st*=120;}}
static double*mU; 
static void setm(Q*Um,Q*Up){ // m_U = exp(beta/2 sum_u <q(u),U_-(u) q(u+1) U_+(u)*>)
  double*tab=malloc(w*120*120*8);for(int u=0;u<w;u++)for(int i=0;i<120;i++)for(int j=0;j<120;j++)tab[(u*120+i)*120+j]=ip(G[i],mul(mul(Um[u],G[j]),cj(Up[u])));
  for(long n=0;n<dim;n++){int g[8];long r=n;for(int u=0;u<w;u++){g[u]=r%120;r/=120;}double s=0;for(int u=0;u<w;u++)s+=tab[(u*120+g[u])*120+g[(u+1)%w]];mU[n]=exp(beta*s/2);}free(tab);}
static double dot(double*x,double*y){double s=0;for(long i=0;i<dim;i++)s+=x[i]*y[i];return s;}
static void appT(double*x){for(long i=0;i<dim;i++)x[i]*=mU[i];applyK(Kmat,x);for(long i=0;i<dim;i++)x[i]*=mU[i];}
static double top(double*psi){for(long i=0;i<dim;i++)psi[i]=mU[i];double mu=0;for(int it=0;it<200;it++){double n=sqrt(dot(psi,psi));for(long i=0;i<dim;i++)psi[i]/=n;memcpy(tmp,psi,dim*8);appT(tmp);double m=dot(psi,tmp);double d=0;for(long i=0;i<dim;i++){d+=(tmp[i]/m-psi[i])*(tmp[i]/m-psi[i]);}memcpy(psi,tmp,dim*8);mu=m;if(d<1e-26)break;}double n=sqrt(dot(psi,psi));for(long i=0;i<dim;i++)psi[i]/=n;return mu;}
static double sigma(double*psi,double mu,Q*Um,Q*Up,int u0,double*Jm){double tot=0;double*v0=malloc(dim*8),*v=malloc(dim*8);for(int a=0;a<3;a++){Q X={0,a==0,a==1,a==2};double tab[120*120];for(int i=0;i<120;i++)for(int j=0;j<120;j++)tab[i*120+j]=beta*ip(G[i],mul(mul(mul(X,Um[u0]),G[j]),cj(Up[u0])));
    for(long n=0;n<dim;n++){int g[8];long r=n;for(int u=0;u<w;u++){g[u]=r%120;r/=120;}v0[n]=psi[n]*tab[g[u0]*120+g[(u0+1)%w]];}double J=dot(psi,v0);Jm[a]=J;for(long i=0;i<dim;i++)v0[i]-=J*psi[i];memcpy(v,v0,dim*8);
    for(int m=0;m<60;m++){appT(v);for(long i=0;i<dim;i++)v[i]/=mu;double c=dot(v0,v);tot+=(m+1)*c;if((m+1)*fabs(c)<1e-16)break;}}free(v0);free(v);return tot;}
static void omega(double*psi,double mu,double*om){for(long i=0;i<dim;i++)om[i]=mU[i]*psi[i]/sqrt(mu);applyK(Khalf,om);}
int main(int argc,char**argv){beta=atof(argv[1]);w=atoi(argv[2]);int fd=argc>3?atoi(argv[3]):0;gen();dim=1;for(int u=0;u<w;u++)dim*=120;kern();mU=malloc(dim*8);tmp=malloc(dim*8);double*psi=malloc(dim*8);printf("SU(2) ring beta=%g w=%d |2I|=%d\n",beta,w,NG);
  double lam01=lam(1,beta)/lam(0,beta);printf(" kappa_1/kappa_0=%.5f (kappa1/kappa0)^w=%.3e\n",lam01,pow(lam01,w));
  Q one={1,0,0,0};struct{const char*nm;Q hm,hp;}cf[]={{"h-=1,h+=1",one,one},{"h-=e^{i pi/2},h+=1",ex(M_PI/2,1,0,0),one},{"h-=-1,h+=1",ex(M_PI,1,0,0),one},{"h-=e^{0.9 n},h+=e^{1.3 n'}",ex(0.9,1,2,-1),ex(1.3,0,1,3)},{"h-=e^{2 n},h+=e^{0.4 n'}",ex(2.0,3,-1,1),ex(0.4,1,1,0)}};
  for(int c=0;c<5;c++){Q Um[8],Up[8];for(int u=0;u<w;u++){Um[u]=one;Up[u]=one;}Um[w-1]=cf[c].hm;Up[w-1]=cf[c].hp;setm(Um,Up);double mu=top(psi);printf(" %-28s log mu1=%.12f",cf[c].nm,log(mu));for(int u=0;u<w;u++){double J[3];double s=sigma(psi,mu,Um,Up,u,J);printf(" | l=%d sigma=%.10f |<J>|=%.2e",u,s,sqrt(J[0]*J[0]+J[1]*J[1]+J[2]*J[2]));}printf("\n");fflush(stdout);}
  // generic (gauge rotated) background, same holonomy classes as config 3
  {Q Um[8],Up[8],gm[8],gp[8];for(int u=0;u<w;u++){gm[u]=ex(0.7+u,1,u+0.5,-1);gp[u]=ex(1.9-0.6*u,u-1.0,1,0.3);}for(int u=0;u<w;u++){Q a=u==w-1?cf[3].hm:one,b=u==w-1?cf[3].hp:one;Um[u]=mul(mul(gm[u],a),cj(gm[(u+1)%w]));Up[u]=mul(mul(gp[u],b),cj(gp[(u+1)%w]));}setm(Um,Up);double mu=top(psi);printf(" generic gauge copy of #4        log mu1=%.12f",log(mu));for(int u=0;u<w;u++){double J[3];double s=sigma(psi,mu,Um,Up,u,J);printf(" | l=%d sigma=%.10f",u,s);}printf("\n");
   if(fd){double*o1=malloc(dim*8),*o2=malloc(dim*8);double t=1e-3,tot=0;for(int a=0;a<3;a++){Q sv=Um[0];Um[0]=mul(ex(t,a==0,a==1,a==2),sv);setm(Um,Up);double m1=top(psi);omega(psi,m1,o1);Um[0]=mul(ex(-t,a==0,a==1,a==2),sv);setm(Um,Up);double m2=top(psi);omega(psi,m2,o2);Um[0]=sv;double s=0;for(long i=0;i<dim;i++)s+=(o1[i]-o2[i])*(o1[i]-o2[i]);tot+=s/(4*t*t);}printf("   finite difference sum_a |D_a Omega|^2 at l=0: %.10f   |Omega|^2=%.12f\n",tot,dot(o1,o1));}}
  return 0;}
