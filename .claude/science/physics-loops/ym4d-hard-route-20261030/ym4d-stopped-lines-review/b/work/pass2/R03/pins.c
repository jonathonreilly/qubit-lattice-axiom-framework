/* Classical four-pin difference for the SU(2) Wilson slab.
   S(x,y) = min over interior links of sum_p (1 - tr U_p/2), slab of k steps, spatial torus L^3,
   spatial plaquettes on slices 1..k-1 (end slices drop out of the four-pin difference).
   Delta(x) = 2 S(x,1) - S(x,x) - S(1,1).  By reflection S(x,x) = 2 Efree(x), Efree = min over k/2 steps,
   last slice free with half weight.  log CR(x,1;x,1) ~ beta*Delta at beta -> infinity, L fixed.
   Reader's own guide calculation (floating point). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct { double a,b,c,d; } Q;
static inline Q mul(Q p,Q q){ Q r; r.a=p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d;
 r.b=p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c; r.c=p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b; r.d=p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a; return r;}
static inline Q dag(Q p){ Q r={p.a,-p.b,-p.c,-p.d}; return r;}
static inline Q add(Q p,Q q){ Q r={p.a+q.a,p.b+q.b,p.c+q.c,p.d+q.d}; return r;}
static inline Q sca(double s,Q p){ Q r={s*p.a,s*p.b,s*p.c,s*p.d}; return r;}
static inline double nrm(Q p){ return sqrt(p.a*p.a+p.b*p.b+p.c*p.c+p.d*p.d);}
static const Q ONE={1,0,0,0};
static uint64_t rs=88172645463325252ULL;
static double rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
static Q rq(double s){ /* exp of random algebra element, |comp|<=s */
 double x=s*(2*rnd()-1),y=s*(2*rnd()-1),z=s*(2*rnd()-1),r=sqrt(x*x+y*y+z*z)+1e-300,sn=sin(r)/r; Q q={cos(r),sn*x,sn*y,sn*z}; return q;}
static Q haar(void){ Q q; double n; do{ q.a=2*rnd()-1;q.b=2*rnd()-1;q.c=2*rnd()-1;q.d=2*rnd()-1;n=nrm(q);}while(n>1||n<1e-3); return sca(1/n,q);}
typedef struct { int L,V,K,pin; Q *U,*T; int *up[3],*dn[3]; } Slab;
#define US(s,t,i,n) ((s)->U[((t)*3+(i))*(size_t)(s)->V+(n)])
#define UT(s,t,n) ((s)->T[(t)*(size_t)(s)->V+(n)])
static Slab *mk(int L,int K,int pin){ Slab*s=calloc(1,sizeof*s); int V=L*L*L; s->L=L;s->V=V;s->K=K;s->pin=pin;
 s->U=malloc(sizeof(Q)*3*(size_t)V*(K+1)); s->T=malloc(sizeof(Q)*(size_t)V*K);
 for(int i=0;i<3;i++){s->up[i]=malloc(sizeof(int)*V);s->dn[i]=malloc(sizeof(int)*V);}
 for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++){int n=(x*L+y)*L+z;
  s->up[0][n]=(((x+1)%L)*L+y)*L+z; s->dn[0][n]=(((x+L-1)%L)*L+y)*L+z;
  s->up[1][n]=(x*L+(y+1)%L)*L+z; s->dn[1][n]=(x*L+(y+L-1)%L)*L+z;
  s->up[2][n]=(x*L+y)*L+(z+1)%L; s->dn[2][n]=(x*L+y)*L+(z+L-1)%L;}
 return s;}
static double wsp(const Slab*s,int t){ if(t==0) return 0; if(t==s->K) return s->pin?0:0.5; return 1; }
static double energy(const Slab*s){ double E=0; int V=s->V;
 for(int t=0;t<=s->K;t++){ double w=wsp(s,t); if(w>0) for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)for(int n=0;n<V;n++){
   Q p=mul(mul(US(s,t,i,n),US(s,t,j,s->up[i][n])),dag(mul(US(s,t,j,n),US(s,t,i,s->up[j][n])))); E+=w*(1-p.a);} }
 for(int t=0;t<s->K;t++)for(int i=0;i<3;i++)for(int n=0;n<V;n++){
   Q p=mul(mul(UT(s,t,n),US(s,t+1,i,n)),dag(mul(US(s,t,i,n),UT(s,t,s->up[i][n])))); E+=1-p.a;}
 return E;}
/* staple A with S contribution  const - Re(U A) */
static inline Q stT(const Slab*s,int t,int i,int n){ /* temporal plaquettes on spatial link (t,i,n) */
 Q A={0,0,0,0}; int ni=s->up[i][n];
 if(t<s->K) A=add(A,mul(mul(UT(s,t,ni),dag(US(s,t+1,i,n))),dag(UT(s,t,n))));
 if(t>0)    A=add(A,mul(mul(dag(UT(s,t-1,ni)),dag(US(s,t-1,i,n))),UT(s,t-1,n)));
 return A;}
static inline Q stS(const Slab*s,int t,int i,int n){ Q A={0,0,0,0}; int ni=s->up[i][n];
 for(int j=0;j<3;j++) if(j!=i){ int nj=s->up[j][n], mj=s->dn[j][n], nimj=s->dn[j][ni];
  A=add(A,mul(US(s,t,j,ni),dag(mul(US(s,t,j,n),US(s,t,i,nj)))));
  A=add(A,mul(dag(mul(US(s,t,i,mj),US(s,t,j,nimj))),US(s,t,j,mj))); }
 return A;}
static inline Q relax(Q U,Q A,double w){ double a=nrm(A); if(a<1e-12) return U; Q V=sca(1/a,dag(A)); Q r=add(sca(1-w,U),sca(w,V)); double m=nrm(r); if(m<1e-9) return V; return sca(1/m,r);}
static void sweep(Slab*s,double w){ int V=s->V,K=s->K;
 for(int t=0;t<=K;t++){
  if(t>0 && (t<K||!s->pin)){ double ws=wsp(s,t);
   for(int i=0;i<3;i++)for(int n=0;n<V;n++){ Q A=add(stT(s,t,i,n),sca(ws,stS(s,t,i,n))); US(s,t,i,n)=relax(US(s,t,i,n),A,w);} }
  if(t<K) for(int n=0;n<V;n++){ Q A={0,0,0,0};
   for(int i=0;i<3;i++){ int ni=s->up[i][n], mi=s->dn[i][n];
    A=add(A,mul(US(s,t+1,i,n),dag(mul(US(s,t,i,n),UT(s,t,ni)))));
    A=add(A,mul(dag(mul(UT(s,t,mi),US(s,t+1,i,mi))),US(s,t,i,mi))); }
   UT(s,t,n)=relax(UT(s,t,n),A,w);} } }
static double minimize(Slab*s,int maxsw,double tol,int *used){ double w=2.0/(1+2.2/s->L*1.0); if(w>1.9)w=1.9; if(w<1.5)w=1.5;
 for(int i=0;i<4;i++) sweep(s,1.0);
 double E0=energy(s); int it=4; 
 while(it<maxsw){ for(int i=0;i<20;i++) sweep(s,w); it+=20; double E=energy(s); if(E0-E<tol*(1+E0*0)) { E0=E; break;} E0=E; }
 for(int i=0;i<6;i++) sweep(s,1.0); it+=6; if(used)*used=it; return energy(s);}
/* pins */
static void setpin(Q*x,int L,int type,double al){ int V=L*L*L; for(int i=0;i<3*V;i++)x[i]=ONE;
 for(int a=0;a<L;a++)for(int b=0;b<L;b++)for(int c=0;c<L;c++){ int n=(a*L+b)*L+c; double p=2*M_PI/L;
  if(type==0){ double th=al*cos(p*b); Q q={cos(th),0,0,sin(th)}; x[n]=q; }
  if(type==1){ double t0=al*cos(p*b),t1=al*cos(p*c),t2=al*cos(p*a);
    Q q0={cos(t0),0,0,sin(t0)},q1={cos(t1),sin(t1),0,0},q2={cos(t2),0,sin(t2),0}; x[n]=q0;x[V+n]=q1;x[2*V+n]=q2;}
  if(type==2){ Q q0={cos(al),sin(al),0,0},q1={cos(al),0,sin(al),0},q2={cos(al),0,0,sin(al)}; x[n]=q0;x[V+n]=q1;x[2*V+n]=q2;}
  if(type==3){ x[n]=haar();x[V+n]=haar();x[2*V+n]=haar(); }
  if(type==4){ /* Cartan, three transverse cosines, all commuting */
    double t0=al*cos(p*b),t1=al*cos(p*c),t2=al*cos(p*a); Q q0={cos(t0),0,0,sin(t0)},q1={cos(t1),0,0,sin(t1)},q2={cos(t2),0,0,sin(t2)}; x[n]=q0;x[V+n]=q1;x[2*V+n]=q2;}
 } }
static Q qpow(Q q,double f){ double r=sqrt(q.b*q.b+q.c*q.c+q.d*q.d); if(r<1e-14) return ONE; double th=atan2(r,q.a)*f; double s=sin(th)/r; Q o={cos(th),s*q.b,s*q.c,s*q.d}; return o;}
static void start(Slab*s,const Q*x,double noise,int mode){ int V=s->V,K=s->K;
 for(int t=0;t<=K;t++)for(int m=0;m<3*V;m++){ double f= s->pin? 1-(double)t/K : 1-0.5*(double)t/K; if(mode==1&&t>0) f=0; if(mode==2) f=(t<K||!s->pin)?1:0;
   Q q=(t==0)?x[m]:(t==K&&s->pin)?ONE:qpow(x[m],f); if(t>0&&!(t==K&&s->pin)&&noise>0) q=mul(rq(noise),q); s->U[(size_t)t*3*V+m]=q; }
 for(int t=0;t<K;t++)for(int n=0;n<V;n++) UT(s,t,n)= noise>0? rq(noise):ONE; }
int main(int c,char**v){ if(c<6){fprintf(stderr,"pins L type alpha noise maxsw\n");return 1;}
 int L=atoi(v[1]),type=atoi(v[2]); double al=atof(v[3]),noise=atof(v[4]); int maxsw=atoi(v[5]); int k=L/2,h=k/2; if(k%2){fprintf(stderr,"need 4|L\n");return 1;}
 int V=L*L*L; Q*x=malloc(sizeof(Q)*3*V); setpin(x,L,type,al);
 Slab*a=mk(L,k,1),*b=mk(L,h,0); double bestA=1e300,bestB=1e300; int u1,u2; int modes= noise>0?3:1;
 for(int m=0;m<modes;m++){ start(a,x,noise,m); double e=minimize(a,maxsw,1e-4,&u1); start(b,x,noise,m); double f=minimize(b,maxsw,1e-4,&u2);
   printf("  L=%d type=%d al=%.3f noise=%.2f start=%d  S(x,1)=%.4f (%d)  2Efree=%.4f (%d)\n",L,type,al,noise,m,e,u1,2*f,u2); fflush(stdout); if(e<bestA)bestA=e; if(f<bestB)bestB=f; }
 double s=4*sin(M_PI/L)*sin(M_PI/L),w=acosh(1+s/2),cq=sinh(w)/sinh(k*w); double ab=(V/2.0)*al*al*cq; if(type==4) ab*=3;
 printf("L=%d type=%d al=%.3f noise=%.2f  Delta=%.4f   quadratic-abelian=%.4f\n",L,type,al,noise,2*(bestA-bestB),(type==0||type==4)?ab:0.0); return 0; }
