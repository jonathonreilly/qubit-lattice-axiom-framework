/* Exact Z(n), Z^tw(n), O(n) for Z2 gauge theory (w_b(+1)=1, w_b(-1)=e^{-2b}) on periodic boxes, d=3,4,
   arbitrary plane couplings, in the electric-flux (closed Z2 1-chains on the slice) basis, double-double arithmetic.
   Tr T_mu^L = Tr (K^{1/2} e^{-V} K^{1/2})^L on closed chains; homology sectors are conserved.
   Tests 1.2, 1.3, C.1, C.3, C.4 of text.md on all boxes [a]=(2^{a_mu} n_mu) that are accessible (slice small). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double h,l;}dd;
static inline dd mk(double a){dd r={a,0};return r;}
static inline dd qts(double a,double b){dd r;r.h=a+b;r.l=b-(r.h-a);return r;}
static inline dd add(dd a,dd b){double s=a.h+b.h,bb=s-a.h,e=(a.h-(s-bb))+(b.h-bb);e+=a.l+b.l;return qts(s,e);}
static inline dd neg(dd a){a.h=-a.h;a.l=-a.l;return a;}
static inline dd sub(dd a,dd b){return add(a,neg(b));}
static inline dd mulr(dd a,dd b){double p=a.h*b.h,e=fma(a.h,b.h,-p);e+=a.h*b.l+a.l*b.h;return qts(p,e);}
static inline dd dvd(dd a,dd b){double q1=a.h/b.h;dd r=sub(a,mulr(mk(q1),b));double q2=r.h/b.h;r=sub(r,mulr(mk(q2),b));double q3=r.h/b.h;return add(add(mk(q1),mk(q2)),mk(q3));}
static dd ddsqrt(dd a){if(a.h<=0)return mk(0);double x=1/sqrt(a.h);double ax=a.h*x;dd e=sub(a,mulr(mk(ax),mk(ax)));return add(mk(ax),mk(e.h*x*0.5));}
static dd ddexp(double x){ /* e^x for double x */
  int k=0;double y=x;while(fabs(y)>1e-3){y/=2;k++;} dd s=mk(1),t=mk(1);for(int i=1;i<14;i++){t=dvd(mulr(t,mk(y)),mk(i));s=add(s,t);}while(k--)s=mulr(s,s);return s;}
static double ddlog1p(dd a){return log1p(a.h)+a.l/(1+a.h);} /* log(1+a), relative accuracy ~1e-16 */

static int d; static double b[4][4];
typedef struct{int mu,ds,dir[3],ns[3],Vs,L,r,ns_ec; unsigned basis[24]; int piv[24]; unsigned hom[8]; int nsec;
   unsigned bmask[72]; int ptw[72]; double pb[72]; int np; int wind[8][3];}SL;
static int sstep(SL*t,int x,int a){int s=1;for(int i=0;i<a;i++)s*=t->ns[i];int c=(x/s)%t->ns[a];return x-c*s+((c+1)%t->ns[a])*s;}
static int scoord(SL*t,int x,int a){int s=1;for(int i=0;i<a;i++)s*=t->ns[i];return (x/s)%t->ns[a];}
static void slice(SL*t,int mu,const int*n){
  memset(t,0,sizeof *t);t->mu=mu;t->Vs=1;for(int i=0;i<d;i++)if(i!=mu){t->dir[t->ds]=i;t->ns[t->ds++]=n[i];t->Vs*=n[i];}
  t->L=t->ds*t->Vs;
  /* plaquettes */
  for(int a=0;a<t->ds;a++)for(int c=a+1;c<t->ds;c++)for(int x=0;x<t->Vs;x++){
    unsigned m=0; m^=1u<<(a*t->Vs+x); m^=1u<<(c*t->Vs+sstep(t,x,a)); m^=1u<<(a*t->Vs+sstep(t,x,c)); m^=1u<<(c*t->Vs+x);
    t->bmask[t->np]=m; t->pb[t->np]=b[t->dir[a]][t->dir[c]]; t->ptw[t->np]=(t->dir[a]==0&&t->dir[c]==1&&scoord(t,x,a)==0&&scoord(t,x,c)==0); t->np++;}
  /* reduced basis of the space of boundaries */
  t->r=0;
  for(int k=0;k<t->np;k++){unsigned m=t->bmask[k];for(int i=0;i<t->r;i++)if(m>>t->piv[i]&1)m^=t->basis[i];
     if(!m)continue;int p=__builtin_ctz(m);for(int i=0;i<t->r;i++)if(t->basis[i]>>p&1)t->basis[i]^=m;t->basis[t->r]=m;t->piv[t->r++]=p;}
  /* straight winding loops generate the homology */
  t->nsec=1<<t->ds;
  for(int s=0;s<t->nsec;s++){unsigned m=0;for(int a=0;a<t->ds;a++)if(s>>a&1){int x=0;for(int k=0;k<t->ns[a];k++){m^=1u<<(a*t->Vs+x);x=sstep(t,x,a);}}t->hom[s]=m;}
}
static unsigned coordOf(SL*t,unsigned m){unsigned c=0;for(int i=0;i<t->r;i++)if(m>>t->piv[i]&1)c|=1u<<i;return c;}
/* traces: res[tw] summed over sectors, oddpart = traces over the sectors odd under the twist operator (mu=0,1) */
static void matmul(dd*A,dd*B,dd*C,int N){for(int i=0;i<N;i++){dd*c=C+i*N;for(int j=0;j<N;j++)c[j]=mk(0);for(int k=0;k<N;k++){dd a=A[i*N+k];dd*q=B+k*N;for(int j=0;j<N;j++)c[j]=add(c[j],mulr(a,q[j]));}}}
static long rescale(dd*A,int N){double m=0;for(int i=0;i<N*N;i++){double a=fabs(A[i].h);if(a>m)m=a;}if(m==0)return 0;int e;frexp(m,&e);double f=ldexp(1,-e);for(int i=0;i<N*N;i++){A[i].h*=f;A[i].l*=f;}return e;}
typedef struct{dd m;long e;}xd; /* m*2^e */
static xd xnorm(dd m,long e){xd r;if(m.h==0){r.m=m;r.e=-(1L<<40);return r;}int k;frexp(m.h,&k);double f=ldexp(1,-k);r.m.h=m.h*f;r.m.l=m.l*f;r.e=e+k;return r;}
static xd xadd(xd a,xd b){if(a.e<b.e){xd t=a;a=b;b=t;}long s=a.e-b.e;if(s>400||b.m.h==0)return a;double f=ldexp(1,-(int)s);dd q={b.m.h*f,b.m.l*f};return xnorm(add(a.m,q),a.e);}
static xd xneg(xd a){a.m=neg(a.m);return a;}
static xd xhalf(xd a){a.e--;return a;}
static dd xratio(xd a,xd b){dd r=dvd(a.m,b.m);long s=a.e-b.e;if(s<-1000)return mk(0);double f=ldexp(1,(int)s);r.h*=f;r.l*=f;return r;}
static xd xmul(xd a,xd b){return xnorm(mulr(a.m,b.m),a.e+b.e);}
static xd xzero(void){xd r={{0,0},-(1L<<40)};return r;}
static xd trpow(dd*M,int N,int L){ /* Tr M^L */
  dd*T=malloc(sizeof(dd)*N*N),*P=malloc(sizeof(dd)*N*N),*R=malloc(sizeof(dd)*N*N);memcpy(P,M,sizeof(dd)*N*N);int haveR=0;long eP=0,eR=0;dd s=mk(0);long e;
  eP=rescale(P,N);
  while(1){
    if(L==1){ if(!haveR){for(int i=0;i<N;i++)s=add(s,P[i*N+i]);e=eP;} else {for(int i=0;i<N;i++)for(int j=0;j<N;j++)s=add(s,mulr(R[i*N+j],P[j*N+i]));e=eP+eR;} break;}
    if(L==2&&!haveR){for(int i=0;i<N;i++)for(int j=0;j<N;j++)s=add(s,mulr(P[i*N+j],P[j*N+i]));e=2*eP;break;}
    if(L&1){ if(!haveR){memcpy(R,P,sizeof(dd)*N*N);haveR=1;eR=eP;} else {matmul(R,P,T,N);dd*x=R;R=T;T=x;eR+=eP;eR+=rescale(R,N);} L--; }
    matmul(P,P,T,N);dd*x=P;P=T;T=x;L/=2;eP=2*eP;eP+=rescale(P,N);
  }
  free(P);free(T);free(R);return xnorm(s,e);}
static void traces(int mu,const int*n,xd*Z,xd*Zt,xd*O,int needtw){
  SL t;slice(&t,mu,n);int N=1<<t.r; dd kap[24][2];
  for(int l=0;l<t.L;l++){dd e=ddexp(-2*b[mu][t.dir[l/t.Vs]]);kap[l][0]=mk(1);kap[l][1]=ddsqrt(dvd(sub(mk(1),e),add(mk(1),e)));}
  dd*M=malloc(sizeof(dd)*N*N);dd*sq=malloc(sizeof(dd)*N);
  /* e^{-V} as convolution on boundary coordinates: vector f with (e^{-V})_{ij}=f[i^j] */
  dd*f=malloc(sizeof(dd)*N); xd z[2]={xzero(),xzero()},o=xzero();
  int a1=-1;for(int a=0;a<t.ds;a++)if(mu<2&&t.dir[a]==1-mu)a1=a;
  for(int tw=0;tw<=(needtw&&mu>=2);tw++){
    for(int i=0;i<N;i++)f[i]=mk(0);f[0]=mk(1);
    for(int k=0;k<t.np;k++){dd e=ddexp(-2*t.pb[k]);dd A=mk(1),B=dvd(sub(mk(1),e),add(mk(1),e));if(tw&&t.ptw[k])B=neg(B);
       unsigned c=coordOf(&t,t.bmask[k]); if(!c){dd s=add(A,B);for(int i=0;i<N;i++)f[i]=mulr(f[i],s);continue;}
       for(int i=0;i<N;i++){int j=i^c;if(j>i){dd u=f[i],v=f[j];f[i]=add(mulr(A,u),mulr(B,v));f[j]=add(mulr(A,v),mulr(B,u));}}}
    for(int s=0;s<t.nsec;s++){
      for(int i=0;i<N;i++){unsigned m=t.hom[s];for(int k=0;k<t.r;k++)if(i>>k&1)m^=t.basis[k];dd w=mk(1);for(int l=0;l<t.L;l++)w=mulr(w,kap[l][m>>l&1]);sq[i]=w;}
      for(int i=0;i<N;i++)for(int j=0;j<N;j++)M[i*N+j]=mulr(mulr(sq[i],f[i^j]),sq[j]);
      xd x=trpow(M,N,n[mu]); z[tw]=xadd(z[tw],x);
      if(mu<2){ /* flux through the cross-section x_other=0 : parity of links in direction 'other' at coordinate 0 */
        int p=0;for(int y=0;y<t.Vs;y++)if(scoord(&t,y,a1)==0)p^=(t.hom[s]>>(a1*t.Vs+y))&1; if(p)o=xadd(o,x);}
    }
  }
  *Z=z[0]; if(mu<2){xd t2=o;t2.e++;*O=o;*Zt=xadd(z[0],xneg(t2));} else {*Zt=z[1];*O=xhalf(xadd(z[0],xneg(z[1])));}
  free(M);free(sq);free(f);}
/* ---------------- cache ---------------- */
typedef struct{int n[4];int has;xd Z,O,Zt;int hasO;}Ent; static Ent cache[20000];static int nc=0;
static int VSMAX=8;
static int slicevol(int mu,const int*n){int v=1;for(int i=0;i<d;i++)if(i!=mu)v*=n[i];return v;}
static Ent*get(const int*n,int needO){
  for(int i=0;i<nc;i++)if(!memcmp(cache[i].n,n,sizeof(int)*4)){if(!needO||cache[i].hasO)return cache[i].has?&cache[i]:NULL;}
  int best=-1,bv=1<<30;for(int mu=0;mu<d;mu++){int v=slicevol(mu,n);if(needO&&mu<2&&v<=VSMAX)v-=0; if(v<bv){bv=v;best=mu;}}
  /* prefer direction 0/1 for O (no cancellation) */
  if(needO){for(int mu=0;mu<2;mu++)if(slicevol(mu,n)<=VSMAX){best=mu;bv=slicevol(mu,n);break;}}
  Ent*e=&cache[nc++];memcpy(e->n,n,sizeof(int)*4);e->has=0;e->hasO=0; if(bv>VSMAX)return NULL;
  xd Z,Zt,O;traces(best,n,&Z,&Zt,&O,needO);e->Z=Z;e->has=1;if(needO||best<2){e->O=O;e->Zt=Zt;e->hasO=1;}return e;}
static int base[4];
static void boxof(const int*a,int*n){for(int i=0;i<4;i++)n[i]=i<d?base[i]<<a[i]:1;}
static double NAN_=-1;
static double D(int i,const int*a){int n[4],m[4];boxof(a,n);memcpy(m,n,sizeof m);m[i]*=2;Ent*p=get(n,0);if(!p)return NAN_;xd z=p->Z;Ent*q=get(m,0);if(!q)return NAN_;
  dd r=xratio(xmul(z,z),q->Z);double v=ddlog1p(sub(r,mk(1)));return v<0&&v>-1e-25?0:v;}
static double Of(const int*a){int n[4];boxof(a,n);Ent*p=get(n,1);if(!p)return NAN_;return xratio(p->O,p->Z).h;}
static double Gf(const int*a){int n[4];boxof(a,n);Ent*p=get(n,1);if(!p)return NAN_;
  dd r=xratio(p->Zt,p->Z); if(r.h<1e-24)return NAN_; /* not resolved in double-double */
  dd x=mulr(mk(-2),xratio(p->O,p->Z)); return r.h>0.5?-ddlog1p(x):-(log(r.h)+r.l/r.h);}
static double eps(void){double e=0;for(int i=0;i<d;i++){int a[4];for(int j=0;j<4;j++)a[j]=(j==i)?0:1;double v=D(i,a);if(v<0&&v!=NAN_)printf("NEG d %g\n",v);if(v==NAN_)return -1;if(v>e)e=v;}return e;}
static long nchk=0,nbad=0;static double worst[40];static char wname[40][24];static int nw=0;static char wwhere[40][64];
static void chk(const char*name,double lhs,double rhs,const int*a,int i,int j){nchk++;double r=rhs>1e-22?lhs/rhs:(lhs<=1e-22?0:1e9);
  int k;for(k=0;k<nw;k++)if(!strcmp(wname[k],name))break;if(k==nw){strcpy(wname[nw],name);worst[nw++]=0;}
  if(r>worst[k]){worst[k]=r;sprintf(wwhere[k],"[%d,%d;%d%s%.0d] i=%d j=%d",a[0],a[1],a[2],d==4?",":"",d==4?a[3]:0,i,j);}
  if(lhs>rhs*(1+1e-9)+1e-28){nbad++;printf("  VIOLATION %s: lhs=%.12g rhs=%.12g at [%d,%d;%d,%d] i=%d j=%d couplings %.4f %.4f %.4f\n",name,lhs,rhs,a[0],a[1],a[2],a[3],i,j,b[0][1],b[0][2],b[1][2]);}}
static void up(const int*a,int i,int k,int*r){memcpy(r,a,sizeof(int)*4);r[i]+=k;}
/* all general lemmas on all accessible boxes with exponents <= M_i */
static void lemmas(int M){int a[4]={0,0,0,0},r[4],s[4];
  for(a[0]=0;a[0]<=M;a[0]++)for(a[1]=0;a[1]<=M;a[1]++)for(a[2]=0;a[2]<=M+1;a[2]++)for(a[3]=0;a[3]<=(d==4?M:0);a[3]++){
    double di[4];for(int i=0;i<d;i++)di[i]=D(i,a);
    for(int i=0;i<d;i++){if(di[i]==NAN_)continue;chk("d_i>=0",di[i]<0?1:0,0.5,a,i,0);
      up(a,i,1,r);double e=D(i,r);if(e!=NAN_){chk("(Cb) d_i(E_i)<=d_i",e,di[i],a,i,0);if(di[i]<=.1)chk("1.2(c)",e,.6*di[i]*di[i],a,i,0);}
      for(int j=0;j<d;j++)if(j!=i){up(a,j,1,s);double x=D(i,s),y=D(j,r);if(x!=NAN_&&y!=NAN_)chk("1.3",x,2*di[i]+y,a,i,j);}}
    double o=Of(a);if(o==NAN_)continue; double g=Gf(a); if(g!=NAN_){chk("o<=g/2",o,g/2,a,0,0);if(o<=.08)chk("g<=2.2o",g,2.2*o,a,0,0);}chk("o<1/2",o,.5,a,0,0);
    for(int i=0;i<2;i++){if(di[i]!=NAN_&&di[i]<=.1)chk("C1b+1.2b",o,.54*di[i],a,i,0);
      up(a,i,1,r);double oo=Of(r);if(oo!=NAN_&&di[i]!=NAN_)chk("C1c",oo,o*o*exp(di[i]),a,i,0);}
    for(int i=2;i<d;i++){up(a,i,1,r);up(a,i,2,s);double g1=Gf(r),g2=Gf(s);if(g1!=NAN_&&g2!=NAN_&&di[i]!=NAN_)chk("C1d",g2,3*g1+di[i],a,i,0);}
  }}
static double qpow(double q,int p){return pow(q,pow(2,p));}
static double c4worst=0;static char c4where[128];
static void claims(int Ks,int M,double q){
  int a[4];int nt=d-2;
  for(int sw=0;sw<2;sw++){int A=sw,Bd=1-sw; /* k in direction A, m in direction Bd */
   for(int k=1;k<=M;k++){
    for(int m=k-1;m<=M;m++)for(int i=0;i<d;i++)if(i!=A){for(int j=0;j<4;j++)a[j]=j<d?m+1:0;a[A]=k;a[i]=m;double v=D(i,a);if(v!=NAN_)chk(m==k-1?"C3a m=k-1":"C3a m>=k",v,(m==k-1?.02:.004)*qpow(q,m),a,i,0);}
    for(int m=k;m<=M;m++)for(int p=m-1;p<=k+m+2;p++)for(int i=2;i<d;i++){for(int j=0;j<4;j++)a[j]=j<d?p+1:0;a[A]=k;a[Bd]=m;a[i]=p;double v=D(i,a);if(v!=NAN_)chk(p==m-1?"C3b p=m-1":"C3b p>=m",v,(p==m-1?.02:.001)*qpow(q,p),a,i,0);}
    for(int m=(k-1>1?k-1:1);m<=M;m++)for(int p=m+1;p<=k+m+3;p++){for(int j=0;j<4;j++)a[j]=j<d?p:0;a[A]=k;a[Bd]=m;double v=D(Bd,a);if(v!=NAN_)chk(m==k-1?"C3c m=k-1":"C3c m>=k",v,(m>=k?.0041:.0201)*pow(4,p-m-1)*qpow(q,m),a,Bd,0);}
   }}
  for(int k=1;k<Ks;k++)for(int m=1;k+m<=Ks;m++)for(int p=(k>m?k:m);p<=k+m+1;p++){for(int j=0;j<4;j++)a[j]=j<d?p:0;a[0]=k;a[1]=m;double o=Of(a);if(o==NAN_)continue;
     double c=.01*qpow(q,k+m-1);chk("C4",o,c,a,0,0);if(o/c>c4worst){c4worst=o/c;sprintf(c4where,"n=(%d,%d,%d%s%.0d) [%d,%d;%d] b01=%.4f b02=%.4f b12=%.4f q=%.4f o=%.3e claim=%.3e",base[0],base[1],base[2],d==4?",":"",d==4?base[3]:0,k,m,p,b[0][1],b[0][2],b[1][2],q,o,c);}}
  (void)nt;}
/* ---- d=4 theory with couplings only on (0,1),(0,2),(1,2): product over x_3 of 3D theories ---- */
static int n3f=1;
static double D4(int i,const int*a){if(i==3)return 0;int c[4]={a[0],a[1],a[2],0};double v=D(i,c);return v==NAN_?NAN_:v*n3f*(1<<a[3]);}
static double G4(const int*a){int c[4]={a[0],a[1],a[2],0};double v=Gf(c);return v==NAN_?NAN_:v*n3f*(1<<a[3]);}
static double O4(const int*a){double g=G4(a);return g==NAN_?NAN_:-expm1(-g)/2;}
static double eps4(void){double e=0;for(int i=0;i<4;i++){int a[4];for(int j=0;j<4;j++)a[j]=(j==i)?0:1;double v=D4(i,a);if(v>e)e=v;}return e;}
static void claims4(int Ks,int M,double q){int a[4];
  for(int sw=0;sw<2;sw++){int A=sw,Bd=1-sw;for(int k=1;k<=M;k++){
    for(int m=k-1;m<=M;m++)for(int i=0;i<4;i++)if(i!=A){for(int j=0;j<4;j++)a[j]=m+1;a[A]=k;a[i]=m;double v=D4(i,a);if(v!=NAN_)chk(m==k-1?"4:C3a m=k-1":"4:C3a m>=k",v,(m==k-1?.02:.004)*qpow(q,m),a,i,0);}
    for(int m=k;m<=M;m++)for(int p=m-1;p<=k+m+2;p++)for(int i=2;i<4;i++){a[2]=a[3]=p+1;a[A]=k;a[Bd]=m;a[i]=p;double v=D4(i,a);if(v!=NAN_)chk(p==m-1?"4:C3b p=m-1":"4:C3b p>=m",v,(p==m-1?.02:.001)*qpow(q,p),a,i,0);}
    for(int m=(k-1>1?k-1:1);m<=M;m++)for(int p=m+1;p<=k+m+3;p++){a[2]=a[3]=p;a[A]=k;a[Bd]=m;double v=D4(Bd,a);if(v!=NAN_)chk(m==k-1?"4:C3c m=k-1":"4:C3c m>=k",v,(m>=k?.0041:.0201)*pow(4,p-m-1)*qpow(q,m),a,Bd,0);}}}
  for(int k=1;k<Ks;k++)for(int m=1;k+m<=Ks;m++)for(int p=(k>m?k:m);p<=k+m+1;p++){a[2]=a[3]=p;a[0]=k;a[1]=m;double o=O4(a);if(o==NAN_)continue;double c=.01*qpow(q,k+m-1);char nm[20];sprintf(nm,"4:C4 k+m=%d",k+m);chk(nm,o,c,a,0,0);}
  /* C.1(c),(d) and 1.3 in d=4 */
  for(a[0]=0;a[0]<=M-1;a[0]++)for(a[1]=0;a[1]<=M-1;a[1]++)for(a[2]=0;a[2]<=M;a[2]++)for(a[3]=0;a[3]<=M;a[3]++){int r[4],t[4];double o=O4(a);if(o==NAN_)continue;
    for(int i=0;i<2;i++){up(a,i,1,r);double oo=O4(r),dd=D4(i,a);if(oo!=NAN_&&dd!=NAN_)chk("4:C1c",oo,o*o*exp(dd),a,i,0);if(dd!=NAN_&&dd<=.1)chk("4:C1b",o,.54*dd,a,i,0);}
    for(int i=2;i<4;i++){up(a,i,1,r);up(a,i,2,t);double g1=G4(r),g2=G4(t),dd=D4(i,a);if(g1!=NAN_&&g2!=NAN_&&dd!=NAN_)chk("4:C1d",g2,3*g1+dd,a,i,0);}
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j){up(a,i,1,r);up(a,j,1,t);double x=D4(i,t),y=D4(j,r),z=D4(i,a);if(x!=NAN_&&y!=NAN_&&z!=NAN_)chk("4:1.3",x,2*z+y,a,i,j);}}}
static void setb(double L,double m02,double m12,double T){for(int i=0;i<4;i++)for(int j=0;j<4;j++)b[i][j]=0;b[0][1]=b[1][0]=L;for(int i=2;i<4;i++){b[0][i]=b[i][0]=m02;b[1][i]=b[i][1]=m12;}b[2][3]=b[3][2]=T;nc=0;}
int main(int argc,char**argv){
  int seed=argc>1?atoi(argv[1]):1,nr=argc>2?atoi(argv[2]):6;srand48(seed);
  int mode=argc>3?atoi(argv[3]):3;
  if(mode==9){ d=atoi(argv[4]);int n[4];for(int i=0;i<4;i++)n[i]=atoi(argv[5+i]);int k=9;for(int m=0;m<4;m++)for(int v=m+1;v<4;v++){b[m][v]=b[v][m]=atof(argv[k++]);}
    for(int mu=0;mu<d;mu++){if(slicevol(mu,n)>8)continue;xd Z,Zt,O;traces(mu,n,&Z,&Zt,&O,1);int VV=1;for(int i=0;i<d;i++)VV*=n[i];double pf=1;for(int m=0;m<d;m++)for(int v=m+1;v<d;v++)pf*=pow(.5*(1+exp(-2*b[m][v])),VV);printf("%d %.17g %.17g %.17g\n",mu,pf*ldexp(Z.m.h,(int)Z.e),pf*ldexp(Zt.m.h,(int)Zt.e),pf*ldexp(O.m.h,(int)O.e));}return 0;}
  if(mode==5){ d=3; int bases[][4]={{1,1,1,1},{1,1,2,1},{1,1,1,3},{2,1,1,1}};
    for(int bi=0;bi<4;bi++){for(int i=0;i<3;i++)base[i]=bases[bi][i];base[3]=1;n3f=bases[bi][3];
      for(int r=0;r<nr;r++){double x=drand48(),y=drand48(),z=drand48();if(r==0)x=y=z=1;if(r==1){x=1;y=z=0;}if(r==2){x=.2;y=z=1;}
        double target=(r%3==2)?1e-2*pow(10,-2*drand48()):1e-2*(1-1e-9);double lo=0,hi=3;for(int it=0;it<60;it++){double mi=.5*(lo+hi);setb(mi*x,mi*y,mi*z,0);if(eps4()<=target)lo=mi;else hi=mi;}
        setb(lo*x,lo*y,lo*z,0);double e=eps4();claims4(3,3,50*e);}
      printf("d=4 product theory, base (%d,%d,%d,%d): checks %ld violations %ld\n",base[0],base[1],base[2],n3f,nchk,nbad);fflush(stdout);}
    printf("largest lhs/rhs per inequality:\n");for(int k=0;k<nw;k++)printf("   %-20s %.6g   at %s\n",wname[k],worst[k],wwhere[k]);return 0;}
  if(mode==3){ d=3;
    int bases[][3]={{1,1,1},{1,1,2},{1,1,3},{2,1,1},{1,2,1},{1,1,4}};
    for(int bi=0;bi<6;bi++){for(int i=0;i<3;i++)base[i]=bases[bi][i];base[3]=1;
      /* (A) general lemmas at arbitrary couplings */
      for(int r=0;r<nr;r++){double s=pow(10,-1.5+2*drand48());setb(s*drand48(),s*drand48(),s*drand48(),0);lemmas(3);}
      printf("d=3 base (%d,%d,%d): general lemmas done, checks %ld, violations %ld\n",base[0],base[1],base[2],nchk,nbad);fflush(stdout);
      /* (B) couplings with eps(n)=target; then C.3, C.4 with q=50 eps */
      for(int r=0;r<nr;r++){double x=drand48(),y=drand48(),z=drand48();if(r==0)x=y=z=1;if(r==1){x=1;y=z=0;}if(r==2){x=1;y=z=.2;}if(r==3){x=.3;y=z=1;}
        double target=(r%3==2)?1e-2*pow(10,-3*drand48()):1e-2*(1-1e-9);double lo=0,hi=3;
        for(int it=0;it<60;it++){double mi=.5*(lo+hi);setb(mi*x,mi*y,mi*z,0);if(eps()<=target)lo=mi;else hi=mi;}
        setb(lo*x,lo*y,lo*z,0);double e=eps();claims(3,3,50*e);lemmas(2);
      }
      printf("   C.3/C.4 with q=50 eps(n) done: checks %ld, violations %ld; worst o/claim so far %.3g at %s\n",nchk,nbad,c4worst,c4where);fflush(stdout);
    }
  } else { d=4; VSMAX=4;
    int bases[][4]={{1,1,1,1},{1,1,1,2},{1,1,2,1},{2,1,1,1},{1,2,1,1}};
    for(int bi=0;bi<5;bi++){for(int i=0;i<4;i++)base[i]=bases[bi][i];
      for(int r=0;r<nr;r++){double s=pow(10,-1.5+2*drand48());setb(s*drand48(),s*drand48(),s*drand48(),s*drand48());b[0][3]=b[3][0]=s*drand48();b[1][3]=b[3][1]=s*drand48();lemmas(2);}
      printf("d=4 base (%d,%d,%d,%d): general lemmas done, checks %ld, violations %ld\n",base[0],base[1],base[2],base[3],nchk,nbad);fflush(stdout);}
  }
  printf("largest lhs/rhs per inequality:\n");for(int k=0;k<nw;k++)printf("   %-20s %.6g   at %s\n",wname[k],worst[k],wwhere[k]);
  printf("checks %ld  violations %ld\n",nchk,nbad);
}
