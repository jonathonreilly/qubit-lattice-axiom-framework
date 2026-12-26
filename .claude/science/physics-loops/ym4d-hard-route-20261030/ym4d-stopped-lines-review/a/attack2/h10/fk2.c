/* H10: direct finite-beta test of inequality (2) of outside97c.md for one pin (Feynman-Kac).
   Operator on vector fields a(U), U in SU(2)^D, components on C only:  A = grad^* grad + 2 + Mtilde(U)   (Wilson measure on D, pin fixed).
   (2) <=> lowest eigenvalue k0(A) > 0.   exp(-tA) a (U0) = E[ damped transport of a(U_t) along the Langevin path  dU = -grad V dt + sqrt2 dW ].
   C(t) = E <a(U0), exp(-tA) a(U0)> has a positive spectral measure, so  k0 <= -ln(C(t)/C(0))/t  for EVERY t and EVERY trial field a (no smoothness needed).
   trial a(U): lowest eigenvector of Mtilde at the reference field U_f, carried to U with the gauge transformation (1 on pinned vertices) that brings U closest to U_f.
   integer-base windows, q in units of beta, d = |dt|, no fold.
   usage: fk m b f q h beta eps*beta tmax*beta nmeas npaths seed [pin]   pin: 0 const field (default), 1 random pin (hot), 2 pin from file  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct {double w,x,y,z;} Q;
static inline Q qm(Q a,Q b){Q r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,
 a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static inline Q qc(Q a){Q r={a.w,-a.x,-a.y,-a.z};return r;}
static inline Q nrm(Q a){double n=1/sqrt(a.w*a.w+a.x*a.x+a.y*a.y+a.z*a.z);Q r={a.w*n,a.x*n,a.y*n,a.z*n};return r;}
static uint64_t s0=88172645463325252ULL,s1=1234567;
static inline double ur(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
static double gsp;static int gh=0;
static inline double gr(void){if(gh){gh=0;return gsp;}double u,v,s;do{u=2*ur()-1;v=2*ur()-1;s=u*u+v*v;}while(s>=1||s==0);double f=sqrt(-2*log(s)/s);gsp=v*f;gh=1;return u*f;}
static inline void rot(Q g,double*v){ /* v -> Ad(g) v */
 double tx=2*(g.y*v[2]-g.z*v[1]),ty=2*(g.z*v[0]-g.x*v[2]),tz=2*(g.x*v[1]-g.y*v[0]);
 double a=v[0]+g.w*tx+g.y*tz-g.z*ty,b=v[1]+g.w*ty+g.z*tx-g.x*tz,c=v[2]+g.w*tz+g.x*ty-g.y*tx;v[0]=a;v[1]=b;v[2]=c;}
static inline Q ex(double x,double y,double z){double n2=x*x+y*y+z*z,n=sqrt(n2);double s=n>1e-8?sin(n)/n:1-n2/6;Q r={cos(n),s*x,s*y,s*z};return r;}
static int m,b,L,N,*nb,*pb,pw[4];static char*inD,*inC,*free_v;static double q,h,beta,cth;
static void co(int s,int*x){for(int i=0;i<4;i++){x[i]=s%L;s/=L;}}
typedef struct{int l[4];double om[6];}P; /* pairs 01 02 03 12 13 23 */
typedef struct{int l[8];int sg[8];int n;double om[8][8];}S;
static P*pl;static int np;static S*sv;static int ns;static int*Dl,nD,*Cl,nC;
static double omega(int l1,int l2){int x[4],y[4];co(l1/4,x);co(l2/4,y);int k=0;for(int i=0;i<4;i++)k+=abs(x[i]-y[i]);
 double d=fabs((x[3]+(l1%4==3?0.5:0))-(y[3]+(l2%4==3?0.5:0)));return cosh(h*d)/pow(cth,k);}
static void build(void){int x[4];np=0;ns=0;
 for(int pass=0;pass<2;pass++){int k=0;for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int a=nb[4*s+mu],c=nb[4*s+nu];if(a<0||c<0)continue;
   int l[4]={4*s+mu,4*a+nu,4*c+mu,4*s+nu};if(!(inC[l[0]]||inC[l[1]]||inC[l[2]]||inC[l[3]]))continue;
   if(pass){memcpy(pl[k].l,l,16);int t=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)pl[k].om[t++]=omega(l[i],l[j]);}k++;}
  if(!pass){np=k;pl=malloc(sizeof(P)*k);}}
 for(int pass=0;pass<2;pass++){int k=0;for(int s=0;s<N;s++){co(s,x);S t;t.n=0;for(int mu=0;mu<4;mu++){if(inC[4*s+mu]){t.l[t.n]=4*s+mu;t.sg[t.n++]=1;}
    int d=pb[4*s+mu];if(d>=0&&inC[4*d+mu]){t.l[t.n]=4*d+mu;t.sg[t.n++]=-1;}}if(!t.n)continue;
   if(pass){for(int i=0;i<t.n;i++)for(int j=0;j<t.n;j++)t.om[i][j]=i==j?1:omega(t.l[i],t.l[j]);sv[k]=t;}k++;}
  if(!pass){ns=k;sv=malloc(sizeof(S)*k);}}}
/* Y = Mtilde(U) X (X on C, units of beta) */
static void applyM(const Q*U,const double*X,double*Y){
 for(int i=0;i<nC;i++){int l=Cl[i];Y[3*l]=Y[3*l+1]=Y[3*l+2]=0;}
 for(int k=0;k<np;k++){P*p=pl+k;int*l=p->l;Q W=qm(qm(U[l[0]],U[l[1]]),qc(U[l[2]]));Q up=qm(W,qc(U[l[3]]));
  double Z[4][3],G[4][3];for(int c=0;c<3;c++){Z[0][c]=X[3*l[0]+c];Z[1][c]=X[3*l[1]+c];Z[2][c]=-X[3*l[2]+c];Z[3][c]=-X[3*l[3]+c];}
  rot(U[l[0]],Z[1]);rot(W,Z[2]);rot(up,Z[3]);
  for(int i=0;i<4;i++)for(int c=0;c<3;c++)G[i][c]=up.w*Z[i][c];
  int t=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){double w=p->om[t++],*a=Z[i],*z=Z[j];
   G[i][0]+=w*(up.w*z[0]+z[1]*up.z-z[2]*up.y);G[i][1]+=w*(up.w*z[1]+z[2]*up.x-z[0]*up.z);G[i][2]+=w*(up.w*z[2]+z[0]*up.y-z[1]*up.x);
   G[j][0]+=w*(up.w*a[0]-a[1]*up.z+a[2]*up.y);G[j][1]+=w*(up.w*a[1]-a[2]*up.x+a[0]*up.z);G[j][2]+=w*(up.w*a[2]-a[0]*up.y+a[1]*up.x);}
  rot(qc(U[l[0]]),G[1]);rot(qc(W),G[2]);rot(qc(up),G[3]);
  for(int c=0;c<3;c++){Y[3*l[0]+c]+=G[0][c];Y[3*l[1]+c]+=G[1][c];Y[3*l[2]+c]-=G[2][c];Y[3*l[3]+c]-=G[3][c];}}
 if(q!=0)for(int k=0;k<ns;k++){S*s=sv+k;double V[8][3];for(int i=0;i<s->n;i++){int l=s->l[i];for(int c=0;c<3;c++)V[i][c]=s->sg[i]*X[3*l+c];if(s->sg[i]<0)rot(qc(U[l]),V[i]);}
  for(int i=0;i<s->n;i++){double g[3]={0,0,0};for(int j=0;j<s->n;j++)for(int c=0;c<3;c++)g[c]+=s->om[i][j]*V[j][c];int l=s->l[i];if(s->sg[i]<0)rot(U[l],g);for(int c=0;c<3;c++)Y[3*l+c]+=q*s->sg[i]*g[c];}}
 for(int k=0;k<np;k++)for(int i=0;i<4;i++){int l=pl[k].l[i];if(!inC[l])Y[3*l]=Y[3*l+1]=Y[3*l+2]=0;}
}
static double cdot(const double*a,const double*c){double s=0;for(int i=0;i<nC;i++){int l=Cl[i];s+=a[3*l]*c[3*l]+a[3*l+1]*c[3*l+1]+a[3*l+2]*c[3*l+2];}return s;}
static double lowest(const Q*U,double*x){ /* Rayleigh quotient minimisation on C */
 size_t n=12*(size_t)N;double*A=calloc(n,8),*r=calloc(n,8),*p=calloc(n,8),*Ap=calloc(n,8),*Ar=calloc(n,8);double t=sqrt(cdot(x,x));for(int i=0;i<nC;i++)for(int c=0;c<3;c++)x[3*Cl[i]+c]/=t;
 applyM(U,x,A);double lam=cdot(x,A);int hp=0;
#define FOR for(int ii=0;ii<nC;ii++)for(int i=3*Cl[ii];i<3*Cl[ii]+3;i++)
 for(int it=0;it<3000;it++){FOR r[i]=A[i]-lam*x[i];double rn=sqrt(cdot(r,r));if(rn<1e-8)break;FOR r[i]/=rn;double xr=cdot(x,r);FOR r[i]-=xr*x[i];rn=sqrt(cdot(r,r));FOR r[i]/=rn;applyM(U,r,Ar);
  double M[3][3]={{lam,cdot(x,Ar),0},{0,cdot(r,Ar),0},{0,0,1e30}},E[3][3]={{1,0,0},{0,1,0},{0,0,1}};M[1][0]=M[0][1];
  if(hp){double xp=cdot(x,p),rp=cdot(r,p);FOR{p[i]-=xp*x[i]+rp*r[i];Ap[i]-=xp*A[i]+rp*Ar[i];}double pn=sqrt(cdot(p,p));if(pn>1e-10){FOR{p[i]/=pn;Ap[i]/=pn;}M[0][2]=M[2][0]=cdot(x,Ap);M[1][2]=M[2][1]=cdot(r,Ap);M[2][2]=cdot(p,Ap);}}
  for(int sw=0;sw<60;sw++)for(int i=0;i<2;i++)for(int j=i+1;j<3;j++){if(fabs(M[i][j])<1e-300)continue;double th=(M[j][j]-M[i][i])/(2*M[i][j]),tt=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(tt*tt+1),s=tt*c;
    for(int k=0;k<3;k++){double u=M[k][i],v=M[k][j];M[k][i]=c*u-s*v;M[k][j]=s*u+c*v;}for(int k=0;k<3;k++){double u=M[i][k],v=M[j][k];M[i][k]=c*u-s*v;M[j][k]=s*u+c*v;}for(int k=0;k<3;k++){double u=E[k][i],v=E[k][j];E[k][i]=c*u-s*v;E[k][j]=s*u+c*v;}}
  int bi=0;for(int i=1;i<3;i++)if(M[i][i]<M[bi][bi])bi=i;double c1=E[0][bi],c2=E[1][bi],c3=E[2][bi];
  FOR{double a=c2*r[i]+c3*p[i],d=c2*Ar[i]+c3*Ap[i];p[i]=a;Ap[i]=d;x[i]=c1*x[i]+a;A[i]=c1*A[i]+d;}hp=1;double nn=sqrt(cdot(x,x));FOR{x[i]/=nn;A[i]/=nn;}lam=cdot(x,A);}
 free(A);free(r);free(p);free(Ap);free(Ar);return lam;}
static inline Q staple(const Q*U,int s,int mu){Q A={0,0,0,0};int xm=nb[4*s+mu];for(int nu=0;nu<4;nu++)if(nu!=mu){Q t=qm(qm(U[4*xm+nu],qc(U[4*nb[4*s+nu]+mu])),qc(U[4*s+nu]));A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;
  int d=pb[4*s+nu],dm=pb[4*xm+nu];t=qm(qm(qc(U[4*dm+nu]),qc(U[4*d+mu])),U[4*d+nu]);A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;}return A;}
static Q hb(Q A,double be){double k=sqrt(A.w*A.w+A.x*A.x+A.y*A.y+A.z*A.z),bk=be*k,x0;
 if(bk<0.7){for(;;){x0=2*ur()-1;if(ur()<sqrt(1-x0*x0)*exp(bk*(x0-1)))break;}}
 else for(;;){double r1=ur(),r2=ur(),r3=ur(),r4=ur();if(r1<1e-300)r1=1e-300;if(r3<1e-300)r3=1e-300;double c=cos(2*M_PI*r2),d=-(log(r1)+c*c*log(r3))/bk;x0=1-d;if(d<2&&r4*r4<=1-0.5*d)break;}
 double r=sqrt(fmax(0,1-x0*x0)),ct=2*ur()-1,ph=2*M_PI*ur(),st=sqrt(1-ct*ct);Q v={x0,r*st*cos(ph),r*st*sin(ph),r*ct};return qm(v,qc(nrm(A)));}
static Q*Uf,*g;
static double gfix(const Q*U){ /* relaxation to the closest gauge copy; returns mean |g U g^-1 - Uf|^2 per link */
 Q one={1,0,0,0};for(int s=0;s<N;s++)if(!free_v[s])g[s]=one;double last=-1e9;
 for(int it=0;it<400;it++){double R=0;for(int s=0;s<N;s++)if(free_v[s]){Q K={0,0,0,0},t;for(int mu=0;mu<4;mu++){int a=nb[4*s+mu],d=pb[4*s+mu];
    t=qm(qm(U[4*s+mu],qc(g[a])),qc(Uf[4*s+mu]));K.w+=t.w;K.x+=t.x;K.y+=t.y;K.z+=t.z;
    t=qc(qm(qm(qc(Uf[4*d+mu]),g[d]),U[4*d+mu]));K.w+=t.w;K.x+=t.x;K.y+=t.y;K.z+=t.z;}
   double kn=sqrt(K.w*K.w+K.x*K.x+K.y*K.y+K.z*K.z);R+=kn;Q o=nrm(qc(K));Q d=qm(o,qc(g[s]));if(d.w>0){double n=sqrt(d.x*d.x+d.y*d.y+d.z*d.z),th=1.7*atan2(n,d.w),z=n>1e-14?sin(th)/n:1.7;Q e={cos(th),z*d.x,z*d.y,z*d.z};g[s]=nrm(qm(e,g[s]));}else g[s]=o;}
  if(fabs(R-last)<1e-7*(1+fabs(R))&&it>5)break;last=R;}
 double dd=0;for(int i=0;i<nD;i++){int l=Dl[i],s=l/4,mu=l%4;Q t=qm(qm(g[s],U[l]),qc(g[nb[4*s+mu]]));dd+=(t.w-Uf[l].w)*(t.w-Uf[l].w)+(t.x-Uf[l].x)*(t.x-Uf[l].x)+(t.y-Uf[l].y)*(t.y-Uf[l].y)+(t.z-Uf[l].z)*(t.z-Uf[l].z);}return dd/nD;}
static Q leaf(const Q*U,int s,int mu,int nu){int a=nb[4*s+mu],c=nb[4*s+nu],d=pb[4*s+mu],e=pb[4*s+nu];Q r={0,0,0,0},t;
 t=qm(qm(U[4*s+mu],U[4*a+nu]),qc(qm(U[4*s+nu],U[4*c+mu])));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int dc=nb[4*d+nu];t=qm(qm(U[4*s+nu],qc(U[4*dc+mu])),qm(qc(U[4*d+nu]),U[4*d+mu]));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int de=pb[4*d+nu];t=qm(qm(qc(U[4*d+mu]),qc(U[4*de+nu])),qm(U[4*de+mu],U[4*e+nu]));r.x+=t.x;r.y+=t.y;r.z+=t.z;
 int ae=pb[4*a+nu];t=qm(qm(qc(U[4*e+nu]),U[4*e+mu]),qm(U[4*ae+nu],qc(U[4*s+mu])));r.x+=t.x;r.y+=t.y;r.z+=t.z;r.x/=4;r.y/=4;r.z/=4;return r;}
static double qcool(const Q*U0,int nc){static Q*V=0;if(!V)V=malloc(sizeof(Q)*4*(size_t)N);memcpy(V,U0,sizeof(Q)*4*(size_t)N);for(int i=0;i<nc;i++)for(int k=0;k<nD;k++){int l=Dl[k];V[l]=qc(nrm(staple(V,l/4,l%4)));}
 double q=0;for(int s=0;s<N;s++){int x[4];co(s,x);int ok=1;for(int i=0;i<4;i++)if(x[i]<1||x[i]>L-2)ok=0;if(!ok)continue;Q F[4][4];for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)F[i][j]=leaf(V,s,i,j);
#define DD(a,b) (a.x*b.x+a.y*b.y+a.z*b.z)
  q+=(DD(F[0][1],F[2][3])-DD(F[0][2],F[1][3])+DD(F[0][3],F[1][2]))/(2*M_PI*M_PI);}return q;}
int main(int c,char**v){double qs0=0,qs1=0,qm1=1e9;
 if(c<12){fprintf(stderr,"usage\n");return 1;}
 m=atoi(v[1]);b=atoi(v[2]);double f=atof(v[3]);q=atof(v[4]);h=atof(v[5]);beta=atof(v[6]);double eps=atof(v[7])/beta,tmax=atof(v[8])/beta;int nm=atoi(v[9]),npath=atoi(v[10]);s0^=(uint64_t)atoi(v[11])*104729;for(int i=0;i<20;i++)ur();int pin=c>12?atoi(v[12]):0;
 L=m+2*b+2;N=L*L*L*L;cth=cos(M_PI/(m+1));pw[0]=1;pw[1]=L;pw[2]=L*L;pw[3]=L*L*L;nb=malloc(16*N);pb=malloc(16*N);inD=calloc(4*N,1);inC=calloc(4*N,1);free_v=calloc(N,1);Dl=malloc(16*N);Cl=malloc(16*N);
 Uf=malloc(sizeof(Q)*4*N);g=malloc(sizeof(Q)*N);Q*U=malloc(sizeof(Q)*4*N),*W=malloc(sizeof(Q)*4*N);int x[4];nD=nC=0;
 for(int s=0;s<N;s++){co(s,x);int d=1,cc=1,fr=1;for(int i=0;i<4;i++){nb[4*s+i]=x[i]+1<L?s+pw[i]:-1;pb[4*s+i]=x[i]>0?s-pw[i]:-1;int y=x[i]-1-b;if(y<-b||y>m-1+b)d=0;if(y<0||y>m-1)cc=0;if(y<=-b||y>m-1+b)fr=0;}
  free_v[s]=fr;for(int mu=0;mu<4;mu++){inD[4*s+mu]=d;inC[4*s+mu]=cc;if(d)Dl[nD++]=4*s+mu;if(cc)Cl[nC++]=4*s+mu;Q u={1,0,0,0};if(mu==1){double t=f*(x[0]-1-b-(m-1)/2.0);u.w=cos(t);u.z=sin(t);}
   if(pin==1&&!d){Q r={gr(),gr(),gr(),gr()};u=nrm(r);}Uf[4*s+mu]=u;}}
 if(pin==2){FILE*fi=fopen(v[13],"rb");size_t k=fread(Uf,sizeof(Q),4*N,fi);fclose(fi);if((int)k!=4*N){printf("bad file\n");return 1;}printf("reference field and outer links from %s; every path restarts from it (planted), 12 heat-bath sweeps\n",v[13]);}
 build();size_t n=12*(size_t)N;double*a0=calloc(n,8),*Ph=calloc(n,8),*Y=calloc(n,8),*Z=calloc(n,8);
 for(int i=0;i<nC;i++){int l=Cl[i];co(l/4,x);double w=1;for(int k=0;k<4;k++)w*=sin(M_PI*(x[k]-b)/(m+1.0));for(int k=0;k<3;k++)a0[3*l+k]=w*(1+0.6*(2*ur()-1));}
 double lam=lowest(Uf,a0);printf("m=%d b=%d f=%.5f q=%g h=%g beta=%g : D links %d, C links %d; lowest Mtilde(Uf) = %.6f beta = %.4f; eps*beta=%s\n",m,b,f,q,h,beta,nD,nC,lam,lam*beta,v[7]);
 int nst=(int)(tmax/eps/nm+0.5);double*C1=calloc(nm+1,8),*C2=calloc(nm+1,8);double dsum=0;memcpy(U,Uf,sizeof(Q)*4*N);
 for(int i=0;i<200;i++)for(int k=0;k<nD;k++){int l=Dl[k];U[l]=hb(staple(U,l/4,l%4),beta);}
 int NB=20;double*Cb=calloc((nm+1)*NB,8);int*cb=calloc(NB,4);
 for(int p=0;p<npath;p++){
  if(pin==2)memcpy(U,Uf,sizeof(Q)*4*N);
  for(int i=0;i<(pin==2?12:10);i++)for(int k=0;k<nD;k++){int l=Dl[k];U[l]=hb(staple(U,l/4,l%4),beta);}
  memcpy(W,U,sizeof(Q)*4*N);dsum+=gfix(W);for(int i=0;i<nC;i++){int l=Cl[i];memcpy(Ph+3*l,a0+3*l,24);rot(qc(g[l/4]),Ph+3*l);}
  if(pin==2)qs0+=fabs(qcool(W,15));C1[0]+=1;C2[0]+=1;Cb[(p%NB)*(nm+1)]+=1;cb[p%NB]++;
  for(int k=1;k<=nm;k++){for(int st=0;st<nst;st++){
    /* half damping, move, half damping */
    for(int hf=0;hf<2;hf++){applyM(W,Ph,Y);double e=0.5*eps;FOR Y[i]=2*Ph[i]+beta*Y[i];applyM(W,Y,Z);FOR{double zz=2*Y[i]+beta*Z[i];Ph[i]=Ph[i]-e*Y[i]+0.5*e*e*zz;}
     if(hf==0){static Q*nw=0;static double*et=0;if(!nw){nw=malloc(sizeof(Q)*4*N);et=malloc(24*(size_t)nD);}double sq=sqrt(2*eps);
      for(int i=0;i<nD;i++){int l=Dl[i];Q t=qm(W[l],staple(W,l/4,l%4));et[3*i]=-eps*beta*t.x+sq*gr();et[3*i+1]=-eps*beta*t.y+sq*gr();et[3*i+2]=-eps*beta*t.z+sq*gr();}
      for(int i=0;i<nD;i++){int l=Dl[i];double*u=et+3*i;if(inC[l])rot(ex(u[0]/2,u[1]/2,u[2]/2),Ph+3*l);W[l]=qm(ex(u[0],u[1],u[2]),W[l]);}}}}
   for(int i=0;i<nD;i++)W[Dl[i]]=nrm(W[Dl[i]]);
   gfix(W);double s=0;for(int i=0;i<nC;i++){int l=Cl[i];double t[3];memcpy(t,a0+3*l,24);rot(qc(g[l/4]),t);s+=t[0]*Ph[3*l]+t[1]*Ph[3*l+1]+t[2]*Ph[3*l+2];}
   C1[k]+=s;C2[k]+=s*s;Cb[(p%NB)*(nm+1)+k]+=s;}
  if(pin==2){double z=fabs(qcool(W,15));qs1+=z;if(z<qm1)qm1=z;}
 }
 if(pin==2)printf(" |clover charge| in the box after 15 cooling sweeps: start %.3f, end %.3f, smallest at end %.3f\n",qs0/npath,qs1/npath,qm1);
 printf(" paths %d  mean |gUg^-1-Uf|^2 per link %.4f\n   t*beta     C(t)        err      k0<= -lnC/t   err    slope(dlnC)   [units of beta: k0/beta]\n",npath,dsum/npath);
 for(int k=1;k<=nm;k++){double t=k*nst*eps,mC=C1[k]/npath,er=sqrt(fmax(0,C2[k]/npath-mC*mC)/npath);double pm=C1[k-1]/npath;
  /* jackknife of the slope */double js=0,jm=0,tv[64];for(int j=0;j<NB;j++){double A=(C1[k]-Cb[j*(nm+1)+k])/(npath-cb[j]),B=(C1[k-1]-Cb[j*(nm+1)+k-1])/(npath-cb[j]);tv[j]=-log(A/B)/(nst*eps);jm+=tv[j]/NB;}for(int j=0;j<NB;j++)js+=(tv[j]-jm)*(tv[j]-jm);js=sqrt(js*(NB-1.0)/NB);
  printf("  %7.4f  %.6e %.1e  %+9.4f  %.4f  %+9.4f(%.4f)  [%+.5f]\n",t*beta,mC,er,-log(mC)/t,er/mC/t,-log(mC/pm)/(nst*eps),js,-log(mC)/t/beta);}
 return 0;}
