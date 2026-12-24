// Second iterate of (6.3) with HISTORY DEPENDENT regions, SU(2), X_g = shortest logarithm (quadrature over g1,t1,g2,t2), frustrated bilinear + quadratic bonds.
// free sites 0,1,2 ; bonds 01, 02, 12, 1p, 2p', 2p''. U0={0}; if b1=01: U1={0,1}; if b1=02: U1={0,1,2} (a different kind of region).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double v[4];} Q;
static Q qm(Q a,Q b){Q r;r.v[0]=a.v[0]*b.v[0]-a.v[1]*b.v[1]-a.v[2]*b.v[2]-a.v[3]*b.v[3];r.v[1]=a.v[0]*b.v[1]+a.v[1]*b.v[0]+a.v[2]*b.v[3]-a.v[3]*b.v[2];r.v[2]=a.v[0]*b.v[2]-a.v[1]*b.v[3]+a.v[2]*b.v[0]+a.v[3]*b.v[1];r.v[3]=a.v[0]*b.v[3]+a.v[1]*b.v[2]-a.v[2]*b.v[1]+a.v[3]*b.v[0];return r;}
static Q qc(Q a){Q r={{a.v[0],-a.v[1],-a.v[2],-a.v[3]}};return r;}
static double dt(Q a,Q b){return a.v[0]*b.v[0]+a.v[1]*b.v[1]+a.v[2]*b.v[2]+a.v[3]*b.v[3];}
static Q rq(void){Q r;double n=0;for(int i=0;i<4;i++){r.v[i]=sqrt(-2*log(1-drand48()))*cos(2*M_PI*drand48());n+=r.v[i]*r.v[i];}n=sqrt(n);for(int i=0;i<4;i++)r.v[i]/=n;return r;}
typedef struct{int x,y;double b1,b2;Q M1,M2;}E;
static double P0(const E*e,Q h){double b=dt(h,e->M2);return e->b1*dt(h,e->M1)+e->b2*b*b;}
static double dP(const E*e,Q h,Q dh){return e->b1*dt(dh,e->M1)+2*e->b2*dt(h,e->M2)*dt(dh,e->M2);}
static double gx[64],gw[64];static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
Q FC;static double f(Q q){return dt(q,FC);} // fundamental: zero average
int main(int c,char**v){srand48(atoi(v[1]));double sc=atof(v[2]);int nth=atoi(v[3]),nph=atoi(v[4]);FC=rq();
 gl(nth,gx,gw);int nq=nth*nph*nph;Q*q=malloc(nq*sizeof(Q));double*w=malloc(nq*8);int k=0;for(int i=0;i<nth;i++)for(int j=0;j<nph;j++)for(int l=0;l<nph;l++){double u=0.5*(gx[i]+1),s=sqrt(u),co=sqrt(1-u),a=2*M_PI*(j+.3)/nph,b=2*M_PI*(l+.6)/nph;Q z={{co*cos(a),co*sin(a),s*cos(b),s*sin(b)}};q[k]=z;w[k++]=0.5*gw[i]/nph/nph;}
 // group quadrature for (g,t): list of (X, t, weight)
 int no=14,nc=8,na=16,nt=8;double ox[64],ow[64],cx[64],cw[64],tx[64],tw[64];gl(no,ox,ow);gl(nc,cx,cw);gl(nt,tx,tw);int NG=no*nc*na*nt;double(*GX)[3]=malloc(NG*sizeof*GX);double*GT=malloc(NG*8),*GW=malloc(NG*8);int n=0;double tot=0;
 for(int o=0;o<no;o++)for(int a=0;a<nc;a++)for(int b=0;b<na;b++)for(int t=0;t<nt;t++){double om=M_PI*(ox[o]+1),z=cx[a],s=sqrt(1-z*z),ph=2*M_PI*(b+.5)/na;GX[n][0]=om*s*cos(ph);GX[n][1]=om*s*sin(ph);GX[n][2]=om*z;GT[n]=0.5*(tx[t]+1);GW[n]=M_PI*ow[o]*(1-cos(om))/(2*M_PI)*0.5*cw[a]/na*0.5*tw[t];tot+=GW[n];n++;}
 #define EXPQ(X,T) ({double l_=sqrt((X)[0]*(X)[0]+(X)[1]*(X)[1]+(X)[2]*(X)[2])*(T);double s_=l_<1e-12?0.5*(T):sin(l_/2)/l_*(T);Q r_={{cos(l_/2),s_*(X)[0],s_*(X)[1],s_*(X)[2]}};r_;})
 // V^a = <f(e^{tX}q) X^a> = linear in q: V^a(q)=dt(A_a q', ...) : store linear maps: V^a(q)=sum_m A[a][m] q_m
 double A[3][4]={{0}};for(int i=0;i<NG;i++){Q e=EXPQ(GX[i],GT[i]);for(int m=0;m<4;m++){Q b={{0,0,0,0}};b.v[m]=1;double val=f(qm(e,b));for(int a=0;a<3;a++)A[a][m]+=GW[i]*val*GX[i][a];}}
 // T^{ac}(q) = < V'^a (e^{t2X2} q) X2^c >, V'^a = component a of Ad(e^{-t2X2}) V
 double T[3][3][4]={{{0}}};for(int i=0;i<NG;i++){Q e=EXPQ(GX[i],GT[i]);for(int m=0;m<4;m++){Q b={{0,0,0,0}};b.v[m]=1;Q r=qm(e,b);Q V={{0,0,0,0}};for(int a=0;a<3;a++)for(int l=0;l<4;l++)V.v[1+a]+=A[a][l]*r.v[l];Q VV=qm(qm(qc(e),V),e);for(int a=0;a<3;a++)for(int cc=0;cc<3;cc++)T[a][cc][m]+=GW[i]*VV.v[1+a]*GX[i][cc];}}
 int EE[][2]={{0,1},{0,2},{1,2},{1,3},{2,4},{2,5}};E ed[6];Q pin[6];for(int e=0;e<6;e++){ed[e].x=EE[e][0];ed[e].y=EE[e][1];ed[e].b1=sc*(2*drand48()-1)*1.5;ed[e].b2=sc*(2*drand48()-1);ed[e].M1=rq();ed[e].M2=rq();}for(int i=3;i<6;i++)pin[i]=rq();
 double Z=0,EF=0,E1=0,E2=0;
 for(int i=0;i<nq;i++){Q s0=q[i];double f0=f(s0),V[3]={0},TT[3][3]={{0}};for(int a=0;a<3;a++)for(int m=0;m<4;m++){V[a]+=A[a][m]*s0.v[m];for(int cc=0;cc<3;cc++)TT[a][cc]+=T[a][cc][m]*s0.v[m];}
  pin[0]=s0;for(int j=0;j<nq;j++){pin[1]=q[j];for(int l=0;l<nq;l++){pin[2]=q[l];double act=0;double Jo[6][3],Ji[6][3];
   for(int e=0;e<6;e++){Q xi=qc(pin[ed[e].x]),y=pin[ed[e].y];Q h=qm(xi,y);act+=P0(&ed[e],h);for(int a=0;a<3;a++){Q g={{0,0,0,0}};g.v[1+a]=0.5;Q dh=qm(qm(xi,g),y);double d=dP(&ed[e],h,dh);Ji[e][a]=d;Jo[e][a]=-d;}} // rotating x: h=x^-1 e^{-sX} y -> -d ; rotating y: +d
   double ww=w[i]*w[j]*w[l]*exp(act);Z+=ww;EF+=ww*f0;
   for(int a=0;a<3;a++){E1+=ww*V[a]*(Jo[0][a]+Jo[1][a]);
    for(int cc=0;cc<3;cc++){ // b1=01, U1={0,1}: dU1 = 02 (x=0 inside), 12 (x=1 inside), 13 (x=1 inside)
      E2+=ww*TT[a][cc]*Jo[0][a]*(Jo[1][cc]+Jo[2][cc]+Jo[3][cc]);
      // b1=02, U1={0,1,2}: dU1 = 13, 24, 25
      E2+=ww*TT[a][cc]*Jo[1][a]*(Jo[3][cc]+Jo[4][cc]+Jo[5][cc]);}}
  }}}
 printf("seed %s nq %d (g,t)-weight %.12f : E[f]=%.9f  first iterate %.9f  second iterate %.9f\n",v[1],nq,tot,EF/Z,E1/Z,E2/Z);return 0;}
