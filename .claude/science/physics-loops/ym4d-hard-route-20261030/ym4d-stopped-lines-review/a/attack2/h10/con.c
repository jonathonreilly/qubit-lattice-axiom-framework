/* H10: finite-beta test of (2) WITH the constraints (11), variational.
   Trial field a = w e^chi grad u_t on C,  u_t = exp(-t L_D) u,  L_D = grad^* grad on the D links for the pinned Wilson measure,
   u = sum over straight lines across D of <c_line, H_line H0_line^-1>  (H = holonomy between frozen ends: invariant under interior gauge maps).
   a satisfies (11) exactly.  Commuting grad through L_D and using B grad u = 0 at interior vertices:
     F(a) := E[ |grad a|^2 + 2|a|^2 + <a,Mtilde a> ] = -1/2 d/dt G(t) + E sum_{e != f} kap_ef <grad_e u_t, M_ef grad_f u_t>,   G(t) = E sum_e W_e |grad_e u_t|^2
     W_e = w_e^2 e^{2chi_e},  kap_ef = cosh(chi_e-chi_f)/c_ef w_e w_f e^{chi_e+chi_f} - (W_e+W_f)/2,  M = Hess V + q B^*B.
   grad u_t (U) = E[ T^t grad u(U_t) ] (damped transport with Ricci + Hess V on D): two independent halves of a stationary path give G and the pair term.
   (2)+(11) => k <= F/G for every t.
   usage: con m b f q h beta eps*beta nk dk npaths seed sign   (times t = k*dk steps, k=0..nk)   */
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
static inline void rot(Q g,double*v){double tx=2*(g.y*v[2]-g.z*v[1]),ty=2*(g.z*v[0]-g.x*v[2]),tz=2*(g.x*v[1]-g.y*v[0]);
 double a=v[0]+g.w*tx+g.y*tz-g.z*ty,b=v[1]+g.w*ty+g.z*tx-g.x*tz,c=v[2]+g.w*tz+g.x*ty-g.y*tx;v[0]=a;v[1]=b;v[2]=c;}
static inline Q ex(double x,double y,double z){double n2=x*x+y*y+z*z,n=sqrt(n2);double s=n>1e-8?sin(n)/n:1-n2/6;Q r={cos(n),s*x,s*y,s*z};return r;}
static int m,b,L,N,*nb,*pb,pw[4];static char*inD,*inC;static double q,h,beta,cth;
static void co(int s,int*x){for(int i=0;i<4;i++){x[i]=s%L;s/=L;}}
typedef struct{int l[4];double ka[6],cf[6];}P;typedef struct{int l[8],sg[8],n;double ka[8][8],cf[8][8];}S;
static P*pl;static int np,npC;static S*sv;static int ns;static int*Dl,nD,*Cl,nC;static double*w,*chi,*W;
static double tm(int l){int x[4];co(l/4,x);return x[3]-1-b+(l%4==3?0.5:0);}
static double coef(int e,int f){if(!inC[e]||!inC[f])return 0;int x[4],y[4];co(e/4,x);co(f/4,y);int k=0;for(int i=0;i<4;i++)k+=abs(x[i]-y[i]);return cosh(chi[e]-chi[f])/pow(cth,k)*w[e]*w[f]*exp(chi[e]+chi[f]);}
static void build(void){ /* plaquettes touching D, those touching C first */
 np=0;ns=0;pl=malloc(sizeof(P)*6*(size_t)N);sv=malloc(sizeof(S)*(size_t)N);
 for(int pass=0;pass<2;pass++){for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int a=nb[4*s+mu],c=nb[4*s+nu];if(a<0||c<0)continue;
   int l[4]={4*s+mu,4*a+nu,4*c+mu,4*s+nu};int d=0,cc=0;for(int i=0;i<4;i++){d|=inD[l[i]];cc|=inC[l[i]];}if(!d||(pass==0)!=(cc!=0))continue;P*p=pl+np++;memcpy(p->l,l,16);int t=0;
   for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){p->cf[t]=coef(l[i],l[j]);p->ka[t]=p->cf[t]-0.5*(W[l[i]]+W[l[j]]);t++;}}if(!pass)npC=np;}
 for(int s=0;s<N;s++){S t;t.n=0;int cc=0;for(int mu=0;mu<4;mu++){int d=pb[4*s+mu];if(inD[4*s+mu]){t.l[t.n]=4*s+mu;t.sg[t.n++]=1;cc|=inC[4*s+mu];}if(d>=0&&inD[4*d+mu]){t.l[t.n]=4*d+mu;t.sg[t.n++]=-1;cc|=inC[4*d+mu];}}
  if(!cc)continue;if(t.n!=8){fprintf(stderr,"star\n");exit(1);}for(int i=0;i<8;i++)for(int j=0;j<8;j++){t.cf[i][j]=i==j?0:coef(t.l[i],t.l[j]);t.ka[i][j]=i==j?0:t.cf[i][j]-0.5*(W[t.l[i]]+W[t.l[j]]);}sv[ns++]=t;}}
static void applyH(const Q*U,const double*X,double*Y){ /* Y = Hess V X on D, units of beta */
 for(int i=0;i<nD;i++){int l=Dl[i];Y[3*l]=Y[3*l+1]=Y[3*l+2]=0;}
 for(int k=0;k<np;k++){const int*l=pl[k].l;Q A=qm(qm(U[l[0]],U[l[1]]),qc(U[l[2]]));Q up=qm(A,qc(U[l[3]]));
  double Z[4][3],G[4][3],T[3]={0,0,0};for(int c=0;c<3;c++){Z[0][c]=X[3*l[0]+c];Z[1][c]=X[3*l[1]+c];Z[2][c]=-X[3*l[2]+c];Z[3][c]=-X[3*l[3]+c];}
  rot(U[l[0]],Z[1]);rot(A,Z[2]);rot(up,Z[3]);for(int i=0;i<4;i++)for(int c=0;c<3;c++)T[c]+=Z[i][c];
  /* G_i = u0 T + (sum_{j>i} Z_j - sum_{j<i} Z_j) x u */
  double R[3]={T[0],T[1],T[2]};for(int i=0;i<4;i++){for(int c=0;c<3;c++)R[c]-=Z[i][c];G[i][0]=up.w*T[0]+R[1]*up.z-R[2]*up.y;G[i][1]=up.w*T[1]+R[2]*up.x-R[0]*up.z;G[i][2]=up.w*T[2]+R[0]*up.y-R[1]*up.x;for(int c=0;c<3;c++)R[c]-=Z[i][c];}
  rot(qc(U[l[0]]),G[1]);rot(qc(A),G[2]);rot(qc(up),G[3]);
  for(int c=0;c<3;c++){Y[3*l[0]+c]+=G[0][c];Y[3*l[1]+c]+=G[1][c];Y[3*l[2]+c]-=G[2][c];Y[3*l[3]+c]-=G[3][c];}}
 for(int k=0;k<np;k++)for(int i=0;i<4;i++){int l=pl[k].l[i];if(!inD[l])Y[3*l]=Y[3*l+1]=Y[3*l+2]=0;}}
/* sum_{e != f} weight_ef <A_e, M_ef B_f>, units of beta; kind 0: ka, 1: cf + diagonal W_e M_ee */
static double pairs(const Q*U,const double*A,const double*B,int kind){double r=0;
 for(int k=0;k<npC;k++){const int*l=pl[k].l;const double*wt=kind?pl[k].cf:pl[k].ka;Q C=qm(qm(U[l[0]],U[l[1]]),qc(U[l[2]]));Q up=qm(C,qc(U[l[3]]));double a[4][3],z[4][3];
  for(int i=0;i<4;i++)for(int c=0;c<3;c++){double s=i<2?1:-1;a[i][c]=s*A[3*l[i]+c];z[i][c]=s*B[3*l[i]+c];}
  rot(U[l[0]],a[1]);rot(C,a[2]);rot(up,a[3]);rot(U[l[0]],z[1]);rot(C,z[2]);rot(up,z[3]);int t=0;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){double v=wt[t++];
   double d1=a[i][0]*z[j][0]+a[i][1]*z[j][1]+a[i][2]*z[j][2],d2=z[i][0]*a[j][0]+z[i][1]*a[j][1]+z[i][2]*a[j][2];
   double c1=(a[i][1]*z[j][2]-a[i][2]*z[j][1])*up.x+(a[i][2]*z[j][0]-a[i][0]*z[j][2])*up.y+(a[i][0]*z[j][1]-a[i][1]*z[j][0])*up.z;
   double c2=(z[i][1]*a[j][2]-z[i][2]*a[j][1])*up.x+(z[i][2]*a[j][0]-z[i][0]*a[j][2])*up.y+(z[i][0]*a[j][1]-z[i][1]*a[j][0])*up.z;
   r+=v*(up.w*(d1+d2)+c1+c2);}
  if(kind)for(int i=0;i<4;i++)r+=W[l[i]]*up.w*(a[i][0]*z[i][0]+a[i][1]*z[i][1]+a[i][2]*z[i][2]);}
 if(q!=0)for(int k=0;k<ns;k++){S*s=sv+k;double a[8][3],z[8][3];for(int i=0;i<8;i++){int l=s->l[i];for(int c=0;c<3;c++){a[i][c]=s->sg[i]*A[3*l+c];z[i][c]=s->sg[i]*B[3*l+c];}if(s->sg[i]<0){rot(qc(U[l]),a[i]);rot(qc(U[l]),z[i]);}}
  for(int i=0;i<8;i++)for(int j=0;j<8;j++){double v=kind?(i==j?W[s->l[i]]:s->cf[i][j]):s->ka[i][j];r+=q*v*(a[i][0]*z[j][0]+a[i][1]*z[j][1]+a[i][2]*z[j][2]);}}
 return r;}
static double wdot(const double*a,const double*c){double s=0;for(int i=0;i<nC;i++){int l=Cl[i];s+=W[l]*(a[3*l]*c[3*l]+a[3*l+1]*c[3*l+1]+a[3*l+2]*c[3*l+2]);}return s;}
static inline Q staple(const Q*U,int s,int mu){Q A={0,0,0,0};int xm=nb[4*s+mu];for(int nu=0;nu<4;nu++)if(nu!=mu){Q t=qm(qm(U[4*xm+nu],qc(U[4*nb[4*s+nu]+mu])),qc(U[4*s+nu]));A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;
  int d=pb[4*s+nu],dm=pb[4*xm+nu];t=qm(qm(qc(U[4*dm+nu]),qc(U[4*d+mu])),U[4*d+nu]);A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;}return A;}
static Q hb(Q A,double be){double k=sqrt(A.w*A.w+A.x*A.x+A.y*A.y+A.z*A.z),bk=be*k,x0;
 if(bk<0.7){for(;;){x0=2*ur()-1;if(ur()<sqrt(1-x0*x0)*exp(bk*(x0-1)))break;}}
 else for(;;){double r1=ur(),r2=ur(),r3=ur(),r4=ur();if(r1<1e-300)r1=1e-300;if(r3<1e-300)r3=1e-300;double c=cos(2*M_PI*r2),d=-(log(r1)+c*c*log(r3))/bk;x0=1-d;if(d<2&&r4*r4<=1-0.5*d)break;}
 double r=sqrt(fmax(0,1-x0*x0)),ct=2*ur()-1,ph=2*M_PI*ur(),st=sqrt(1-ct*ct);Q v={x0,r*st*cos(ph),r*st*sin(ph),r*ct};return qm(v,qc(nrm(A)));}
typedef struct{int l[64],n;double c[3];Q H0;double Ws;}Ln;static Ln*ln;static int nln;
static Q hol(const Q*U,Ln*p){Q H={1,0,0,0};for(int i=0;i<p->n;i++)H=qm(H,U[p->l[i]]);return H;}
static void gradu(const Q*U,double*Y,double*dd){ /* grad u; dd: sum_e W_e sum_f |grad_f grad_e u|^2 */
 memset(Y,0,12*(size_t)N*sizeof(double));double r=0;for(int k=0;k<nln;k++){Ln*p=ln+k;Q c={0,p->c[0],p->c[1],p->c[2]};Q g=qm(qm(c,p->H0),qc(hol(U,p)));double v[3]={g.x,g.y,g.z};r+=p->Ws*(3*p->n*g.w*g.w+2*(p->n-1)*(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]));
  for(int i=0;i<p->n;i++){int l=p->l[i];memcpy(Y+3*l,v,24);rot(qc(U[l]),v);}}if(dd)*dd=r;}
int main(int c,char**v){
 if(c<13){fprintf(stderr,"usage\n");return 1;}
 m=atoi(v[1]);b=atoi(v[2]);double f=atof(v[3]);q=atof(v[4]);h=atof(v[5]);beta=atof(v[6]);double eps=atof(v[7])/beta;int nk=atoi(v[8]),dk=atoi(v[9]),npath=atoi(v[10]);s0^=(uint64_t)atoi(v[11])*104729;for(int i=0;i<20;i++)ur();double sg=atof(v[12]);
 L=m+2*b+2;N=L*L*L*L;cth=cos(M_PI/(m+1));pw[0]=1;pw[1]=L;pw[2]=L*L;pw[3]=L*L*L;nb=malloc(16*N);pb=malloc(16*N);inD=calloc(4*N,1);inC=calloc(4*N,1);Dl=malloc(16*N);Cl=malloc(16*N);w=calloc(4*N,8);chi=calloc(4*N,8);W=calloc(4*N,8);
 Q*Uf=malloc(sizeof(Q)*4*N),*U=malloc(sizeof(Q)*4*N);int x[4];nD=nC=0;double c0=1+b+(m-1)/2.0;
 for(int s=0;s<N;s++){co(s,x);int d=1,cc=1;for(int i=0;i<4;i++){nb[4*s+i]=x[i]+1<L?s+pw[i]:-1;pb[4*s+i]=x[i]>0?s-pw[i]:-1;int y=x[i]-1-b;if(y<-b||y>m-1+b)d=0;if(y<0||y>m-1)cc=0;}
  for(int mu=0;mu<4;mu++){int l=4*s+mu;inD[l]=d;inC[l]=cc;if(d)Dl[nD++]=l;if(cc){Cl[nC++]=l;double ww=1;for(int k=0;k<4;k++)ww*=sin(M_PI*(x[k]-b)/(m+1.0));w[l]=ww;}Q u={1,0,0,0};if(mu==1){double t=f*(x[0]-c0);u.w=cos(t);u.z=sin(t);}Uf[l]=u;}}
 for(int l=0;l<4*N;l++){chi[l]=h*(tm(l)-(m-1)/2.0);W[l]=w[l]*w[l]*exp(2*chi[l]);}
 build();
 /* lines in directions 1 and 2, colour vector constant in the symmetric gauge; weight e^{-chi} so that w e^chi grad u = w * const at U_f */
 ln=malloc(sizeof(Ln)*2*L*L*L);nln=0;size_t n=12*(size_t)N;
 for(int mu=0;mu<2;mu++)for(int s=0;s<N;s++){co(s,x);if(x[mu]!=1||!inD[4*s+mu])continue;Ln*p=ln+nln++;p->n=0;int t=s;while(inD[4*t+mu]){p->l[p->n++]=4*t+mu;t=nb[4*t+mu];}p->H0=hol(Uf,p);
   /* average over the line of the transported constant vector */
   double av[3]={0,0,0};Q A={1,0,0,0};p->Ws=0;for(int i=0;i<p->n;i++){int l=p->l[i];co(l/4,x);double th=0.5*f*(x[0]-c0)*(x[1]-c0);Q g={cos(th),0,0,sin(th)};double X[3]={mu==0?1:0,mu==1?sg:0,0};rot(qc(g),X);rot(A,X);double ww=W[l]>0?W[l]:1e-6;for(int k=0;k<3;k++)av[k]+=ww*X[k];A=qm(A,Uf[l]);p->Ws+=W[l];}
   double a=sqrt(av[0]*av[0]+av[1]*av[1]+av[2]*av[2]);for(int k=0;k<3;k++)p->c[k]=av[k]/a*exp(-chi[p->l[0]]);}
 double*Y0=calloc(n,8);gradu(Uf,Y0,0);double G0=wdot(Y0,Y0);double*HY=calloc(n,8);applyH(Uf,Y0,HY);
 printf("(2)+(11): m=%d b=%d f=%.5f q=%g h=%g beta=%g eps*beta=%s sign %+g; D %d C %d lines %d\n classical value of the trial field at U_f: %.6f beta  (check via identity: %.6f)\n",m,b,f,q,h,beta,v[7],sg,nD,nC,nln,pairs(Uf,Y0,Y0,1)/G0,(wdot(Y0,HY)+pairs(Uf,Y0,Y0,0))/G0);
 int nh=nk*dk,nst=2*nh;Q*path=malloc(sizeof(Q)*(size_t)nD*(nst+1));float*mv=malloc(sizeof(float)*3*(size_t)nD*(nst+1));
 double*Y1=calloc(n,8),*Y2=calloc(n,8),*T1=calloc(n,8),*T2=calloc(n,8);double*et=malloc(24*(size_t)nD);
 #define NB 20
 static double g[64][NB+1],mm[64][NB+1],dir[NB+1],gd[NB+1];int cb[NB+1]={0};
 memcpy(U,Uf,sizeof(Q)*4*N);for(int i=0;i<200;i++)for(int k=0;k<nD;k++){int l=Dl[k];U[l]=hb(staple(U,l/4,l%4),beta);}
 double e2=0.5*eps,sq=sqrt(2*eps);
#define DAMP(X) {applyH(U,X,T1);for(int ii=0;ii<nD;ii++)for(int i=3*Dl[ii];i<3*Dl[ii]+3;i++)T1[i]=2*X[i]+beta*T1[i];applyH(U,T1,T2);for(int ii=0;ii<nD;ii++)for(int i=3*Dl[ii];i<3*Dl[ii]+3;i++){double zz=2*T1[i]+beta*T2[i];X[i]+=-e2*T1[i]+0.5*e2*e2*zz;}}
#define LOAD(j) for(int i=0;i<nD;i++)U[Dl[i]]=path[(size_t)(j)*nD+i];
 for(int p=0;p<npath;p++){int B=p%NB;cb[B]++;
  for(int i=0;i<10;i++)for(int k=0;k<nD;k++){int l=Dl[k];U[l]=hb(staple(U,l/4,l%4),beta);}
  for(int j=0;j<=nst;j++){for(int i=0;i<nD;i++)path[(size_t)j*nD+i]=U[Dl[i]];if(j==nst)break;
   for(int i=0;i<nD;i++){int l=Dl[i];Q t=qm(U[l],staple(U,l/4,l%4));et[3*i]=-eps*beta*t.x+sq*gr();et[3*i+1]=-eps*beta*t.y+sq*gr();et[3*i+2]=-eps*beta*t.z+sq*gr();for(int k=0;k<3;k++)mv[3*((size_t)j*nD+i)+k]=et[3*i+k];}
   for(int i=0;i<nD;i++){int l=Dl[i];U[l]=nrm(qm(ex(et[3*i],et[3*i+1],et[3*i+2]),U[l]));}}
  for(int k=0;k<=nk;k++){int j0=nh-k*dk,j1=nh+k*dk;
   LOAD(j0);double dd;gradu(U,Y1,&dd);if(k==0){double gg=wdot(Y1,Y1);dir[B]+=dd+2*gg+beta*pairs(U,Y1,Y1,1);gd[B]+=gg;}
   for(int j=j0;j<nh;j++){DAMP(Y1);for(int i=0;i<nD;i++){float*u=mv+3*((size_t)j*nD+i);rot(ex(u[0]/2,u[1]/2,u[2]/2),Y1+3*Dl[i]);}LOAD(j+1);DAMP(Y1);}
   LOAD(j1);gradu(U,Y2,0);
   for(int j=j1;j>nh;j--){DAMP(Y2);for(int i=0;i<nD;i++){float*u=mv+3*((size_t)(j-1)*nD+i);rot(ex(-u[0]/2,-u[1]/2,-u[2]/2),Y2+3*Dl[i]);}LOAD(j-1);DAMP(Y2);}
   g[k][B]+=wdot(Y1,Y2);mm[k][B]+=beta*pairs(U,Y1,Y2,0);}
  LOAD(nst);}
 /* jackknife */
 #define SUM(a) ({double s_=0;for(int j_=0;j_<NB;j_++)if(j_!=J)s_+=(a)[j_];s_;})
 double res[64],er[64],pr[64],per[64],sl[64],sler[64],gv[64];for(int k=0;k<=nk;k++){double tv[NB+1],tp[NB+1],ts[NB+1];for(int J=0;J<=NB;J++){double G=SUM(g[k]),M=SUM(mm[k]);double dt=dk*eps,d=0;if(k>0&&k<nk)d=-0.5*log(SUM(g[k+1])/SUM(g[k-1]))/(2*dt);else if(k==0){double y0=log(SUM(g[0])),y1=log(SUM(g[1])),y2=log(SUM(g[2]));d=-0.5*(-3*y0+4*y1-y2)/(2*dt);}else{double y0=log(SUM(g[k])),y1=log(SUM(g[k-1])),y2=log(SUM(g[k-2]));d=-0.5*(3*y0-4*y1+y2)/(2*dt);}
   tv[J]=d+M/G;tp[J]=M/G;ts[J]=d;}
  double a1=0,a2=0,a3=0;for(int J=0;J<NB;J++){a1+=tv[J]/NB;a2+=tp[J]/NB;a3+=ts[J]/NB;}double b1=0,b2=0,b3=0;for(int J=0;J<NB;J++){b1+=(tv[J]-a1)*(tv[J]-a1);b2+=(tp[J]-a2)*(tp[J]-a2);b3+=(ts[J]-a3)*(ts[J]-a3);}double fc=(NB-1.0)/NB;res[k]=tv[NB];pr[k]=tp[NB];sl[k]=ts[NB];er[k]=sqrt(fc*b1);per[k]=sqrt(fc*b2);sler[k]=sqrt(fc*b3);int J=NB;gv[k]=SUM(g[k])/npath/G0;}
 double tv[NB+1];for(int J=0;J<=NB;J++)tv[J]=SUM(dir)/SUM(gd);double a1=0,b1=0;for(int J=0;J<NB;J++)a1+=tv[J]/NB;for(int J=0;J<NB;J++)b1+=(tv[J]-a1)*(tv[J]-a1);
 printf(" paths %d; direct value of F/G at t=0: %+.3f(%.3f)\n  t*beta   G/G(cl)    -G'/2G            pair term         F/G = bound on k      [/beta]\n",npath,tv[NB],sqrt(b1*(NB-1.0)/NB));
 for(int k=0;k<=nk;k++)printf("  %.4f  %.5f  %+9.3f(%.3f)  %+9.3f(%.3f)  %+9.3f(%.3f)   %+.4f\n",k*dk*eps*beta,gv[k],sl[k],sler[k],pr[k],per[k],res[k],er[k],res[k]/beta);
 return 0;}
