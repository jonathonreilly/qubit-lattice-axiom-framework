/* H10 own check of claim A.  Written without looking at work/t21/pin.c.
   SU(2) as unit quaternions, V = - sum_p Re U_p  (beta = 1 units), tangent a_e = X_e U_e, X_e in R^3.
   For a face U1 U2 U3^-1 U4^-1 = u0 + u:  Z1 = X1, Z2 = Ad(U1) X2, Z3 = -Ad(U1 U2 U3^-1) X3, Z4 = -Ad(Up) X4
     second variation = u0 |Z1+..+Z4|^2 + 2 sum_{i<j} (Zi x Zj).u
   Mtilde: every pair (i,j), i != j, gets the factor cosh(h d_ij)/c_ij.
   Gauge term q |B a|^2 at each vertex: outgoing link +X, incoming link -Ad(U^-1) X; pairs get the same factors.
   usage: hh mode m b f q h type  plane fold
     type 0: integer base windows, c = cos(pi/(m+1))^{|dbase|_1}
     type 1..16: half grid windows of the note, bits of (type-1) = half offset in axis i  (z_i = 0 or -1/2)
     plane 12 or 14 (4 = time): U_2(x)=exp(i s3 f x1)  or U_4(x)=exp(i s3 f x1)
     fold: -999 none, else integer time plane; the collinear time pair meeting across it gets d = 0            */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double w,x,y,z;} Q;
static Q qm(Q a,Q b){Q r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,
 a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static Q qc(Q a){Q r={a.w,-a.x,-a.y,-a.z};return r;}
static void rot(Q g,double R[9]){ /* Ad(g) */
 double w=g.w,x=g.x,y=g.y,z=g.z;
 R[0]=w*w+x*x-y*y-z*z;R[1]=2*(x*y-w*z);R[2]=2*(x*z+w*y);
 R[3]=2*(x*y+w*z);R[4]=w*w-x*x+y*y-z*z;R[5]=2*(y*z-w*x);
 R[6]=2*(x*z-w*y);R[7]=2*(y*z+w*x);R[8]=w*w-x*x-y*y+z*z;}
static inline void mv(const double*R,const double*v,double*o){for(int i=0;i<3;i++)o[i]=R[3*i]*v[0]+R[3*i+1]*v[1]+R[3*i+2]*v[2];}
static inline void mtv(const double*R,const double*v,double*o){for(int i=0;i<3;i++)o[i]=R[i]*v[0]+R[3+i]*v[1]+R[6+i]*v[2];}
static int m,b,L,N,off; static int st[4];
static int id(const int*x){int r=0;for(int i=3;i>=0;i--)r=r*L+x[i];return r;}
static void co(int s,int*x){for(int i=0;i<4;i++){x[i]=s%L;s/=L;}}
static Q*U; static char*act; /* act[4*s+mu]: is the link in the active region */
static double *wfun; /* window */
static double qg,hh,cth; static int wtype,fold;
static double ov1,ov2; /* type>0: c_angle (one half step in one axis => cos(pi/2m)), c_par */
typedef struct{int l[4];float dummy;double u0,u[3],R2[9],R3[9],R4[9],om[4][4];}P;
typedef struct{int l[8];int n;double s[8];double R[8][9];double om[8][8];}S;
static P*pl;static int np;static S*sv;static int ns;
/* midpoint of link in half units */
static void mid(int l,int*h){int x[4];co(l/4,x);for(int i=0;i<4;i++)h[i]=2*(x[i]-off);h[l%4]+=1;}
static double om(int l1,int l2,int plain){
 if(l1==l2)return 1; if(plain)return 1;
 int h1[4],h2[4];mid(l1,h1);mid(l2,h2);
 int dt=abs(h1[3]-h2[3]);double d=dt/2.0;
 if(fold!=-999 && l1%4==3 && l2%4==3 && dt==2 && (h1[3]+h2[3])/2==2*fold && h1[0]==h2[0]&&h1[1]==h2[1]&&h1[2]==h2[2]) d=0;
 double c;
 if(wtype==0){int x1[4],x2[4];co(l1/4,x1);co(l2/4,x2);int k=0;for(int i=0;i<4;i++)k+=abs(x1[i]-x2[i]);c=pow(cth,k);}
 else{ c=1;for(int i=0;i<4;i++){int k=abs(h1[i]-h2[i]);if(k==1)c*=ov1;else if(k==2)c*=ov2;}}
 return cosh(hh*d)/c;}
static int inC(int l){int x[4];co(l/4,x);
 if(wtype==0){for(int i=0;i<4;i++)if(x[i]<off||x[i]>=off+m)return 0;return 1;}
 int h[4];mid(l,h);for(int i=0;i<4;i++){int zz=((wtype-1)>>i&1)?-1:0;int r=h[i]-zz;if(r<=0||r>=2*m)return 0;}return 1;}
static double win(int l){ if(!inC(l))return 0;double w=1;
 if(wtype==0){int x[4];co(l/4,x);for(int i=0;i<4;i++)w*=sqrt(2.0/(m+1))*sin(M_PI*(x[i]-off+1)/(m+1));return w;}
 int h[4];mid(l,h);for(int i=0;i<4;i++){int zz=((wtype-1)>>i&1)?-1:0;w*=sin(M_PI*(h[i]-zz)/(2.0*m))/sqrt(m);}return w;}
static void build(int plain){
 np=0;ns=0;int x[4],y[4];
 for(int pass=0;pass<2;pass++){int k=0;
  for(int s=0;s<N;s++){co(s,x);for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){
   if(x[mu]+1>=L||x[nu]+1>=L)continue;
   int l1=4*s+mu;memcpy(y,x,sizeof x);y[mu]++;int l2=4*id(y)+nu;memcpy(y,x,sizeof x);y[nu]++;int l3=4*id(y)+mu;int l4=4*s+nu;
   if(!(act[l1]||act[l2]||act[l3]||act[l4]))continue;
   if(pass){P*p=pl+k;p->l[0]=l1;p->l[1]=l2;p->l[2]=l3;p->l[3]=l4;
    Q W=qm(qm(U[l1],U[l2]),qc(U[l3]));Q up=qm(W,qc(U[l4]));
    p->u0=up.w;p->u[0]=up.x;p->u[1]=up.y;p->u[2]=up.z;rot(U[l1],p->R2);rot(W,p->R3);rot(up,p->R4);
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)p->om[i][j]=om(p->l[i],p->l[j],plain);}
   k++;}}
  if(!pass){np=k;pl=malloc(sizeof(P)*(size_t)np);}
 }
 for(int pass=0;pass<2;pass++){int k=0;
  for(int s=0;s<N;s++){co(s,x);S t;t.n=0;
   for(int mu=0;mu<4;mu++){int l=4*s+mu;if(act[l]){t.l[t.n]=l;t.s[t.n]=1;Q one={1,0,0,0};rot(one,t.R[t.n]);t.n++;}
    if(x[mu]>0){memcpy(y,x,sizeof x);y[mu]--;l=4*id(y)+mu;if(act[l]){t.l[t.n]=l;t.s[t.n]=-1;rot(qc(U[l]),t.R[t.n]);t.n++;}}}
   if(!t.n)continue;
   if(pass){for(int i=0;i<t.n;i++)for(int j=0;j<t.n;j++)t.om[i][j]=om(t.l[i],t.l[j],plain);sv[k]=t;}
   k++;}
  if(!pass){ns=k;sv=malloc(sizeof(S)*(size_t)ns);}}
}
static void freeb(void){free(pl);free(sv);}
static void apply(const double*X,double*Y){
 memset(Y,0,sizeof(double)*12*(size_t)N);
 for(int k=0;k<np;k++){P*p=pl+k;double Z[4][3],G[4][3],t[3];
  for(int c=0;c<3;c++)Z[0][c]=X[3*p->l[0]+c];
  mv(p->R2,X+3*p->l[1],Z[1]);mv(p->R3,X+3*p->l[2],Z[2]);mv(p->R4,X+3*p->l[3],Z[3]);
  for(int c=0;c<3;c++){Z[2][c]=-Z[2][c];Z[3][c]=-Z[3][c];}
  double*u=p->u;
  for(int i=0;i<4;i++){for(int c=0;c<3;c++)G[i][c]=0;
   for(int j=0;j<4;j++){double w=p->om[i][j];
    for(int c=0;c<3;c++)G[i][c]+=w*p->u0*Z[j][c];
    if(j!=i){double s=(j>i)?w:-w;double*z=Z[j];
     G[i][0]+=s*(z[1]*u[2]-z[2]*u[1]);G[i][1]+=s*(z[2]*u[0]-z[0]*u[2]);G[i][2]+=s*(z[0]*u[1]-z[1]*u[0]);}}}
  for(int c=0;c<3;c++)Y[3*p->l[0]+c]+=G[0][c];
  mtv(p->R2,G[1],t);for(int c=0;c<3;c++)Y[3*p->l[1]+c]+=t[c];
  mtv(p->R3,G[2],t);for(int c=0;c<3;c++)Y[3*p->l[2]+c]-=t[c];
  mtv(p->R4,G[3],t);for(int c=0;c<3;c++)Y[3*p->l[3]+c]-=t[c];}
 if(qg!=0)for(int k=0;k<ns;k++){S*s=sv+k;double V[8][3],t[3];
  for(int i=0;i<s->n;i++){mv(s->R[i],X+3*s->l[i],V[i]);for(int c=0;c<3;c++)V[i][c]*=s->s[i];}
  for(int i=0;i<s->n;i++){double g[3]={0,0,0};for(int j=0;j<s->n;j++)for(int c=0;c<3;c++)g[c]+=s->om[i][j]*V[j][c];
   mtv(s->R[i],g,t);for(int c=0;c<3;c++)Y[3*s->l[i]+c]+=qg*s->s[i]*t[c];}}
 for(int l=0;l<4*N;l++)if(!act[l])Y[3*l]=Y[3*l+1]=Y[3*l+2]=0;
}
static size_t D3;
static double dot(const double*a,const double*b){double s=0;for(size_t i=0;i<D3;i++)s+=a[i]*b[i];return s;}
/* constraint (11): K a = B(e^{-chi} a / w) at vertices whose star lies in C */
static int useK=0;static int*kst;static int nk;static double*scal; /* scal[l]=e^{-chi}/w */
static void Kx(const double*X,double*o){for(int k=0;k<nk;k++){S*s=sv+kst[k];double g[3]={0,0,0},v[3];
  for(int i=0;i<s->n;i++){mv(s->R[i],X+3*s->l[i],v);for(int c=0;c<3;c++)g[c]+=s->s[i]*scal[s->l[i]]*v[c];}
  for(int c=0;c<3;c++)o[3*k+c]=g[c];}}
static void KTx(const double*o,double*X){memset(X,0,sizeof(double)*D3);for(int k=0;k<nk;k++){S*s=sv+kst[k];double t[3];
  for(int i=0;i<s->n;i++){mtv(s->R[i],o+3*k,t);for(int c=0;c<3;c++)X[3*s->l[i]+c]+=s->s[i]*scal[s->l[i]]*t[c];}}}
static void proj(double*X){ if(!useK)return;int n=3*nk;double*r=malloc(8*n),*z=calloc(n,8),*p=malloc(8*n),*Ap=malloc(8*n),*t=malloc(8*D3);
 Kx(X,r);memcpy(p,r,8*n);double rr=0;for(int i=0;i<n;i++)rr+=r[i]*r[i];double r0=rr;
 for(int it=0;it<4000&&rr>1e-26*(r0+1e-300)&&rr>1e-28;it++){KTx(p,t);Kx(t,Ap);double pa=0;for(int i=0;i<n;i++)pa+=p[i]*Ap[i];double al=rr/pa;
  double rn=0;for(int i=0;i<n;i++){z[i]+=al*p[i];r[i]-=al*Ap[i];rn+=r[i]*r[i];}double be=rn/rr;rr=rn;for(int i=0;i<n;i++)p[i]=r[i]+be*p[i];}
 KTx(z,t);for(size_t i=0;i<D3;i++)X[i]-=t[i];free(r);free(z);free(p);free(Ap);free(t);}
/* lowest eigenvalue: minimisation of the Rayleigh quotient on span{x,r,p} */
static double lowest(double*x,int itmax,double tol,int verbose){
 double*Ax=malloc(8*D3),*r=malloc(8*D3),*p=calloc(D3,8),*Ap=calloc(D3,8),*Ar=malloc(8*D3);
 proj(x);double n=sqrt(dot(x,x));for(size_t i=0;i<D3;i++)x[i]/=n;apply(x,Ax);double lam=dot(x,Ax);int hp=0;
 for(int it=0;it<itmax;it++){
  for(size_t i=0;i<D3;i++)r[i]=Ax[i]-lam*x[i];
  proj(r);double rn=sqrt(dot(r,r));if(verbose&&it%100==0)fprintf(stderr,"  it %d lam %.8f res %.2e\n",it,lam,rn);if(rn<tol)break;
  for(size_t i=0;i<D3;i++)r[i]/=rn; double xr=dot(x,r);for(size_t i=0;i<D3;i++)r[i]-=xr*x[i];n=sqrt(dot(r,r));for(size_t i=0;i<D3;i++)r[i]/=n;
  apply(r,Ar);
  double a11=lam,a12=dot(x,Ar),a22=dot(r,Ar),a13=0,a23=0,a33=0;int k=2;
  if(hp){double xp=dot(x,p),rp=dot(r,p);for(size_t i=0;i<D3;i++){p[i]-=xp*x[i]+rp*r[i];Ap[i]-=xp*Ax[i]+rp*Ar[i];}
   double pn=sqrt(dot(p,p));if(pn>1e-10){for(size_t i=0;i<D3;i++){p[i]/=pn;Ap[i]/=pn;}a13=dot(x,Ap);a23=dot(r,Ap);a33=dot(p,Ap);k=3;}}
  /* smallest eigenpair of 3x3 (or 2x2) by Jacobi */
  double A[3][3]={{a11,a12,a13},{a12,a22,a23},{a13,a23,a33}},E[3][3]={{1,0,0},{0,1,0},{0,0,1}};
  if(k==2){A[2][2]=1e30;}
  for(int sw=0;sw<60;sw++){double o=fabs(A[0][1])+fabs(A[0][2])+fabs(A[1][2]);if(o<1e-16)break;
   for(int i=0;i<2;i++)for(int j=i+1;j<3;j++){if(fabs(A[i][j])<1e-300)continue;double th=(A[j][j]-A[i][i])/(2*A[i][j]);double t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1));double c=1/sqrt(t*t+1),s=t*c;
     for(int q=0;q<3;q++){double u=A[q][i],v=A[q][j];A[q][i]=c*u-s*v;A[q][j]=s*u+c*v;}
     for(int q=0;q<3;q++){double u=A[i][q],v=A[j][q];A[i][q]=c*u-s*v;A[j][q]=s*u+c*v;}
     for(int q=0;q<3;q++){double u=E[q][i],v=E[q][j];E[q][i]=c*u-s*v;E[q][j]=s*u+c*v;}}}
  int bi=0;for(int i=1;i<3;i++)if(A[i][i]<A[bi][bi])bi=i;
  double c1=E[0][bi],c2=E[1][bi],c3=(k==3)?E[2][bi]:0;
  for(size_t i=0;i<D3;i++){double pi=c2*r[i]+c3*p[i],Api=c2*Ar[i]+c3*Ap[i];p[i]=pi;Ap[i]=Api;x[i]=c1*x[i]+pi;Ax[i]=c1*Ax[i]+Api;}
  hp=1;n=sqrt(dot(x,x));for(size_t i=0;i<D3;i++){x[i]/=n;Ax[i]/=n;}
  if(it%50==49){proj(x);n=sqrt(dot(x,x));for(size_t i=0;i<D3;i++)x[i]/=n;apply(x,Ax);}
  lam=dot(x,Ax);}
 free(Ax);free(r);free(p);free(Ap);free(Ar);return lam;}
static double rnd(void){return 2.0*rand()/RAND_MAX-1;}
static Q rq(double eps){double x=eps*rnd(),y=eps*rnd(),z=eps*rnd();double n=sqrt(1+x*x+y*y+z*z);Q r={1/n,x/n,y/n,z/n};return r;}
static double actionS(Q*W){double s=0;int x[4],y[4];for(int t=0;t<N;t++){co(t,x);for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){if(x[mu]+1>=L||x[nu]+1>=L)continue;
   int l1=4*t+mu;memcpy(y,x,sizeof x);y[mu]++;int l2=4*id(y)+nu;memcpy(y,x,sizeof x);y[nu]++;int l3=4*id(y)+mu;int l4=4*t+nu;
   if(!(act[l1]||act[l2]||act[l3]||act[l4]))continue;s+=1-qm(qm(W[l1],W[l2]),qc(qm(W[l4],W[l3]))).w;}}return s;}
int main(int c,char**v){
 if(c<10){fprintf(stderr,"args\n");return 1;}
 int mode=atoi(v[1]);m=atoi(v[2]);b=atoi(v[3]);double f=atof(v[4]);qg=atof(v[5]);hh=atof(v[6]);wtype=atoi(v[7]);int plane=atoi(v[8]);fold=atoi(v[9]);
 off=b+1+(wtype>0);L=m+2*b+2+2*(wtype>0);N=L*L*L*L;D3=12*(size_t)N;cth=cos(M_PI/(m+1));ov1=cos(M_PI/(2*m));ov2=((2*m-1)*cos(M_PI/m)+1)/(2.0*m);
 U=malloc(sizeof(Q)*4*N);act=calloc(4*N,1);int x[4];
 for(int s=0;s<N;s++){co(s,x);for(int mu=0;mu<4;mu++){Q g={1,0,0,0};if(mu==(plane%10)-1){double t=f*(x[0]-off);g.w=cos(t);g.z=sin(t);}U[4*s+mu]=g;}}
 double*X=calloc(D3,8),*Y=calloc(D3,8);srand(5);
 if(c>10){FILE*fi=fopen(v[10],"rb");size_t k=fread(U,sizeof(Q),4*N,fi);fclose(fi);if((int)k!=4*N){printf("bad file\n");return 1;}printf("links read from %s\n",v[10]);}
 if(mode==0){ /* finite difference check at random links, plain Hessian; and pair weights sum rule */
  for(int l=0;l<4*N;l++){act[l]=1;int y[4];co(l/4,y);for(int i=0;i<4;i++)if(y[i]<1||y[i]>=L-1)act[l]=0;U[l]=rq(1.5);}
  double qs=qg;qg=0;build(1);for(int l=0;l<4*N;l++)if(act[l])for(int k=0;k<3;k++)X[3*l+k]=rnd();
  apply(X,Y);double qf=dot(X,Y);double S0=actionS(U);double e=1e-3;Q*W=malloc(sizeof(Q)*4*N);double Sp[2];
  for(int s=0;s<2;s++){double t=s?-e:e;for(int l=0;l<4*N;l++){double*a=X+3*l;double n=sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2]);Q g={cos(t*n),0,0,0};if(n>0){double q=sin(t*n)/n;g.x=q*a[0];g.y=q*a[1];g.z=q*a[2];}W[l]=qm(g,U[l]);}Sp[s]=actionS(W);}
  printf("finite difference: form %.8f  second difference %.8f\n",qf,(Sp[0]+Sp[1]-2*S0)/(e*e));qg=qs;return 0;}
 if(mode==1){ /* plain Hessian + q gauge term on D links (Dirichlet) */
  for(int l=0;l<4*N;l++){int y[4];co(l/4,y);act[l]=1;for(int i=0;i<4;i++)if(y[i]<1||y[i]>=L-1)act[l]=0;}
  build(1);for(int l=0;l<4*N;l++)if(act[l])for(int k=0;k<3;k++)X[3*l+k]=1+0.3*rnd();
  double e=lowest(X,3000,1e-7,0);printf("plain Hessian on D: m=%d b=%d f=%.5f f*(m+2b)^2=%.3f q=%g lowest %.6f  S(f)=%.6f\n",m,b,f,f*(m+2*b)*(m+2*b),qg,e,actionS(U));return 0;}
 for(int l=0;l<4*N;l++)act[l]=inC(l);
 build(0);
 /* trial vector: window times the constant field X_1 = s1, X_2 = -+ s2 */
 int nu=(plane%10)-1;
 for(int s=-1;s<=1;s+=2){memset(X,0,8*D3);double nn=0;for(int l=0;l<4*N;l++)if(act[l]){double w=win(l);if(l%4==0)X[3*l]=w;if(l%4==nu)X[3*l+1]=s*w;}
  apply(X,Y);nn=dot(X,X);printf("  window x constant, sign %+d : quotient %.6f (norm^2 %.6f)\n",s,dot(X,Y)/nn,nn);}
 double wtot=0;for(int l=0;l<4*N;l++)if(act[l]&&l%4==0)wtot+=win(l)*win(l);
 memset(X,0,8*D3);for(int l=0;l<4*N;l++)if(act[l])for(int k=0;k<3;k++)X[3*l+k]=win(l)*(1+0.5*rnd())+0.01*rnd();
 double e=lowest(X,6000,1e-8,0);
 printf("Mtilde on C: m=%d b=%d f=%.5f q=%g h=%g type=%d plane=%d fold=%d  lowest %.6f  (-4f = %.6f) sum w^2 %.6f\n",m,b,f,qg,hh,wtype,plane,fold,e,-4*f,wtot);
 if(mode==3){ /* with B Y = 0, Y = e^{-chi} a / w, no fold: chi = h t */
  scal=calloc(4*N,8);for(int l=0;l<4*N;l++)if(act[l]){int h[4];mid(l,h);scal[l]=exp(-hh*h[3]/2.0)/win(l);}
  kst=malloc(sizeof(int)*ns);nk=0;for(int k=0;k<ns;k++)if(sv[k].n==8)kst[nk++]=k;useK=1;
  double qs=qg;double e2=lowest(X,3000,1e-7,0);double*o=malloc(24*nk);Kx(X,o);double r=0;for(int i=0;i<3*nk;i++)r+=o[i]*o[i];
  printf("  with (11): %d inner vertices, lowest %.6f, |BY| = %.2e\n",nk,e2,sqrt(r));qg=qs;}
 freeb();return 0;}
