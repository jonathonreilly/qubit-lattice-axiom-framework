/* Referee L: exact test of the Lemma with exponent 1/216 (section 4.5) for the group Z_2 on the 3x3x3 torus.
   Weights 1 + t_p s_p, 0<=t_p<=1 (nonnegative, central, positive kernels).  Z = sum over closed surfaces X of prod_{p in X} t_p.
   Dual form: 27 spins on the dual sites, 8 twists; the dual link of a plaquette is unsatisfied iff the plaquette is in X.
   Plaquettes are labelled (site z=(z1,z2,z3), missing direction m): the plaquette spanned by the two other directions with lower corner z.
   Dual sites = cubes, labelled by their lower corner c. The plaquette (z,m) separates the cubes z and z-e_m.
   Z for uniform weights from the exact table N(n1,n2,n3) of closed surfaces, computed once by enumeration of all 2^26*8 states.
   The octant sigma at the site x: plaquette of missing direction m, spanned by i,j, with corner x, in the quadrant (sigma_i,sigma_j):
   its lower corner is x + min(0,sigma_i) e_i + min(0,sigma_j) e_j. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static int id(int a,int b,int c){a=(a%3+3)%3;b=(b%3+3)%3;c=(c%3+3)%3;return a+3*b+9*c;}
static double cnt[28][28][28];
static uint32_t rot(uint32_t s,int m){ /* shifted configuration: r(z)=s(z-e_m) */
  uint32_t r=0; if(m==0){ /* index a: r(a)=s(a-1) */ uint32_t lo=s&0x3FFFFFFu; (void)lo; r=((s&0x36DB6DBu? 0:0),0); }
  return r;}
static uint32_t M0[3]; /* sites with z_m=0 (the seam of twist m) */
static inline uint32_t sh0(uint32_t s){ /* z1 -> z1+1 mod 3 : bit a+3b+9c from bit a-1 */ return ((s&033333333u*1u)<<1 & 0x7FFFFFFu) ; }
/* generic shifts with precomputed masks */
static uint32_t mA[3],mB[3]; static int sA[3],sB[3];
static inline uint32_t shift(uint32_t s,int m){ return ((s&mA[m])<<sA[m])|((s&mB[m])>>sB[m]); }
static void setup(){ int st[3]={1,3,9}; for(int m=0;m<3;m++){ mA[m]=mB[m]=0; M0[m]=0; for(int c=0;c<3;c++)for(int b=0;b<3;b++)for(int a=0;a<3;a++){int z[3]={a,b,c}; int i=id(a,b,c); if(z[m]<2) mA[m]|=1u<<i; else mB[m]|=1u<<i; if(z[m]==0) M0[m]|=1u<<i;} sA[m]=st[m]; sB[m]=2*st[m]; } }
static void enumerate(){ static uint32_t C[28][28][28]; memset(C,0,sizeof C);
  for(int tw=0;tw<8;tw++){ uint32_t w0=(tw&1)?M0[0]:0,w1=(tw&2)?M0[1]:0,w2=(tw&4)?M0[2]:0;
    for(uint32_t s=0;s<(1u<<26);s++){ int n0=__builtin_popcount(s^shift(s,0)^w0),n1=__builtin_popcount(s^shift(s,1)^w1),n2=__builtin_popcount(s^shift(s,2)^w2); C[n0][n1][n2]++; } }
  for(int i=0;i<28;i++)for(int j=0;j<28;j++)for(int k=0;k<28;k++)cnt[i][j][k]=C[i][j][k]; }
static double Zunif(double t0,double t1,double t2){ double p0[28],p1[28],p2[28]; p0[0]=p1[0]=p2[0]=1; for(int i=1;i<28;i++){p0[i]=p0[i-1]*t0;p1[i]=p1[i-1]*t1;p2[i]=p2[i-1]*t2;} double z=0; for(int i=0;i<28;i++)for(int j=0;j<28;j++){double q=p0[i]*p1[j]; if(q==0) continue; double y=0; for(int k=0;k<28;k++) if(cnt[i][j][k]!=0) y+=cnt[i][j][k]*p2[k]; z+=q*y;} return z; }
/* inhomogeneous Z by three layers in direction 3 */
static double T[27][3]; /* T[z][m] = t of plaquette with lower corner z and missing direction m */
static double Zgen(){ double tot=0;
  for(int tw=0;tw<8;tw++){
    static double D[3][512];
    for(int c=0;c<3;c++) for(int s=0;s<512;s++){ double w=1; for(int b=0;b<3;b++)for(int a=0;a<3;a++){ int me=(s>>(a+3*b))&1; int l0=(s>>(((a+2)%3)+3*b))&1; int l1=(s>>(a+3*((b+2)%3)))&1; int u0=me^l0^((tw&1)&&a==0), u1=me^l1^((tw&2)&&b==0); if(u0) w*=T[id(a,b,c)][0]; if(u1) w*=T[id(a,b,c)][1]; } D[c][s]=w; }
    /* vertical: plaquette (a,b,c;m=2) between cube c and c-1 */
    for(int s0=0;s0<256;s0++){ /* layer c=0 state, global flip factor: use states with bit 8 = 0 */
      double v[512],u[512];
      /* V(0->1): between layer 1 and layer 0: T[id(a,b,1)][2] */
      for(int s=0;s<512;s++) v[s]=0; v[s0]=D[0][s0];
      for(int c=1;c<=3;c++){ int cc=c%3; for(int j=0;j<9;j++){ double t=T[id(j%3,j/3,cc)][2]; int fl=(cc==0)&&(tw&4); for(int s=0;s<512;s++) if(!((s>>j)&1)){ int s1=s|(1<<j); double x=v[s],y=v[s1]; if(!fl){u[s]=x+t*y;u[s1]=t*x+y;} else {u[s]=t*x+y;u[s1]=x+t*y;} } memcpy(v,u,sizeof v);} if(c<3) for(int s=0;s<512;s++) v[s]*=D[c][s]; }
      tot+=v[s0]; }
  }
  return tot; }
static double lemma_log(int which){ /* which=0: exponent 1/216 over (x,sigma); 1: printed (1965) */
  double sum=0; if(which==0){ for(int sg=0;sg<8;sg++) for(int c=0;c<3;c++)for(int b=0;b<3;b++)for(int a=0;a<3;a++){ int o[3]={(sg&1)?-1:0,(sg&2)?-1:0,(sg&4)?-1:0};
        double t0=T[id(a,b+o[1],c+o[2])][0], t1=T[id(a+o[0],b,c+o[2])][1], t2=T[id(a+o[0],b+o[1],c)][2]; sum+=log(Zunif(t0,t1,t2)); } return sum/216; }
  for(int c=0;c<3;c++)for(int b=0;b<3;b++)for(int a=0;a<3;a++){ /* plaquette based at v in directions i,j belongs to site v-e_i-e_j : so site z has plaquette with lower corner z+e_i+e_j */
        double t0=T[id(a,b+1,c+1)][0], t1=T[id(a+1,b,c+1)][1], t2=T[id(a+1,b+1,c)][2]; sum+=log(Zunif(t0,t1,t2)); } return sum/27; }
static uint64_t S=88172645463325252ull; static double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);}
static void randomT(int kind){ for(int z=0;z<27;z++)for(int m=0;m<3;m++){ double t; switch(kind){case 0:t=U();break;case 1:t=U()<0.5?0:1;break;case 2:t=U()<0.3?1:0;break;case 3:t=pow(U(),4);break;case 4:t=1-pow(U(),4);break;case 5:t=U()<0.15?1:0;break;case 6:t=(U()<0.5?0.02:0.98);break;default:t=0.3*U();} T[z][m]=t; } if(kind==7){ /* sparse structure: random closed surfaces */ for(int z=0;z<27;z++)for(int m=0;m<3;m++)T[z][m]=0; int n=1+(int)(4*U()); for(int q=0;q<n;q++){int a=3*U(),b=3*U(),c=3*U(); double w=0.2+0.8*U(); T[id(a,b,c)][0]=T[id(a+1,b,c)][0]=w; T[id(a,b,c)][1]=T[id(a,b+1,c)][1]=w; T[id(a,b,c)][2]=T[id(a,b,c+1)][2]=w;} } }
int main(int argc,char**argv){ int n=argc>1?atoi(argv[1]):200; setup(); enumerate(); double tot=0; for(int i=0;i<28;i++)for(int j=0;j<28;j++)for(int k=0;k<28;k++)tot+=cnt[i][j][k];
  printf("closed surfaces counted: %.0f (expected 2^29 = %.0f), empty: %.0f, area 6 (one cube): %.0f\n",tot,pow(2,29),cnt[0][0][0],cnt[2][2][2]);
  /* control: Zgen with uniform weights = Zunif */ for(int z=0;z<27;z++){T[z][0]=0.3;T[z][1]=0.55;T[z][2]=0.8;} printf("control: Zgen %.12g  Zunif %.12g\n",Zgen(),Zunif(0.3,0.55,0.8));
  /* the paper's counterexample to (1965): one cube */ for(int z=0;z<27;z++)for(int m=0;m<3;m++)T[z][m]=0; double t=0.7; T[id(1,1,1)][0]=T[id(2,1,1)][0]=t;T[id(1,1,1)][1]=T[id(1,2,1)][1]=t;T[id(1,1,1)][2]=T[id(1,1,2)][2]=t; double Z=Zgen(); printf("one cube, t=0.7: Z=%.9f (1+t^6=%.9f); (1965) right side %.9f [(1+t^9)^(2/3)=%.9f]; Lemma right side %.9f\n",Z,1+pow(t,6),exp(lemma_log(1)),pow(1+pow(t,9),2./3),exp(lemma_log(0)));
  int viol=0,viol65=0,cases=0; double minr=1e9; for(int i=0;i<n;i++){ int kind=i%9; randomT(kind); double lz=log(Zgen()); double a=lemma_log(0)-lz,b=lemma_log(1)-lz; cases++; if(a<-1e-10) viol++; if(b<-1e-10) viol65++; double rel=lz>1e-9?a/lz:1e9; if(rel<minr)minr=rel; }
  printf("random sets: %d; violations of the Lemma: %d; violations of (1965): %d; smallest (log rhs - log Z)/log Z = %.4f\n",cases,viol,viol65,minr);
  /* hill climbing: minimise (log rhs - log Z)/log Z */
  double best=1e9; int restarts=argc>2?atoi(argv[2]):6, its=argc>3?atoi(argv[3]):250; for(int r=0;r<restarts;r++){ randomT(r%2?7:0); if(r%2==0) for(int z=0;z<27;z++)for(int m=0;m<3;m++) if(U()<0.6) T[z][m]*=0.2; double lz=log(Zgen()); double cur=lz>1e-6?(lemma_log(0)-lz)/lz:1e9; for(int k=0;k<its;k++){ double sv[27][3]; memcpy(sv,T,sizeof T); int q=1+(int)(3*U()); for(int j=0;j<q;j++){int z=27*U(),m=3*U(); double x=U()<0.25?(U()<0.5?0:1):T[z][m]+0.4*(U()-0.5); if(x<0)x=0;if(x>1)x=1;T[z][m]=x;} lz=log(Zgen()); double f=lz>1e-3?(lemma_log(0)-lz)/lz:1e9; if(f<=cur) cur=f; else memcpy(T,sv,sizeof T);} printf("  hill climb %d: smallest relative margin %.5f (log Z=%.4f)\n",r,cur,log(Zgen())); if(cur<best)best=cur; }
  printf("best attempt to violate: relative margin %.5f (negative would be a violation; 0 is reached at uniform weights)\n",best);
  return 0;}
