/* Own enumeration of the closed walks behind the price of result B (MT CCIII.2, CCIV.1-CCIV.2), on the infinite lattice Z^4.
   Vertex = selected link (doubled midpoint coordinates, exactly one odd entry). Arc = plaquette leading to its other selected link.
   Mark = XOR of the two complementary links. Counts cyclically nonbacktracking closed words.
   A: six start arcs at a selected link: all / zero physical mark / zero residue (32 types mod two sites).
   B: twelve start arcs whose plaquette contains a fixed complementary link: largest multiplicity of one physical mark and of one residue. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef struct{int p[4];} L;
static const int J[4]={0,2,3,1};
static int fl2(int a){return a>=0?a/2:-((-a+1)/2);}
static int dir(const L*l){for(int i=0;i<4;i++) if(l->p[i]&1) return i; return -1;}
static int colour(const L*l){int i=dir(l),c=i;for(int j=0;j<4;j++) if(fl2(l->p[j])&1) c^=J[i^j];return c;}
static int S0=0,S1=1;
static int sel(const L*l){int c=colour(l);return c==S0||c==S1;}
static uint64_t mix(uint64_t z){z+=0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static uint64_t key(const L*l){uint64_t k=0;for(int i=0;i<4;i++)k=k*1009+(uint64_t)(l->p[i]+300);return mix(mix(k)^0x5bd1e995);}
static int typ[256];static int ntyp;
static uint32_t res(const L*l){int r=0;for(int i=0;i<4;i++)r=4*r+(((l->p[i]%4)+4)%4);return 1u<<typ[r];}
/* plaquette through link l: given by other direction j and sign; links: l, l+2s e_j, and the two sides */
static void plaq(const L*l,int j,int s,L out[3]){int i=dir(l);
  out[0]=*l;out[0].p[j]+=2*s;
  out[1]=*l;out[1].p[i]-=1;out[1].p[j]+=s; out[2]=*l;out[2].p[i]+=1;out[2].p[j]+=s;}
typedef struct{L to;uint64_t m;uint32_t r;int pl;} Arc; /* pl identifies the plaquette by hash */
static uint64_t phash(const L*l,int j,int s){L o[3];plaq(l,j,s,o);int c[4];for(int k=0;k<4;k++)c[k]=(l->p[k]+o[0].p[k]);uint64_t h=0;for(int k=0;k<4;k++)h=h*2003+(uint64_t)(c[k]+600);return h;}
typedef struct{L to;uint64_t m;uint32_t r;uint64_t ph;L comp[2];} A6;
static int arcs(const L*l,A6*a){int i=dir(l),n=0;for(int j=0;j<4;j++)if(j!=i)for(int s=-1;s<=1;s+=2){L o[3];plaq(l,j,s,o);
   int cnt=0,k2=-1;for(int k=0;k<3;k++)if(sel(&o[k])){cnt++;k2=k;} if(cnt!=1){printf("geometry failure\n");exit(1);}
   a[n].to=o[k2];int q=0;a[n].m=0;a[n].r=0;for(int k=0;k<3;k++)if(k!=k2){a[n].comp[q++]=o[k];a[n].m^=key(&o[k]);a[n].r^=res(&o[k]);}
   a[n].ph=phash(l,j,s);n++;}return n;}
/* cache of arcs per link */
#define R 27
#define W (2*R+1)
static A6*(*cache);
static A6*get(const L*l){long ix=0;for(int i=0;i<4;i++){int c=l->p[i]+R;if(c<0||c>=W){printf("range\n");exit(1);}ix=ix*W+c;}
  if(!cache[ix]){cache[ix]=malloc(6*sizeof(A6));if(arcs(l,cache[ix])!=6)exit(1);}return cache[ix];}
static int d1(const L*a,const L*b){int d=0;for(int i=0;i<4;i++)d+=abs(a->p[i]-b->p[i]);return d;}
static L start;static uint64_t ph0;static long cnt,zero,zres;static int N;
static int store;static uint64_t*sm;static uint32_t*sr;static long ns;
static void rec(const L*v,uint64_t ph,int k,uint64_t m,uint32_t r){ /* k arcs used, at v, last plaquette ph */
  if(k==N){ if(d1(v,&start)==0&&ph!=ph0){cnt++;if(!m)zero++;if(!r)zres++;if(store){sm[ns]=m;sr[ns]=r;ns++;}}return;}
  if(d1(v,&start)>2*(N-k))return;
  A6*a=get(v);for(int e=0;e<6;e++)if(a[e].ph!=ph)rec(&a[e].to,a[e].ph,k+1,m^a[e].m,r^a[e].r);}
static int c64(const void*a,const void*b){uint64_t x=*(uint64_t*)a,y=*(uint64_t*)b;return x<y?-1:x>y;}
static int c32(const void*a,const void*b){uint32_t x=*(uint32_t*)a,y=*(uint32_t*)b;return x<y?-1:x>y;}
int main(int c,char**v){int maxN=atoi(v[1]),maxM=atoi(v[2]);if(c>4){S0=atoi(v[3]);S1=atoi(v[4]);}
  cache=calloc((long)W*W*W*W,sizeof(A6*));
  /* types */
  int nsel=0;for(int r=0;r<256;r++){L l;int t=r;for(int i=3;i>=0;i--){l.p[i]=t%4;t/=4;}int odd=0;for(int i=0;i<4;i++)odd+=l.p[i]&1;if(odd!=1)continue;if(sel(&l))nsel++;else typ[r]=ntyp++;}
  printf("colours %d,%d: selected residues %d, complementary types %d\n",S0,S1,nsel,ntyp);
  L s0={{1,0,0,0}},best;int f=0;for(int x=0;x<4&&!f;x+=2)for(int y=0;y<4&&!f;y+=2){L l=s0;l.p[1]=x;l.p[2]=y;if(sel(&l)){best=l;f=1;}}
  start=best;
  printf("length: all, zero physical mark, zero residue (six start arcs)\n");
  for(N=4;N<=maxN;N+=2){cnt=zero=zres=0;A6*a=get(&start);for(int e=0;e<6;e++){ph0=a[e].ph;rec(&a[e].to,a[e].ph,1,a[e].m,a[e].r);}
    printf("%2d: %ld %ld %ld\n",N,cnt,zero,zres);fflush(stdout);}
  /* anchor: complementary link */
  L an=s0;f=0;for(int x=0;x<4&&!f;x+=2)for(int y=0;y<4&&!f;y+=2){L l=s0;l.p[1]=x;l.p[2]=y;if(!sel(&l)){an=l;f=1;}}
  printf("length: words through a complementary link (12 arcs)/2, largest multiplicity of one physical mark containing it /2, of one residue /2\n");
  sm=malloc(60000000L*8);sr=malloc(60000000L*4);store=1;uint64_t ka=key(&an);(void)ka;
  for(N=4;N<=maxM;N+=2){ns=0;cnt=zero=zres=0;int na=0;int i=dir(&an);
    for(int j=0;j<4;j++)if(j!=i)for(int s=-1;s<=1;s+=2){L o[3];plaq(&an,j,s,o);uint64_t ph=phash(&an,j,s);
      for(int k=0;k<3;k++)if(sel(&o[k])){start=o[k];ph0=ph;A6*a=get(&start);for(int e=0;e<6;e++)if(a[e].ph==ph){na++;rec(&a[e].to,a[e].ph,1,a[e].m,a[e].r);}}}
    long n=ns;qsort(sm,n,8,c64);long b1=0,run=0;for(long q=0;q<n;q++){run=(q&&sm[q]==sm[q-1])?run+1:1;if(sm[q]&&run>b1)b1=run;}
    qsort(sr,n,4,c32);long b2=0,bz=0;run=0;for(long q=0;q<n;q++){run=(q&&sr[q]==sr[q-1])?run+1:1;if(!sr[q]){if(run>bz)bz=run;}else if(run>b2)b2=run;}
    printf("%2d: arcs %d words/2 %.1f  max mark/2 %.1f  max nonzero residue/2 %.1f  zero residue/2 %.1f\n",N,na,n/2.0,b1/2.0,b2/2.0,bz/2.0);fflush(stdout);}
  return 0;}
