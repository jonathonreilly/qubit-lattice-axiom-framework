/* Brute-force / transfer-matrix comparison for finite subgroups G of SU(2) containing -1:
   Z2={+-1}, Z4={i^k}, Q8.  w_b(U)=exp(-b(1-tr U/2)).
   Checks on small tori (sides 1,2,...; d=3,4), arbitrary couplings b[mu][nu]:
     Z(n)   = Tr T_mu^{n_mu}                     for every mu
     Z^tw   = Tr T_0^{n_0} C_1 = Tr T_1^{n_1} C_0 = Tr (T_i^tw)^{n_i}, i>=2
     positivity/symmetry of T_mu, T_i^tw (Cholesky-type test through traces is not enough: min eigenvalue by shifted power iteration)
     [T_0,C_1]=0
*/
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXG 8
static int NG, mul[MAXG][MAXG], inv_[MAXG], neg_[MAXG]; static double htr[MAXG];
static void group(int which){
  if(which==2){NG=2; for(int a=0;a<2;a++)for(int b=0;b<2;b++)mul[a][b]=a^b; htr[0]=1;htr[1]=-1; inv_[0]=0;inv_[1]=1; neg_[0]=1;neg_[1]=0;}
  if(which==4){NG=4; for(int a=0;a<4;a++){for(int b=0;b<4;b++)mul[a][b]=(a+b)&3; inv_[a]=(4-a)&3; neg_[a]=(a+2)&3;} htr[0]=1;htr[1]=0;htr[2]=-1;htr[3]=0;}
  if(which==8){NG=8; /* element = s*4... : index 2*q+s, q in {1,i,j,k}, s sign */
    int qm[4][4]={{0,1,2,3},{1,0,3,2},{2,3,0,1},{3,2,1,0}};
    int sg[4][4]={{0,0,0,0},{0,1,0,1},{0,1,1,0},{0,0,1,1}}; /* i*i=-1,i*j=k,i*k=-j; j*i=-k,j*j=-1,j*k=i; k*i=j,k*j=-i,k*k=-1 */
    for(int a=0;a<8;a++)for(int b=0;b<8;b++){int qa=a>>1,qb=b>>1; mul[a][b]=2*qm[qa][qb]+(((a&1)+(b&1)+sg[qa][qb])&1);}
    for(int a=0;a<8;a++){neg_[a]=a^1; htr[a]=(a>>1)?0:((a&1)?-1:1); for(int b=0;b<8;b++)if(mul[a][b]==0)inv_[a]=b;}
    /* associativity check */
    for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++)if(mul[mul[a][b]][c]!=mul[a][mul[b][c]]){printf("not associative\n");exit(1);}
  }
}
static int d; static int n[4]; static double b[4][4];
static double W[4][4][MAXG], Wt[4][4][MAXG];
static void weights(void){for(int m=0;m<d;m++)for(int v=0;v<d;v++)for(int a=0;a<NG;a++){W[m][v][a]=exp(-b[m][v]*(1-htr[a]));Wt[m][v][a]=exp(-b[m][v]*(1+htr[a]));}}

/* ---------- brute force with gauge fixing on a spanning tree ---------- */
static int V;
static int step(int x,int mu){int s=1;for(int i=0;i<mu;i++)s*=n[i];int c=(x/s)%n[mu];return x-c*s+((c+1)%n[mu])*s;}
static int coord(int x,int mu){int s=1;for(int i=0;i<mu;i++)s*=n[i];return (x/s)%n[mu];}
typedef struct{int l1,l2,l3,l4,mu,nu,tw,last;}Pl;
static Pl pl[512]; static int npl;
static int nl; static int val[128]; static int freel[128]; static int nfree;
static int plat[128][64], nplat[128];
static double sumZ,sumT;
static void rec(int depth,double w,double wt){
  if(depth==nfree){sumZ+=w;sumT+=wt;return;}
  int l=freel[depth];
  for(int g=0;g<NG;g++){val[l]=g;double a=w,c=wt;
    for(int k=0;k<nplat[depth];k++){Pl*p=&pl[plat[depth][k]];
      int u=mul[mul[val[p->l1]][val[p->l2]]][inv_[mul[val[p->l4]][val[p->l3]]]];
      /* U1 U2 U3^-1 U4^-1 = U1 U2 (U4 U3)^-1 */
      a*=W[p->mu][p->nu][u]; c*= p->tw? Wt[p->mu][p->nu][u]:W[p->mu][p->nu][u];}
    rec(depth+1,a,c);}
}
static void brute(double*Z,double*Zt){
  V=1;for(int i=0;i<d;i++)V*=n[i]; nl=V*d; npl=0;
  for(int m=0;m<d;m++)for(int v=m+1;v<d;v++)for(int x=0;x<V;x++){Pl p; p.mu=m;p.nu=v;
     p.l1=m*V+x;p.l2=v*V+step(x,m);p.l3=m*V+step(x,v);p.l4=v*V+x; p.tw=(m==0&&v==1&&coord(x,0)==0&&coord(x,1)==0); pl[npl++]=p;}
  int fixed[128]={0}, seen[64]={0}, q[64],h=0,t=0; seen[0]=1;q[t++]=0;
  while(h<t){int x=q[h++];for(int m=0;m<d;m++){int y=step(x,m); if(!seen[y]){seen[y]=1;q[t++]=y;fixed[m*V+x]=1;}
      for(int z=0;z<V;z++)if(step(z,m)==x&&!seen[z]){seen[z]=1;q[t++]=z;fixed[m*V+z]=1;}}}
  nfree=0; int pos[128]; for(int l=0;l<nl;l++){if(fixed[l]){val[l]=0;pos[l]=-1;}else{pos[l]=nfree;freel[nfree++]=l;}}
  memset(nplat,0,sizeof nplat);
  double w0=1,w0t=1;
  for(int k=0;k<npl;k++){Pl*p=&pl[k];int m=pos[p->l1];if(pos[p->l2]>m)m=pos[p->l2];if(pos[p->l3]>m)m=pos[p->l3];if(pos[p->l4]>m)m=pos[p->l4];
     if(m<0){w0*=W[p->mu][p->nu][0];w0t*=p->tw?Wt[p->mu][p->nu][0]:W[p->mu][p->nu][0];} else plat[m][nplat[m]++]=k;}
  sumZ=sumT=0; rec(0,w0,w0t); double N=pow(NG,nfree); *Z=sumZ/N; *Zt=sumT/N;
}
/* ---------- transfer matrix in direction mu, dense ---------- */
typedef struct{int mu,ds,dir[3],ns[3],Vs,L,N;double*T,*Tt;int*perm;}TM;
static int sstep(TM*t,int x,int a){int s=1;for(int i=0;i<a;i++)s*=t->ns[i];int c=(x/s)%t->ns[a];return x-c*s+((c+1)%t->ns[a])*s;}
static int scoord(TM*t,int x,int a){int s=1;for(int i=0;i<a;i++)s*=t->ns[i];return (x/s)%t->ns[a];}
static void dec(TM*t,int s,int*u){for(int l=0;l<t->L;l++){u[l]=s%NG;s/=NG;}}
static int enc(TM*t,int*u){int s=0;for(int l=t->L-1;l>=0;l--)s=s*NG+u[l];return s;}
static double slice(TM*t,int*u,int tw){ /* e^{-V(U)} (or V') */
  double w=1;
  for(int a=0;a<t->ds;a++)for(int c=a+1;c<t->ds;c++)for(int x=0;x<t->Vs;x++){
    int l1=a*t->Vs+x,l2=c*t->Vs+sstep(t,x,a),l3=a*t->Vs+sstep(t,x,c),l4=c*t->Vs+x;
    int g=mul[mul[u[l1]][u[l2]]][inv_[mul[u[l4]][u[l3]]]];
    int istw=tw&&t->dir[a]==0&&t->dir[c]==1&&scoord(t,x,a)==0&&scoord(t,x,c)==0;
    w*=istw?Wt[t->dir[a]][t->dir[c]][g]:W[t->dir[a]][t->dir[c]][g];}
  return w;}
static int build(TM*t,int mu,int maxN){
  t->mu=mu;t->ds=0;t->Vs=1;for(int i=0;i<d;i++)if(i!=mu){t->dir[t->ds]=i;t->ns[t->ds++]=n[i];t->Vs*=n[i];}
  t->L=t->ds*t->Vs; double Nd=pow(NG,t->L); if(Nd>maxN)return 0; t->N=(int)Nd; int N=t->N;
  t->T=malloc(sizeof(double)*N*N); t->Tt=NULL; t->perm=NULL;
  double*e=malloc(sizeof(double)*N),*et=malloc(sizeof(double)*N); int u[24],up[24],ug[24];
  for(int s=0;s<N;s++){dec(t,s,u);e[s]=sqrt(slice(t,u,0));et[s]=sqrt(slice(t,u,1));}
  int NGa=1;for(int i=0;i<t->Vs;i++)NGa*=NG;
  /* kernel avg_g prod w(U_nu(x) (g(x)U'_nu(x)g(x+e_nu)^-1)^-1) */
  int*gp=malloc(sizeof(int)*NGa);
  double*K=malloc(sizeof(double)*N);
  /* K(U,U') depends on U_l U'_l^-1; precompute per link tables on the fly */
  for(int s2=0;s2<N;s2++){dec(t,s2,up);
     for(int g=0;g<NGa;g++){int gg[8],r=g;for(int i=0;i<t->Vs;i++){gg[i]=r%NG;r/=NG;}
        for(int a=0;a<t->ds;a++)for(int x=0;x<t->Vs;x++){int l=a*t->Vs+x;ug[l]=mul[mul[gg[x]][up[l]]][inv_[gg[sstep(t,x,a)]]];}
        gp[g]=enc(t,ug);}
     /* multiplicities */
     for(int s1=0;s1<N;s1++)K[s1]=0;
     /* count orbit points */
     static int *cnt=NULL; static int cn=0; if(cn<N){free(cnt);cnt=calloc(N,sizeof(int));cn=N;}
     int lst=0; static int*list=NULL; static int ln=0; if(ln<NGa){free(list);list=malloc(sizeof(int)*NGa);ln=NGa;}
     for(int g=0;g<NGa;g++){if(cnt[gp[g]]==0)list[lst++]=gp[g];cnt[gp[g]]++;}
     for(int s1=0;s1<N;s1++){dec(t,s1,u);double S=0;
        for(int k=0;k<lst;k++){int q=list[k];int r=q;double w=cnt[q];for(int l=0;l<t->L;l++){int h=r%NG;r/=NG;w*=W[mu][t->dir[l/t->Vs]][mul[u[l]][inv_[h]]];}S+=w;}
        K[s1]=S/NGa;}
     for(int k=0;k<lst;k++)cnt[list[k]]=0;
     for(int s1=0;s1<N;s1++)t->T[(long)s1*N+s2]=K[s1]/N;
  }
  if(mu>=2){t->Tt=malloc(sizeof(double)*N*N);for(int i=0;i<N;i++)for(int j=0;j<N;j++)t->Tt[(long)i*N+j]=t->T[(long)i*N+j]*et[i]*et[j];}
  else{ /* C: sign of links U_other(x*_other, y), y in Y */
    int o=1-mu, a=0; for(int i=0;i<t->ds;i++)if(t->dir[i]==o)a=i;
    t->perm=malloc(sizeof(int)*N);
    for(int s=0;s<N;s++){dec(t,s,u);for(int x=0;x<t->Vs;x++)if(scoord(t,x,a)==0){int l=a*t->Vs+x;u[l]=neg_[u[l]];}t->perm[s]=enc(t,u);}
  }
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)t->T[(long)i*N+j]*=e[i]*e[j];
  free(e);free(et);free(gp);free(K); return 1;
}
static void mm(double*A,double*B,double*C,int N){
  memset(C,0,sizeof(double)*(long)N*N);
  for(int i=0;i<N;i++)for(int k=0;k<N;k++){double a=A[(long)i*N+k];if(a==0)continue;double*c=C+(long)i*N,*q=B+(long)k*N;for(int j=0;j<N;j++)c[j]+=a*q[j];}
}
static double trp(double*A,int N,int m,int*perm){ /* Tr A^m C */
  double*P=malloc(sizeof(double)*(long)N*N),*Q=malloc(sizeof(double)*(long)N*N); memcpy(P,A,sizeof(double)*(long)N*N);
  for(int k=1;k<m;k++){mm(P,A,Q,N);double*t=P;P=Q;Q=t;}
  double s=0;for(int i=0;i<N;i++)s+=P[(long)i*N+(perm?perm[i]:i)]; free(P);free(Q);return s;}
static double mineig(double*A,int N){ /* smallest eigenvalue of symmetric A by power iteration on cI-A, c=max row sum */
  double c=0,asym=0;for(int i=0;i<N;i++){double s=0;for(int j=0;j<N;j++){s+=fabs(A[(long)i*N+j]);double q=fabs(A[(long)i*N+j]-A[(long)j*N+i]);if(q>asym)asym=q;}if(s>c)c=s;}
  if(asym>1e-14)printf("   ASYMMETRY %g\n",asym);
  double*v=malloc(sizeof(double)*N),*w=malloc(sizeof(double)*N);srand(5);for(int i=0;i<N;i++)v[i]=rand()/(double)RAND_MAX-.5;double lam=0;
  for(int it=0;it<400;it++){double nn=0;for(int i=0;i<N;i++){double s=0;for(int j=0;j<N;j++)s+=A[(long)i*N+j]*v[j];w[i]=c*v[i]-s;nn+=w[i]*w[i];}nn=sqrt(nn);double dt=0;for(int i=0;i<N;i++)dt+=w[i]*v[i];lam=dt;for(int i=0;i<N;i++)v[i]=w[i]/nn;}
  free(v);free(w);return c-lam;}
static double maxerr=0, worstmin=0; static long ntests=0;
static double rel(double a,double c){double e=fabs(a-c)/fabs(c);if(e>maxerr)maxerr=e;ntests++;return e;}
int main(int argc,char**argv){
  int seed=argc>1?atoi(argv[1]):1; int big=argc>2?atoi(argv[2]):0; srand48(seed);
  int groups[3]={2,4,8};
  for(int gi=0;gi<3;gi++){group(groups[gi]);
    for(d=3;d<=4;d++){
      int lim= NG==2?(d==3?8:8):(NG==4?(d==3?4:2):(d==3?(big?4:2):2)); /* max volume for brute force */
      for(int cd=0;cd<(d==3?64:256);cd++){int r=cd;V=1;for(int i=0;i<d;i++){n[i]=1+(r&3);r>>=2;V*=n[i];}
        if(V>lim)continue; if(NG==8&&d==4&&V>2)continue;
        for(int rep=0;rep<(V<=2?3:1);rep++){
        for(int m=0;m<d;m++)for(int v=m;v<d;v++)b[m][v]=b[v][m]=(m==v)?0:(rep==2&&drand48()<.3?0:2.5*drand48());
        weights(); double Z,Zt; brute(&Z,&Zt);
        double e1=0; char buf[400]="";
        for(int mu=0;mu<d;mu++){TM t; if(!build(&t,mu,NG==2?512:(NG==4?256:512)))continue;
          double z=trp(t.T,t.N,n[mu],NULL); double a=rel(z,Z); if(a>e1)e1=a;
          double zt= mu<2? trp(t.T,t.N,n[mu],t.perm):trp(t.Tt,t.N,n[mu],NULL); double c=rel(zt,Zt); if(c>e1)e1=c;
          if(mu<2){double cm=0;for(int i=0;i<t.N;i++)for(int j=0;j<t.N;j++){double q=fabs(t.T[(long)t.perm[i]*t.N+t.perm[j]]-t.T[(long)i*t.N+j]);if(q>cm)cm=q;} if(cm>1e-13)printf("   [T,C] != 0: %g\n",cm);}
          double me=mineig(t.T,t.N); if(me<worstmin)worstmin=me; if(t.Tt){me=mineig(t.Tt,t.N);if(me<worstmin)worstmin=me;free(t.Tt);}
          sprintf(buf+strlen(buf)," %d",mu); free(t.T);if(t.perm)free(t.perm);
        }
        if(Zt>Z*(1+1e-12)||Zt<=0)printf("   Z^tw OUT OF RANGE\n");
        if(V>=4||e1>1e-9)printf("G=%d d=%d n=(%d,%d,%d%s%c) Z=%.10g Ztw=%.10g  max rel.err %.1e  directions tested:%s\n",NG,d,n[0],n[1],n[2],d==4?",":"",d==4?'0'+n[3]:' ',Z,Zt,e1,buf);
        }}
    }}
  printf("tests: %ld comparisons, max relative error %.2e, most negative eigenvalue estimate %.2e\n",ntests,maxerr,worstmin);
}
