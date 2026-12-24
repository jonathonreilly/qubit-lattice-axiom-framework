/* H10: small BPST instanton in the middle of the window, singular gauge, and TRIVIAL pin: all links outside D are set to 1; then nsw cooling sweeps on D.
   usage: sing m b rho outfile nsw
   A = Im(x dxbar)/(x^2+rho^2) (regular gauge); link = path ordered product of 64 segments.  usage: inst m b rho outfile [scale of start noise] */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double w,x,y,z;} Q;
static Q qm(Q a,Q b){Q r={a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w};return r;}
static Q qc(Q a){Q r={a.w,-a.x,-a.y,-a.z};return r;}
static Q nrm(Q a){double n=1/sqrt(a.w*a.w+a.x*a.x+a.y*a.y+a.z*a.z);Q r={a.w*n,a.x*n,a.y*n,a.z*n};return r;}
static Q ex(double x,double y,double z){double n=sqrt(x*x+y*y+z*z),s=n>1e-12?sin(n)/n:1;Q r={cos(n),s*x,s*y,s*z};return r;}
static int m,b,L,N;static Q*U;static char*act;static int*nb,*pb;
static void co(int s,int*x){for(int i=0;i<4;i++){x[i]=s%L;s/=L;}}
static double S(void){double t=0;for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int a=nb[4*s+mu],c=nb[4*s+nu];if(a<0||c<0)continue;if(!(act[4*s+mu]||act[4*a+nu]||act[4*c+mu]||act[4*s+nu]))continue;t+=1-qm(qm(U[4*s+mu],U[4*a+nu]),qc(qm(U[4*s+nu],U[4*c+mu]))).w;}return t;}
static Q staple(int s,int mu){Q A={0,0,0,0};int xm=nb[4*s+mu];for(int nu=0;nu<4;nu++)if(nu!=mu){Q t=qm(qm(U[4*xm+nu],qc(U[4*nb[4*s+nu]+mu])),qc(U[4*s+nu]));A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;
  int d=pb[4*s+nu],dm=pb[4*xm+nu];t=qm(qm(qc(U[4*dm+nu]),qc(U[4*d+mu])),U[4*d+nu]);A.w+=t.w;A.x+=t.x;A.y+=t.y;A.z+=t.z;}return A;}
int main(int c,char**v){m=atoi(v[1]);b=atoi(v[2]);double rho=atof(v[3]);L=m+2*b+2;N=L*L*L*L;U=malloc(sizeof(Q)*4*N);act=calloc(4*N,1);nb=malloc(16*N);pb=malloc(16*N);int x[4],pw[4]={1,L,L*L,L*L*L};
 /* window links have midpoints; centre of the core base points is (m-1)/2, links extend by 1/2 in one direction: use centre (m-1)/2+1/4 */
 double ce=b+1+(m-1)/2.0+0.25;int nsw=c>5?atoi(v[5]):0;
 for(int s=0;s<N;s++){co(s,x);int in=1;for(int i=0;i<4;i++){nb[4*s+i]=x[i]+1<L?s+pw[i]:-1;pb[4*s+i]=x[i]>0?s-pw[i]:-1;if(x[i]<1||x[i]>m+2*b)in=0;}
  for(int mu=0;mu<4;mu++){act[4*s+mu]=in;Q g={1,0,0,0};int n=64;for(int k=0;k<n;k++){double y[4];for(int i=0;i<4;i++)y[i]=x[i]-ce;y[mu]+=(k+0.5)/n;
     /* quaternion x = y3 + i y0 + j y1 + k y2 ; dxbar for direction mu */
     Q X={y[3],y[0],y[1],y[2]};Q d={0,0,0,0};if(mu==3)d.w=1;if(mu==0)d.x=-1;if(mu==1)d.y=-1;if(mu==2)d.z=-1;Q t=qm(X,d);double r2=y[0]*y[0]+y[1]*y[1]+y[2]*y[2]+y[3]*y[3]+rho*rho;g=qm(g,ex(t.x/r2/n,t.y/r2/n,t.z/r2/n));}
   U[4*s+mu]=nrm(g);}}
 for(int s=0;s<N;s++){co(s,x);for(int mu=0;mu<4;mu++){double y[4],z[4];for(int i=0;i<4;i++)y[i]=z[i]=x[i]-ce;z[mu]+=1;Q g={y[3],y[0],y[1],y[2]},gp={z[3],z[0],z[1],z[2]};U[4*s+mu]=qm(qm(qc(nrm(g)),U[4*s+mu]),nrm(gp));if(!act[4*s+mu]){Q o={1,0,0,0};U[4*s+mu]=o;}}}
 double s0=S();double last=1e9,s1=0;int it;for(it=0;it<nsw;it++){for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)if(act[4*s+mu]){Q w=qc(nrm(staple(s,mu)));Q d=qm(w,qc(U[4*s+mu]));double n=sqrt(d.x*d.x+d.y*d.y+d.z*d.z),th=1.8*atan2(n,d.w),q=n>1e-14?sin(th)/n:1.8;Q g={cos(th),q*d.x,q*d.y,q*d.z};U[4*s+mu]=nrm(qm(g,U[4*s+mu]));}
  }s1=S();(void)last;
 double mx=0;for(int s=0;s<N;s++)for(int mu=0;mu<4;mu++)for(int nu=mu+1;nu<4;nu++){int a=nb[4*s+mu],cc=nb[4*s+nu];if(a<0||cc<0)continue;double t=1-qm(qm(U[4*s+mu],U[4*a+nu]),qc(qm(U[4*s+nu],U[4*cc+mu]))).w;if(t>mx)mx=t;}
 printf("trivial pin, instanton inside: m=%d b=%d rho=%.2f: S_D before %.5f, after cooling %.5f (2 pi^2 = 19.739), sweeps %d, max plaquette action %.4f\n",m,b,rho,s0,s1,it,mx);
 FILE*f=fopen(v[4],"wb");fwrite(U,sizeof(Q),4*N,f);fclose(f);return 0;}
