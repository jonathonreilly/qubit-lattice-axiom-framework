/* Swendsen-Wang (single-reflection embedding) for 2D nearest-neighbour model
   weight exp(b s.s'), s in a finite set of unit 4-vectors closed under reflections.
   set: 24 (2T), 48 (2O), 120 (2I), or 0 = full O(4) (random reflection) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static u64 S[4];
static inline u64 rotl(u64 x,int k){return (x<<k)|(x>>(64-k));}
static inline u64 nx(void){u64 r=rotl(S[1]*5,7)*9,t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rotl(S[3],45);return r;}
static inline double ud(void){return (nx()>>11)*(1.0/9007199254740992.0);}
static void seed(u64 s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;u64 z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;S[i]=z^(z>>31);}}
static double V[200][4];static int nv=0;
static void addv(double a,double b,double c,double d){double n=sqrt(a*a+b*b+c*c+d*d);a/=n;b/=n;c/=n;d/=n;for(int i=0;i<nv;i++){if(fabs(V[i][0]-a)+fabs(V[i][1]-b)+fabs(V[i][2]-c)+fabs(V[i][3]-d)<1e-9)return;}V[nv][0]=a;V[nv][1]=b;V[nv][2]=c;V[nv][3]=d;nv++;}
static void build(int set){
  for(int i=0;i<4;i++)for(int s=-1;s<=1;s+=2){double v[4]={0,0,0,0};v[i]=s;addv(v[0],v[1],v[2],v[3]);}
  if(set>=24)for(int m=0;m<16;m++)addv(m&1?1:-1,m&2?1:-1,m&4?1:-1,m&8?1:-1);
  if(set==48)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int m=0;m<4;m++){double v[4]={0,0,0,0};v[i]=m&1?1:-1;v[j]=m&2?1:-1;addv(v[0],v[1],v[2],v[3]);}
  if(set==120){double p=(1+sqrt(5))/2;double w[4]={p,1,1/p,0};int perm[24][4];int np=0;
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++){if(a==b||a==c||a==d||b==c||b==d||c==d)continue;int q[4]={a,b,c,d};int inv=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(q[i]>q[j])inv++;if(inv%2==0){memcpy(perm[np++],q,sizeof q);}}
    for(int k=0;k<np;k++)for(int m=0;m<8;m++){double v[4];double x[4]={ (m&1?1:-1)*w[0],(m&2?1:-1)*w[1],(m&4?1:-1)*w[2],0};for(int i=0;i<4;i++)v[perm[k][i]]=x[i];addv(v[0],v[1],v[2],v[3]);}
  }
}
int main(int c,char**a){
  int set=atoi(a[1]);int L=atoi(a[2]);double b=atof(a[3]);long therm=atol(a[4]),meas=atol(a[5]);u64 sd=strtoull(a[6],0,10);int start=c>7?atoi(a[7]):0; /* start 0 cold, 1 hot */
  seed(sd);int V2=L*L;
  if(set)build(set);
  static short refl[200][200];static double dt[200][200];
  if(set){for(int r=0;r<nv;r++)for(int s=0;s<nv;s++){double d=0;for(int k=0;k<4;k++)d+=V[r][k]*V[s][k];dt[r][s]=d;double w[4];for(int k=0;k<4;k++)w[k]=V[s][k]-2*d*V[r][k];int f=-1;for(int t=0;t<nv;t++)if(fabs(V[t][0]-w[0])+fabs(V[t][1]-w[1])+fabs(V[t][2]-w[2])+fabs(V[t][3]-w[3])<1e-9)f=t;if(f<0){fprintf(stderr,"not closed\n");return 1;}refl[r][s]=f;}}
  short*sp=malloc(sizeof(short)*V2);double(*sf)[4]=malloc(sizeof(double)*4*V2);double*pr=malloc(sizeof(double)*V2);int*lab=malloc(sizeof(int)*V2);char*fl=malloc(V2);
  for(int i=0;i<V2;i++){if(set)sp[i]=start?(short)(ud()*nv):0;else{double v[4],n=0;for(int k=0;k<4;k++){v[k]=start?sqrt(-2*log(ud()+1e-300))*cos(6.283185307179586*ud()):(k==0);n+=v[k]*v[k];}n=sqrt(n);for(int k=0;k<4;k++)sf[i][k]=v[k]/n;}}
  int nb=50;double *bE=calloc(nb,8),*bM=calloc(nb,8),*bA=calloc(nb,8),*bM4=calloc(nb,8),*bF=calloc(nb,8);long per=meas/nb;
  long hist[60];memset(hist,0,sizeof hist);
  for(long it=-therm;it<per*nb;it++){
    int r=0;double rv[4];
    if(set){r=(int)(ud()*nv);for(int i=0;i<V2;i++)pr[i]=dt[r][sp[i]];}
    else{double n=0;for(int k=0;k<4;k++){rv[k]=sqrt(-2*log(ud()+1e-300))*cos(6.283185307179586*ud());n+=rv[k]*rv[k];}n=sqrt(n);for(int k=0;k<4;k++)rv[k]/=n;for(int i=0;i<V2;i++){double d=0;for(int k=0;k<4;k++)d+=rv[k]*sf[i][k];pr[i]=d;}}
    for(int i=0;i<V2;i++)lab[i]=i;
    #define FIND(x) ({int _x=(x);while(lab[_x]!=_x){lab[_x]=lab[lab[_x]];_x=lab[_x];}_x;})
    for(int y=0;y<L;y++)for(int x=0;x<L;x++){int i=y*L+x;int j=y*L+(x+1)%L,k=((y+1)%L)*L+x;
      double p=pr[i]*pr[j];if(p>1e-12&&ud()<1-exp(-2*b*p)){int u=FIND(i),v=FIND(j);if(u!=v){if(u<v)lab[v]=u;else lab[u]=v;}}
      p=pr[i]*pr[k];if(p>1e-12&&ud()<1-exp(-2*b*p)){int u=FIND(i),v=FIND(k);if(u!=v){if(u<v)lab[v]=u;else lab[u]=v;}}}
    for(int i=0;i<V2;i++)fl[i]=(char)(nx()>>63);
    for(int i=0;i<V2;i++){int u=FIND(i);if(fl[u]){if(set)sp[i]=refl[r][sp[i]];else{for(int k=0;k<4;k++)sf[i][k]-=2*pr[i]*rv[k];}}}
    if(!set&&(it&255)==0)for(int i=0;i<V2;i++){double n=0;for(int k=0;k<4;k++)n+=sf[i][k]*sf[i][k];n=1/sqrt(n);for(int k=0;k<4;k++)sf[i][k]*=n;}
    if(set==48||set==8)for(int y=0;y<L;y++)for(int x=0;x<L;x++){int i=y*L+x;int j=y*L+(x+1)%L,k=((y+1)%L)*L+x,j2=y*L+(x+L-1)%L,k2=((y+L-1)%L)*L+x;
      double h[4];for(int q=0;q<4;q++)h[q]=V[sp[j]][q]+V[sp[k]][q]+V[sp[j2]][q]+V[sp[k2]][q];
      int t=(int)(ud()*nv);double d=0;for(int q=0;q<4;q++)d+=(V[t][q]-V[sp[i]][q])*h[q];if(d>=0||ud()<exp(b*d))sp[i]=t;}
    if(it<0)continue;
    double m[4]={0,0,0,0},E=0;long cnt[200];if(set)memset(cnt,0,sizeof cnt);
    for(int y=0;y<L;y++)for(int x=0;x<L;x++){int i=y*L+x;int j=y*L+(x+1)%L,k=((y+1)%L)*L+x;
      if(set){E+=dt[sp[i]][sp[j]]+dt[sp[i]][sp[k]];cnt[sp[i]]++;}else{for(int q=0;q<4;q++){E+=sf[i][q]*(sf[j][q]+sf[k][q]);m[q]+=sf[i][q];}}}
    double fm=0;if(set){for(int t=0;t<nv;t++){for(int q=0;q<4;q++)m[q]+=cnt[t]*V[t][q];if(cnt[t]>fm)fm=cnt[t];}}
    double M2=0;for(int q=0;q<4;q++)M2+=m[q]*m[q];double Mn=sqrt(M2);M2/=(double)V2*V2;E/=2.0*V2;
    double A=0;if(set&&Mn>0){ /* zonal harmonic of the lowest invariant degree l summed over the set */
      int l=set==120?12:(set==48?8:(set==24?6:4));for(int t=0;t<nv;t++){double cs=0;for(int q=0;q<4;q++)cs+=V[t][q]*m[q]/Mn;if(cs>1)cs=1;if(cs<-1)cs=-1;double u0=1,u1=2*cs;for(int n=2;n<=l;n++){double u2=2*cs*u1-u0;u0=u1;u1=u2;}A+=u1;}A/=nv;}
    int bn=it/per;bE[bn]+=E;bM[bn]+=M2;bM4[bn]+=M2*M2;bA[bn]+=A;bF[bn]+=fm/V2;
    int h=(int)(E*60);if(h>=0&&h<60)hist[h]++;
  }
  #define ST(x) ({double m_=0,v_=0;for(int i=0;i<nb;i++)m_+=x[i]/per;m_/=nb;for(int i=0;i<nb;i++){double d=x[i]/per-m_;v_+=d*d;}printf(" %.6f(%.6f)",m_,sqrt(v_/nb/(nb-1)));m_;})
  printf("set %d L %d b %.4f st %d | E",set,L,b,start);ST(bE);printf(" | M2");ST(bM);printf(" | A");ST(bA);printf(" | fmax");ST(bF);printf("\n");
  return 0;
}
