/* GUIDE. SU(2) Wilson action on N0 x S^3 (cubic: all four directions used as time), heat bath + over-relaxation.
   Measures the time-summed covariance  C(r) = sum_t Cov(E(t,r),B(0,0)),  E,B = sums of 3 time-like / 3 space-like plaquette deficits at a site.
   usage: stat4d L beta nmeas sweeps_per_meas seed                                                                                              */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double a[4];} Q;
static unsigned long long s[4];
static inline unsigned long long rl(unsigned long long x,int k){return (x<<k)|(x>>(64-k));}
static inline double rn(void){unsigned long long r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return ((r>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q z;z.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 z.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]-x.a[2]*y.a[3]+x.a[3]*y.a[2];z.a[2]=x.a[0]*y.a[2]+x.a[2]*y.a[0]-x.a[3]*y.a[1]+x.a[1]*y.a[3];
 z.a[3]=x.a[0]*y.a[3]+x.a[3]*y.a[0]-x.a[1]*y.a[2]+x.a[2]*y.a[1];return z;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
int L,V;Q*U;int*up,*dn;
static double pl(int x,int m,int n){Q p=mul(mul(U[4*x+m],U[4*up[4*x+m]+n]),mul(dg(U[4*up[4*x+n]+m]),dg(U[4*x+n])));return 1-p.a[0];}
static Q staple(int x,int m){Q r;memset(&r,0,sizeof r);for(int n=0;n<4;n++)if(n!=m){
 Q a=mul(mul(U[4*up[4*x+m]+n],dg(U[4*up[4*x+n]+m])),dg(U[4*x+n]));int y=dn[4*x+n];
 Q b=mul(mul(dg(U[4*up[4*y+m]+n]),dg(U[4*y+m])),U[4*y+n]);for(int i=0;i<4;i++)r.a[i]+=a.a[i]+b.a[i];}return r;}
static void sweep(double beta,int hb){for(int x=0;x<V;x++)for(int m=0;m<4;m++){Q A=staple(x,m);double k=sqrt(A.a[0]*A.a[0]+A.a[1]*A.a[1]+A.a[2]*A.a[2]+A.a[3]*A.a[3]);
 if(k<1e-12)continue;for(int i=0;i<4;i++)A.a[i]/=k;Q R;
 if(hb){double al=beta*k,x0,d;do{double r1=log(rn()),r2=log(rn()),c=cos(2*M_PI*rn());d=-(r1+c*c*r2)/al;x0=1-d;double q=rn();if(q*q<=1-0.5*d)break;}while(1);
  double ct=2*rn()-1,ph=2*M_PI*rn(),sr=sqrt(fmax(0,1-x0*x0)),st=sqrt(1-ct*ct);R.a[0]=x0;R.a[1]=sr*st*cos(ph);R.a[2]=sr*st*sin(ph);R.a[3]=sr*ct;U[4*x+m]=mul(R,dg(A));}
 else{Q Ad=dg(A);U[4*x+m]=mul(mul(Ad,dg(U[4*x+m])),Ad);}
 }}
int main(int c,char**v){L=atoi(v[1]);double beta=atof(v[2]);long nm=atol(v[3]);int ns=atoi(v[4]);unsigned long long sd=atoll(v[5]);
 for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;unsigned long long z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 V=L*L*L*L;U=malloc(4*V*sizeof(Q));up=malloc(4*V*sizeof(int));dn=malloc(4*V*sizeof(int));int st[4]={1,L,L*L,L*L*L};
 for(int x=0;x<V;x++)for(int m=0;m<4;m++){int q=(x/st[m])%L;up[4*x+m]=x+((q+1)%L-q)*st[m];dn[4*x+m]=x+((q+L-1)%L-q)*st[m];Q o={{1,0,0,0}};U[4*x+m]=o;}
 for(int i=0;i<500;i++){sweep(beta,1);sweep(beta,0);}
 double ref=0;int nq=0;for(int i=0;i<2000;i++){sweep(beta,1);sweep(beta,0);if(i%4==0){for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)ref+=pl(x,m,n);nq++;}}ref/=6.0*V*nq;ref*=3*L;
 int V3=L*L*L,nb=50;double*P=malloc(16*V*sizeof(double)),*E=malloc(V3*sizeof(double)),*B=malloc(V3*sizeof(double));
 int nr=(L/2+1)*(L/2+1)*(L/2+1);double*acc=calloc(nb*nr,sizeof(double)),*cnt=calloc(nr,sizeof(double)),*mE=calloc(nb,sizeof(double)),*mB=calloc(nb,sizeof(double));
 for(long it=0;it<nm;it++){int b=it*nb/nm;for(int i=0;i<ns;i++){sweep(beta,1);sweep(beta,0);sweep(beta,0);}
  for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)P[16*x+4*m+n]=P[16*x+4*n+m]=pl(x,m,n);
  for(int d=0;d<4;d++){int o[3],k=0;for(int m=0;m<4;m++)if(m!=d)o[k++]=m;
   for(int i=0;i<V3;i++){int c0=i%L,c1=(i/L)%L,c2=i/L/L;double e=0,bb=0;for(int t=0;t<L;t++){int x=t*st[d]+c0*st[o[0]]+c1*st[o[1]]+c2*st[o[2]];
     e+=P[16*x+4*d+o[0]]+P[16*x+4*d+o[1]]+P[16*x+4*d+o[2]];bb+=P[16*x+4*o[0]+o[1]]+P[16*x+4*o[0]+o[2]]+P[16*x+4*o[1]+o[2]];}E[i]=e-ref;B[i]=bb-ref;}
   double se=0,sb=0;for(int i=0;i<V3;i++){se+=E[i];sb+=B[i];}mE[b]+=se/V3;mB[b]+=sb/V3;
   for(int i=0;i<V3;i++){int a0=i%L,a1=(i/L)%L,a2=i/L/L;for(int j=0;j<V3;j++){int r0=abs(a0-j%L),r1=abs(a1-(j/L)%L),r2=abs(a2-j/L/L);
     if(r0>L-r0)r0=L-r0;if(r1>L-r1)r1=L-r1;if(r2>L-r2)r2=L-r2;int id=r0+(L/2+1)*(r1+(L/2+1)*r2);acc[b*nr+id]+=E[i]*B[j]/V3;if(it==0&&d==0)cnt[id]+=1.0/V3;}}
  }}
 double nn=4.0*(nm/nb);printf("L=%d beta=%g  <1-trU/2>=%.5f  nmeas=%ld\n r (sorted classes)      beta^2 * sum_t Cov(E(t,r),B(0))   err\n",L,beta,(mE[0]/nn+ref)/(3*L),nm);
 double GE=0,GB=0;for(int b=0;b<nb;b++){GE+=mE[b]/nn/nb;GB+=mB[b]/nn/nb;}
 for(int r2=0;r2<=L/2;r2++)for(int r1=r2;r1<=L/2;r1++)for(int r0=r1;r0<=L/2;r0++){double m=0,mm=0;int perm[6][3]={{r0,r1,r2},{r0,r2,r1},{r1,r0,r2},{r1,r2,r0},{r2,r0,r1},{r2,r1,r0}};
  for(int b=0;b<nb;b++){double num=0,den=0;for(int q=0;q<6;q++){int id=perm[q][0]+(L/2+1)*(perm[q][1]+(L/2+1)*perm[q][2]);num+=acc[b*nr+id]/nn;den+=cnt[id];}
   double val=(num/den-GE*GB)/L; /* GE common mean */ m+=val/nb;mm+=val*val/nb;}
  printf(" (%d,%d,%d)  %+.6e  %.1e\n",r0,r1,r2,beta*beta*m,beta*beta*sqrt((mm-m*m)/(nb-1)));}
 return 0;}
