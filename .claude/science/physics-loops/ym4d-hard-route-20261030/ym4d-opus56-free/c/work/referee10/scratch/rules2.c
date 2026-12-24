// Independent "proof search": least fixed point of the bounds that follow from
//   base:  d_i(e_i=0; e_j=1) <= eps = q/50
//   A:     d_i(e+1_i) <= .6 d_i(e)^2           if d_i(e)<=.1
//   B:     d_i(e+1_j) <= 2 d_i(e) + d_j(e+1_i)
//   (b)    o(e) <= .54 d_0(e)                  if d_0(e)<=.1
//   (a)    o<=g/2, g<=2.8 o if o<=1/4
//   (c)    o(e+1_0) <= o(e)^2 exp d_0(e), same for direction 1
//   (d)    g(e+2 1_i) <= 4 g(e+1_i)+2 d_i(e), i>=2
// no index of the text is used; afterwards the claims of Lemma C.2 and Prop. C.3 are compared.
// everything in logs. d=3 or 4.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#ifndef L0
#define L0 8
#endif
#ifndef P0
#define P0 14
#endif
static int D, S[4], str[4], N;
static double *U[4], *O, *G;
static double lae(double a,double b){ if(a<b){double t=a;a=b;b=t;} if(isinf(b)&&b<0) return a; if(isinf(a)) return a; return a+log1p(exp(b-a)); }
static int id(const int*e){int s=0;for(int m=0;m<D;m++)s+=e[m]*str[m];return s;}
int main(int argc,char**argv){
  D=atoi(argv[1]); double q=atof(argv[2]);
  S[0]=S[1]=L0;S[2]=P0;S[3]=(D==4)?P0:1;
  N=1;for(int m=0;m<D;m++){str[m]=N;N*=S[m];}
  for(int i=0;i<D;i++){U[i]=malloc(N*sizeof(double));for(int s=0;s<N;s++)U[i][s]=INFINITY;}
  O=malloc(N*sizeof(double));G=malloc(N*sizeof(double));
  for(int s=0;s<N;s++){O[s]=log(0.5);G[s]=INFINITY;}
  for(int i=0;i<D;i++){int e[4];for(int m=0;m<D;m++)e[m]=(m!=i);U[i][id(e)]=log(q/50);}
  int it,ch;
  for(it=0;it<400;it++){ ch=0;
    for(int s=0;s<N;s++){int e[4],t=s;for(int m=0;m<D;m++){e[m]=t%S[m];t/=S[m];}
      for(int i=0;i<D;i++){ double b=U[i][s];
        if(e[i]>=1){double a=U[i][s-str[i]]; if(a<=log(.1)){double c=log(.6)+2*a; if(c<b)b=c;}}
        for(int j=0;j<D;j++) if(j!=i&&e[j]>=1&&e[i]+1<S[i]){ double c=lae(log(2)+U[i][s-str[j]],U[j][s-str[j]+str[i]]); if(c<b)b=c;}
        if(b<U[i][s]-1e-13*fabs(b)){U[i][s]=b;ch=1;}
      }}
    if(!ch)break; }
  fprintf(stderr,"d iterations %d\n",it);
  for(it=0;it<400;it++){ ch=0;
    for(int s=0;s<N;s++){int e[4],t=s;for(int m=0;m<D;m++){e[m]=t%S[m];t/=S[m];}
      double o=O[s],g=G[s];
      if(U[0][s]<=log(.1)&&log(.54)+U[0][s]<o)o=log(.54)+U[0][s];
      for(int i=0;i<2;i++) if(e[i]>=1){double c=2*O[s-str[i]]+exp(U[i][s-str[i]]); if(c<o)o=c;}
      for(int i=2;i<D;i++) if(e[i]>=2){double c=lae(log(4)+G[s-str[i]],log(2)+U[i][s-2*str[i]]); if(c<g)g=c;}
      if(g-log(2)<o)o=g-log(2);
      if(o<=log(.25)&&log(2.8)+o<g)g=log(2.8)+o;
      if(o<O[s]-1e-13*fabs(o)){O[s]=o;ch=1;} if(g<G[s]-1e-13*fabs(g)){G[s]=g;ch=1;}
    } if(!ch)break; }
  fprintf(stderr,"o,g iterations %d\n",it);
  if(argc>3){ int k=atoi(argv[3]),p=atoi(argv[4]); int e[4]={k,k,p,D==4?p:0}; char mode='o'; printf("best path for o(%d,%d;%d): log o=%.4f, -log o/4^k=%.4f\n",k,k,p,O[id(e)],-O[id(e)]/pow(4,k));
    for(int st=0;st<60;st++){ int s=id(e); if(mode=='o'){ double o=O[s]; if(fabs(log(.54)+U[0][s]-o)<1e-9*fabs(o)){printf("  o(%d,%d;%d,%d)=%.3f from (b): .54 d_0, d_0=%.3g\n",e[0],e[1],e[2],e[3],o,exp(U[0][s]));break;} int done=0;
        for(int i=0;i<2&&!done;i++)if(e[i]>=1){double c=2*O[s-str[i]]+exp(U[i][s-str[i]]);if(fabs(c-o)<1e-9*fabs(o)){printf("  o(%d,%d;%d,%d)=%.3f longitudinal dir %d, d=%.3g\n",e[0],e[1],e[2],e[3],o,i,exp(U[i][s-str[i]]));e[i]--;done=1;}}
        if(!done){printf("  o(%d,%d;%d,%d)=%.3f = g/2\n",e[0],e[1],e[2],e[3],o);mode='g';} }
      else { double g=G[s]; if(fabs(log(2.8)+O[s]-g)<1e-9*fabs(g)){printf("  g=2.8 o\n");mode='o';continue;} int done=0; for(int i=2;i<D&&!done;i++)if(e[i]>=2){double c=lae(log(4)+G[s-str[i]],log(2)+U[i][s-2*str[i]]);if(fabs(c-g)<1e-9*fabs(g)){printf("  g(%d,%d;%d,%d)=%.3f transverse dir %d, log 4g=%.3f log 2d=%.3f\n",e[0],e[1],e[2],e[3],g,i,log(4)+G[s-str[i]],log(2)+U[i][s-2*str[i]]);e[i]--;done=1;}} if(!done){printf("lost\n");break;} } }
    return 0;}
  double lq=log(q); int bad=0,cnt=0; double worst=-INFINITY;
#define C(val,claim,...) do{cnt++; double _v=(val),_c=(claim); double r=_v-_c; if(r>worst)worst=r; if(!(_v<=_c+1e-9*fabs(_c))){bad++; if(bad<20){printf("NOT DERIVED: ");printf(__VA_ARGS__);printf("  bound %.6g claim %.6g (logs)\n",_v,_c);}}}while(0)
  for(int k=1;k+1<L0;k++) for(int a=k;a<=k+1;a++) for(int b=k;b<=k+1;b++){
    for(int p=k-1;p+2<P0-1;p++){ double le=log(.081)+pow(2,p)*lq;
      if(D==4){ int e[4]={a,b,p,p+1}; C(U[2][id(e)],le,"d2(%d,%d;%d,%d)",a,b,p,p+1);
        int f[4]={a,b,p+1,p}; C(U[3][id(f)],le,"d3(%d,%d;%d,%d)",a,b,p+1,p);
        int g[4]={a,b,p,p+2}; C(U[2][id(g)],le+log(2.03),"d2(%d,%d;%d,%d)",a,b,p,p+2);
        int h[4]={a,b,p+2,p}; C(U[3][id(h)],le+log(2.03),"d3(%d,%d;%d,%d)",a,b,p+2,p);
        int u[4]={a,b,p+1,p+1}; C(U[2][id(u)],log(.6)+2*le,"d2 diag"); C(U[3][id(u)],log(.6)+2*le,"d3 diag");
      } else { int e[4]={a,b,p,0}; C(U[2][id(e)],le,"d2(%d,%d;%d)",a,b,p); } }
    for(int p=k;p<P0-2;p++){ double cl=log(.025)+(p-k)*log(4)+pow(2,k)*lq;
      if(a==k){int e[4]={k,b,p,D==4?p:0}; C(U[0][id(e)],cl,"d0(%d,%d;%d)",k,b,p);}
      if(b==k){int e[4]={a,k,p,D==4?p:0}; C(U[1][id(e)],cl,"d1(%d,%d;%d)",a,k,p);} }
  }
  printf("d=%d q=%g  Lemma C.2: %d claims, %d not derived, worst log(bound/claim)=%.4f\n",D,q,cnt,bad,worst);
  for(int kap=1;kap<=5;kap++){ double lQ=pow(2,kap)*lq; if(log(65)+lQ>=0)continue;
    for(int j=0;kap+j<L0-1&&kap+1+2*j<P0-1;j++){ int e[4]={kap+j,kap+j,kap+1+2*j,D==4?kap+1+2*j:0};
      if(j==0) printf("  kappa=%d j=0 G0/Q bound %.4f (claim .16)\n",kap,exp(G[id(e)]-lQ));
      else {double cl=-log(8)+pow(4,j-1)*(log(65)+lQ); printf("  kappa=%d j=%d log o(B_j): derived %.4f claim %.4f %s\n",kap,j,O[id(e)],cl,O[id(e)]<=cl?"ok":"NOT DERIVED");} } }
  return 0; }
