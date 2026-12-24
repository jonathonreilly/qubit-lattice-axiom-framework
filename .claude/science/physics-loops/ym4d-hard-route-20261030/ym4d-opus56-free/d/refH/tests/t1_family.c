// Independent check of Lemma A.1, identity (A.2) and inequality (A.1).
// Spins q_x in SU(2) (unit quaternions). Bond functions Phi_e(h), h = q_x^{-1} q_y, GENERAL (not bilinear, not class functions):
//   Phi_e(h) = b1 <h,M1> + b2 <h,M2>^2 + b3 <h M3 h^{-1}, M4> + b4 <h,M5>^3 .
// Derivatives in t1..t4 along (a,b,a,b) etc are taken exactly with "multi-dual" numbers (t_i^2=0, 16 components).
// Haar integration: free sites run over a finite quadrature on S^3:
//   mode 1: product rule in Hopf angles (exact for polynomials up to a given degree).
// Graph: free sites 0,1,(2); pinned sites; edges among them. rho_0 is irrelevant here (it is constant given the orbits).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cplx;
typedef struct {double v[4];} Q;            // w,x,y,z
static Q qm(Q a, Q b){Q r; r.v[0]=a.v[0]*b.v[0]-a.v[1]*b.v[1]-a.v[2]*b.v[2]-a.v[3]*b.v[3];
 r.v[1]=a.v[0]*b.v[1]+a.v[1]*b.v[0]+a.v[2]*b.v[3]-a.v[3]*b.v[2];
 r.v[2]=a.v[0]*b.v[2]-a.v[1]*b.v[3]+a.v[2]*b.v[0]+a.v[3]*b.v[1];
 r.v[3]=a.v[0]*b.v[3]+a.v[1]*b.v[2]-a.v[2]*b.v[1]+a.v[3]*b.v[0]; return r;}
static Q qc(Q a){Q r={{a.v[0],-a.v[1],-a.v[2],-a.v[3]}};return r;}
static unsigned long long S=88172645463325252ULL;
static double U(void){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
static double G(void){return sqrt(-2*log(1-U()))*cos(2*M_PI*U());}
static Q rq(void){Q r;double n=0;for(int i=0;i<4;i++){r.v[i]=G();n+=r.v[i]*r.v[i];}n=sqrt(n);for(int i=0;i<4;i++)r.v[i]/=n;return r;}
// multidual numbers with K=4 generators
#define DM 16
typedef struct {double c[DM];} MD;
static MD mdmul(const MD*a,const MD*b){MD r; for(int m=0;m<DM;m++){double s=0; int k=m; for(;;){ s+=a->c[k]*b->c[m^k]; if(!k)break; k=(k-1)&m;} r.c[m]=s;} return r;}
typedef struct {MD q[4];} MQ;
// E = exp(sum t_k g_k), g_k in {a,b,c}=(i,j,k)/2 : coefficient of t^mask = (1/|m|!) sum over orderings
static void perm(int*idx,int n,int used,int cnt,Q acc,const Q*g,Q*sum){ if(cnt==n){for(int i=0;i<4;i++)sum->v[i]+=acc.v[i];return;}
 for(int i=0;i<n;i++)if(!(used>>i&1))perm(idx,n,used|1<<i,cnt+1,qm(acc,g[idx[i]]),g,sum);}
static MQ expo(const int gen[4]){ Q gg[4]; for(int k=0;k<4;k++){memset(&gg[k],0,sizeof(Q)); gg[k].v[1+gen[k]]=0.5;}
 MQ E; for(int m=0;m<DM;m++){int idx[4],n=0;for(int k=0;k<4;k++)if(m>>k&1)idx[n++]=k; Q s={{0,0,0,0}},one={{1,0,0,0}}; perm(idx,n,0,0,one,gg,&s); double f=1;for(int k=2;k<=n;k++)f*=k; for(int i=0;i<4;i++)E.q[i].c[m]=s.v[i]/f;} return E;}
typedef struct {int x,y; double b1,b2,b3,b4; Q M1,M2,M3,M4,M5;} Edge;
static double dotq(Q a,Q b){return a.v[0]*b.v[0]+a.v[1]*b.v[1]+a.v[2]*b.v[2]+a.v[3]*b.v[3];}
static MQ sandwich(Q l,const MQ*E,Q r){ MQ o; for(int m=0;m<DM;m++){Q e={{E->q[0].c[m],E->q[1].c[m],E->q[2].c[m],E->q[3].c[m]}}; Q t=qm(qm(l,e),r); for(int i=0;i<4;i++)o.q[i].c[m]=t.v[i];} return o;}
static MD mdot(const MQ*h,Q M){MD r;for(int m=0;m<DM;m++){r.c[m]=0;for(int i=0;i<4;i++)r.c[m]+=h->q[i].c[m]*M.v[i];}return r;}
static MD phi(const Edge*e,const MQ*h){ MD a=mdot(h,e->M1),b=mdot(h,e->M2),d=mdot(h,e->M5); MD b2=mdmul(&b,&b); MD d2=mdmul(&d,&d); MD d3=mdmul(&d2,&d);
 // <h M3 h^{-1}, M4> = <h M3, M4 h>
 MD s; memset(&s,0,sizeof s); MQ l,r2; for(int m=0;m<DM;m++){Q e1={{h->q[0].c[m],h->q[1].c[m],h->q[2].c[m],h->q[3].c[m]}}; Q x=qm(e1,e->M3),y=qm(e->M4,e1); for(int i=0;i<4;i++){l.q[i].c[m]=x.v[i];r2.q[i].c[m]=y.v[i];}}
 for(int i=0;i<4;i++){MD p=mdmul(&l.q[i],&r2.q[i]);for(int m=0;m<DM;m++)s.c[m]+=p.c[m];}
 MD o; for(int m=0;m<DM;m++)o.c[m]=e->b1*a.c[m]+e->b2*b2.c[m]+e->b3*s.c[m]+e->b4*d3.c[m]; return o;}
#define NEMAX 12
#define NF 3   // number of test functions
#define NV 9
int nfree,nv,ne; Edge ed[NEMAX]; Q pin[NV];
static double glx[64],glw[64];
static void gauleg(int n){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double z1=z;z=z1-p1/pp;if(fabs(z-z1)<1e-15)break;}glx[i]=z;glw[i]=2/((1-z*z)*pp*pp);}}
int main(int argc,char**argv){
 int nth=argc>1?atoi(argv[1]):6, nph=argc>2?atoi(argv[2]):10; double scale=argc>3?atof(argv[3]):1.0; int seed=argc>4?atoi(argv[4]):1; nfree=argc>5?atoi(argv[5]):2;
 S^=(unsigned long long)seed*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)U();
 // quadrature: q=(cos(th) e^{i p1}, sin(th) e^{i p2}), u=sin^2 th uniform on [0,1]
 gauleg(nth); int nq=nth*nph*nph; Q*qq=malloc(nq*sizeof(Q)); double*qw=malloc(nq*sizeof(double)); int c=0;
 for(int i=0;i<nth;i++){double u=0.5*(glx[i]+1),w=0.5*glw[i];double s=sqrt(u),co=sqrt(1-u);for(int j=0;j<nph;j++)for(int k=0;k<nph;k++){double p1=2*M_PI*(j+0.3)/nph,p2=2*M_PI*(k+0.7)/nph;Q q={{co*cos(p1),co*sin(p1),s*cos(p2),s*sin(p2)}};qq[c]=q;qw[c]=w/nph/nph;c++;}}
 // graph: free 0..nfree-1, pins nfree..nv-1
 int npin=4; nv=nfree+npin; for(int i=nfree;i<nv;i++)pin[i]=rq();
 ne=0; int E2[][2]={{0,1},{0,2},{3,0},{1,4},{5,1},{0,1}}; int E3[][2]={{0,1},{1,2},{2,0},{0,3},{4,1},{2,5},{6,0}};
 int nn=nfree==2?6:7; for(int i=0;i<nn;i++){Edge*e=&ed[ne++]; if(nfree==2){e->x=E2[i][0];e->y=E2[i][1];}else{e->x=E3[i][0];e->y=E3[i][1];}
  e->b1=scale*(2*U()-1);e->b2=scale*(2*U()-1)*0.7;e->b3=scale*(2*U()-1)*0.4;e->b4=scale*(2*U()-1)*0.5;e->M1=rq();e->M2=rq();e->M3=rq();e->M4=rq();e->M5=rq();}
 cplx f[NF][NV]; for(int i=0;i<NF;i++)for(int x=0;x<nv;x++)f[i][x]=x<nfree?G()+I*G():0;
 cplx u[NF][NEMAX]; for(int i=0;i<NF;i++)for(int e=0;e<ne;e++)u[i][e]=f[i][ed[e].y]-f[i][ed[e].x];
 #define SS(i,ci,j,cj,e) (0.5*((ci?conj(f[i][ed[e].x]):f[i][ed[e].x])*(cj?conj(f[j][ed[e].y]):f[j][ed[e].y])-(cj?conj(f[j][ed[e].x]):f[j][ed[e].x])*(ci?conj(f[i][ed[e].y]):f[i][ed[e].y])))
 cplx Qe[NEMAX],Sij[NF][NF][NEMAX]; for(int e=0;e<ne;e++){Qe[e]=0;for(int i=0;i<NF;i++){Qe[e]+=SS(i,0,i,1,e);for(int j=0;j<NF;j++)Sij[i][j][e]=SS(i,0,j,0,e);}}
 int gA[4]={0,1,0,1}, gC[4]={2,2,2,2}; MQ EA=expo(gA),EC=expo(gC);
 double Z=0; cplx RQ=0,RS=0,D4=0; double sq=0; double XA2=0,XC2=0; double RQreal=0; cplx rinv=0; double Jmax=0;
 cplx hh[NEMAX]; for(int e=0;e<ne;e++)hh[e]=G()+I*G(); cplx dfC[NEMAX]; for(int e=0;e<ne;e++)dfC[e]=u[0][e]; cplx RH1=0,RH2=0;
 long tot=1; for(int i=0;i<nfree;i++)tot*=nq;
 for(long t=0;t<tot;t++){ Q s[NV]; long r=t; double w=1; for(int i=0;i<nfree;i++){int k=r%nq;r/=nq;s[i]=qq[k];w*=qw[k];} for(int i=nfree;i<nv;i++)s[i]=pin[i];
  double JA[NEMAX][DM],JC[NEMAX][DM]; double act=0; for(int e=0;e<ne;e++){Q l=qc(s[ed[e].x]);MQ h=sandwich(l,&EA,s[ed[e].y]);MD p=phi(&ed[e],&h);act+=p.c[0];memcpy(JA[e],p.c,sizeof p.c);h=sandwich(l,&EC,s[ed[e].y]);p=phi(&ed[e],&h);memcpy(JC[e],p.c,sizeof p.c);
   for(int m=1;m<DM;m++){if(fabs(JA[e][m])>Jmax)Jmax=fabs(JA[e][m]);if(fabs(JC[e][m])>Jmax)Jmax=fabs(JC[e][m]);}}
  w*=exp(act); Z+=w;
  // R(Q,Q*)
  cplx H2=0,X=0; for(int e=0;e<ne;e++){H2+=JC[e][3]*Qe[e]*conj(Qe[e]);X+=JC[e][1]*Qe[e];} RQ+=-w*(H2+X*conj(X));
  for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){H2=0;X=0;for(int e=0;e<ne;e++){H2+=JC[e][3]*Sij[i][j][e]*conj(Sij[i][j][e]);X+=JC[e][1]*Sij[i][j][e];}RS+=-w*(H2+X*conj(X));}
  for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){ cplx Hm[DM]; for(int m=1;m<DM;m++){Hm[m]=0;for(int e=0;e<ne;e++){cplx p=JA[e][m]; if(m&1)p*=u[i][e]; if(m&2)p*=conj(u[i][e]); if(m&4)p*=conj(u[j][e]); if(m&8)p*=u[j][e]; Hm[m]+=p;}}
    // coefficient of t1t2t3t4 in exp(H): recursion over subsets
    cplx ex[DM]; ex[0]=1; for(int m=1;m<DM;m++){int low=m&-m; int rest=m^low; cplx sum=0; int k=rest; for(;;){ sum+=Hm[low|k]*ex[rest^k]; if(!k)break; k=(k-1)&rest;} ex[m]=sum;}
    D4+=w*ex[15]; }
  cplx xa=0,xc=0; for(int e=0;e<ne;e++){xa+=JA[e][1]*u[0][e];xc+=JC[e][1]*u[0][e];} XA2+=w*creal(xa*conj(xa));XC2+=w*creal(xc*conj(xc));
  // Lemma A.1 (iii): R(h+df,h') = R(h,h')
  cplx h1=0,h2=0,x1=0,x2=0,xp=0; for(int e=0;e<ne;e++){h1+=JC[e][3]*hh[e]*Qe[e];h2+=JC[e][3]*(hh[e]+dfC[e])*Qe[e];x1+=JC[e][1]*hh[e];x2+=JC[e][1]*(hh[e]+dfC[e]);xp+=JC[e][1]*Qe[e];} RH1+=-w*(h1+x1*xp);RH2+=-w*(h2+x2*xp);
 }
 RQ/=Z;RS/=Z;D4/=Z;XA2/=Z;XC2/=Z;RH1/=Z;RH2/=Z;
 double du2=0,T2=0,mn=0; for(int e=0;e<ne;e++)du2+=creal(u[0][e]*conj(u[0][e])); for(int e=0;e<ne;e++)for(int l=0;l<ne;l++){cplx T=0;for(int i=0;i<NF;i++)T+=u[i][e]*conj(u[i][l]);T2+=creal(T*conj(T));}
 double sup[NF],nd[NF]; for(int i=0;i<NF;i++){sup[i]=0;nd[i]=0;for(int x=0;x<nv;x++){double a=cabs(f[i][x]);if(a>sup[i])sup[i]=a;}for(int e=0;e<ne;e++)nd[i]+=creal(u[i][e]*conj(u[i][e]));}
 for(int i=0;i<NF;i++)for(int j=0;j<NF;j++)mn+=fmin(sup[i]*sup[i]*nd[j],sup[j]*sup[j]*nd[i]);
 double bh=Jmax; double rhs=(6*bh*bh+4*pow(bh,1.5)+bh)*T2+bh*mn;
 printf("seed %d nq %d scale %.2f bh(sampled) %.3f\n",seed,nq,scale,bh);
 printf("  (A.2): R(Q,Q*)=%.10f%+.1ei   rhs=%.10f%+.1ei   diff %.2e\n",creal(RQ),cimag(RQ),creal(RS-D4),cimag(RS-D4),cabs(RQ-RS+D4));
 printf("  parts: sum R(Sij,Sij*)=%.6f  sum D4W=%.6f ; (A.1) bound=%.4f  ratio %.4f\n",creal(RS),creal(D4),rhs,creal(RQ)/rhs);
 printf("  Lemma (i): <|X_a(df)|^2>=%.6f <|X_c(df)|^2>=%.6f <= bh|df|^2=%.6f ; (iii): R(h,h')=%.8f%+.8fi  R(h+df,h')=%.8f%+.8fi\n",XA2,XC2,bh*du2,creal(RH1),cimag(RH1),creal(RH2),cimag(RH2));
 return 0;}
