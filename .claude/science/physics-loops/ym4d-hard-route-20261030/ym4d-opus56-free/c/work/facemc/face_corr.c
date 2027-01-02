/* Heat bath for the "face" model (beta_L = infinity) and the "double face" model (beta_L = beta_T = infinity), group SU(2).
   Weights as in attack.md: exp( beta * (1/2) tr U_p ).
   mode 0 : double face. One SU(2) spin g(x,y) per site of X x Y (X = L0 x L1, Y = L2 x L3), only mixed plaquettes:
            (1/2) tr[ g(x,y) g(x,y')^+ g(x',y') g(x',y)^+ ].
   mode 1 : face. Links U_2, U_3 at every site, mixed plaquettes (1/2) tr U_i(x,y) U_i(x',y)^+, coupling bM,
            transverse plaquettes (1/2) tr U_23, coupling bT.
   Numerical guide only, no proof. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t s0=s[0],s1=s[1],r=s0+s1;s1^=s0;s[0]=rotl(s0,24)^s1^(s1<<16);s[1]=rotl(s1,37);return r;}
static inline double U01(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q z;z.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;z.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;z.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;z.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return z;}
static inline Q cj(Q x){Q z={x.a,-x.b,-x.c,-x.d};return z;}
static inline Q add(Q x,Q y){Q z={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return z;}
static inline Q scal(double t,Q x){Q z={t*x.a,t*x.b,t*x.c,t*x.d};return z;}
static inline double nrm(Q x){return sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d);}
static Q rndq(void){Q z;double n;do{z.a=2*U01()-1;z.b=2*U01()-1;z.c=2*U01()-1;z.d=2*U01()-1;n=nrm(z);}while(n>1||n<1e-3);return scal(1/n,z);}
/* sample u in SU(2) with weight exp(k * u.a) */
static Q hb(double k){
  double x0;
  if(k<1e-8) return rndq();
  if(k>1.7){ /* Kennedy-Pendleton */
    double d;
    for(;;){
      double r1=U01(),r2=U01(),r3=U01(),r4=U01();
      double c=cos(2*M_PI*r2);
      d=-(log(r1)+log(r3)*c*c)/k;
      if(r4*r4<=1-0.5*d) break;
    }
    x0=1-d;
  } else { /* Creutz */
    double e=exp(-2*k);
    for(;;){double r=U01();x0=1+log(e+(1-e)*r)/k; if(U01()<=sqrt(fmax(0,1-x0*x0))) break;}
  }
  double r=sqrt(fmax(0,1-x0*x0)),ct=2*U01()-1,st=sqrt(fmax(0,1-ct*ct)),ph=2*M_PI*U01();
  Q z={x0,r*st*cos(ph),r*st*sin(ph),r*ct};return z;
}
static int L[4],V; static int (*nb)[8];
static int idx(int*c){return ((c[3]*L[2]+c[2])*L[1]+c[1])*L[0]+c[0];}
static void setup(void){V=L[0]*L[1]*L[2]*L[3];nb=malloc(sizeof(int)*8*V);int c[4];
  for(c[3]=0;c[3]<L[3];c[3]++)for(c[2]=0;c[2]<L[2];c[2]++)for(c[1]=0;c[1]<L[1];c[1]++)for(c[0]=0;c[0]<L[0];c[0]++){
    int i=idx(c);for(int m=0;m<4;m++){int t=c[m];c[m]=(t+1)%L[m];nb[i][m]=idx(c);c[m]=(t+L[m]-1)%L[m];nb[i][m+4]=idx(c);c[m]=t;}}}
static Q *g; /* mode 0 */
static Q *u; /* mode 1: u[2*i+k], k=0 -> direction 2, k=1 -> direction 3 */
static const int XD[4]={0,1,4,5}, YD[4]={2,3,6,7};
static void sweep0(double b){
  for(int i=0;i<V;i++){Q w={0,0,0,0};
    for(int a=0;a<4;a++){int ix=nb[i][XD[a]];Q gx=cj(g[ix]);
      for(int k=0;k<4;k++){int iy=nb[i][YD[k]];int ixy=nb[ix][YD[k]];
        w=add(w,mul(mul(cj(g[iy]),g[ixy]),gx));}}
    double n=nrm(w); if(n<1e-12){g[i]=rndq();continue;}
    Q uu=hb(b*n); g[i]=mul(uu,scal(1/n,cj(w))); double m=nrm(g[i]); g[i]=scal(1/m,g[i]);}
}
static double en0(void){double e=0;for(int i=0;i<V;i++)for(int a=0;a<2;a++){int ix=nb[i][a];for(int k=2;k<4;k++){int iy=nb[i][k],ixy=nb[ix][k];
   e+=mul(mul(g[i],cj(g[iy])),mul(g[ixy],cj(g[ix]))).a;}}return e/(4.0*V);}
static void sweep1(double bM,double bT){
  for(int i=0;i<V;i++)for(int k=0;k<2;k++){
    int di=2+k,dj=2+(1-k); /* link in direction di, other transverse direction dj */
    Q w={0,0,0,0};
    for(int a=0;a<4;a++) w=add(w,scal(bM,cj(u[2*nb[i][XD[a]]+k])));
    if(bT>0){
      int j=1-k; int ipi=nb[i][di], ipj=nb[i][dj], imj=nb[i][dj+4], ipimj=nb[ipi][dj+4];
      /* forward: U_i(y) U_j(y+i) U_i(y+j)^+ U_j(y)^+ */
      Q s1=mul(mul(u[2*ipi+j],cj(u[2*ipj+k])),cj(u[2*i+j]));
      /* backward: U_i(y) U_j(y+i-j)^+ U_i(y-j)^+ U_j(y-j) */
      Q s2=mul(mul(cj(u[2*ipimj+j]),cj(u[2*imj+k])),u[2*imj+j]);
      w=add(w,scal(bT,add(s1,s2)));
    }
    double n=nrm(w); if(n<1e-12){u[2*i+k]=rndq();continue;}
    Q uu=hb(n); Q v=mul(uu,scal(1/n,cj(w))); u[2*i+k]=scal(1/nrm(v),v);
  }
}
static void en1(double*eM,double*eT){double a=0,t=0;for(int i=0;i<V;i++){for(int k=0;k<2;k++)for(int m=0;m<2;m++)a+=mul(u[2*i+k],cj(u[2*nb[i][m]+k])).a;
   int i2=nb[i][2],i3=nb[i][3];t+=mul(mul(u[2*i],u[2*i2+1]),mul(cj(u[2*i3]),cj(u[2*i+1]))).a;}*eM=a/(4.0*V);*eT=t/V;}
/* two-point function of a transverse link, G(R) = < U_l(x) . U_l(x + R e_0) >, mode 0 */
static void corr0(double*G,int*ord){int R=L[0]/2;for(int i=0;i<V;i++)for(int k=2;k<4;k++){Q a=mul(g[i],cj(g[nb[i][k]]));int j=i;
   for(int r=1;r<=R;r++){j=nb[j][0];Q b=mul(g[j],cj(g[nb[j][k]]));G[r]+=a.a*b.a+a.b*b.b+a.c*b.c+a.d*b.d;}}(*ord)++;}
int main(int c,char**v){
  if(c<11){fprintf(stderr,"usage: face_mc mode L0 L1 L2 L3 bT b_start b_end nsteps therm meas [seed]\n");return 1;}
  int mode=atoi(v[1]);for(int m=0;m<4;m++)L[m]=atoi(v[2+m]);double bT=atof(v[6]),b0=atof(v[7]),b1=atof(v[8]);int ns=atoi(v[9]),th=atoi(v[10]),me=atoi(v[11]);
  int wantG=c>13?atoi(v[13]):0; double G[256];
  uint64_t seed=c>12?strtoull(v[12],0,10):1; s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed*0xBF58476D1CE4E5B9ULL+7;for(int i=0;i<50;i++)nxt();
  setup(); g=malloc(sizeof(Q)*V);u=malloc(sizeof(Q)*2*V);
  for(int cold=0;cold<2;cold++){
    Q one={1,0,0,0};
    for(int i=0;i<V;i++)g[i]=cold?one:rndq(); for(int i=0;i<2*V;i++)u[i]=cold?one:rndq();
    for(int st=0;st<=ns;st++){
      /* hot run goes upwards in b, cold run downwards */
      double f=ns?(double)st/ns:0; double b=cold?b1+(b0-b1)*f:b0+(b1-b0)*f;
      for(int t=0;t<th;t++) mode==0?sweep0(b):sweep1(b,bT);
      double S=0,S2=0,T=0; int nG=0; for(int r=0;r<256;r++)G[r]=0;
      for(int t=0;t<me;t++){ if(mode==0){sweep0(b);double e=en0();S+=e;S2+=e*e; if(wantG&&t%10==0)corr0(G,&nG);} else {sweep1(b,bT);double e,x;en1(&e,&x);S+=e;S2+=e*e;T+=x;} }
      S/=me;S2=S2/me-S*S;T/=me;
      printf("%s b=%.4f  eM=%.5f  sd=%.5f",cold?"cold":"hot ",b,S,sqrt(fmax(0,S2))); if(mode)printf("  eT=%.5f",T); printf("\n"); if(nG){printf("   G:");for(int r=1;r<=L[0]/2;r++)printf(" %.4f",G[r]/(2.0*V*nG));printf("\n");}fflush(stdout);
    }
  }
  return 0;
}
