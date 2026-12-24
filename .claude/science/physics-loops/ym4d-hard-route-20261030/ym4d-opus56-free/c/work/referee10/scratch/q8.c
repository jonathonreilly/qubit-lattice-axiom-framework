// Q_8 subset SU(2): non-abelian check of C.1 (trace formulas) and C.4 (loop as a trace) from the definitions.
// brute force: all links free except a spanning tree set to 1. operators: matrix-free, exactly as written in the text.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#define NG 8
typedef double complex cd;
static int mt[NG][NG],inv[NG];static double re[NG];static cd Mx[NG][2][2];static double qq[NG][4];
static void group(void){for(int a=0;a<8;a++){for(int k=0;k<4;k++)qq[a][k]=0;qq[a][a%4]=a<4?1:-1;}
 for(int a=0;a<8;a++){re[a]=qq[a][0];Mx[a][0][0]=qq[a][0]+I*qq[a][3];Mx[a][0][1]=qq[a][2]+I*qq[a][1];Mx[a][1][0]=-qq[a][2]+I*qq[a][1];Mx[a][1][1]=qq[a][0]-I*qq[a][3];}
 for(int a=0;a<8;a++)for(int b=0;b<8;b++){cd p[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)p[i][j]=Mx[a][i][0]*Mx[b][0][j]+Mx[a][i][1]*Mx[b][1][j];
  int f=-1;for(int c=0;c<8;c++){double d=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)d+=cabs(p[i][j]-Mx[c][i][j]);if(d<1e-9)f=c;}if(f<0){printf("group error\n");exit(1);}mt[a][b]=f;if(f==0)inv[a]=b;}}
#define NEG 4 /* index of -1 */
static int d,n[3],V;static double b[3][3];static double w[3][3][NG];
static int site(const int*x){int s=0;for(int m=d-1;m>=0;m--)s=s*n[m]+((x[m]%n[m])+n[m])%n[m];return s;}
static void coord(int s,int*x){for(int m=0;m<3;m++)x[m]=0;for(int m=0;m<d;m++){x[m]=s%n[m];s/=n[m];}}
static void setw(void){for(int m=0;m<3;m++)for(int k=0;k<3;k++)for(int a=0;a<8;a++)w[m][k][a]=exp(-b[m][k]*(1-re[a]));}
typedef struct{double Z,Ztw,W,pol;}Res;
// brute force; loop: T links in direction 0, R links in direction 1 at origin; orientation: +1 from x along R, up T, back, down
static Res brute(int T,int R){Res r={0,0,0,0};int L=d*V;static int nb[64][3];for(int s=0;s<V;s++)for(int m=0;m<d;m++){int x[3];coord(s,x);x[m]++;nb[s][m]=site(x);}
 int fixed[64]={0};int seen[64]={0};seen[0]=1;int q[64],h=0,t=0;q[t++]=0;while(h<t){int s=q[h++];for(int m=0;m<d;m++){int u=nb[s][m];if(!seen[u]){seen[u]=1;fixed[s*d+m]=1;q[t++]=u;}}for(int m=0;m<d;m++)for(int u=0;u<V;u++)if(nb[u][m]==s&&!seen[u]){seen[u]=1;fixed[u*d+m]=1;q[t++]=u;}}
 int fr[64],nf=0;for(int l=0;l<L;l++)if(!fixed[l])fr[nf++]=l;
 int U[64];for(int l=0;l<L;l++)U[l]=0;long long tot=1;for(int i=0;i<nf;i++)tot*=8;
 for(long long c=0;c<tot;c++){ long long cc=c;for(int i=0;i<nf;i++){U[fr[i]]=cc&7;cc>>=3;}
  double wt=1,rt=1;for(int s=0;s<V;s++)for(int m=0;m<d;m++)for(int k=m+1;k<d;k++){int p=mt[mt[U[s*d+m]][U[nb[s][m]*d+k]]][inv[mt[U[s*d+k]][U[nb[s][k]*d+m]]]];double f=w[m][k][p];wt*=f;if(m==0&&k==1){int x[3];coord(s,x);if(x[0]==0&&x[1]==0)rt*=w[m][k][mt[NEG][p]]/f;}}
  r.Z+=wt;r.Ztw+=wt*rt;
  // loop
  if(T>0){int g=0;int x[3]={0,0,0};for(int i=0;i<R;i++){x[0]=0;x[1]=i;g=mt[g][U[site(x)*d+1]];}for(int i=0;i<T;i++){x[1]=R;x[0]=i;g=mt[g][U[site(x)*d+0]];}for(int i=R-1;i>=0;i--){x[0]=T;x[1]=i;g=mt[g][inv[U[site(x)*d+1]]];}for(int i=T-1;i>=0;i--){x[1]=0;x[0]=i;g=mt[g][inv[U[site(x)*d+0]]];}
   r.W+=wt*re[g]; int A=0,B=0;for(int i=0;i<n[0];i++){x[0]=i;x[1]=0;A=mt[A][U[site(x)*d]];x[1]=R;B=mt[B][U[site(x)*d]];}r.pol+=wt*re[A]*re[B];}
 }
 r.W/=r.Z;r.pol/=r.Z;r.Z/=tot;r.Ztw/=tot;return r;}
// ---------- operators, direction dir; slice = other directions
static int sd,so[2],sn[2],sV,sl,dim;static double*eV;static int*lk(int c){static int u[16];for(int i=0;i<sl;i++){u[i]=c&7;c>>=3;}return u;}
static int pk(const int*u){int c=0;for(int i=sl-1;i>=0;i--)c=c*8+u[i];return c;}
static int sst(int*x){int s=0;for(int m=sd-1;m>=0;m--)s=s*sn[m]+(x[m]%sn[m]);return s;}static void scd(int s,int*x){for(int m=0;m<sd;m++){x[m]=s%sn[m];s/=sn[m];}}
static int ngs;static int**perm=0;static int (*gs)[8];static int*c1;
static void setup(int dir,int twist){sd=0;for(int m=0;m<d;m++)if(m!=dir){so[sd]=m;sn[sd]=n[m];sd++;}sV=1;for(int m=0;m<sd;m++)sV*=sn[m];sl=sd*sV;dim=1<<(3*sl);
 eV=malloc(dim*sizeof(double));for(int c=0;c<dim;c++){int*u=lk(c);double v=1;if(sd==2)for(int s=0;s<sV;s++){int x[2],y[2],z[2];scd(s,x);memcpy(y,x,8);memcpy(z,x,8);y[0]++;z[1]++;int p=mt[mt[u[s*sd]][u[sst(y)*sd+1]]][inv[mt[u[s*sd+1]][u[sst(z)*sd]]]];if(twist&&so[0]==0&&so[1]==1&&s==0)p=mt[NEG][p];v*=w[so[0]][so[1]][p];}eV[c]=sqrt(v);}
 ngs=1<<(3*sV);gs=malloc(ngs*sizeof(*gs));perm=malloc(ngs*sizeof(int*));for(int g=0;g<ngs;g++){int t=g;for(int s=0;s<sV;s++){gs[g][s]=t&7;t>>=3;}perm[g]=malloc(dim*sizeof(int));for(int c=0;c<dim;c++){int*u=lk(c);int v[16];for(int s=0;s<sV;s++)for(int m=0;m<sd;m++){int x[2];scd(s,x);x[m]++;v[s*sd+m]=mt[mt[inv[gs[g][s]]][u[s*sd+m]]][gs[g][sst(x)]];}perm[g][c]=pk(v);/* index of g^{-1}U */}}
 c1=malloc(dim*sizeof(int));for(int c=0;c<dim;c++){int*u=lk(c);int v[16];memcpy(v,u,sizeof(v));for(int s=0;s<sV;s++)for(int m=0;m<sd;m++){int x[2]={0,0};scd(s,x);if(so[m]==(dir==0?1:0)&&x[m]==0)v[s*sd+m]=mt[NEG][v[s*sd+m]];}c1[c]=pk(v);}}
static void teardown(void){free(eV);for(int g=0;g<ngs;g++)free(perm[g]);free(perm);free(gs);free(c1);}
static cd*tmpv;
static void Khat(cd*f,int comp,int dir){ // f[c*comp+k]
 for(int c=0;c<dim;c++)for(int k=0;k<comp;k++)f[c*comp+k]*=eV[c];
 for(int l=0;l<sl;l++){int mu=so[l%sd];int st=1<<(3*l);double (*ww)=mu<dir?w[mu][dir]:w[dir][mu];
  for(int c=0;c<dim;c++)if(((c>>(3*l))&7)==0){cd in[8][4];for(int a=0;a<8;a++)for(int k=0;k<comp;k++)in[a][k]=f[(c+a*st)*comp+k];
   for(int a=0;a<8;a++)for(int k=0;k<comp;k++){cd s=0;for(int e=0;e<8;e++)s+=ww[mt[a][inv[e]]]*in[e][k];f[(c+a*st)*comp+k]=s/8;}}}
 for(int c=0;c<dim;c++)for(int k=0;k<comp;k++)f[c*comp+k]*=eV[c];}
static void Pscal(cd*f){for(int c=0;c<dim;c++)tmpv[c]=0;for(int g=0;g<ngs;g++)for(int c=0;c<dim;c++)tmpv[c]+=f[perm[g][c]];for(int c=0;c<dim;c++)f[c]=tmpv[c]/ngs;}
static void mm(cd A[2][2],const cd*B,cd*C){for(int i=0;i<2;i++)for(int j=0;j<2;j++)C[2*i+j]=A[i][0]*B[j]+A[i][1]*B[2+j];}
static void mmr(const cd*A,cd B[2][2],cd*C){for(int i=0;i<2;i++)for(int j=0;j<2;j++)C[2*i+j]=A[2*i]*B[0][j]+A[2*i+1]*B[1][j];}
static int s0,sR;static void Pmat(cd*f){for(int c=0;c<4*dim;c++)tmpv[c]=0;for(int g=0;g<ngs;g++)for(int c=0;c<dim;c++){cd a[4],e[4];mm(Mx[gs[g][s0]],f+4*perm[g][c],a);mmr(a,Mx[inv[gs[g][sR]]],e);for(int k=0;k<4;k++)tmpv[4*c+k]+=e[k];}for(int c=0;c<4*dim;c++)f[c]=tmpv[c]/ngs;}
static int Lop(int c,int R){int*u=lk(c);int g=0;for(int i=0;i<R;i++){int x[2]={i,0};int m=0;/* so[0]==1 for dir 0 */g=mt[g][u[sst(x)*sd+m]];}return g;}
static int orbit_rep(int c){int r=c;for(int g=0;g<ngs;g++)if(perm[g][c]<r)r=perm[g][c];return r;}
int main(int argc,char**argv){group();srand48(argc>1?atoi(argv[1]):3);
 // ---- part 1: d=2, (n0,n1) with T up to n0-1 (order of the g_t matters)
 int bx[][3]={{3,2,2},{3,2,1},{2,2,1},{2,3,1}};
 for(int ib=0;ib<4;ib++){d=2;n[0]=bx[ib][0];n[1]=bx[ib][1];n[2]=1;V=n[0]*n[1];int T=bx[ib][2],R=1;b[0][1]=b[1][0]=.4+2*drand48();setw();Res r=brute(T,R);
  setup(0,0);tmpv=malloc(4*dim*sizeof(cd));int x[2]={0,0};s0=sst(x);x[0]=R;sR=sst(x);cd*v=malloc(4*dim*sizeof(cd)),*f=malloc(dim*sizeof(cd));
  double Z=0,Ztw=0,W=0,P=0;for(int c=0;c<dim;c++){for(int k=0;k<dim;k++)f[k]=(k==c);for(int t=0;t<n[0];t++){Pscal(f);Khat(f,1,0);}Z+=creal(f[c]);
    for(int k=0;k<dim;k++)f[k]=(c1[k]==c);for(int t=0;t<n[0];t++){Pscal(f);Khat(f,1,0);}Ztw+=creal(f[c]);
    for(int k=0;k<4*dim;k++)v[k]=0;int g=Lop(c,R);for(int i=0;i<2;i++)for(int j=0;j<2;j++)v[4*c+2*i+j]=Mx[g][i][j];for(int t=0;t<T;t++){Pmat(v);Khat(v,4,0);}
    for(int k=0;k<dim;k++){int gg=Lop(k,R);cd s=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)s+=conj(Mx[gg][i][j])*v[4*k+2*i+j];f[k]=s;}for(int t=0;t<n[0]-T;t++){Pscal(f);Khat(f,1,0);}W+=.5*creal(f[c]);
    for(int e=0;e<4;e++){for(int k=0;k<4*dim;k++)v[k]=0;v[4*c+e]=1;for(int t=0;t<n[0];t++){Pmat(v);Khat(v,4,0);}P+=creal(v[4*c+e]);}}
  double o=.5*(1-r.Ztw/r.Z);printf("d=2 (%d,%d) T=%d R=%d b=%.3f: Z err %.1e Ztw err %.1e; W brute %.8f operator %.8f; 4p brute %.8f operator %.8f; o=%.5f bound(4p)^(T/n0)=%.4f, final bound %.4f\n",n[0],n[1],T,R,b[0][1],Z/r.Z-1,Ztw/r.Ztw-1,r.W,W/Z,4*r.pol,P/Z,o,pow(4*r.pol,(double)T/n[0]),pow(8*pow(o,(double)R/n[1]),(double)T/n[0]));fflush(stdout);
  free(v);free(f);free(tmpv);teardown();}
 // ---- part 2: d=3, box (2,2,1), slice potential present
 d=3;n[0]=2;n[1]=2;n[2]=1;V=4;for(int m=0;m<3;m++)for(int k=m+1;k<3;k++)b[m][k]=b[k][m]=.4+2*drand48();setw();{Res r=brute(1,1);
  for(int dir=0;dir<2;dir++){setup(dir,0);tmpv=malloc(4*dim*sizeof(cd));cd*v=malloc(4*dim*sizeof(cd)),*f=malloc(dim*sizeof(cd));double Z=0,Ztw=0,W=0,P=0;int x[2]={0,0};s0=sst(x);x[0]=1;sR=sst(x);
   for(int c=0;c<dim;c++){int rep=orbit_rep(c);if(rep!=c)continue;int sz=0;for(int k=0;k<dim;k++)if(orbit_rep(k)==c)sz++; /* class functions of the orbit: Z, Ztw, 4p */
    for(int k=0;k<dim;k++)f[k]=(k==c);for(int t=0;t<n[dir];t++){Pscal(f);Khat(f,1,dir);}Z+=sz*creal(f[c]);
    for(int k=0;k<dim;k++)f[k]=(c1[k]==c);for(int t=0;t<n[dir];t++){Pscal(f);Khat(f,1,dir);}Ztw+=sz*creal(f[c]);
    if(dir==0)for(int e=0;e<4;e++){for(int k=0;k<4*dim;k++)v[k]=0;v[4*c+e]=1;for(int t=0;t<n[0];t++){Pmat(v);Khat(v,4,0);}P+=sz*creal(v[4*c+e]);}}
   if(dir==0)for(int c=0;c<dim;c+=1){ /* full trace, no gauge shortcut */ for(int k=0;k<4*dim;k++)v[k]=0;int g=Lop(c,1);for(int i=0;i<2;i++)for(int j=0;j<2;j++)v[4*c+2*i+j]=Mx[g][i][j];Pmat(v);Khat(v,4,0);
    for(int k=0;k<dim;k++){int gg=Lop(k,1);cd s=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)s+=conj(Mx[gg][i][j])*v[4*k+2*i+j];f[k]=s;}Pscal(f);Khat(f,1,0);W+=.5*creal(f[c]);}
   double o=.5*(1-r.Ztw/r.Z);printf("d=3 (2,2,1) b=%.3f %.3f %.3f direction %d: Z err %.1e Ztw err %.1e",b[0][1],b[0][2],b[1][2],dir,Z/r.Z-1,Ztw/r.Ztw-1);
   if(dir==0)printf("; W brute %.8f operator %.8f; 4p brute %.8f operator %.8f; o=%.5f; (4p)^(1/2)=%.4f final %.4f",r.W,W/Z,4*r.pol,P/Z,o,sqrt(4*r.pol),pow(8*sqrt(o),.5));printf("\n");fflush(stdout);
   free(v);free(f);free(tmpv);teardown();}}
 // ---- part 3: d=3, box (2,1,2): direction 2 with the twisted potential, n_2=2
 n[0]=2;n[1]=1;n[2]=2;V=4;{Res r=brute(0,0);setup(2,0);tmpv=malloc(4*dim*sizeof(cd));cd*f=malloc(dim*sizeof(cd));double Z=0,Ztw=0;
  for(int c=0;c<dim;c++){if(orbit_rep(c)!=c)continue;int sz=0;for(int k=0;k<dim;k++)if(orbit_rep(k)==c)sz++;for(int k=0;k<dim;k++)f[k]=(k==c);for(int t=0;t<2;t++){Pscal(f);Khat(f,1,2);}Z+=sz*creal(f[c]);}
  teardown();setup(2,1);for(int c=0;c<dim;c++){if(orbit_rep(c)!=c)continue;int sz=0;for(int k=0;k<dim;k++)if(orbit_rep(k)==c)sz++;for(int k=0;k<dim;k++)f[k]=(k==c);for(int t=0;t<2;t++){Pscal(f);Khat(f,1,2);}Ztw+=sz*creal(f[c]);}
  printf("d=3 (2,1,2) direction 2: Z err %.1e  Ztw err (T_2^tw) %.1e  o=%.5f\n",Z/r.Z-1,Ztw/r.Ztw-1,.5*(1-r.Ztw/r.Z));}
 return 0;}
