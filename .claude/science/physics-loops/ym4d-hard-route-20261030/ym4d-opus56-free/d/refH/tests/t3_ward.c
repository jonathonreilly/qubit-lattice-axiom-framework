// Local Ward identity (6.3) for G = SO(3) (not simply connected; even functions of a unit quaternion) and for G = SU(2),
// with X_g = shortest logarithm, general bond functions.  Also the variant F_b' = -sum_a (L_a Lap^{-1} F) J_b^a.
// Free sites 0,1. U = A = {0}. dU = bonds (0,1), (0,p1) [with site 0 also second entry]. Extra bond (1,p2),(1,p3).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double v[4];} Q;
static Q qm(Q a,Q b){Q r;r.v[0]=a.v[0]*b.v[0]-a.v[1]*b.v[1]-a.v[2]*b.v[2]-a.v[3]*b.v[3];r.v[1]=a.v[0]*b.v[1]+a.v[1]*b.v[0]+a.v[2]*b.v[3]-a.v[3]*b.v[2];r.v[2]=a.v[0]*b.v[2]-a.v[1]*b.v[3]+a.v[2]*b.v[0]+a.v[3]*b.v[1];r.v[3]=a.v[0]*b.v[3]+a.v[1]*b.v[2]-a.v[2]*b.v[1]+a.v[3]*b.v[0];return r;}
static Q qc(Q a){Q r={{a.v[0],-a.v[1],-a.v[2],-a.v[3]}};return r;}
static double dt(Q a,Q b){return a.v[0]*b.v[0]+a.v[1]*b.v[1]+a.v[2]*b.v[2]+a.v[3]*b.v[3];}
static Q ax(int a){Q r={{0,0,0,0}};r.v[1+a]=0.5;return r;} // a,b,c = i/2,j/2,k/2
static Q expX(double x,double y,double z){double n=sqrt(x*x+y*y+z*z);double s=n<1e-12?0.5:sin(n/2)/n;Q r={{cos(n/2),s*x,s*y,s*z}};return r;}
static Q rq(void){Q r;double n=0;for(int i=0;i<4;i++){r.v[i]=sqrt(-2*log(1-drand48()))*cos(2*M_PI*drand48());n+=r.v[i]*r.v[i];}n=sqrt(n);for(int i=0;i<4;i++)r.v[i]/=n;return r;}
int so3; typedef struct{double b1,b2,b3;Q M1,M2,M3,M4;}B;
static double Phi(const B*e,Q h,Q dh,double*d){ // value and derivative along dh
 double a=dt(h,e->M1),da=dt(dh,e->M1),b=dt(h,e->M2),db=dt(dh,e->M2);Q l=qm(h,e->M3),r=qm(e->M4,h),dl=qm(dh,e->M3),dr=qm(e->M4,dh);double s=dt(l,r),ds=dt(dl,r)+dt(l,dr);
 if(so3){*d=e->b1*2*a*da+e->b2*4*b*b*b*db+e->b3*ds;return e->b1*a*a+e->b2*b*b*b*b+e->b3*s;} *d=e->b1*da+e->b2*2*b*db+e->b3*ds;return e->b1*a+e->b2*b*b+e->b3*s;}
Q FA,FB,FC; static double F(Q q){ if(so3){Q l=qm(q,FA);return dt(l,qm(FB,q));} return dt(q,FC)+0.5*dt(qm(q,FA),qm(FB,q));} // zero average under left mult: FA imaginary -> <q FA q^-1,FB>, FB imaginary
static double gx[64],gw[64];static void gl(int n){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}gx[i]=z;gw[i]=2/((1-z*z)*pp*pp);}}
int main(int c,char**v){so3=atoi(v[1]);srand48(atoi(v[2]));double sc=atof(v[3]);int nth=atoi(v[4]),nph=atoi(v[5]);int wrong=c>6?atoi(v[6]):0;
 FA=rq();FB=rq();FC=rq();FA.v[0]=FB.v[0]=0;
 B e01,e0p,e1p,e1r;B*L[4]={&e01,&e0p,&e1p,&e1r};for(int i=0;i<4;i++){B*b=L[i];b->b1=sc*(2*drand48()-1);b->b2=sc*(2*drand48()-1);b->b3=sc*(2*drand48()-1);b->M1=rq();b->M2=rq();b->M3=rq();b->M4=rq();}Q p1=rq(),p2=rq(),p3=rq();
 gl(nth);int nq=nth*nph*nph;Q*q=malloc(nq*sizeof(Q));double*w=malloc(nq*8);int k=0;for(int i=0;i<nth;i++)for(int j=0;j<nph;j++)for(int l=0;l<nph;l++){double u=0.5*(gx[i]+1),s=sqrt(u),co=sqrt(1-u),a=2*M_PI*(j+.3)/nph,b=2*M_PI*(l+.6)/nph;Q z={{co*cos(a),co*sin(a),s*cos(b),s*sin(b)}};q[k]=z;w[k++]=0.5*gw[i]/nph/nph;}
 // V^a(q) = int dg int dt F(e^{tX_g} q) X_g^a, g=(axis n, angle om): density of om: (1-cos om)/(2 pi) on [0,2pi] for SU(2) (|X|=om), (1-cos om)/pi on [0,pi] for SO(3)
 double(*V)[3]=calloc(nq,sizeof *V);double(*VL)[3]=calloc(nq,sizeof *VL);
 {double tx[24],tw[24];int nt=12;gl(nt);memcpy(tx,gx,sizeof tx);memcpy(tw,gw,sizeof tw);int no=16;gl(no);double ox[24],ow[24];memcpy(ox,gx,sizeof ox);memcpy(ow,gw,sizeof ow);int nc=8,na=16;gl(nc);double om_max=so3?M_PI:2*M_PI;
  for(int i=0;i<nq;i++)for(int o=0;o<no;o++){double om=0.5*om_max*(ox[o]+1),wo=0.5*om_max*ow[o]*(1-cos(om))/om_max;for(int a=0;a<nc;a++)for(int b=0;b<na;b++){double z=gx[a],s=sqrt(1-z*z),ph=2*M_PI*(b+.5)/na;double n0=s*cos(ph),n1=s*sin(ph),n2=z;double wg=wo*0.5*gw[a]/na;
     double len=om; if(wrong&&n2>0.0&&so3)len=om-2*M_PI; // a NON equivariant choice of logarithm for part of the group
     for(int t=0;t<nt;t++){double T=0.5*(tx[t]+1),wt=0.5*tw[t];double f=F(qm(expX(T*len*n0,T*len*n1,T*len*n2),q[i]));double W=wg*wt*f*len;V[i][0]+=W*n0;V[i][1]+=W*n1;V[i][2]+=W*n2;}}}
  // Laplacian variant: F = F_adj + F_fund with Casimir j(j+1) for generators i/2.. : L_a F = d/ds F(e^{s a} q); Lap = sum L_a^2 = -j(j+1). V' = -L_a Lap^{-1}F *(-1)...
  for(int i=0;i<nq;i++)for(int a=0;a<3;a++){double h=1e-4;Q g1={{0}},g2={{0}};double x[3]={0,0,0};x[a]=h;g1=expX(x[0],x[1],x[2]);x[a]=-h;g2=expX(x[0],x[1],x[2]);Q u=qm(g1,q[i]),d=qm(g2,q[i]);
    double adj=(dt(qm(u,FA),qm(FB,u))-dt(qm(d,FA),qm(FB,d)))/(2*h),fun=(dt(u,FC)-dt(d,FC))/(2*h);VL[i][a]=so3?adj/2.0:0.5*adj/2.0+fun/0.75;}}
 double Z=0,EF=0,W1=0,W2=0,L1=0,L2=0,nor=0,sup=0;
 for(int i=0;i<nq;i++)for(int j=0;j<nq;j++){Q a=q[i],b=q[j];double d,act=0;Q z0={{0,0,0,0}};Q h01=qm(qc(a),b),h0p=qm(qc(a),p1),h1p=qm(qc(b),p2),h1r=qm(qc(p3),b);
  act+=Phi(&e01,h01,z0,&d)+Phi(&e0p,h0p,z0,&d)+Phi(&e1p,h1p,z0,&d)+Phi(&e1r,h1r,z0,&d);double ww=w[i]*w[j]*exp(act);Z+=ww;EF+=ww*F(a);double f=F(a);if(fabs(f)>sup)sup=fabs(f);
  for(int A=0;A<3;A++){Q g=ax(A);for(int m=0;m<4;m++)g.v[m]=-g.v[m];double J1,J2;Phi(&e01,h01,qm(qm(qc(a),g),b),&J1);Phi(&e0p,h0p,qm(qm(qc(a),g),p1),&J2); // J^X = d/ds w(e^{sX} x,y) : h=x^-1 e^{-sX} y
   W1+=ww*V[i][A]*J1;W2+=ww*V[i][A]*J2;L1+=ww*VL[i][A]*J1;L2+=ww*VL[i][A]*J2;}}
 // equivariance: average over k of F_b(R_V(k) sigma) for a fixed sigma, b=(0,1): sum_a V^a(k x) J^a(kx,ky)
 double av=0,avabs=0;Q a0=rq(),b0=rq();{ // direct evaluation on the k-grid; V at k a0 needs recomputation: use F_b at k*sigma with sigma0 := q[i], i.e. k=q[i] a0^{-1}
  for(int i=0;i<nq;i++){Q kk=qm(q[i],qc(a0));Q y=qm(kk,b0);double s=0;for(int A=0;A<3;A++){Q g=ax(A);for(int m=0;m<4;m++)g.v[m]=-g.v[m];double J;Phi(&e01,qm(qc(q[i]),y),qm(qm(qc(q[i]),g),y),&J);s+=V[i][A]*J;}av+=w[i]*s;avabs+=w[i]*fabs(s);}}
 printf("G=%s seed %s scale %.2f nq %d%s\n  E[F]=%.9f (sup F %.3f)  sum_b E[F_b]=%.9f  (diff %.1e)   Laplacian variant %.9f (diff %.1e)\n  int F_b(R_V(k) s) dk = %.2e  (mean |F_b| %.2e)\n",so3?"SO(3)":"SU(2)",v[2],sc,nq,wrong?" NON-equivariant log":"",EF/Z,sup,(W1+W2)/Z,fabs(EF-W1-W2)/Z,(L1+L2)/Z,fabs(EF-L1-L2)/Z,av,avabs);return 0;}
