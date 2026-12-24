/* Z2 lattice gauge weights 1+t_p s_p on the 3^3 torus with arbitrary 0<=t_p<=1: Z = sum over closed surfaces prod t_p,
   evaluated exactly through the dual spin representation (8 twists, transfer matrix over 3 layers of 2^9 spins).
   Tests (a) display (1965) as printed, (b) the corrected statement: for every octant sigma the three plaquettes at corner x. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int S(int a,int b,int c){a=((a%3)+3)%3;b=((b%3)+3)%3;c=((c%3)+3)%3;return a+3*b+9*c;}
/* t[k][v] : weight of the plaquette with normal k based at v (k=2: 12-plane, k=1: 13-plane, k=0: 23-plane) */
static double Zt(double t[3][27]){
  /* spins on cubes C(v); plaquette with normal k based at v separates C(v) and C(v-e_k); twist tau_k on all links of direction k with v_k=0 */
  double tot=0; static double D[3][512];
  for(int tw=0;tw<4;tw++){ int t0=tw&1,t1=tw>>1&1;
    for(int z=0;z<3;z++)for(int s=0;s<512;s++){double p=1; for(int y=0;y<3;y++)for(int x=0;x<3;x++){int c=s>>(x+3*y)&1;
        int l=s>>((x+2)%3+3*y)&1, d=s>>(x+3*((y+2)%3))&1; int X0=c^l^(x==0?t0:0), X1=c^d^(y==0?t1:0);
        if(X0)p*=t[0][S(x,y,z)]; if(X1)p*=t[1][S(x,y,z)]; } D[z][s]=p; }
    for(int t2=0;t2<2;t2++){
      double tr=0; static double v[512];
      for(int s0=0;s0<256;s0++){ /* global flip symmetry: fix one spin of layer 2 */
        memset(v,0,sizeof v); v[s0]=1; /* state of layer 2 */
        for(int z=0;z<3;z++){ /* go from layer z-1 to layer z through plaquettes with normal 2 based at height z */
          for(int i=0;i<9;i++){ double w=t[2][S(i%3,i/3,z)]; int fl=(z==0)?t2:0; double a=fl?w:1,b=fl?1:w; int m=1<<i;
            for(int s=0;s<512;s++) if(!(s&m)){double p=v[s],q=v[s|m]; v[s]=a*p+b*q; v[s|m]=b*p+a*q;} }
          for(int s=0;s<512;s++)v[s]*=D[z][s]; }
        tr+=v[s0]; }
      tot+=tr; } }
  return tot; }
static double U(double a,double b,double c){ /* uniform with normals 0,1,2 */ double t[3][27]; for(int v=0;v<27;v++){t[0][v]=a;t[1][v]=b;t[2][v]=c;} return Zt(t);}
int main(void){
  double t[3][27]; for(int k=0;k<3;k++)for(int v=0;v<27;v++)t[k][v]=.415; printf("check T_.415(0) = %.6f (refG_codes gives 1.169419)\n",Zt(t));
  srand48(12345); int viol=0,viol2=0,n=0; double worst=1e9,worst2=1e9;
  for(int trial=0;trial<24;trial++){
    double w[3][27]; int kind=trial%4;
    for(int k=0;k<3;k++)for(int v=0;v<27;v++){double r=drand48(); w[k][v]= kind==0? r : kind==1? (r<.5?0.05:.9) : kind==2? (r<.3?1.:.2) : .5*r;}
    if(trial==23){memset(w,0,sizeof w); w[2][0]=w[2][S(0,0,1)]=w[1][0]=w[1][S(0,1,0)]=w[0][0]=w[0][S(1,0,0)]=.8;}
    double L=log(Zt(w)), R1=0,R2=0;
    for(int z=0;z<9*3;z++){int a=z%3,b=(z/3)%3,c=z/9;
      /* text: plaquette (v;ij) <-> z=v-e_i-e_j, i.e. v=z+e_i+e_j */
      R1+=log(U(w[0][S(a,b+1,c+1)],w[1][S(a+1,b,c+1)],w[2][S(a+1,b+1,c)]))/27;
      for(int o=0;o<8;o++){int dx=(o&1)?-1:0,dy=(o&2)?-1:0,dz=(o&4)?-1:0; /* base of the plaquette at corner (a,b,c) in octant o */
        R2+=log(U(w[0][S(a,b+dy,c+dz)],w[1][S(a+dx,b,c+dz)],w[2][S(a+dx,b+dy,c)]))/216;}
    }
    n++; if(L>R1+1e-12)viol++; if(L>R2+1e-12)viol2++; if(R1-L<worst)worst=R1-L; if(R2-L<worst2)worst2=R2-L;
    printf("trial %2d kind %d: log Z=%.8f  text (1965)=%.8f %s   corrected=%.8f %s\n",trial,kind,L,R1,L>R1+1e-12?"VIOLATED":"ok",R2,L>R2+1e-12?"VIOLATED":"ok"); fflush(stdout);
  }
  printf("violations: text %d of %d, corrected %d of %d; smallest margins %.3e , %.3e\n",viol,n,viol2,n,worst,worst2);
  return 0;}
