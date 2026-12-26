// Closure of the rules of the text on a grid of boxes, in log space. Independent of the text's order of steps.
// Rules for d_i[a]:  base d_i(2^p n_i; 2^{p+1} n_j) <= q_p/50 ; R1: d_i(E_i n)<=.6 d_i(n)^2 if d_i<=.1 ; R2: d_i(E_j n)<=2d_i(n)+d_j(E_i n)
// Rules for o,g:     o<=.54 d_0, .54 d_1 (if <=.1) ; o(E_0 n)<=o^2 e^{d_0}; g(E_i^2 n)<=3g(E_i n)+d_i(n) (i>=2); o<=g ; g<=2.2 o if o<=.08
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define P 9      /* exponents 0..P */
#define W (P+1)
#define INF 1e300
static int dim;
static double D[4][W][W][W][W], O[W][W][W][W], G[W][W][W][W];
static double lae(double x,double y){ if(x<y){double t=x;x=y;y=t;} if(y<-1e299) return x; return x+log1p(exp(y-x)); }
static double *dp(int i,int*a){return &D[i][a[0]][a[1]][a[2]][a[3]];}
static double *op(int*a){return &O[a[0]][a[1]][a[2]][a[3]];}
static double *gp(int*a){return &G[a[0]][a[1]][a[2]][a[3]];}
static const double L01=-2.302585092994046; // log .1
static double worst[20]; static char wst[20][200];
static void cmp(int c,double val,double claim,const char*s){ double r=val-claim; if(r>worst[c]){worst[c]=r; snprintf(wst[c],200,"%s",s);} }
int main(int argc,char**argv){
  dim=atoi(argv[1]); double q=atof(argv[2]); double lq=log(q);
  int hi3 = dim==4?P:0;
  int a[4];
  #define ALL for(a[0]=0;a[0]<=P;a[0]++)for(a[1]=0;a[1]<=P;a[1]++)for(a[2]=0;a[2]<=P;a[2]++)for(a[3]=0;a[3]<=hi3;a[3]++)
  ALL{ for(int i=0;i<4;i++)*dp(i,a)=INF; *op(a)=log(0.5); *gp(a)=INF; }
  for(int i=0;i<dim;i++) for(int p=0;p+1<=P;p++){ for(int j=0;j<4;j++)a[j]=(j<dim)?p+1:0; a[i]=p; double v=lq*pow(2,p)-log(50.0); if(v<*dp(i,a))*dp(i,a)=v; }
  int ch=1,it=0;
  while(ch){ ch=0; it++;
    ALL for(int i=0;i<dim;i++){ double best=*dp(i,a);
      if(a[i]>=1){ a[i]--; double x=*dp(i,a); a[i]++; if(x<=L01+1e-12){ double v=log(0.6)+2*x; if(v<best)best=v; } }
      for(int j=0;j<dim;j++) if(j!=i&&a[j]>=1&&a[i]+1<=P){ a[j]--; double x=*dp(i,a); a[i]++; double y=*dp(j,a); a[i]--; a[j]++; if(x<INF/2&&y<INF/2){ double v=lae(log(2)+x,y); if(v<best)best=v; } }
      if(best<*dp(i,a)-1e-13*fabs(*dp(i,a))-1e-15){*dp(i,a)=best;ch=1;} }
  }
  int it1=it; ch=1; it=0;
  while(ch){ ch=0; it++;
    ALL{ double o=*op(a), g=*gp(a);
      for(int i=0;i<2;i++){ double x=*dp(i,a); if(x<=L01+1e-12){ double v=log(0.54)+x; if(v<o)o=v; }
        if(a[i]>=1){ a[i]--; double d=*dp(i,a), oo=*op(a); a[i]++; if(d<INF/2){ double v=2*oo+exp(d); if(v<o)o=v; } } }
      for(int i=2;i<dim;i++) if(a[i]>=2){ a[i]--; double g1=*gp(a); a[i]--; double d=*dp(i,a); a[i]+=2; if(g1<INF/2&&d<INF/2){ double v=lae(log(3)+g1,d); if(v<g)g=v; } }
      if(g<o)o=g;
      if(o<=log(0.08)){ double v=log(2.2)+o; if(v<g)g=v; }
      if(o<*op(a)-1e-13*fabs(*op(a))-1e-15){*op(a)=o;ch=1;} if(g<*gp(a)-1e-13*fabs(*gp(a))-1e-15){*gp(a)=g;ch=1;} }
  }
  for(int c=0;c<20;c++)worst[c]=-INF;
  char s[200]; long cnt[20]={0};
  #define QP(p) (lq*pow(2,(p)))
  // C.3 (a)
  for(int k=1;k<=P;k++)for(int m=k-1;m+1<=P;m++)for(int sw=0;sw<2;sw++)for(int i=1;i<dim;i++){
     for(int j=0;j<4;j++)a[j]=j<dim?m+1:0; a[0]=k;a[i]=m; int ii=i; if(sw){int t=a[0];a[0]=a[1];a[1]=t; if(i==1)ii=0;}
     double v=*dp(ii,a); snprintf(s,200,"k=%d m=%d i=%d sw=%d",k,m,i,sw); int c=(m==k-1)?0:1; cnt[c]++; cmp(c,v,(m==k-1?log(0.02):log(0.004))+QP(m),s); }
  // C.3 (b)
  for(int k=1;k<=P;k++)for(int m=k;m<=P;m++)for(int p=m-1;p+1<=P;p++)for(int sw=0;sw<2;sw++)for(int i=2;i<dim;i++){
     a[0]=k;a[1]=m;a[2]=a[3]=dim==4?p+1:0; if(dim==3)a[3]=0; a[i]=p; if(sw){a[0]=m;a[1]=k;}
     double v=*dp(i,a); snprintf(s,200,"k=%d m=%d p=%d i=%d sw=%d",k,m,p,i,sw); int c=p==m-1?2:p==m?3:4; cnt[c]++; cmp(c,v,(p==m-1?log(0.02):p==m?log(0.001):log(3e-6))+QP(p),s); }
  // C.3 (c)
  for(int k=1;k<=P;k++)for(int m=(k-1>1?k-1:1);m<=P;m++)for(int p=m+1;p<=P-1;p++)for(int sw=0;sw<2;sw++){
     a[0]=k;a[1]=m;a[2]=p;a[3]=dim==4?p:0; int ii=1; if(sw){a[0]=m;a[1]=k;ii=0;}
     double v=*dp(ii,a); snprintf(s,200,"k=%d m=%d p=%d sw=%d",k,m,p,sw); int c=m>=k?5:6; cnt[c]++; cmp(c,v,(m>=k?log(0.0041):log(0.0201))+(p-m-1)*log(4)+QP(m),s); }
  // C.4 and (Ce)
  for(int k=1;k<=P;k++)for(int m=1;m<=P;m++){ int mx=k>m?k:m; for(int p=mx;p<=k+m+1&&p<=P-2;p++){
     a[0]=k;a[1]=m;a[2]=p;a[3]=dim==4?p:0; double v=*op(a); snprintf(s,200,"k=%d m=%d p=%d",k,m,p); cnt[7]++; cmp(7,v,log(0.01)+QP(k+m-1),s);
     if(p<=k+m && k+m>=3){cnt[8]++; cmp(8,v,log(1.2e-4)+QP(k+m-1),s);} }
     if(k==m && 2*k+2<=P-1){ a[0]=a[1]=k;a[2]=2*k+2;a[3]=dim==4?2*k+2:0; double v=*op(a); snprintf(s,200,"k=%d",k); cnt[9]++; cmp(9,v,log(0.036)+QP(2*k-1),s);} }
  const char*nm[]={"C3a m=k-1 (.02)","C3a m>=k (.004)","C3b p=m-1 (.02)","C3b p=m (.001)","C3b p>=m+1 (3e-6)","C3c m>=k (.0041)","C3c m=k-1 (.0201)","C4 (.01)","Cd (1.2e-4)","Ce (.036)"};
  printf("d=%d q=%g  (rounds %d,%d)\n",dim,q,it1,it);
  for(int c=0;c<10;c++) printf("  %-20s cases %5ld  worst log(bound/claim)=%9.5f  ratio=%.5f  at %s %s\n",nm[c],cnt[c],worst[c],exp(worst[c]),wst[c],worst[c]>1e-9?"<<< EXCEEDS":"");
  return 0; }
