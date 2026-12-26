// SU(2) on Ls x Ls x T x T, couplings bL (0,1), bM mixed, bT (2,3).  Heat bath + overrelaxation + Swendsen-Wang sign clusters on every sheet
// (sheet = transverse link (xperp,mu) over the (0,1) plane; at bT=0, U_l -> -U_l on the whole sheet is an exact symmetry).
// Order parameter per transverse plaquette p: S_p = mean over the (0,1) plane of W_p = (1/2) tr U_2 U_3 U_2^+ U_3^+.
// usage: z2 Ls T bL bM bT ntherm nmeas nor seed start(0 cold,1 hot) [corr]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{double a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q r;r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;r.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;r.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;r.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline double dot(Q x,Q y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
static int Ls,T,V,N[4],e[4];static Q*G;static int*up,*dn;static double B[4][4];
static inline Q staple(int x,int m){Q t={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){double w=B[m][n];if(w==0)continue;
 Q q=mul(mul(G[4*up[4*x+m]+n],dag(G[4*up[4*x+n]+m])),dag(G[4*x+n]));int y=dn[4*x+n];int ym=up[4*y+m];
 Q r=mul(mul(dag(G[4*ym+n]),dag(G[4*y+m])),G[4*y+n]);
 t.a+=w*(q.a+r.a);t.b+=w*(q.b+r.b);t.c+=w*(q.c+r.c);t.d+=w*(q.d+r.d);}return t;}
static void hb(int x,int m){Q A=staple(x,m);double k=sqrt(dot(A,A));Q Ah={A.a/k,A.b/k,A.c/k,A.d/k};double a0;
 if(k>1.0){for(;;){double r1=-log(U()),r2=-log(U()),c=cos(2*M_PI*U());double d=(r1+r2*c*c)/k;double u=U();if(u*u<=1-0.5*d){a0=1-d;if(a0>=-1)break;}}}
 else{for(;;){double ee=exp(-2*k);a0=1+log(ee+(1-ee)*U())/k;if(U()<=sqrt(1-a0*a0))break;}}
 double st=sqrt(fmax(0,1-a0*a0)),ct=2*U()-1,ph=2*M_PI*U(),sn=sqrt(1-ct*ct);Q v={a0,st*sn*cos(ph),st*sn*sin(ph),st*ct};G[4*x+m]=mul(v,dag(Ah));}
static void orl(int x,int m){Q A=staple(x,m);double k2=dot(A,A);if(k2<1e-30)return;double k=sqrt(k2);Q o={A.a/k,-A.b/k,-A.c/k,-A.d/k};
 Q g=mul(mul(o,dag(G[4*x+m])),o);double n=1/sqrt(dot(g,g));g.a*=n;g.b*=n;g.c*=n;g.d*=n;G[4*x+m]=g;}
static inline double pl(int x,int m,int n){return dot(mul(G[4*x+m],G[4*up[4*x+m]+n]),mul(G[4*x+n],G[4*up[4*x+n]+m]));}
static int*par;static int fnd(int i){while(par[i]!=i){par[i]=par[par[i]];i=par[i];}return i;}
static double*H;
static void sw(int xp,int m){ // sheet (xp,m); xp = site offset with x0=x1=0
 int A=Ls*Ls;for(int i=0;i<A;i++){par[i]=i;H[i]=0;}
 for(int i=0;i<A;i++){int x=xp+i;for(int a=0;a<2;a++){double J=B[a][m]*pl(x,a,m);if(J>0&&U()<1-exp(-2*J)){int j=up[4*x+a]-xp;int r1=fnd(i),r2=fnd(j);if(r1!=r2)par[r1]=r2;}}}
 if(B[2][3]!=0){int n=5-m;for(int i=0;i<A;i++){int x=xp+i;H[fnd(i)]+=B[2][3]*(pl(x,2,3)+pl(dn[4*x+n],2,3));}}
 for(int i=0;i<A;i++)if(par[i]==i){double h=H[i];double p=1/(1+exp(2*h));H[i]=(U()<p)?-1:1;}
 for(int i=0;i<A;i++)if(H[fnd(i)]<0){Q*g=&G[4*(xp+i)+m];g->a=-g->a;g->b=-g->b;g->c=-g->c;g->d=-g->d;}
}
int main(int c,char**v){Ls=atoi(v[1]);T=atoi(v[2]);double bL=atof(v[3]),bM=atof(v[4]),bT=atof(v[5]);int nt=atoi(v[6]),nm=atoi(v[7]),no=atoi(v[8]);uint64_t sd=atoll(v[9]);int hot=atoi(v[10]);int corr=c>11?atoi(v[11]):0;
 for(int i=0;i<4;i++){sd=sd*6364136223846793005ULL+1442695040888963407ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 N[0]=N[1]=Ls;N[2]=N[3]=T;e[0]=1;e[1]=Ls;e[2]=Ls*Ls;e[3]=Ls*Ls*T;V=Ls*Ls*T*T;
 G=malloc(sizeof(Q)*4*V);up=malloc(sizeof(int)*4*V);dn=malloc(sizeof(int)*4*V);par=malloc(sizeof(int)*Ls*Ls);H=malloc(sizeof(double)*Ls*Ls);
 for(int x=0;x<V;x++)for(int m=0;m<4;m++){int cx=(x/e[m])%N[m];up[4*x+m]=x+(((cx+1)%N[m])-cx)*e[m];dn[4*x+m]=x+(((cx+N[m]-1)%N[m])-cx)*e[m];
  Q o={1,0,0,0};if(hot){double q[4],n=0;for(int i=0;i<4;i++){q[i]=sqrt(-2*log(U()))*cos(2*M_PI*U());n+=q[i]*q[i];}n=1/sqrt(n);o.a=q[0]*n;o.b=q[1]*n;o.c=q[2]*n;o.d=q[3]*n;}G[4*x+m]=o;}
 for(int m=0;m<4;m++)for(int n=0;n<4;n++)B[m][n]=bM;B[0][1]=B[1][0]=bL;B[2][3]=B[3][2]=bT;
 int nb=20,P=T*T,A=Ls*Ls;double M1[32]={0},M2[32]={0},M4[32]={0},Ma[32]={0},W[32]={0},E0[32]={0},EM[32]={0};
 double*Cr=calloc((Ls/2+1)*nb,sizeof(double)),*Vb=calloc(nb,sizeof(double));double*sl=malloc(sizeof(double)*Ls*P);
 for(int it=-nt;it<nm;it++){for(int x=0;x<V;x++)for(int m=0;m<4;m++)hb(x,m);
  for(int o=0;o<no;o++)for(int x=0;x<V;x++)for(int m=0;m<4;m++)orl(x,m);
  for(int p=0;p<P;p++)for(int m=2;m<4;m++)sw(p*A,m);
  if(it<0)continue;int b=(int)((long)it*nb/nm);
  double e0=0,em=0;for(int x=0;x<V;x+=1){e0+=pl(x,0,1);em+=pl(x,0,2)+pl(x,1,3);}E0[b]+=e0/V;EM[b]+=em/(2*V);
  double a1=0,a2=0,a4=0,aa=0,w2=0;for(int p=0;p<P;p++){double S=0;for(int t=0;t<Ls;t++){double q=0;for(int k=0;k<Ls;k++){double z=pl(p*A+t+k*Ls,2,3);q+=z;w2+=z*z;}sl[t+Ls*p]=q/Ls;S+=q;}S/=A;a1+=S;a2+=S*S;a4+=S*S*S*S;aa+=fabs(S);}
  M1[b]+=a1/P;M2[b]+=a2/P;M4[b]+=a4/P;Ma[b]+=aa/P;W[b]+=w2/P/A;
  if(corr)for(int d=0;d<=Ls/2;d++){double q=0;for(int p=0;p<P;p++)for(int t=0;t<Ls;t++)q+=sl[t+Ls*p]*sl[(t+d)%Ls+Ls*p];Cr[b*(Ls/2+1)+d]+=q/(P*Ls);}
 }
 double per=(double)nm/nb;
 #define ST(X) ({double m=0,q=0;for(int b=0;b<nb;b++){double z=X;m+=z;q+=z*z;}m/=nb;q/=nb;printf(" %.5f(%.5f)",m,sqrt(fmax(0,q-m*m)/(nb-1)));m;})
 printf("%d %d %g %g %g |",Ls,T,bL,bM,bT);
 ST(M1[b]/per);ST(Ma[b]/per);ST(1-(M4[b]/per)/(3*(M2[b]/per)*(M2[b]/per)));ST(W[b]/per);ST(E0[b]/per);ST(EM[b]/per);ST(A*M2[b]/per);printf("\n");
 if(getenv("HIST")){printf("  hist |S|");for(int b=0;b<nb;b++)printf(" %.3f",Ma[b]/per);printf("\n  hist W2 ");for(int b=0;b<nb;b++)printf(" %.3f",W[b]/per);printf("\n");}
 if(corr){printf("  corr");for(int d=0;d<=Ls/2;d++){double m=0;for(int b=0;b<nb;b++)m+=Cr[b*(Ls/2+1)+d]/per;printf(" %.5f",m/nb);}printf("\n");}
 return 0;}
