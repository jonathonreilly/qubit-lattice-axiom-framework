/* End to end test of Prop. C.4 and Theorem 6 (b) in exact Z_2 gauge theory, d=3, three independent couplings.
   Slices A x B with A*B <= 8; gauge orbits <-> 2^(AB+1) representatives (spanning tree links = 0).
   T(u,u') = e^{-V(u)/2} F(u^u') e^{-V(u')/2}, F(u) = sum_g w(u + dg).                                            */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double bb[3][3];static double rnd(void){return rand()/(RAND_MAX+1.0);}
typedef struct{int A,B,D;double*T;}Op;
static int LA(int A,int B,int x,int y){return ((y%B+B)%B)*A+((x%A+A)%A);}         /* link along first slice direction */
static int LB(int A,int B,int x,int y){return A*B+((y%B+B)%B)*A+((x%A+A)%A);}     /* second */
static int freebits(int A,int B,int*f){int k=0;for(int y=0;y<B;y++)f[k++]=LA(A,B,A-1,y);for(int y=0;y<B;y++)for(int x=0;x<A;x++)if(x||y==B-1)f[k++]=LB(A,B,x,y);return k;}
static unsigned expand(int s,const int*f,int k){unsigned u=0;for(int i=0;i<k;i++)if(s>>i&1)u|=1u<<f[i];return u;}
static double V(int A,int B,unsigned u,double bs,int tw){double e=0;for(int y=0;y<B;y++)for(int x=0;x<A;x++){int p=(u>>LA(A,B,x,y)&1)^(u>>LB(A,B,x+1,y)&1)^(u>>LA(A,B,x,y+1)&1)^(u>>LB(A,B,x,y)&1);if(tw&&!x&&!y)p^=1;e+=2*bs*p;}return e;}
/* direction i, first slice direction p, second q; charge pair at (0,0),(R,0) if R>0; tw: twisted slice plaquette */
static double*build(int i,int p,int q,int A,int B,int tw,int R,int*Dp){int f[32];int k=freebits(A,B,f);int D=1<<k;*Dp=D;double bp=bb[i][p],bq=bb[i][q],bs=bb[p][q];
 double*F=malloc(8*D),*E=malloc(8*D),*T=malloc(sizeof(double)*D*D);int ns=A*B;unsigned ma=(1u<<ns)-1;static unsigned dg[1<<8];
 for(int g=0;g<(1<<ns);g++){unsigned u=0;for(int y=0;y<B;y++)for(int x=0;x<A;x++){int a=g>>LA(A,B,x,y)&1;if(a^(g>>LA(A,B,x+1,y)&1))u|=1u<<LA(A,B,x,y);if(a^(g>>LA(A,B,x,y+1)&1))u|=1u<<LB(A,B,x,y);}dg[g]=u;}
 for(int s=0;s<D;s++){unsigned u=expand(s,f,k);E[s]=exp(-0.5*V(A,B,u,bs,tw));double t=0;for(int g=0;g<(1<<ns);g++){unsigned w=u^dg[g];double z=exp(-2*bp*__builtin_popcount(w&ma)-2*bq*__builtin_popcount(w>>ns));if(R&&(((g>>0)^(g>>R))&1))z=-z;t+=z;}F[s]=t*pow(2,-2*ns-1);}
 for(int s=0;s<D;s++)for(int t=0;t<D;t++)T[(long)s*D+t]=E[s]*F[s^t]*E[t];free(F);free(E);return T;}
static double*mul(const double*X,const double*Y,int D){double*R=calloc((long)D*D,8);for(int i=0;i<D;i++)for(int k=0;k<D;k++){double a=X[(long)i*D+k];const double*y=Y+(long)k*D;double*r=R+(long)i*D;for(int j=0;j<D;j++)r[j]+=a*y[j];}return R;}
static double*power(const double*T,int D,int n){double*R=NULL,*P=malloc(sizeof(double)*D*D);memcpy(P,T,sizeof(double)*D*D);while(n){if(n&1){if(!R){R=malloc(sizeof(double)*D*D);memcpy(R,P,sizeof(double)*D*D);}else{double*q=mul(R,P,D);free(R);R=q;}}n>>=1;if(n){double*q=mul(P,P,D);free(P);P=q;}}free(P);return R;}
static double trpow(const double*T,int D,int n){if(n==1){double s=0;for(int i=0;i<D;i++)s+=T[(long)i*D+i];return s;}double*A=power(T,D,n/2),*B=(n&1)?power(T,D,n-n/2):A;double s=0;for(long i=0;i<D;i++)for(long j=0;j<D;j++)s+=A[i*D+j]*B[j*D+i];if(B!=A)free(B);free(A);return s;}
/* partition function, optionally odd part of the twist in plane (0,1) */
static int slice(const int*N,int want){int best=-1,bv=9;for(int i=0;i<3;i++){int v=N[(i+1)%3]*N[(i+2)%3];if(want>=0&&i!=want)continue;if(v<bv){bv=v;best=i;}}return best;}
typedef struct{int N[3];int dir;double lz,o,lam;}Memo;static Memo mem[400];static int nm=0;
static int getbox(const int*N0,int dir,double*lz,double*o,double*lam){int N[3]={N0[0],N0[1],N0[2]};int i=slice(N,dir);if(i<0)return 0;
 for(int m=0;m<nm;m++)if(!memcmp(mem[m].N,N,sizeof N)&&mem[m].dir==i){*lz=mem[m].lz;*o=mem[m].o;if(lam)*lam=mem[m].lam;return 1;}
 int p,q;if(i==0){p=1;q=2;}else if(i==1){p=0;q=2;}else{p=0;q=1;}int A=N[p],B=N[q],D;double*T=build(i,p,q,A,B,0,0,&D);double Z=trpow(T,D,N[i]);double od,la=0;
 if(i<2){int f[32],k=freebits(A,B,f);unsigned mask=0;for(int t=0;t<k;t++)if(t<B)mask|=1u<<t;double*Q=malloc(sizeof(double)*D*D);for(int s=0;s<D;s++)for(int t=0;t<D;t++)Q[(long)s*D+t]=.5*(T[(long)s*D+t]-T[(long)s*D+(t^mask)]);od=trpow(Q,D,N[i])/Z;
   /* top odd eigenvalue over top eigenvalue, by power iteration */ double*v=malloc(8*D),*w=malloc(8*D);double l[2];for(int c=0;c<2;c++){const double*X=c?Q:T;for(int s=0;s<D;s++)v[s]=c?((s&1)?-1:1)*(1+.1*rnd()):1;double n=0;for(int it=0;it<300;it++){n=0;for(int s=0;s<D;s++){double t=0;for(int u=0;u<D;u++)t+=X[(long)s*D+u]*v[u];w[s]=t;n+=t*t;}n=sqrt(n);if(n==0)break;double df=0;for(int s=0;s<D;s++){df+=fabs(w[s]/n-v[s]);v[s]=w[s]/n;}if(df<1e-13)break;}l[c]=n;}la=l[1]/l[0];free(v);free(w);free(Q);}
 else{double*T2=build(i,p,q,A,B,1,0,&D);od=.5*(1-trpow(T2,D,N[i])/Z);free(T2);}
 free(T);*lz=log(Z);*o=od;if(lam)*lam=la;if(nm<400){memcpy(mem[nm].N,N,sizeof N);mem[nm].dir=i;mem[nm].lz=*lz;mem[nm].o=od;mem[nm].lam=la;nm++;}return 1;}
static double lZ(int a,int b,int c){int N[3]={a,b,c};double z,o;if(!getbox(N,-1,&z,&o,NULL)){printf("box too large\n");exit(1);}return z;}
static double loop(const int*N,int T,int R){int i=0;if(N[1]*N[2]>8)return NAN;int D;double*T0=build(0,1,2,N[1],N[2],0,0,&D),*Tc=build(0,1,2,N[1],N[2],0,R,&D);int f[32],k=freebits(N[1],N[2],f);(void)i;
 double*A=power(T0,D,N[0]-T),*B=power(Tc,D,T);double Z=trpow(T0,D,N[0]),s=0;for(int a=0;a<D;a++)for(int b=0;b<D;b++){unsigned u=expand(a,f,k)^expand(b,f,k);int sg=0;for(int x=0;x<R;x++)sg^=u>>LA(N[1],N[2],x,0)&1;s+=(sg?-1:1)*A[(long)b*D+a]*B[(long)a*D+b];}
 free(T0);free(Tc);free(A);free(B);return s/Z;}
int main(int argc,char**argv){int want=atoi(argv[1]);srand(atoi(argv[2]));int bases[][3]={{1,1,1},{1,1,2},{1,2,1},{2,1,1},{2,2,1},{1,1,4},{1,2,2},{2,1,2}};int nb=8;
 long chk=0;int viol=0,pass=0,tried=0;double w[8]={0};double cons=0;int ctrl=0,nctrl=0;long skipped=0;double emax=0;
 while(pass<want&&tried<20000){tried++;double sc=pow(10,-4.3+4.35*rnd());double b01=sc*rnd(),b02=sc*rnd(),b12=sc*rnd();bb[0][1]=bb[1][0]=b01;bb[0][2]=bb[2][0]=b02;bb[1][2]=bb[2][1]=b12;nm=0;int any=0;
  for(int c=0;c<nb;c++){int*n=bases[c];double Z2=lZ(2*n[0],2*n[1],2*n[2]);double e=fmax(2*lZ(n[0],2*n[1],2*n[2])-Z2,fmax(2*lZ(2*n[0],n[1],2*n[2])-Z2,2*lZ(2*n[0],2*n[1],n[2])-Z2));
   if(e>0.01||e<2e-9)continue;any=1;if(e>emax)emax=e;double q=50*e,sig=-log(q)/(2.0*n[0]*n[1]);
   /* C.4: boxes [k,m;p] */
   for(int k=1;k<=3;k++)for(int m=1;m<=3;m++)for(int p=(k>m?k:m);p<=k+m+1;p++){int N[3]={n[0]<<k,n[1]<<m,n[2]<<p};int i=slice(N,-1);if(i<0||N[(i+1)%3]*N[(i+2)%3]>8)continue;double z,o;double bd=0.01*pow(q,pow(2,k+m-1));if(i==2?bd<1e-9:pow(bd,1.0/N[i])<1e-9){skipped++;continue;}getbox(N,-1,&z,&o,NULL);chk++;double r=o/bd;if(r>w[0])w[0]=r;if(r>1+1e-9){viol++;printf("C.4 violated n=%d%d%d k%d m%d p%d r=%g\n",n[0],n[1],n[2],k,m,p,r);}
     if(k+m>=2){nctrl++;if(o>0.01*pow(q,1.5*pow(2,k+m-1)))ctrl++;}}
   /* Theorem 6 (b) on N = 2n and 4n if possible */
   for(int k=1;k<=2;k++){int N[3]={n[0]<<k,n[1]<<k,n[2]<<k};int i=slice(N,-1);if(N[(i+1)%3]*N[(i+2)%3]>8)continue;double z,o,la;getbox(N,-1,&z,&o,NULL);if(i<2?pow(o+1e-300,1.0/N[i])>1e-9:o>1e-9){double g=-log1p(-2*o),b=0.03*exp(-sig*N[0]*N[1]);chk++;w[1]=fmax(w[1],g/b);if(g>b*(1+1e-9)){viol++;printf("twist violated\n");}}
    if(N[1]*N[2]<=8){getbox(N,0,&z,&o,&la);chk++;double b=exp(-sig*N[1]);if(b>1e-10)w[2]=fmax(w[2],la/b);if(b>1e-10&&la>b*(1+1e-6)){viol++;printf("flux energy violated %g %g\n",la,b);}
     for(int T=1;T<=N[0]/2;T++)for(int R=1;R<=N[1]/2;R++){double W=loop(N,T,R);chk++;double b2=3*exp(-sig*T*R);w[3]=fmax(w[3],fabs(W)/b2);if(fabs(W)>b2){viol++;printf("loop violated %d x %d: %g > %g\n",T,R,W,b2);}
        double cr;/* C.5 (b) */ double b3=pow(8,(double)T/N[0])*pow(o,(double)T*R/(N[0]*N[1]));(void)cr;chk++;if(b3>1e-10)w[4]=fmax(w[4],fabs(W)/b3);if(b3>1e-10&&fabs(W)>b3*(1+1e-6)){viol++;printf("C.5b violated\n");}}}}
   /* consistency: same Z and same odd part from different directions */
   {int N[3]={2*n[0],2*n[1],2*n[2]};double z0=0,o0=0;int first=1;for(int i=0;i<3;i++)if(N[(i+1)%3]*N[(i+2)%3]<=8){double z,o;getbox(N,i,&z,&o,NULL);if(first){z0=z;o0=o;first=0;}else{cons=fmax(cons,fabs(z-z0));if(i<2)cons=fmax(cons,fabs(o-o0));}}}
  }
  if(any)pass++;}
 printf("%d coupling triples with a passing box (of %d tried), largest eps used %.5f, %ld checks, %d violations, %ld boxes skipped for precision\n",pass,tried,emax,chk,viol,skipped);
 printf("largest value/bound: C.4 odd part %.3f | twist cost %.3f | flux eigenvalue %.3f | loops on 2^k n %.3f | C.5(b) %.3f ; directions agree to %.1e\n",w[0],w[1],w[2],w[3],w[4],cons);
 printf("control (exponent of C.4 multiplied by 1.5): %d of %d fail\n",ctrl,nctrl);return 0;}
