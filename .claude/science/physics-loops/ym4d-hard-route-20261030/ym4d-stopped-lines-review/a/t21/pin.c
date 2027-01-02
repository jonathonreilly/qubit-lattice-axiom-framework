// T21. Classical limit (beta -> infinity, fixed window) of inequality (2) of outside97c.md, integer-base windows, q = beta.
// Outer links carry a weak constant field: U_2(x) = exp(i sigma_3 f x_1), other directions 1. Exact critical point of the Wilson action.
// Prints: lowest eigenvalue of the plain Hessian (+ q B^*B) on the whole region D with fixed outer links (must be > 0: the constant field is a strict local minimum),
//         lowest eigenvalue of Mtilde on the core C (inequality (2) needs >= 0 up to O(1/beta)),
//         the same with the constraint (11) (B Y = 0 at stars inside C, Y = a/w) imposed by a penalty.
// All in units of beta.   cc -O2 -o pin pin.c -lm ;  ./pin m b f h
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double w,x,y,z;} Q;
static Q mul(Q a,Q b){Q r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static Q inv(Q a){Q r={a.w,-a.x,-a.y,-a.z};return r;}
static void Ad(Q u,double R[9]){ // R v = u v u^-1
  double w=u.w,x=u.x,y=u.y,z=u.z;
  R[0]=w*w+x*x-y*y-z*z;R[1]=2*(x*y-w*z);R[2]=2*(x*z+w*y);
  R[3]=2*(x*y+w*z);R[4]=w*w-x*x+y*y-z*z;R[5]=2*(y*z-w*x);
  R[6]=2*(x*z-w*y);R[7]=2*(y*z+w*x);R[8]=w*w-x*x-y*y+z*z;}
static void mm(const double*A,const double*B,double*C){for(int i=0;i<3;i++)for(int j=0;j<3;j++){double s=0;for(int k=0;k<3;k++)s+=A[3*i+k]*B[3*k+j];C[3*i+j]=s;}}
static void tr(const double*A,double*B){for(int i=0;i<3;i++)for(int j=0;j<3;j++)B[3*i+j]=A[3*j+i];}
static int N; // vertices 0..N-1 per axis
static int off; // coordinate = index - off
static Q *U;
static long L(const int*x,int mu){return 4L*(x[0]+(long)N*(x[1]+(long)N*(x[2]+(long)N*x[3])))+mu;}
typedef struct{int i,j;double K[9];}Blk; // quadratic form 2 a_i^T K a_j for i<j ; diag handled apart
static Blk*bl;static long nb,capb;
static void add(int i,int j,const double*K){ if(i==j){fprintf(stderr,"diag\n");exit(1);} if(nb==capb){capb=capb?2*capb:1<<16;bl=realloc(bl,capb*sizeof(Blk));}
  Blk*b=&bl[nb++]; if(i<j){b->i=i;b->j=j;memcpy(b->K,K,72);}else{b->i=j;b->j=i;tr(K,b->K);} }
static int*id;static int nl;static int*lx;static int*lm; // links of the active set
static double*diag; // scalar diagonal
static void applyM(const double*a,double*r){
  for(int i=0;i<nl;i++)for(int k=0;k<3;k++)r[3*i+k]=diag[i]*a[3*i+k];
  for(long n=0;n<nb;n++){Blk*b=&bl[n];const double*ai=a+3*b->i,*aj=a+3*b->j;double*ri=r+3*b->i,*rj=r+3*b->j;const double*K=b->K;
    for(int p=0;p<3;p++){ri[p]+=K[3*p]*aj[0]+K[3*p+1]*aj[1]+K[3*p+2]*aj[2];rj[p]+=K[p]*ai[0]+K[3+p]*ai[1]+K[6+p]*ai[2];}}}
static double w1(int m,int s){return sin(M_PI*(s+1)/(m+1));}
// build on the set of links with base in [lo,hi)^4 ; tilt!=0: multiply off-diagonal blocks by cosh(h d)/c^{|Delta base|}; pen: penalty Lambda for constraint (11)
static void build(int lo,int hi,int tilt,double h,double q,double pen,int m){
  long tot=4L*N*N*N*N; for(long i=0;i<tot;i++)id[i]=-1; nl=0;nb=0; int x[4];
  for(x[3]=lo;x[3]<hi;x[3]++)for(x[2]=lo;x[2]<hi;x[2]++)for(x[1]=lo;x[1]<hi;x[1]++)for(x[0]=lo;x[0]<hi;x[0]++)for(int mu=0;mu<4;mu++){
    int y[4]={x[0]+off,x[1]+off,x[2]+off,x[3]+off}; id[L(y,mu)]=nl; for(int k=0;k<4;k++)lx[4*nl+k]=x[k]; lm[nl]=mu; diag[nl]=0; nl++; }
  double c=cos(M_PI/(m+1));
#define FAC(i,j) (tilt? cosh(h*fabs((lx[4*(i)+3]+(lm[i]==3?0.5:0))-(lx[4*(j)+3]+(lm[j]==3?0.5:0))))/pow(c,abs(lx[4*(i)]-lx[4*(j)])+abs(lx[4*(i)+1]-lx[4*(j)+1])+abs(lx[4*(i)+2]-lx[4*(j)+2])+abs(lx[4*(i)+3]-lx[4*(j)+3])):1.0)
  int v[4];
  // faces
  for(v[3]=0;v[3]<N-1;v[3]++)for(v[2]=0;v[2]<N-1;v[2]++)for(v[1]=0;v[1]<N-1;v[1]++)for(v[0]=0;v[0]<N-1;v[0]++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){
    int a1[4],a2[4];memcpy(a1,v,16);memcpy(a2,v,16);a1[mu]++;a2[nu]++;
    long e[4]={L(v,mu),L(a1,nu),L(a2,mu),L(v,nu)}; int I[4],any=0;for(int k=0;k<4;k++){I[k]=id[e[k]];if(I[k]>=0)any=1;} if(!any)continue;
    Q g=U[e[0]]; double R[4][9]; Q one={1,0,0,0}; Ad(one,R[0]); Ad(U[e[0]],R[1]); g=mul(mul(U[e[0]],U[e[1]]),inv(U[e[2]])); Ad(g,R[2]); Q up=mul(g,inv(U[e[3]])); Ad(up,R[3]);
    double s[4]={1,1,-1,-1}; double cc=up.w; double S[9]={cc,up.z,-up.y,-up.z,cc,up.x,up.y,-up.x,cc}; // c I - [v]x ; [v]x = (0,-z,y; z,0,-x; -y,x,0)
    for(int k=0;k<4;k++)if(I[k]>=0)diag[I[k]]+=cc;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(I[i]>=0&&I[j]>=0){double Rt[9],T[9],K[9];tr(R[i],Rt);mm(Rt,S,T);mm(T,R[j],K);double fa=s[i]*s[j]*FAC(I[i],I[j]);for(int k=0;k<9;k++)K[k]*=fa;add(I[i],I[j],K);}
  }
  // vertices
  for(v[3]=1;v[3]<N-1;v[3]++)for(v[2]=1;v[2]<N-1;v[2]++)for(v[1]=1;v[1]<N-1;v[1]++)for(v[0]=1;v[0]<N-1;v[0]++){
    int I[8];double S[8][9],sg[8];int all=1;
    for(int mu=0;mu<4;mu++){long eo=L(v,mu);Q one={1,0,0,0};I[mu]=id[eo];Ad(one,S[mu]);sg[mu]=1;int y[4];memcpy(y,v,16);y[mu]--;long ei=L(y,mu);I[4+mu]=id[ei];Ad(inv(U[ei]),S[4+mu]);sg[4+mu]=-1;}
    for(int k=0;k<8;k++){if(I[k]>=0)diag[I[k]]+=q;else all=0;}
    double wx=1; double we[8]; if(pen>0&&all){ for(int k=0;k<8;k++){we[k]=1;for(int d=0;d<4;d++)we[k]*=w1(m,lx[4*I[k]+d]);} wx=0;for(int k=0;k<8;k++)wx+=1/we[k];wx=8/wx; }
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)if(I[i]>=0&&I[j]>=0){double St[9],K[9];tr(S[i],St);mm(St,S[j],K);double fa=sg[i]*sg[j]*(q*FAC(I[i],I[j])+((pen>0&&all)?pen*wx*wx/(we[i]*we[j]):0));for(int k=0;k<9;k++)K[k]*=fa;add(I[i],I[j],K);}
    if(pen>0&&all)for(int k=0;k<8;k++)diag[I[k]]+=pen*wx*wx/(we[k]*we[k]);
  }
}
static int sturm(const double*al,const double*be,int n,double x){int c=0;double d=1;for(int i=0;i<n;i++){d=al[i]-x-(i?be[i-1]*be[i-1]/d:0);if(d==0)d=1e-300;if(d<0)c++;}return c;}
static double lanczos(int it){ int n=3*nl; double*v=malloc(8L*n),*u=calloc(n,8),*r=malloc(8L*n),*al=malloc(8*it),*be=malloc(8*it); double s=0; srand(7);
  for(int i=0;i<n;i++){v[i]=rand()/(double)RAND_MAX-0.5;s+=v[i]*v[i];} s=sqrt(s);for(int i=0;i<n;i++)v[i]/=s; int k=0;double b=0;
  for(;k<it;k++){applyM(v,r);double a=0;for(int i=0;i<n;i++)a+=v[i]*r[i];al[k]=a;double t=0;for(int i=0;i<n;i++){r[i]-=a*v[i]+b*u[i];t+=r[i]*r[i];}b=sqrt(t);be[k]=b;if(b<1e-12){k++;break;}for(int i=0;i<n;i++){u[i]=v[i];v[i]=r[i]/b;}}
  double lo=-50,hi=100;for(int i=0;i<100;i++){double mid=(lo+hi)/2;if(sturm(al,be,k,mid)>=1)hi=mid;else lo=mid;} free(v);free(u);free(r);free(al);free(be);return hi;}
static double action(void){ // -sum Re U_p over all faces inside the box
  int v[4];double s=0;for(v[3]=0;v[3]<N-1;v[3]++)for(v[2]=0;v[2]<N-1;v[2]++)for(v[1]=0;v[1]<N-1;v[1]++)for(v[0]=0;v[0]<N-1;v[0]++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int a1[4],a2[4];memcpy(a1,v,16);memcpy(a2,v,16);a1[mu]++;a2[nu]++;
    Q p=mul(mul(U[L(v,mu)],U[L(a1,nu)]),inv(mul(U[L(v,nu)],U[L(a2,mu)])));s-=p.w;}return s;}
static Q ex(double x,double y,double z){double n=sqrt(x*x+y*y+z*z);double s=n>1e-14?sin(n)/n:1;Q r={cos(n),s*x,s*y,s*z};return r;}
int main(int ac,char**av){ int m=atoi(av[1]),b=atoi(av[2]);double f=atof(av[3]),h=atof(av[4]);int test=ac>5&&!strcmp(av[5],"test");
  off=b+1;N=m+2*b+3; long tot=4L*N*N*N*N; U=malloc(tot*sizeof(Q));id=malloc(tot*sizeof(int));lx=malloc(16*tot);lm=malloc(4*tot);diag=malloc(8*tot);
  int x[4];double xc=(m-1)/2.0;
  for(x[3]=0;x[3]<N;x[3]++)for(x[2]=0;x[2]<N;x[2]++)for(x[1]=0;x[1]<N;x[1]++)for(x[0]=0;x[0]<N;x[0]++)for(int mu=0;mu<4;mu++){
    double ph=mu==1?f*(x[0]-off-xc):0; if(test){U[L(x,mu)]=ex(rand()/(double)RAND_MAX*3,rand()/(double)RAND_MAX*2,rand()/(double)RAND_MAX);}else U[L(x,mu)]=ex(0,0,ph);}
  if(test){ // check of the Hessian by second differences, and of the first variation at the constant field
    build(0,m,0,0,0,0,m); int n=3*nl;double*a=malloc(8L*n),*r=malloc(8L*n);for(int i=0;i<n;i++)a[i]=rand()/(double)RAND_MAX-0.5; applyM(a,r);double qf=0;for(int i=0;i<n;i++)qf+=a[i]*r[i];
    Q*U0=malloc(tot*sizeof(Q));memcpy(U0,U,tot*sizeof(Q));double t=1e-3,S[3];for(int k=-1;k<=1;k++){memcpy(U,U0,tot*sizeof(Q));for(int i=0;i<nl;i++){int y[4];for(int d=0;d<4;d++)y[d]=lx[4*i+d]+off;long e=L(y,lm[i]);U[e]=mul(ex(k*t*a[3*i],k*t*a[3*i+1],k*t*a[3*i+2]),U0[e]);}S[k+1]=action();}
    printf("second difference %.8g   quadratic form %.8g\n",(S[0]-2*S[1]+S[2])/(t*t),qf);return 0;}
  build(-b,m+b,0,0,1.0,0,m); double l0=lanczos(400);
  build(0,m,1,h,1.0,0,m); double l1=lanczos(400);
  build(0,m,1,h,1.0,30.0,m); double l2=lanczos(700);
  printf("m=%d b=%d f=%.4f f(m+2b)^2=%.2f h=%.3f | plain Hessian on D: %+.5f | Mtilde on C: %+.5f | with (11): %+.5f | -4f = %+.4f\n",m,b,f,f*(m+2*b)*(m+2*b),h,l0,l1,l2,-4*f); return 0; }
