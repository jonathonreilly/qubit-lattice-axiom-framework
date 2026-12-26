// Brute force vs transfer operator formulas, group Z_N, d=3 or 4, any torus sides (also 1,2,3)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static int N,d,n[4]; static double b[4][4]; static double w[4][4][16];
static unsigned long long SS;static double rnd(void){SS+=0x9E3779B97F4A7C15ULL;unsigned long long z=SS;z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;z^=z>>31;return (z>>11)/9007199254740992.0;}
// ---------- torus with sides s[0..dd-1], generic
static int vol(const int*s,int dd){int v=1;for(int i=0;i<dd;i++)v*=s[i];return v;}
static void co(int x,const int*s,int dd,int*c){for(int i=0;i<dd;i++){c[i]=x%s[i];x/=s[i];}}
static int id(const int*c,const int*s,int dd){int x=0;for(int i=dd-1;i>=0;i--)x=x*s[i]+c[i];return x;}
static int nb(int x,int mu,const int*s,int dd){int c[4];co(x,s,dd,c);c[mu]=(c[mu]+1)%s[mu];return id(c,s,dd);}
int zc; // central element used for the twist: multiply by zc (additive notation)
// brute force
static void brute(double*Z,double*Ztw /*[N]*/,cd*loop,int T,int R,cd*pol,int Rp){
  int V=vol(n,d),L=d*V; int *u=calloc(L,sizeof(int)); int np=0; static int pl[200][4],pm[200],pn[200],tw[200];
  for(int x=0;x<V;x++){int c[4];co(x,n,d,c);for(int m=0;m<d;m++)for(int v=m+1;v<d;v++){
     pl[np][0]=x*d+m;pl[np][1]=nb(x,m,n,d)*d+v;pl[np][2]=nb(x,v,n,d)*d+m;pl[np][3]=x*d+v;pm[np]=m;pn[np]=v;tw[np]=(m==0&&v==1&&c[0]==0&&c[1]==0);np++;}}
  // loop: rectangle at origin, T in dir 0, R in dir 1 : U_1..., orientation: up 1 at t=0, along 0, back
  int lp[64],ls[64],nl=0; {int c[4]={0,0,0,0};
    for(int r=0;r<R;r++){lp[nl]=id(c,n,d)*d+1;ls[nl++]=1;c[1]=(c[1]+1)%n[1];}
    for(int t=0;t<T;t++){lp[nl]=id(c,n,d)*d+0;ls[nl++]=1;c[0]=(c[0]+1)%n[0];}
    for(int r=0;r<R;r++){c[1]=(c[1]+n[1]-1)%n[1];lp[nl]=id(c,n,d)*d+1;ls[nl++]=-1;}
    for(int t=0;t<T;t++){c[0]=(c[0]+n[0]-1)%n[0];lp[nl]=id(c,n,d)*d+0;ls[nl++]=-1;}}
  int q0[8],q1[8];for(int t=0;t<n[0];t++){int c[4]={t,0,0,0};q0[t]=id(c,n,d)*d;c[1]=Rp%n[1];q1[t]=id(c,n,d)*d;}
  double tot=pow(N,L); *Z=0;*loop=0;*pol=0;for(int l=0;l<N;l++)Ztw[l]=0;
  long long cnt=(long long)(tot+0.5);
  for(long long it=0;it<cnt;it++){
    double p=1;int tv[16],nt=0;
    for(int k=0;k<np;k++){int a=(u[pl[k][0]]+u[pl[k][1]]-u[pl[k][2]]-u[pl[k][3]]+2*N)%N; if(tw[k])tv[nt++]=a;else p*=w[pm[k]][pn[k]][a];}
    double p0=1;for(int k=0;k<nt;k++)p0*=w[0][1][tv[k]];
    for(int l=0;l<N;l++){double q=1;for(int k=0;k<nt;k++)q*=w[0][1][(tv[k]+l*zc)%N];Ztw[l]+=p*q;}
    *Z+=p*p0; int s=0;for(int k=0;k<nl;k++)s+=ls[k]*u[lp[k]]; s=((s%N)+N)%N; *loop+=p*p0*cexp(2*M_PI*I*s/N);
    s=0;for(int t=0;t<n[0];t++)s+=u[q0[t]]-u[q1[t]]; s=((s%N)+N)%N;*pol+=p*p0*cexp(2*M_PI*I*s/N);
    for(int k=0;k<L;k++){if(++u[k]<N)break;u[k]=0;}
  }
  *loop/=*Z;*pol/=*Z;*Z/=tot;for(int l=0;l<N;l++)Ztw[l]/=tot;free(u);
}
// ---------- transfer operator in direction i
typedef struct{int D,V,dd,s[4],dir[4];double*T;}TR; // kernel wrt normalized Haar -> matrix = kernel/D
static int ipw(int a,int e){int r=1;while(e--)r*=a;return r;}
static double Vw(const TR*t,const int*u,int l){ // exp(-V) weight; l = twist of plaquettes (0,1) at slice point x0=x1=0
  double p=1;for(int x=0;x<t->V;x++){int c[4];co(x,t->s,t->dd,c);for(int a=0;a<t->dd;a++)for(int e=a+1;e<t->dd;e++){
    int m=t->dir[a],v=t->dir[e];int k=(u[x*t->dd+a]+u[nb(x,a,t->s,t->dd)*t->dd+e]-u[nb(x,e,t->s,t->dd)*t->dd+a]-u[x*t->dd+e]+2*N)%N;
    if(m==0&&v==1&&c[a]==0&&c[e]==0)k=(k+l*zc)%N; p*=w[m][v][k];}}return p;}
// charged projector: charge +1 at site pa, -1 at site pb (pa=pb=-1: neutral): kernel average over g of chi(g_pa g_pb^-1) K(U,gU')
static cd* build(int i,int l,int pa,int pb,TR*t){
  t->dd=0;for(int m=0;m<d;m++)if(m!=i){t->s[t->dd]=n[m];t->dir[t->dd++]=m;}
  t->V=vol(t->s,t->dd);int L=t->V*t->dd;t->D=ipw(N,L);int D=t->D;
  int G=ipw(N,t->V); int*U=malloc(sizeof(int)*D*L);for(int a=0;a<D;a++){int q=a;for(int k=0;k<L;k++){U[a*L+k]=q%N;q/=N;}}
  double*v=malloc(sizeof(double)*D);for(int a=0;a<D;a++)v[a]=sqrt(Vw(t,U+a*L,l));
  // K(U,gU') depends on U-U' and coboundary; precompute kk[delta] complex
  cd*kk=calloc(D,sizeof(cd));int*g=calloc(t->V,sizeof(int));
  int *nbx=malloc(sizeof(int)*L);for(int x=0;x<t->V;x++)for(int a=0;a<t->dd;a++)nbx[x*t->dd+a]=nb(x,a,t->s,t->dd);
  for(int gi=0;gi<G;gi++){int q=gi;for(int x=0;x<t->V;x++){g[x]=q%N;q/=N;}
    int ch=(pa>=0)?(g[pa]-g[pb]+N)%N:0;cd ph=cexp(2*M_PI*I*ch/N);
    for(int a=0;a<D;a++){double p=1;for(int k=0;k<L;k++){int x=k/t->dd,e=k%t->dd;int m=t->dir[e];int lo=m<i?m:i,hi=m<i?i:m;
        // U_k - (g(x)+U'_k-g(x+e)) , delta=U-U'
        int c=(U[a*L+k]-g[x]+g[nbx[k]]+2*N)%N;p*=w[lo][hi][c];}
      kk[a]+=ph*p;}}
  cd*M=malloc(sizeof(cd)*D*(size_t)D);
  for(int a=0;a<D;a++)for(int c=0;c<D;c++){int dl=0,pw=1;for(int k=0;k<L;k++){dl+=pw*((U[a*L+k]-U[c*L+k]+N)%N);pw*=N;}
    M[a*(size_t)D+c]=v[a]*v[c]*kk[dl]/G/D;}
  free(U);free(v);free(kk);free(g);free(nbx);return M;}
static cd*mul(const cd*A,const cd*B,int D){cd*C=calloc((size_t)D*D,sizeof(cd));for(int i=0;i<D;i++)for(int k=0;k<D;k++){cd a=A[i*(size_t)D+k];if(a==0)continue;const cd*bb=B+k*(size_t)D;cd*c=C+i*(size_t)D;for(int j=0;j<D;j++)c[j]+=a*bb[j];}return C;}
static cd*pwr(const cd*A,int m,int D){cd*C=calloc((size_t)D*D,sizeof(cd));for(int i=0;i<D;i++)C[i*(size_t)D+i]=1;for(int k=0;k<m;k++){cd*E=mul(C,A,D);free(C);C=E;}return C;}
static cd tr(const cd*A,int D){cd s=0;for(int i=0;i<D;i++)s+=A[i*(size_t)D+i];return s;}
static double err(cd a,double z){return cabs(a-z)/fabs(z);}
int main(int c,char**v){
  N=atoi(v[1]);d=atoi(v[2]);for(int i=0;i<d;i++)n[i]=atoi(v[3+i]);zc=atoi(v[3+d]);int T=atoi(v[4+d]),R=atoi(v[5+d]);SS=atoi(v[6+d])*1000003ULL;
  for(int m=0;m<d;m++)for(int e=m+1;e<d;e++){double u=rnd();b[m][e]=(u<0.15)?0:2.5*rnd();for(int k=0;k<N;k++)w[m][e][k]=exp(-b[m][e]*(1-cos(2*M_PI*k/N)));}
  double Z,Zt[16];cd lo,po;brute(&Z,Zt,&lo,T,R,&po,R);
  double me=0,mt=0,ml=0,mp=0,mk=0;TR t;
  for(int i=0;i<d;i++){int L=(d-1)*vol(n,d)/n[i];if(pow(N,L)>800)continue;
    cd*M=build(i,0,-1,-1,&t);cd*P=pwr(M,n[i],t.D);double e=err(tr(P,t.D),Z);if(e>me)me=e;
    if(i<2){ // C: multiply links of direction 1-i at slice coordinate x_{1-i}=0
      int L2=t.V*t.dd;for(int l=0;l<N;l++){cd s=0;for(int a=0;a<t.D;a++){int q=a,dl=0,pw=1;for(int k=0;k<L2;k++){int u=q%N;q/=N;int x=k/t.dd,e2=k%t.dd;int cc[4];co(x,t.s,t.dd,cc);
            int pos=(i==0)?0:0; /* slice index of direction 1-i is 0 in both cases */ if(e2==pos&&t.dir[e2]==1-i&&cc[pos]==0)u=(u+l*zc)%N;dl+=pw*u;pw*=N;}
          s+=P[dl*(size_t)t.D+a];} // Tr(P C) up to sign of l
        double e1=err(s,Zt[l]),e2=err(s,Zt[(N-l)%N]);double ee=e1<e2?e1:e2;if(ee>mt)mt=ee;}
      if(i==0&&n[1]>=1){ // loop formula C.5(b)
        int cc[4]={0,0,0,0};int pa=0;cc[0]=R%n[1];int pb=id(cc,t.s,t.dd);TR t2;cd*Mc=build(0,0,pa,pb,&t2);
        cd*A=pwr(M,n[0]-T,t.D),*B=pwr(Mc,T,t.D);
        // M = mult by L(U)=prod U_1(r,0)
        cd*ph=malloc(sizeof(cd)*t.D);for(int a=0;a<t.D;a++){int q=a,s=0;int u[64];for(int k=0;k<L2;k++){u[k]=q%N;q/=N;}int c3[4]={0,0,0,0};for(int r=0;r<R;r++){s+=u[id(c3,t.s,t.dd)*t.dd+0];c3[0]=(c3[0]+1)%t.s[0];}ph[a]=cexp(2*M_PI*I*(s%N)/N);}
        cd s=0;for(int a=0;a<t.D;a++)for(int e2=0;e2<t.D;e2++)s+=A[a*(size_t)t.D+e2]*conj(ph[e2])*B[e2*(size_t)t.D+a]*ph[a];
        s/=Z;double e3=cabs(conj(s)-lo);double e4=cabs(s-lo);ml=e3<e4?e3:e4;
        cd*B2=pwr(Mc,n[0],t.D);cd s2=tr(B2,t.D)/Z;mp=cabs(s2-po)<cabs(conj(s2)-po)?cabs(s2-po):cabs(conj(s2)-po);
        free(A);free(B);free(B2);free(Mc);free(ph);}
      if(i==1&&R<=n[1]){ // c_R = Tr(T1^{n1-R} chi T1^R chi*)
        cd*A=pwr(M,n[1]-R,t.D),*B=pwr(M,R,t.D);cd*ph=malloc(sizeof(cd)*t.D);
        for(int a=0;a<t.D;a++){int q=a,s=0;for(int k=0;k<L2;k++){int u=q%N;q/=N;int cc[4];co(k/t.dd,t.s,t.dd,cc);if(k%t.dd==0){int ok=1;for(int e2=1;e2<t.dd;e2++)if(cc[e2])ok=0;if(ok)s+=u;}}ph[a]=cexp(2*M_PI*I*(s%N)/N);}
        cd s=0;for(int a=0;a<t.D;a++)for(int e2=0;e2<t.D;e2++)s+=A[a*(size_t)t.D+e2]*ph[e2]*B[e2*(size_t)t.D+a]*conj(ph[a]);s/=Z;
        mk=cabs(s-po)<cabs(conj(s)-po)?cabs(s-po):cabs(conj(s)-po);free(A);free(B);free(ph);}
    } else for(int l=0;l<N;l++){TR t2;cd*M2=build(i,l,-1,-1,&t2);cd*P2=pwr(M2,n[i],t2.D);double e2=err(tr(P2,t2.D),Zt[l]);if(e2>mt)mt=e2;free(M2);free(P2);}
    free(M);free(P);}
  printf("Z%d n=",N);for(int i=0;i<d;i++)printf("%d ",n[i]);printf("z=%d T=%d R=%d  relerr: Z %.1e  twist %.1e  loop %.1e  Tr(KP)^n0=dd c_R %.1e  c_R by T1 %.1e | W=%.4f c_R=%.4f o=%.4f\n",zc,T,R,me,mt,ml,mp,mk,creal(lo),creal(po),0.5*(1-Zt[1]/Z));
}
