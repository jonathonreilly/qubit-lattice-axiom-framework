/* peel_margin.c  --  exact integer certificate for Lemma PEEL of library/gap-middle-fable.md.
 *
 * Lattice Z^4, directions 0..3.  Orientations o = 0..5 are the pairs mu<nu in the order
 * (0,1),(0,2),(0,3),(1,2),(1,3),(2,3).  A plaquette is (o; x), x its base point; its links are
 * (x,mu), (x+e_mu,nu), (x+e_nu,mu), (x,nu).  Its CLASS is (o; x_rho mod 2, x_sigma mod 2), where
 * rho<sigma are the two transverse directions.  There are 24 classes.  A PATTERN is a set of
 * classes, coded as a 24-bit integer (bit = 4*o + 2*(x_rho&1) + (x_sigma&1)).  S(pattern) is the
 * set of all plaquettes whose class is in the pattern.
 *
 * Total order on plaquettes, for a permutation "pr" of the directions (pr[d] = significance of
 * direction d): compare base points lexicographically, most significant direction first; for equal
 * base points compare the orientation index.
 *
 * Rule.  A plaquette p in S is ACCEPTED if it has a link l such that no plaquette of S that
 * precedes p contains l.  Then the accepted plaquettes, listed in the total order, have the
 * property: each one has a link that lies in no earlier accepted plaquette.
 *
 * For a plaquette away from any wrap-around the rule depends only on the parity vector of x.
 * So there are 96 TYPES (o; x mod 2), and acc(pattern, pr) = number of accepted types.
 * best(pattern) = max over the 24 permutations.  Each class holds 4 types, so S holds
 * 4*popcount(pattern) types.  The program prints, for each popcount k = 1..23,
 *     min over patterns of popcount k of ( best - 2k ),
 * that is 16 x (accepted density per site - half the density of S).  Lemma PEEL needs min >= 1.
 * It also prints the same for k = 24 (must be 0) and a 64-bit checksum of the table of "best".
 *
 * Build:  cc -O2 -o peel_margin peel_margin.c      Run:  nice ./peel_margin
 * Query: ./peel_margin 0x7fffff 0x000001 ...  prints best and one best permutation per pattern.
 * One process, one thread, a few MB of memory.  Integers only.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static const int ORI[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static int ori_index(int a, int b){ if(a>b){int t=a;a=b;b=t;} for(int o=0;o<6;o++) if(ORI[o][0]==a&&ORI[o][1]==b) return o; return -1; }
static void transverse(int o, int *rho, int *sigma){
  int mu=ORI[o][0], nu=ORI[o][1], c=0, t[2];
  for(int d=0;d<4;d++) if(d!=mu&&d!=nu) t[c++]=d;
  *rho=t[0]; *sigma=t[1];
}
static int class_bit(int o, const int x[4]){
  int rho, sigma; transverse(o,&rho,&sigma);
  return 4*o + 2*(((x[rho]%2)+2)%2) + (((x[sigma]%2)+2)%2);
}
/* does plaquette (o2; x+off) precede plaquette (o; x) ?  */
static int precedes(int o2, const int off[4], int o, const int pr[4]){
  int best=-1, bd=-1;
  for(int d=0;d<4;d++) if(off[d]!=0 && pr[d]>best){best=pr[d]; bd=d;}
  if(bd<0) return o2<o;
  return off[bd]<0;
}

#define NPERM 24
#define NTYPE 96
static uint32_t pbit[NTYPE];             /* class bit of the type                         */
static uint32_t mask[NPERM][NTYPE][4];   /* classes of the earlier plaquettes on each link */

int main(int argc, char **argv){
  int perms[NPERM][4], np=0;
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++){
    if(a==b||a==c||a==d||b==c||b==d||c==d) continue;
    perms[np][0]=a;perms[np][1]=b;perms[np][2]=c;perms[np][3]=d; np++;
  }
  for(int o=0;o<6;o++) for(int par=0;par<16;par++){
    int ty=16*o+par, x[4]; for(int d=0;d<4;d++) x[d]=(par>>d)&1;
    int mu=ORI[o][0], nu=ORI[o][1];
    pbit[ty]=1u<<class_bit(o,x);
    /* the four links (y,dir): y = x + shift */
    int ldir[4]={mu,nu,mu,nu};
    int lsh[4][4]={{0,0,0,0},{0,0,0,0},{0,0,0,0},{0,0,0,0}};
    lsh[1][mu]=1;   /* (x+e_mu, nu) */
    lsh[2][nu]=1;   /* (x+e_nu, mu) */
    for(int ip=0;ip<NPERM;ip++) for(int l=0;l<4;l++){
      uint32_t m=0; int dd=ldir[l];
      for(int e=0;e<4;e++){ if(e==dd) continue;
        int o2=ori_index(dd,e);
        for(int back=0;back<2;back++){
          int off[4], y[4];
          for(int d=0;d<4;d++){ off[d]=lsh[l][d]; }
          if(back) off[e]-=1;
          int same=(o2==o); for(int d=0;d<4;d++) if(off[d]!=0) same=0;
          if(same) continue;                       /* the plaquette itself */
          if(!precedes(o2,off,o,perms[ip])) continue;
          for(int d=0;d<4;d++) y[d]=x[d]+off[d];
          m |= 1u<<class_bit(o2,y);
        }
      }
      mask[ip][ty][l]=m;
    }
  }
  if(argc>1){   /* query mode: print best(pattern) for the patterns given as hex arguments */
    for(int i=1;i<argc;i++){
      uint32_t pat=(uint32_t)strtoul(argv[i],NULL,16)&0xffffffu; int best=0, bp=0;
      for(int ip=0;ip<NPERM;ip++){ int acc=0;
        for(int ty=0;ty<NTYPE;ty++){ if(!(pat&pbit[ty])) continue; const uint32_t *m=mask[ip][ty];
          if(!(pat&m[0])||!(pat&m[1])||!(pat&m[2])||!(pat&m[3])) acc++; }
        if(acc>best){best=acc;bp=ip;} }
      printf("0x%06x best %d perm %d%d%d%d\n",pat,best,perms[bp][0],perms[bp][1],perms[bp][2],perms[bp][3]);
    }
    return 0;
  }
  int minm[25]; uint32_t argmin[25]; uint64_t cnt[25]; uint64_t hist[25][8];
  for(int k=0;k<25;k++){minm[k]=1000;argmin[k]=0;cnt[k]=0;for(int j=0;j<8;j++)hist[k][j]=0;}
  uint64_t chk=1469598103934665603ULL;
  for(uint32_t pat=0; pat<(1u<<24); pat++){
    int best=0;
    for(int ip=0;ip<NPERM;ip++){
      int acc=0;
      for(int ty=0;ty<NTYPE;ty++){
        if(!(pat&pbit[ty])) continue;
        const uint32_t *m=mask[ip][ty];
        if(!(pat&m[0])||!(pat&m[1])||!(pat&m[2])||!(pat&m[3])) acc++;
      }
      if(acc>best) best=acc;
    }
    int k=__builtin_popcount(pat), mg=best-2*k;
    chk=(chk^(uint64_t)best)*1099511628211ULL;
    cnt[k]++;
    if(mg<minm[k]){minm[k]=mg;argmin[k]=pat;}
    if(mg>=0 && mg<8) hist[k][mg]++; 
  }
  printf("popcount  patterns   min(best-2k)   argmin(hex)   #patterns with best-2k = 0,1,2,3\n");
  int ok=1;
  for(int k=0;k<25;k++){
    printf("%2d %10llu %6d        0x%06x     %llu %llu %llu %llu\n",k,(unsigned long long)cnt[k],minm[k],argmin[k],
      (unsigned long long)hist[k][0],(unsigned long long)hist[k][1],(unsigned long long)hist[k][2],(unsigned long long)hist[k][3]);
    if(k>=1&&k<=23&&minm[k]<1) ok=0;
  }
  printf("checksum of best table (FNV-1a over 2^24 values): %016llx\n",(unsigned long long)chk);
  printf(ok? "RESULT: PEEL-OK: every mixed pattern has best - 2k >= 1\n" : "RESULT: PEEL-FAIL\n");
  return ok?0:1;
}
