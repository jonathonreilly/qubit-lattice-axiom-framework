/* own enumeration of the even edge sets c of K3[]K3[]K3 with an even number of edges in each direction,
   |c| <= KMAX, one by one (no symmetry), and the printed price (2007) for each. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int E0[81],E1[81],dir[81],nfw[27],fw[27][6]; /* forward edges of a vertex: other end is larger */
static int adj[27][27]; static int KMAX; static int chosen[16],nc; static long long N[32]; static double sumF2[32],sumF[32],maxF[32],tail2010[32]; static int maxr[32],minv[32],maxv[32];
static long long pairs4[32]; /* sum over c of sum over pairings 4^#trails */
static const double u=0.2064,q=0.04261,R=4.01,z=0.09,t=0.0076; static double tau,taug;
static double fstar(int v,int h){return pow(1.00011,27-v)*pow(1.00171,v)*pow(1.008,h);} 
static int in[81]; /* edge used by c */
static int nb[27][6],ne[27][6];
/* pairings */
static int inc[27][6],di[27];
static int nxt[16][2]; /* partner of half edge */
static long long rec_pair(int vtx,int *mate){ /* mate over half edges 2*i+side */
  while(vtx<27&&di[vtx]==0)vtx++;
  if(vtx==27){ int seen[32]={0},tr=0; for(int s=0;s<2*nc;s++){ if(seen[s])continue; tr++; int x=s; do{seen[x]=1; int y=x^1; seen[y]=1; x=mate[y];}while(!seen[x]); } long long w=1; for(int i=0;i<tr;i++)w*=4; return w; }
  /* pair the half edges at vtx */
  int free_[6],n=0; for(int i=0;i<di[vtx];i++) if(mate[inc[vtx][i]]<0) free_[n++]=inc[vtx][i];
  if(n==0) return rec_pair(vtx+1,mate);
  long long s=0; int a=free_[0]; for(int i=1;i<n;i++){ int b=free_[i]; mate[a]=b;mate[b]=a; s+=rec_pair(vtx,mate); mate[a]=mate[b]=-1; } return s; }
static void leaf(void){ int k=nc; if(k==0)return; int d3[3]={0,0,0}; for(int i=0;i<k;i++)d3[dir[chosen[i]]]++; if((d3[0]|d3[1]|d3[2])&1)return; N[k]++;
  int deg[27]={0},par[27]; for(int i=0;i<27;i++)par[i]=i; for(int i=0;i<27;i++)di[i]=0;
  for(int i=0;i<k;i++){int e=chosen[i]; deg[E0[e]]++;deg[E1[e]]++; inc[E0[e]][di[E0[e]]++]=2*i; inc[E1[e]][di[E1[e]]++]=2*i+1; int a=E0[e],b=E1[e]; while(par[a]!=a)a=par[a]; while(par[b]!=b)b=par[b]; par[a]=b; }
  int comp[27],v=0,p=0; for(int i=0;i<27;i++){int a=i; while(par[a]!=a)a=par[a]; comp[i]=a; if(deg[i]){v++; if(a==i)p++;}} 
  /* a root may be any vertex of the component; roots with deg>0 are the ones counted */
  int h=k-v,r=h+p; if(r>maxr[k])maxr[k]=r; if(v<minv[k])minv[k]=v; if(v>maxv[k])maxv[k]=v;
  if(k<=12){ int mate[32]; for(int i=0;i<2*k;i++)mate[i]=-1; pairs4[k]+=rec_pair(0,mate); }
  /* walks on the complement, from V(c) to V(c): arc vectors */
  double P1=0,O1=0,P2=0,O2=0,Np[7]={0};
  static double w[27][6],w2[27][6]; /* arc leaving vertex i by slot s (not yet traversed target counted) : number of walks whose last arc is (i->nb) */
  for(int i=0;i<27;i++)for(int s=0;s<6;s++){ w[i][s]=(deg[i]>0&&!in[ne[i][s]])?1:0; }
  for(int e=0;e<81;e++)if(!in[e]&&deg[E0[e]]&&deg[E1[e]]){ if(comp[E0[e]]==comp[E1[e]])P1++; else O1++; }
  for(int m=0;m<27;m++){ int l[6],n=0; for(int s=0;s<6;s++)if(!in[ne[m][s]]&&deg[nb[m][s]])l[n++]=nb[m][s]; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){ if(comp[l[a]]==comp[l[b]])P2++; else O2++; } }
  for(int len=2;len<=6;len++){ /* propagate */
    double insum[27]={0}, rev[27][6]; for(int i=0;i<27;i++)for(int s=0;s<6;s++){ insum[nb[i][s]]+=w[i][s]; }
    for(int i=0;i<27;i++)for(int s=0;s<6;s++){ /* arc i->j=nb ; reverse arc j->i */ int j=nb[i][s]; for(int s2=0;s2<6;s2++) if(nb[j][s2]==i) rev[i][s]=w[j][s2]; }
    for(int i=0;i<27;i++)for(int s=0;s<6;s++) w2[i][s]=in[ne[i][s]]?0:insum[i]-rev[i][s];
    memcpy(w,w2,sizeof w); if(len>=3){ double c=0; for(int i=0;i<27;i++)for(int s=0;s<6;s++)if(deg[nb[i][s]])c+=w[i][s]; Np[len]=c/2; }
    else { double c=0; for(int i=0;i<27;i++)for(int s=0;s<6;s++)if(deg[nb[i][s]])c+=w[i][s]; if(fabs(c/2-P2-O2)>1e-9){printf("walk count error\n");exit(1);} } }
  if(k==4)Np[3]-=4;
  double A=h==0?1.217:h==1?1.263:1.307, J=h==0?1.106:h==1?1.190:1.275, y=A*q, fs=fstar(v,h);
  double x=A*y*P1,zp=A*y*O1,X=A*y*y*P2,Zp=A*y*y*O2,L=8.0*v*3125*A*pow(y,7)/(1-5*y);
  double ta=R*(27*pow(y,3)+81*pow(y,4)+324*pow(y,5)+1148*pow(y,6)+5508*pow(y,7)+26366*pow(y,8)+108405*pow(y,9)+81*390625.0*pow(y,10)/(10*(1-5*y)));
  double e=ta+L+x+zp+X+Zp; for(int i=3;i<=6;i++)e+=A*Np[i]*pow(y,i);
  double G=exp(e)-(zp+Zp)*(1+x+X+ta), T=27*R*pow(y,3), U=A*pow(y,3)*Np[3], F;
  if(k==4) F=pow(2,r)*pow(u,4)*fs*(G-1-X-U-T)+2*fs*pow(u,10)*pow(J,4)*Np[3];
  else if(k==6) F=pow(2,r)*pow(u,6)*fs*(G-1-x-X-(x*x+zp*zp)/2-T+q*q*(P2*pow(J,3)+(P1*(P1-1)/2+O1*(O1-1)/2)*pow(J,4))+27*R*pow(q*J,3))+2*(0.0012*pow(u,6)*(r==2)+0.121*pow(u,8)*P1);
  else if(k==8) F=pow(2,r)*pow(u,8)*fs*(G-1-x+q*P1*J*J)+2*0.121*pow(u,8)*(r==2);
  else F=pow(2,r)*pow(u,k)*fs*(G-2/pow(2,r));
  { static const int mv[28]={0,0,1,3,4,6,9,11,14,18,19,21,24,26,29,33,36,40,45,47,50,54,57,61,66,70,75,81}; double A7=1.307,y7=A7*q,b0=6*v-2*k; double t7=R*(27*pow(y7,3)+81*pow(y7,4)+324*pow(y7,5)+1148*pow(y7,6)+5508*pow(y7,7)+26366*pow(y7,8)+108405*pow(y7,9)+81*390625.0*pow(y7,10)/(10*(1-5*y7)));
    double ek=t7+A7*((y7-2*y7*y7)*(mv[v]-k)+5*y7*y7*b0/(2*(1-5*y7))); tail2010[k]+=pow(4,r)*pow(q,k)*fs*fs*exp(2*ek); if(P1+O1>mv[v]-k){printf("m(v) wrong\n");exit(1);} }
  sumF2[k]+=F*F; sumF[k]+=F; if(F>maxF[k])maxF[k]=F; }
static int dg_[27];
static void rec(int v){ /* decide all forward edges of v */
  if(v==27){leaf();return;}
  int odd=0; for(int i=v;i<27;i++)odd+=dg_[i]&1; if(odd>2*(KMAX-nc))return;
  for(int m=0;m<(1<<nfw[v]);m++){ int b=__builtin_popcount(m); if(((dg_[v]+b)&1)||nc+b>KMAX)continue; int s=nc; for(int i=0;i<nfw[v];i++)if(m>>i&1){int e=fw[v][i]; chosen[nc++]=e; in[e]=1; dg_[E1[e]]++;} 
    rec(v+1); for(int i=s;i<nc;i++){int e=chosen[i]; in[e]=0; dg_[E1[e]]--;} nc=s; } }
int main(int c,char**a){ KMAX=c>1?atoi(a[1]):10; int n=0,cnt[27]={0}; for(int i=0;i<27;i++)for(int j=i+1;j<27;j++){ int x[3]={i%3,i/3%3,i/9},y[3]={j%3,j/3%3,j/9},df=0,dd=0; for(int s=0;s<3;s++)if(x[s]!=y[s]){df++;dd=s;} if(df==1){E0[n]=i;E1[n]=j;dir[n]=dd;fw[i][nfw[i]++]=n; nb[i][cnt[i]]=j;ne[i][cnt[i]++]=n; nb[j][cnt[j]]=i;ne[j][cnt[j]++]=n; n++;} }
  if(n!=81)return 1; for(int i=0;i<32;i++)minv[i]=99; rec(0);
  for(int k=1;k<=KMAX;k++)if(N[k]) printf("k=%d N=%lld v=%d..%d max r=%d sumF2=%.6e sumF=%.6e maxF=%.6e pairings4=%lld sum of (2010)=%.4e\n",k,N[k],minv[k],maxv[k],maxr[k],sumF2[k],sumF[k],maxF[k],pairs4[k],tail2010[k]);
  {int g[4]; (void)g;} printf("square: 81*0.45*F = %.8f (printed < 0.000892)\n",0.45*sumF[4]); double s=0; for(int k=6;k<=10;k++)s+=sumF2[k]; printf("sum over 6..10 of F^2 = %.4e (printed < 1.44e-7)\n",s); return 0; }
