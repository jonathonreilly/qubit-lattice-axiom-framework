// Q8 in SU(2): check C.5(b) (order of products, M, dagger, Tr(KP)^n0 = 4 c_R Z) by brute force.
// torus (n0,n1,n2) with links of all 3 directions; gauge fixing off if small, slice transfer in direction 0
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
int mu[8][8],iv[8];cd mt[8][2][2];double ht[8];
static void init(void){ // elements: 0:1,1:-1,2:i,3:-i,4:j,5:-j,6:k,7:-k
  cd I2=I;cd b[4][2][2]={{{1,0},{0,1}},{{I2,0},{0,-I2}},{{0,1},{-1,0}},{{0,I2},{I2,0}}};
  for(int e=0;e<8;e++)for(int a=0;a<2;a++)for(int c=0;c<2;c++)mt[e][a][c]=(e&1?-1:1)*b[e/2][a][c];
  for(int x=0;x<8;x++)for(int y=0;y<8;y++){cd p[2][2];for(int a=0;a<2;a++)for(int c=0;c<2;c++)p[a][c]=mt[x][a][0]*mt[y][0][c]+mt[x][a][1]*mt[y][1][c];
    int f=-1;for(int e=0;e<8;e++){double s=0;for(int a=0;a<2;a++)for(int c=0;c<2;c++)s+=cabs(p[a][c]-mt[e][a][c]);if(s<1e-9)f=e;}if(f<0)abort();mu[x][y]=f;if(f==0)iv[x]=y;}
  for(int e=0;e<8;e++)ht[e]=creal(mt[e][0][0]+mt[e][1][1])/2;}
int n[3];double B[3][3];double W[3][3][8];
static int sid(int t,int x,int y){return (t%n[0])+n[0]*((x%n[1])+n[1]*(y%n[2]));}
static int nbr(int s,int m){int t=s%n[0],x=(s/n[0])%n[1],y=s/n[0]/n[1];if(m==0)t++;if(m==1)x++;if(m==2)y++;return sid(t,x,y);}
int main(int c,char**v){init();for(int i=0;i<3;i++)n[i]=atoi(v[1+i]);int T=atoi(v[4]),R=atoi(v[5]);B[0][1]=atof(v[6]);B[0][2]=atof(v[7]);B[1][2]=atof(v[8]);int drop2=(B[0][2]==0&&B[1][2]==0);
  for(int a=0;a<3;a++)for(int b=a+1;b<3;b++)for(int e=0;e<8;e++)W[a][b][e]=exp(-B[a][b]*(1-ht[e]));
  int V=n[0]*n[1]*n[2],L=3*V;int u[64]={0};
  // free links: gauge fix a spanning tree
  int fixd[64]={0};int seen[64]={0};seen[0]=1;int ch=1;while(ch){ch=0;for(int s=0;s<V;s++)for(int m=0;m<3;m++){int q=nbr(s,m);if(seen[s]^seen[q]){seen[s]=seen[q]=1;fixd[3*s+m]=1;ch=1;}}}
  int fr[64],nf=0;for(int l=0;l<L;l++){if(fixd[l])continue;if(drop2&&l%3==2)continue;fr[nf++]=l;}
  int np=0,P[64][4],pa[64],pb[64];for(int s=0;s<V;s++)for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){if(drop2&&b==2)continue;P[np][0]=3*s+a;P[np][1]=3*nbr(s,a)+b;P[np][2]=3*nbr(s,b)+a;P[np][3]=3*s+b;pa[np]=a;pb[np++]=b;}
  double Z=0,WL=0,PC=0;long long cnt=1;for(int i=0;i<nf;i++)cnt*=8;
  double Wbad=0; // wrong order variant to show the test is sensitive
  for(long long it=0;it<cnt;it++){double p=1;for(int k=0;k<np;k++)p*=W[pa[k]][pb[k]][mu[mu[mu[u[P[k][0]]][u[P[k][1]]]][iv[u[P[k][2]]]]][iv[u[P[k][3]]]]];
    Z+=p;int g=0;for(int r=0;r<R;r++)g=mu[g][u[3*sid(0,r,0)+1]];int A=0;for(int t=0;t<T;t++)A=mu[A][u[3*sid(t,R,0)]];int Lt=0;for(int r=0;r<R;r++)Lt=mu[Lt][u[3*sid(T,r,0)+1]];int A0=0;for(int t=0;t<T;t++)A0=mu[A0][u[3*sid(t,0,0)]];
    WL+=p*ht[mu[mu[mu[g][A]][iv[Lt]]][iv[A0]]];
    int a=0,b=0;for(int t=0;t<n[0];t++){a=mu[a][u[3*sid(t,0,0)]];b=mu[b][u[3*sid(t,R,0)]];}PC+=p*ht[a]*ht[b];
    for(int k=0;k<nf;k++){if(++u[fr[k]]<8)break;u[fr[k]]=0;}}
  WL/=Z;PC/=Z;Z/=(double)cnt;
  // transfer in direction 0: slice links U1(x,y),U2(x,y)
  int S=n[1]*n[2];int ls=drop2?S:2*S;int D=1;for(int i=0;i<ls;i++)D*=8;int G=1;for(int i=0;i<S;i++)G*=8;
  int DD=4*D;if(DD>2100){printf("too big\n");return 1;}
  cd*K=calloc((size_t)DD*DD,sizeof(cd));double*K0=calloc((size_t)D*D,sizeof(double));int*UU=malloc(sizeof(int)*D*2*S);
  for(int a=0;a<D;a++){int q=a;for(int s=0;s<S;s++)for(int m=0;m<2;m++){if(drop2&&m==1){UU[a*2*S+2*s+m]=0;continue;}UU[a*2*S+2*s+m]=q%8;q/=8;}}
  #define SX(x,y) (((x)%n[1])+n[1]*((y)%n[2]))
  double*vv=malloc(sizeof(double)*D);for(int a=0;a<D;a++){double p=1;int*q=UU+a*2*S;if(!drop2)for(int x=0;x<n[1];x++)for(int y=0;y<n[2];y++)p*=W[1][2][mu[mu[mu[q[2*SX(x,y)]][q[2*SX(x+1,y)+1]]][iv[q[2*SX(x,y+1)]]]][iv[q[2*SX(x,y)+1]]]];vv[a]=sqrt(p);}
  int g[16];for(int gi=0;gi<G;gi++){int q=gi;for(int s=0;s<S;s++){g[s]=q%8;q/=8;}int g0=g[SX(0,0)],gR=iv[g[SX(R,0)]];
    for(int a=0;a<D;a++)for(int b=0;b<D;b++){double p=1;for(int x=0;x<n[1];x++)for(int y=0;y<n[2];y++)for(int m=0;m<(drop2?1:2);m++){int s=SX(x,y),e=m==0?SX(x+1,y):SX(x,y+1);
        // kernel K(U,gU') : w( (gU')_m(s) U_m(s)^-1 )
        p*=W[0][m+1][mu[mu[mu[g[s]][UU[b*2*S+2*s+m]]][iv[g[e]]]][iv[UU[a*2*S+2*s+m]]]];}
      p*=vv[a]*vv[b]/G/D;K0[a*(size_t)D+b]+=p;
      for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<2;k++)for(int l=0;l<2;l++)K[(4*a+2*i+j)*(size_t)DD+4*b+2*k+l]+=p*mt[g0][i][k]*mt[gR][l][j];}}
  // powers
  double*Q=calloc((size_t)D*D,sizeof(double));for(int a=0;a<D;a++)Q[a*(size_t)D+a]=1;double*Qn=NULL;double Zt=0;
  double*Pw[8];Pw[0]=Q;for(int t=1;t<=n[0];t++){double*N2=calloc((size_t)D*D,sizeof(double));for(int a=0;a<D;a++)for(int k=0;k<D;k++){double z=Pw[t-1][a*(size_t)D+k];for(int b=0;b<D;b++)N2[a*(size_t)D+b]+=z*K0[k*(size_t)D+b];}Pw[t]=N2;}
  for(int a=0;a<D;a++)Zt+=Pw[n[0]][a*(size_t)D+a];
  // X_t = K^t applied to M (DD x D matrix)
  cd*X=calloc((size_t)DD*D,sizeof(cd));int*LU=malloc(sizeof(int)*D);for(int a=0;a<D;a++){int h=0;for(int r=0;r<R;r++)h=mu[h][UU[a*2*S+2*SX(r,0)]];LU[a]=h;for(int i=0;i<2;i++)for(int j=0;j<2;j++)X[(4*a+2*i+j)*(size_t)D+a]=mt[h][i][j];}
  for(int t=0;t<T;t++){cd*Y=calloc((size_t)DD*D,sizeof(cd));for(int a=0;a<DD;a++)for(int k=0;k<DD;k++){cd z=K[a*(size_t)DD+k];if(z==0)continue;for(int b=0;b<D;b++)Y[a*(size_t)D+b]+=z*X[k*(size_t)D+b];}free(X);X=Y;}
  cd s=0;for(int a=0;a<D;a++)for(int b=0;b<D;b++){cd y=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)y+=conj(mt[LU[a]][i][j])*X[(4*a+2*i+j)*(size_t)D+b];s+=Pw[n[0]-T][b*(size_t)D+a]*y;}
  s/=2*Zt;
  cd*Y=calloc((size_t)DD*DD,sizeof(cd));for(int a=0;a<DD;a++)Y[a*(size_t)DD+a]=1;for(int t=0;t<n[0];t++){cd*E=calloc((size_t)DD*DD,sizeof(cd));for(int a=0;a<DD;a++)for(int k=0;k<DD;k++){cd z=Y[a*(size_t)DD+k];if(z==0)continue;for(int b=0;b<DD;b++)E[a*(size_t)DD+b]+=z*K[k*(size_t)DD+b];}free(Y);Y=E;}
  cd s2=0;for(int a=0;a<DD;a++)s2+=Y[a*(size_t)DD+a];
  printf("Q8 n=(%d,%d,%d) T=%d R=%d b=(%.2f,%.2f,%.2f): Z brute %.12g transfer %.12g | W brute %.12f operator %.12f%+.1ei | 4c_R brute %.12f Tr(KP)^n0/Z %.12f\n",n[0],n[1],n[2],T,R,B[0][1],B[0][2],B[1][2],Z,Zt,WL,creal(s),cimag(s),4*PC,creal(s2)/Zt);
}
