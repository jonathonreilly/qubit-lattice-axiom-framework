/* 4D gauge theory of a finite subgroup of SU(2), weight exp(b/2 tr U_p); heat bath; mixed start */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;static u64 S[4];
static inline u64 rotl(u64 x,int k){return (x<<k)|(x>>(64-k));}
static inline u64 nx(void){u64 r=rotl(S[1]*5,7)*9,t=S[1]<<17;S[2]^=S[0];S[3]^=S[1];S[1]^=S[2];S[0]^=S[3];S[2]^=t;S[3]=rotl(S[3],45);return r;}
static inline double ud(void){return (nx()>>11)*(1.0/9007199254740992.0);}
static void seed(u64 s){for(int i=0;i<4;i++){s+=0x9e3779b97f4a7c15ULL;u64 z=s;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;S[i]=z^(z>>31);}}
static double V[200][4];static int nv=0;
static void addv(double a,double b,double c,double d){double n=sqrt(a*a+b*b+c*c+d*d);a/=n;b/=n;c/=n;d/=n;for(int i=0;i<nv;i++)if(fabs(V[i][0]-a)+fabs(V[i][1]-b)+fabs(V[i][2]-c)+fabs(V[i][3]-d)<1e-9)return;V[nv][0]=a;V[nv][1]=b;V[nv][2]=c;V[nv][3]=d;nv++;}
static void build(int set){addv(1,0,0,0);
  for(int i=0;i<4;i++)for(int s=-1;s<=1;s+=2){double v[4]={0,0,0,0};v[i]=s;addv(v[0],v[1],v[2],v[3]);}
  if(set>=24)for(int m=0;m<16;m++)addv(m&1?1:-1,m&2?1:-1,m&4?1:-1,m&8?1:-1);
  if(set==48)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int m=0;m<4;m++){double v[4]={0,0,0,0};v[i]=m&1?1:-1;v[j]=m&2?1:-1;addv(v[0],v[1],v[2],v[3]);}
  if(set==120){double p=(1+sqrt(5))/2;double w[4]={p,1,1/p,0};
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++){if(a==b||a==c||a==d||b==c||b==d||c==d)continue;int q[4]={a,b,c,d};int inv=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(q[i]>q[j])inv++;if(inv%2)continue;
      for(int m=0;m<8;m++){double v[4];double x[4]={(m&1?1:-1)*w[0],(m&2?1:-1)*w[1],(m&4?1:-1)*w[2],0};for(int i=0;i<4;i++)v[q[i]]=x[i];addv(v[0],v[1],v[2],v[3]);}}}
}
static void mul(const double*a,const double*b,double*c){c[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];c[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];c[2]=a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1];c[3]=a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0];}
static short M[200][200],Iv[200];
int main(int c,char**a){int set=atoi(a[1]),L=atoi(a[2]),T=atoi(a[3]);double b=atof(a[4]);long sw=atol(a[5]);seed(strtoull(a[6],0,10));int mode=atoi(a[7]);
  build(set);for(int i=0;i<nv;i++){double cj[4]={V[i][0],-V[i][1],-V[i][2],-V[i][3]};for(int k=0;k<nv;k++)if(fabs(V[k][0]-cj[0])+fabs(V[k][1]-cj[1])+fabs(V[k][2]-cj[2])+fabs(V[k][3]-cj[3])<1e-9)Iv[i]=k;for(int j=0;j<nv;j++){double w[4];mul(V[i],V[j],w);int f=-1;for(int k=0;k<nv;k++)if(fabs(V[k][0]-w[0])+fabs(V[k][1]-w[1])+fabs(V[k][2]-w[2])+fabs(V[k][3]-w[3])<1e-9)f=k;if(f<0){printf("not closed\n");return 1;}M[i][j]=f;}}
  int D[4]={T,L,L,L};int N=T*L*L*L;int(*up)[4]=malloc(sizeof(int)*4*N),(*dn)[4]=malloc(sizeof(int)*4*N);
  int st[4]={L*L*L,L*L,L,1};for(int s=0;s<N;s++){for(int m=0;m<4;m++){int x=(s/st[m])%D[m];up[s][m]=s+(((x+1)%D[m])-x)*st[m];dn[s][m]=s+(((x+D[m]-1)%D[m])-x)*st[m];}}
  short(*U)[4]=malloc(sizeof(short)*4*N);for(int s=0;s<N;s++)for(int m=0;m<4;m++){int t=s/st[0];U[s][m]=(mode==0)?0:(mode==1)?(short)(ud()*nv):(t<T/2?0:(short)(ud()*nv));}
  double acc=0;long na=0;
  for(long it=0;it<sw;it++){
    /* for the mixed start: first equilibrate the hot half alone */
    for(int s=0;s<N;s++)for(int m=0;m<4;m++){
      if(mode==2&&it<sw/5&&(s/st[0])<T/2)continue;
      double h[4]={0,0,0,0};for(int n=0;n<4;n++){if(n==m)continue;int g=M[M[U[up[s][m]][n]][Iv[U[up[s][n]][m]]]][Iv[U[s][n]]];int d=dn[s][n];int g2=M[M[Iv[U[up[d][m]][n]]][Iv[U[d][m]]]][U[d][n]];
        for(int k=0;k<4;k++)h[k]+=V[g][k]+V[g2][k];}
      /* Re tr(U W)/2 = u0 w0 - u.w */
      double cu[200],t=0;for(int k=0;k<nv;k++){double e=V[k][0]*h[0]-V[k][1]*h[1]-V[k][2]*h[2]-V[k][3]*h[3];t+=exp(b*(e-6));cu[k]=t;}
      double r=ud()*t;int k=0;while(k<nv-1&&cu[k]<r)k++;U[s][m]=k;}
    if((it+1)%(sw/10)==0||it>=sw-sw/5){double P=0;for(int s=0;s<N;s++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){int g=M[M[U[s][m]][U[up[s][m]][n]]][Iv[M[U[s][n]][U[up[s][n]][m]]]];P+=V[g][0];}P/=6.0*N;if((it+1)%(sw/10)==0)printf("%.4f ",P);if(it>=sw-sw/5){acc+=P;na++;}}
  }
  printf(" | set %d %dx%d^3 b %.3f mode %d last-fifth plaquette %.5f\n",nv,T,L,b,mode,acc/na);return 0;}
