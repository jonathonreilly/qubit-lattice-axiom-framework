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

/* third program: the face patterns that really occur in (1973): weight active exactly where s_p = eps^{dp} = +1, eps arbitrary link signs.
   eps is sampled with a bias J (J<0 favours s_p=-1, i.e. few active faces). Z_2 analogue with weight 1+t on the active faces. */
int main(int ac,char**av){ int T=ac>1?atoi(av[1]):40; srand48(ac>2?atol(av[2]):99); int viol=0,viol2=0; double w1=1e9,w2=1e9; double Y[4]={0,0,0,0};
  for(int trial=0;trial<T;trial++){ int e[3][27]; for(int i=0;i<3;i++)for(int v=0;v<27;v++)e[i][v]=drand48()<.5?1:-1; double J=(double[]){-3,-1.5,-.7,0}[trial%4]; double t=(double[]){.38,.6,.8}[(trial/4)%3];
    #define SG(k,v,out) {int x=(v)%3,y=((v)/3)%3,z=(v)/9;int a=(k+1)%3,b=(k+2)%3;int c1[3]={x,y,z},c2[3]={x,y,z};c1[a]++;c2[b]++; out=e[a][v]*e[b][S(c1[0],c1[1],c1[2])]*e[a][S(c2[0],c2[1],c2[2])]*e[b][v];}
    for(int sw=0;sw<200;sw++)for(int i=0;i<3;i++)for(int v=0;v<27;v++){ double E0=0,E1=0; for(int f=0;f<2;f++){ e[i][v]*=f?-1:1; double E=0; int c[3]={v%3,(v/3)%3,v/9};
          for(int d=1;d<3;d++){int j=(i+d)%3,k=3-i-j; int m[3]={c[0],c[1],c[2]}; m[j]--; int o; SG(k,v,o); E+=o; int v2=S(m[0],m[1],m[2]); SG(k,v2,o); E+=o;} if(f)E1=E;else E0=E; }
        /* now e is flipped */ if(drand48()>=1/(1+exp(J*(E0-E1))))e[i][v]*=-1; }
    double w[3][27]; int na=0; for(int k=0;k<3;k++)for(int v=0;v<27;v++){int o;SG(k,v,o); w[k][v]=o>0?t:0; na+=o>0;}
    double L=log(Zt(w)),R1=0,R2=0;
    for(int z=0;z<27;z++){int a=z%3,b=(z/3)%3,c=z/9; R1+=log(U(w[0][S(a,b+1,c+1)],w[1][S(a+1,b,c+1)],w[2][S(a+1,b+1,c)]))/27;
      for(int o=0;o<8;o++){int dx=(o&1)?-1:0,dy=(o&2)?-1:0,dz=(o&4)?-1:0; R2+=log(U(w[0][S(a,b+dy,c+dz)],w[1][S(a+dx,b,c+dz)],w[2][S(a+dx,b+dy,c)]))/216;} }
    int v1=L>R1+1e-12,v2=L>R2+1e-12; viol+=v1;viol2+=v2; if(R1-L<w1)w1=R1-L; if(R2-L<w2)w2=R2-L;
    printf("%3d J=%.1f t=%.2f active=%d logZ=%.8f printed=%.8f%s corrected=%.8f%s\n",trial,J,t,na,L,R1,v1?" VIOLATED":"",R2,v2?" VIOLATED":""); fflush(stdout); }
  printf("trials %d: printed (1965) violated %d times, corrected version %d times; smallest margins %.3e %.3e\n",T,viol,viol2,w1,w2); return 0; }
