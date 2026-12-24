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

/* second program: many sparse patterns, where the inequality is closest to equality */
int main(int ac,char**av){ int T=ac>1?atoi(av[1]):60; srand48(ac>2?atol(av[2]):4711); int viol=0,viol2=0; double w1=1e9,w2=1e9,rel=1e9;
  for(int trial=0;trial<T;trial++){ double w[3][27]; memset(w,0,sizeof w); int kind=trial%6; double t=(double[]){.2,.4,.6,.8,.95}[lrand48()%5];
    if(kind<4){ int nc=1+lrand48()%(kind==0?2:kind==1?4:kind==2?8:14); /* boundary-type patterns: faces of nc random cubes */
      for(int q=0;q<nc;q++){int c[3]={(int)(lrand48()%3),(int)(lrand48()%3),(int)(lrand48()%3)}; for(int k=0;k<3;k++){int d[3]={c[0],c[1],c[2]}; w[k][S(d[0],d[1],d[2])]=t*(.7+.3*drand48()); d[k]++; w[k][S(d[0],d[1],d[2])]=t*(.7+.3*drand48());} } }
    else if(kind==4){ for(int k=0;k<3;k++)for(int v=0;v<27;v++)w[k][v]=drand48()<.45?t:0; }
    else { /* one full plane plus random */ int h=lrand48()%3,k0=lrand48()%3; for(int v=0;v<27;v++){int c[3]={v%3,(v/3)%3,v/9}; if(c[k0]==h)w[k0][v]=t;} for(int k=0;k<3;k++)for(int v=0;v<27;v++)if(drand48()<.2)w[k][v]=t; }
    double L=log(Zt(w)),R1=0,R2=0; 
    for(int z=0;z<27;z++){int a=z%3,b=(z/3)%3,c=z/9; R1+=log(U(w[0][S(a,b+1,c+1)],w[1][S(a+1,b,c+1)],w[2][S(a+1,b+1,c)]))/27;
      for(int o=0;o<8;o++){int dx=(o&1)?-1:0,dy=(o&2)?-1:0,dz=(o&4)?-1:0; R2+=log(U(w[0][S(a,b+dy,c+dz)],w[1][S(a+dx,b,c+dz)],w[2][S(a+dx,b+dy,c)]))/216;} }
    int v1=L>R1+1e-12,v2=L>R2+1e-12; viol+=v1;viol2+=v2; if(R1-L<w1)w1=R1-L; if(R2-L<w2)w2=R2-L; if(L>1e-9&&R2/L<rel)rel=R2/L;
    printf("%3d kind %d t=%.2f logZ=%.8f printed=%.8f%s corrected=%.8f%s\n",trial,kind,t,L,R1,v1?" VIOLATED":"",R2,v2?" VIOLATED":""); fflush(stdout); }
  printf("trials %d: printed (1965) violated %d times, corrected version %d times; smallest margins %.3e %.3e; smallest ratio corrected/logZ %.4f\n",T,viol,viol2,w1,w2,rel); return 0; }
