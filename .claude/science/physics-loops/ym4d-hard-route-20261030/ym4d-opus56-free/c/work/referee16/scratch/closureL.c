// C.7(c): side L=lam*2^k n_0 in direction 0, 1<=lam<2. First the dyadic closure (as closure.c), then (Cc)+Hoelder in L, then closure in directions 1..d-1.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define P 9
#define W (P+1)
#define INF 1e300
static int dim;
static double D[4][W][W][W][W], O[W][W][W][W], G[W][W][W][W];
static double DL[4][W][W][W], OL[W][W][W], GL[W][W][W];
static double lae(double x,double y){ if(x<y){double t=x;x=y;y=t;} if(y<-1e299) return x; return x+log1p(exp(y-x)); }
static double *dp(int i,int*a){return &D[i][a[0]][a[1]][a[2]][a[3]];}
static double *op(int*a){return &O[a[0]][a[1]][a[2]][a[3]];}
static double *gp(int*a){return &G[a[0]][a[1]][a[2]][a[3]];}
static const double L01=-2.302585092994046;
static double worst[20]; static char wst[20][200]; static long cnt[20];
static void cmp(int c,double val,double claim,const char*s){ cnt[c]++; double r=val-claim; if(r>worst[c]){worst[c]=r; snprintf(wst[c],200,"%s",s);} }
int main(int argc,char**argv){
  dim=atoi(argv[1]); double q=atof(argv[2]); double lq=log(q); int hi3=dim==4?P:0; int a[4];
  #define ALL for(a[0]=0;a[0]<=P;a[0]++)for(a[1]=0;a[1]<=P;a[1]++)for(a[2]=0;a[2]<=P;a[2]++)for(a[3]=0;a[3]<=hi3;a[3]++)
  #define QP(p) (lq*pow(2,(p)))
  ALL{ for(int i=0;i<4;i++)*dp(i,a)=INF; *op(a)=log(0.5); *gp(a)=INF; }
  for(int i=0;i<dim;i++) for(int p=0;p+1<=P;p++){ for(int j=0;j<4;j++)a[j]=(j<dim)?p+1:0; a[i]=p; double v=QP(p)-log(50.0); if(v<*dp(i,a))*dp(i,a)=v; }
  int ch=1;
  while(ch){ ch=0; ALL for(int i=0;i<dim;i++){ double best=*dp(i,a);
      if(a[i]>=1){ a[i]--; double x=*dp(i,a); a[i]++; if(x<=L01+1e-12){ double v=log(0.6)+2*x; if(v<best)best=v; } }
      for(int j=0;j<dim;j++) if(j!=i&&a[j]>=1&&a[i]+1<=P){ a[j]--; double x=*dp(i,a); a[i]++; double y=*dp(j,a); a[i]--; a[j]++; if(x<INF/2&&y<INF/2){ double v=lae(log(2)+x,y); if(v<best)best=v; } }
      if(best<*dp(i,a)-1e-13*fabs(*dp(i,a))-1e-15){*dp(i,a)=best;ch=1;} } }
  ch=1; while(ch){ ch=0; ALL{ double o=*op(a), g=*gp(a);
      for(int i=0;i<2;i++){ double x=*dp(i,a); if(x<=L01+1e-12){ double v=log(0.54)+x; if(v<o)o=v; }
        if(a[i]>=1){ a[i]--; double d=*dp(i,a), oo=*op(a); a[i]++; if(d<INF/2){ double v=2*oo+exp(d); if(v<o)o=v; } } }
      for(int i=2;i<dim;i++) if(a[i]>=2){ a[i]--; double g1=*gp(a); a[i]--; double d=*dp(i,a); a[i]+=2; if(g1<INF/2&&d<INF/2){ double v=lae(log(3)+g1,d); if(v<g)g=v; } }
      if(g<o)o=g; if(o<=log(0.08)){ double v=log(2.2)+o; if(v<g)g=v; }
      if(o<*op(a)-1e-13*fabs(*op(a))-1e-15){*op(a)=o;ch=1;} if(g<*gp(a)-1e-13*fabs(*gp(a))-1e-15){*gp(a)=g;ch=1;} } }
  for(int c=0;c<20;c++)worst[c]=-INF;
  double lams[]={1.0,1.05,1.2,1.3333333,1.5,1.7,1.9,1.99,1.999999}; char s[200];
  #define ALB for(b[1]=0;b[1]<=P;b[1]++)for(b[2]=0;b[2]<=P;b[2]++)for(b[3]=0;b[3]<=hi3;b[3]++)
  for(int k=1;k<=4;k++) for(int il=0;il<9;il++){ double lam=lams[il], sfr=lam-1; int b[4]; b[0]=k;
    #define dl(i) DL[i][b[1]][b[2]][b[3]]
    ALB{ OL[b[1]][b[2]][b[3]]=log(0.5); GL[b[1]][b[2]][b[3]]=INF;
      double d0=*dp(0,b); double S0= d0<=L01+1e-12? log(0.54)+d0 : INF;
      for(int i=1;i<dim;i++){ dl(i)=INF; double di=*dp(i,b); if(b[i]+1<=P&&S0<INF/2&&di<INF/2){ b[i]++; double e0=*dp(0,b); b[i]--; if(e0<=L01+1e-12){ dl(i)=lae(log(lam)+lae(di,log(0.54)+e0),log(2)+S0); } } }
      if(S0<INF/2){ double o0=*op(b); b[0]=k+1; double o1=*op(b); b[0]=k; double v=(1-sfr)*o0+sfr*o1+log1p(exp(S0)); if(v<OL[b[1]][b[2]][b[3]])OL[b[1]][b[2]][b[3]]=v; } }
    ch=1; while(ch){ ch=0; ALB for(int i=1;i<dim;i++){ double best=dl(i);
      if(b[i]>=1){ b[i]--; double x=dl(i); b[i]++; if(x<=L01+1e-12){ double v=log(0.6)+2*x; if(v<best)best=v; } }
      for(int j=1;j<dim;j++) if(j!=i&&b[j]>=1&&b[i]+1<=P){ b[j]--; double x=dl(i); b[i]++; double y=dl(j); b[i]--; b[j]++; if(x<INF/2&&y<INF/2){ double v=lae(log(2)+x,y); if(v<best)best=v; } }
      if(best<dl(i)-1e-13*fabs(dl(i))-1e-15){dl(i)=best;ch=1;} } }
    ch=1; while(ch){ ch=0; ALB{ double o=OL[b[1]][b[2]][b[3]],g=GL[b[1]][b[2]][b[3]];
      { double x=dl(1); if(x<=L01+1e-12){ double v=log(0.54)+x; if(v<o)o=v; }
        if(b[1]>=1){ b[1]--; double d=dl(1),oo=OL[b[1]][b[2]][b[3]]; b[1]++; if(d<INF/2){ double v=2*oo+exp(d); if(v<o)o=v; } } }
      for(int i=2;i<dim;i++) if(b[i]>=2){ b[i]--; double g1=GL[b[1]][b[2]][b[3]]; b[i]--; double d=dl(i); b[i]+=2; if(g1<INF/2&&d<INF/2){ double v=lae(log(3)+g1,d); if(v<g)g=v; } }
      if(g<o)o=g; if(o<=log(0.08)){ double v=log(2.2)+o; if(v<g)g=v; }
      if(o<OL[b[1]][b[2]][b[3]]-1e-13*fabs(OL[b[1]][b[2]][b[3]])-1e-15){OL[b[1]][b[2]][b[3]]=o;ch=1;}
      if(g<GL[b[1]][b[2]][b[3]]-1e-13*fabs(GL[b[1]][b[2]][b[3]])-1e-15){GL[b[1]][b[2]][b[3]]=g;ch=1;} } }
    for(int m=k;m+1<=P;m++)for(int i=1;i<dim;i++){ for(int j=1;j<4;j++)b[j]=j<dim?m+1:0; b[i]=m; snprintf(s,200,"k=%d lam=%g m=%d i=%d",k,lam,m,i); cmp(m==k?0:1,dl(i),log(0.035)+QP(m),s); }
    for(int m=k+1;m<=P;m++)for(int p=m-1;p+1<=P;p++)for(int i=2;i<dim;i++){ b[1]=m;b[2]=p+1;b[3]=dim==4?p+1:0;b[i]=p; snprintf(s,200,"k=%d lam=%g m=%d p=%d i=%d",k,lam,m,p,i); cmp(p==m-1?2:p==m?3:4,dl(i),(p==m-1?log(0.035):p==m?log(0.003):log(3e-5))+QP(p),s); }
    for(int m=k;m<=P;m++)for(int p=m+1;p<=P-1;p++){ b[1]=m;b[2]=p;b[3]=dim==4?p:0; snprintf(s,200,"k=%d lam=%g m=%d p=%d",k,lam,m,p); cmp(5,dl(1),log(0.036)+(p-m-1)*log(4)+QP(m),s); }
    for(int m=k;k+m+2<=P-1;m++){ int p=k+m+2; b[1]=m;b[2]=p;b[3]=dim==4?p:0; snprintf(s,200,"k=%d lam=%g m=%d",k,lam,m); cmp(m==k?6:7,OL[b[1]][b[2]][b[3]],log(0.037)+lq*pow(2,m-1+k)*lam,s); }
  }
  const char*nm[]={"xL m=k (.035)","xL m>k (.035)","yL p=m-1 (.035)","yL p=m (.003)","yL p>=m+1 (3e-5)","d1(L,m;p,p) (.036)","Cf m=k (.037)","Cf m>k (.037)"};
  printf("d=%d q=%g\n",dim,q);
  for(int c=0;c<8;c++) printf("  %-20s cases %5ld worst log(bound/claim)=%9.5f ratio=%.5f at %s %s\n",nm[c],cnt[c],worst[c],exp(worst[c]),wst[c],worst[c]>1e-9?"<<< EXCEEDS":"");
  return 0; }
