// Twist identity of A.3 Step 1: Z(t)=Z(e^{tc} eta, eta'), Z''(t) = -R_t(h,h) Z(t), h = Theta(y)-Theta(x), Theta=1 on inner pins, 0 on outer pins,
// ARBITRARY on the free sites; also period 4 pi and the "max" argument. General bond functions (as in t1), 2 free sites, 3 inner pins, 3 outer pins.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct {double v[4];} Q;
static Q qm(Q a,Q b){Q r;r.v[0]=a.v[0]*b.v[0]-a.v[1]*b.v[1]-a.v[2]*b.v[2]-a.v[3]*b.v[3];r.v[1]=a.v[0]*b.v[1]+a.v[1]*b.v[0]+a.v[2]*b.v[3]-a.v[3]*b.v[2];r.v[2]=a.v[0]*b.v[2]-a.v[1]*b.v[3]+a.v[2]*b.v[0]+a.v[3]*b.v[1];r.v[3]=a.v[0]*b.v[3]+a.v[1]*b.v[2]-a.v[2]*b.v[1]+a.v[3]*b.v[0];return r;}
static Q qc(Q a){Q r={{a.v[0],-a.v[1],-a.v[2],-a.v[3]}};return r;}
static double dt(Q a,Q b){return a.v[0]*b.v[0]+a.v[1]*b.v[1]+a.v[2]*b.v[2]+a.v[3]*b.v[3];}
static Q rq(void){Q r;double n=0;for(int i=0;i<4;i++){r.v[i]=sqrt(-2*log(1-drand48()))*cos(2*M_PI*drand48());n+=r.v[i]*r.v[i];}n=sqrt(n);for(int i=0;i<4;i++)r.v[i]/=n;return r;}
static Q ec(double t){Q r={{cos(t/2),0,0,sin(t/2)}};return r;} // e^{t c}, c=k/2
typedef struct{int x,y;double b1,b2,b3;Q M1,M2,M3,M4;}E;
static double P0(const E*e,Q h){double a=dt(h,e->M1),b=dt(h,e->M2);return e->b1*a+e->b2*b*b+e->b3*dt(qm(h,e->M3),qm(e->M4,h));}
// value, first and second derivative of s -> Phi(x^{-1} e^{s c} y): exact by polarization of the quadratic/linear form
static void P2(const E*e,Q xi,Q y,double*d1,double*d2){Q c={{0,0,0,0.5}},c2={{-0.25,0,0,0}};Q h=qm(xi,y),h1=qm(qm(xi,c),y),h2=qm(qm(xi,c2),y);
 double a1=dt(h1,e->M1),a2=dt(h2,e->M1),b=dt(h,e->M2),b1=dt(h1,e->M2),b2=dt(h2,e->M2);Q l=qm(h,e->M3),l1=qm(h1,e->M3),l2=qm(h2,e->M3),r=qm(e->M4,h),r1=qm(e->M4,h1),r2=qm(e->M4,h2);
 *d1=e->b1*a1+e->b2*2*b*b1+e->b3*(dt(l1,r)+dt(l,r1));*d2=e->b1*a2+e->b2*2*(b1*b1+b*b2)+e->b3*(dt(l2,r)+2*dt(l1,r1)+dt(l,r2));}
static double gx[64],gw[64];static void gl(int n){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}gx[i]=z;gw[i]=2/((1-z*z)*pp*pp);}}
int nq;Q*q;double*w;E ed[16];int ne;Q pin0[8],pin[8];
static double Zf(double t,const double*Th,double*R){for(int i=2;i<5;i++)pin[i]=qm(ec(t),pin0[i]);for(int i=5;i<8;i++)pin[i]=pin0[i];double Z=0,A=0,X2=0;
 for(int i=0;i<nq;i++)for(int j=0;j<nq;j++){pin[0]=q[i];pin[1]=q[j];double a=0,h2=0,x=0;for(int e=0;e<ne;e++){Q xi=qc(pin[ed[e].x]),y=pin[ed[e].y];a+=P0(&ed[e],qm(xi,y));if(R){double d1,d2,h=Th[ed[e].y]-Th[ed[e].x];P2(&ed[e],xi,y,&d1,&d2);h2+=h*h*d2;x+=h*d1;}}double ww=w[i]*w[j]*exp(a);Z+=ww;A+=ww*h2;X2+=ww*x*x;}
 if(R)*R=-(A+X2)/Z;return Z;}
int main(int c,char**v){srand48(atoi(v[1]));double sc=atof(v[2]);int nth=atoi(v[3]),nph=atoi(v[4]);gl(nth);nq=nth*nph*nph;q=malloc(nq*sizeof(Q));w=malloc(nq*8);int k=0;for(int i=0;i<nth;i++)for(int j=0;j<nph;j++)for(int l=0;l<nph;l++){double u=0.5*(gx[i]+1),s=sqrt(u),co=sqrt(1-u),a=2*M_PI*(j+.3)/nph,b=2*M_PI*(l+.6)/nph;Q z={{co*cos(a),co*sin(a),s*cos(b),s*sin(b)}};q[k]=z;w[k++]=0.5*gw[i]/nph/nph;}
 int EE[][2]={{0,1},{2,0},{3,1},{0,5},{1,6},{7,0},{4,1},{2,3},{5,6}};ne=9;for(int e=0;e<ne;e++){E*b=&ed[e];b->x=EE[e][0];b->y=EE[e][1];b->b1=sc*(2*drand48()-1);b->b2=sc*(2*drand48()-1);b->b3=0.6*sc*(2*drand48()-1);b->M1=rq();b->M2=rq();b->M3=rq();b->M4=rq();}for(int i=0;i<8;i++)pin0[i]=rq();
 double Th1[8]={0.3,0.8,1,1,1,0,0,0},Th2[8]={-0.7,1.9,1,1,1,0,0,0};
 for(int m=0;m<3;m++){double t=1.1+2.3*m,d=0.02;double R1,R2;double z0=Zf(t,Th1,&R1);Zf(t,Th2,&R2);double zp=Zf(t+d,0,0),zm=Zf(t-d,0,0),zpp=Zf(t+2*d,0,0),zmm=Zf(t-2*d,0,0);double dd=(-zpp+16*zp-30*z0+16*zm-zmm)/(12*d*d);
  printf("seed %s t=%.1f: Z''/Z=%.8f  -R_t(h,h)=%.8f (Theta 1) %.8f (Theta 2)  Z(t+4pi)/Z(t)-1=%.1e\n",v[1],t,dd/z0,-R1,-R2,Zf(t+4*M_PI,0,0)/z0-1);}return 0;}
