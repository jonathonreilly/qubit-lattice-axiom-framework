/* Exact enumeration test of the lemma in entry (p) on finite sets Lam of plaquettes of Z^3 and Z^4 (double precision sums).
   For a finite Lam the proof works word for word with M = max_{q in Lam} <s_q>_{Lam without q}; all closed subsets are listed.
   Tests for every p in the list: (3) share = sum_C u^|C| Z(Lam-N(C))/Z, (4) |N(C)| <= (4d-7)|C|, (5) Z(Lam-N(C))/Z >= (1+uM)^(-|N(C)|),
   (6) G_Lam(v) <= uM/(1+uM), v = u(1+uM)^(-(4d-7)).  Also prints the largest exponent k(u) for which v = u(1+uM)^(-k) would still pass.
   usage: finite_sets mode ...   mode "box d n0 n1 ..", mode "star d" (a cube and all cubes that share a face with it)      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 B;
#define ONE ((B)1)
static int pop(B x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
static int low(B x){uint64_t a=(uint64_t)x;return a?__builtin_ctzll(a):64+__builtin_ctzll((uint64_t)(x>>64));}
#define MAXP 128
static int d,np=0,nl=0; static int P[MAXP][6]; /* x0..x3,a,b */ static int Lk[1024][5]; static int pl[MAXP][4]; static B lm[1024],nb[MAXP];
static int link_id(int*x,int m){for(int i=0;i<nl;i++)if(!memcmp(Lk[i],x,4*sizeof(int))&&Lk[i][4]==m)return i;memcpy(Lk[nl],x,4*sizeof(int));Lk[nl][4]=m;lm[nl]=0;return nl++;}
static int add_plaq(int*x,int a,int b){if(a>b){int t=a;a=b;b=t;}for(int i=0;i<np;i++)if(!memcmp(P[i],x,4*sizeof(int))&&P[i][4]==a&&P[i][5]==b)return i;
  if(np>=MAXP){fprintf(stderr,"too many plaquettes\n");exit(1);}memcpy(P[np],x,4*sizeof(int));P[np][4]=a;P[np][5]=b;int y[4];
  pl[np][0]=link_id(x,a);memcpy(y,x,sizeof y);y[a]++;pl[np][1]=link_id(y,b);memcpy(y,x,sizeof y);y[b]++;pl[np][2]=link_id(y,a);pl[np][3]=link_id(x,b);
  for(int k=0;k<4;k++)lm[pl[np][k]]|=ONE<<np;return np++;}
static void add_cube(int*x,int a,int b,int c){int t[3]={a,b,c},y[4];for(int i=0;i<3;i++){int m=t[(i+1)%3],n=t[(i+2)%3];add_plaq(x,m,n);memcpy(y,x,sizeof y);y[t[i]]++;add_plaq(y,m,n);}}
static B basis[64];static int nbas;
static void kernel(void){B piv[MAXP];int has[MAXP]={0};for(int l=0;l<nl;l++){B r=lm[l];for(int c=0;c<np;c++)if(has[c]&&(r>>c&1))r^=piv[c];if(!r)continue;int c=low(r);
    for(int k=0;k<np;k++)if(has[k]&&(piv[k]>>c&1))piv[k]^=r;piv[c]=r;has[c]=1;}
  nbas=0;for(int f=0;f<np;f++)if(!has[f]){B v=ONE<<f;for(int c=0;c<np;c++)if(has[c]&&(piv[c]>>f&1))v|=ONE<<c;if(nbas<64)basis[nbas]=v;nbas++;}}
static inline B comp(B X,int p){B c=ONE<<p,fr=c;while(fr){int i=low(fr);fr&=fr-1;B nw=nb[i]&X&~c;c|=nw;fr|=nw;}return c;}
/* hash C -> sum of u^(|X|-|C|) for several u */
#define NU 8
static double us[NU]={0.1,0.2,0.3,0.4,0.5,0.6,0.8,0.95};
typedef struct{B key;double z[NU];}Ent;static Ent*H;static size_t HS=0,Hn=0;
static Ent*get(B k){uint64_t h=((uint64_t)k*0x9E3779B97F4A7C15ULL)^((uint64_t)(k>>64)*0xBF58476D1CE4E5B9ULL);h^=h>>31;size_t i=h&(HS-1);while(H[i].key){if(H[i].key==k)return&H[i];i=(i+1)&(HS-1);}if(Hn*4>HS*3){fprintf(stderr,"hash full\n");exit(1);}H[i].key=k;memset(H[i].z,0,sizeof H[i].z);Hn++;return&H[i];}
int main(int c,char**v){
  d=atoi(v[2]);
  if(!strcmp(v[1],"box")){int n[4]={1,1,1,1};for(int i=0;i<d;i++)n[i]=atoi(v[3+i]);int x[4];
    for(x[3]=0;x[3]<n[3];x[3]++)for(x[2]=0;x[2]<n[2];x[2]++)for(x[1]=0;x[1]<n[1];x[1]++)for(x[0]=0;x[0]<n[0];x[0]++)for(int a=0;a<d;a++)for(int b=a+1;b<d;b++)if(x[a]+1<n[a]&&x[b]+1<n[b])add_plaq(x,a,b);}
  else{ /* star */int x[4]={5,5,5,5};add_cube(x,0,1,2);int n0=np;for(int i=0;i<n0;i++){int a=P[i][4],b=P[i][5];for(int m=0;m<d;m++)if(m!=a&&m!=b)for(int s=0;s<2;s++){int y[4];memcpy(y,P[i],sizeof y);y[m]-=s;add_cube(y,a,b,m);}}}
  for(int i=0;i<np;i++){nb[i]=0;for(int k=0;k<4;k++)nb[i]|=lm[pl[i][k]];}
  kernel();uint64_t N=1ULL<<nbas;printf("%s d=%d: plaquettes %d links %d closed sets 2^%d\n",v[1],d,np,nl,nbas);if(nbas>28)return 1;
  static double pw[NU][MAXP+1];for(int j=0;j<NU;j++){pw[j][0]=1;for(int k=1;k<=np;k++)pw[j][k]=pw[j][k-1]*us[j];}
  /* pass 1: Z and all shares from the size enumerator per plaquette */
  static uint64_t cnt[MAXP+1],cp[MAXP][MAXP+1];B X=0;
  for(uint64_t g=0;g<N;g++){if(g)X^=basis[__builtin_ctzll(g)];int s=pop(X);cnt[s]++;B y=X;while(y){int i=low(y);y&=y-1;cp[i][s]++;}}
  double Z[NU]={0},M[NU]={0},E[NU][MAXP];for(int j=0;j<NU;j++){for(int s=0;s<=np;s++)Z[j]+=cnt[s]*pw[j][s];for(int p=0;p<np;p++){double S=0;for(int s=0;s<=np;s++)S+=cp[p][s]*pw[j][s];E[j][p]=S/(Z[j]-S)/us[j];if(E[j][p]>M[j])M[j]=E[j][p];}}
  int expo=4*d-7;double worst5=1e9,worst6[NU]={0},maxr=0,err3=0;int plist=np<=48?np:6;size_t big=0; /* first six plaquettes: the central cube in mode star */
  HS=1ULL<<((nbas>22?22:nbas)+2);H=malloc(HS*sizeof(Ent));int dohash=nbas<=21;
  double kmin[NU];for(int j=0;j<NU;j++)kmin[j]=1e9;
  for(int p=0;p<plist;p++){static uint64_t cc[MAXP+1];memset(cc,0,sizeof cc);if(dohash){memset(H,0,HS*sizeof(Ent));Hn=0;}
    X=0;for(uint64_t g=0;g<N;g++){if(g)X^=basis[__builtin_ctzll(g)];if(!(X>>p&1))continue;B C=comp(X,p);int s=pop(X);if(C==X)cc[s]++;if(dohash){Ent*e=get(C);int r=s-pop(C);for(int j=0;j<NU;j++)e->z[j]+=pw[j][r];}}
    if(dohash){if(Hn>big)big=Hn;double sh[NU]={0};for(size_t i=0;i<HS;i++)if(H[i].key){B C=H[i].key,Nc=0,y=C;while(y){int q=low(y);y&=y-1;Nc|=nb[q];}int k=pop(Nc),s=pop(C);double r=(double)k/s;if(r>maxr)maxr=r;if(k>expo*s){printf("VIOLATION (4)\n");return 2;}
        for(int j=0;j<NU;j++){double lhs=H[i].z[j]/Z[j],rhs=pow(1+us[j]*M[j],-k);if(lhs/rhs<worst5)worst5=lhs/rhs;if(lhs<rhs*(1-1e-12)){printf("VIOLATION (5) u=%g\n",us[j]);return 2;}sh[j]+=pw[j][s]*lhs;}}
      for(int j=0;j<NU;j++){double s0=us[j]*E[j][p]/(1+us[j]*E[j][p]);double e=fabs(sh[j]/s0-1);if(E[j][p]>0&&e>err3)err3=e;}}
    for(int j=0;j<NU;j++){double vv=us[j]*pow(1+us[j]*M[j],-expo),G=0,bd=us[j]*M[j]/(1+us[j]*M[j]);for(int s=1;s<=np;s++)G+=cc[s]*pow(vv,s);if(G/bd>worst6[j])worst6[j]=G/bd;if(G>bd*(1+1e-12)){printf("VIOLATION (6) u=%g p=%d G=%g bound=%g\n",us[j],p,G,bd);return 2;}
      /* smallest exponent that still passes */double lo=0,hi=expo;double g0=0;for(int s=1;s<=np;s++)g0+=cc[s]*pow(us[j],s);if(g0<=bd)hi=0;else for(int it=0;it<60;it++){double k=(lo+hi)/2,vk=us[j]*pow(1+us[j]*M[j],-k),gk=0;for(int s=1;s<=np;s++)gk+=cc[s]*pow(vk,s);if(gk<=bd)hi=k;else lo=k;}if(kmin[j]>1e8||hi>kmin[j])kmin[j]=hi;}}
  if(dohash)printf("  identity (3) relative error %.1e; largest |N(C)|/|C| %.3f (limit %d); smallest ratio of the two sides of (5) %.6f; connected sets per p up to %zu\n",err3,maxr,expo,worst5,big);
  printf("  u        :");for(int j=0;j<NU;j++)printf(" %9.2f",us[j]);printf("\n  M        :");for(int j=0;j<NU;j++)printf(" %9.3e",M[j]);printf("\n  G/bound  :");for(int j=0;j<NU;j++)printf(" %9.5f",worst6[j]);printf("\n  exponent needed instead of %d:",expo);for(int j=0;j<NU;j++)printf(" %.2f",kmin[j]);printf("\n");return 0;}
