#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
/* q[a][v]: plaquette with normal axis a, based at v=(x0,x1,x2) (the two directions are the other axes) */
static double q[3][27];
static int id(int x,int y,int z){return ((x%3+3)%3)+3*((y%3+3)%3)+9*((z%3+3)%3);}
/* dual spins live on cubes (base c). plaquette normal a at v separates cube v and cube v-e_a */
static double Zcalc(double qq[3][27]){
  double tot=0;
  for(int t=0;t<8;t++){
    /* seam for axis a: the plaquettes with normal a at x_a=0 */
    static double H[3][512]; static double A[3][9][2];
    for(int z=0;z<3;z++){
      for(int s=0;s<512;s++){
        double w=1;
        for(int y=0;y<3&&w!=0;y++)for(int x=0;x<3;x++){
          int c=(s>>(x+3*y))&1;
          int c0=(s>>(((x+2)%3)+3*y))&1, c1=(s>>(x+3*((y+2)%3)))&1;
          int d0=c^c0^((x==0)?(t&1):0), d1=c^c1^((y==0)?((t>>1)&1):0);
          if(d0) w*=qq[0][id(x,y,z)];
          if(d1) w*=qq[1][id(x,y,z)];
        }
        H[z][s]=w;
      }
      /* links between layer z-1 and z: plaquettes normal 2 at height z */
      for(int k=0;k<9;k++){ int f=(z==0)?((t>>2)&1):0; double qv=qq[2][id(k%3,k/3,z)];
        A[z][k][0]= f? qv:1; /* equal spins */ A[z][k][1]= f? 1:qv; }
    }
    /* trace of H0 A1 H1 A2 H2 A0 */
    static double v[512],u[512];
    for(int s0=0;s0<512;s0++){
      if(H[0][s0]==0) continue;
      memset(v,0,sizeof v); v[s0]=H[0][s0];
      for(int step=1;step<=3;step++){
        int z=step%3;
        for(int k=0;k<9;k++){ int b=1<<k;
          for(int s=0;s<512;s++) if(!(s&b)){ double a=v[s],c=v[s|b];
            u[s]=A[z][k][0]*a+A[z][k][1]*c; u[s|b]=A[z][k][1]*a+A[z][k][0]*c; }
          memcpy(v,u,sizeof v);
        }
        if(step<3) for(int s=0;s<512;s++) v[s]*=H[z][s];
      }
      tot+=v[s0];
    }
  }
  return tot/2;
}
static double Zu(double a,double b,double c){ double w[3][27]; for(int v=0;v<27;v++){w[0][v]=a;w[1][v]=b;w[2][v]=c;} return Zcalc(w);}
/* cache for 0/1 patterns */
static double cache[8]; static int have=0;
static double Zu01(double a,double b,double c){
  if((a==0||a==1)&&(b==0||b==1)&&(c==0||c==1)){ int k=(int)a+2*(int)b+4*(int)c;
    if(!have){ for(int i=0;i<8;i++) cache[i]=Zu(i&1,(i>>1)&1,(i>>2)&1); have=1; } return cache[k]; }
  return Zu(a,b,c);
}
static void test(const char*name,int*okS,int*okC,double*mS,double*mC,int verbose){
  double lz=log(Zcalc(q)), S=0, C=0;
  for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++){
    /* plaquette with normal a and new index n is based at n+e_i+e_j */
    double w0=q[0][id(x,y+1,z+1)], w1=q[1][id(x+1,y,z+1)], w2=q[2][id(x+1,y+1,z)];
    S+=log(Zu01(w0,w1,w2))/27;
    for(int k=0;k<8;k++){ double c0=q[0][id(x+(k&1),y,z)], c1=q[1][id(x,y+((k>>1)&1),z)], c2=q[2][id(x,y,z+((k>>2)&1))];
      C+=log(Zu01(c0,c1,c2))/216; }
  }
  if(verbose) printf("%s: Z=%.6f  stated bound=%.6f  corrected bound=%.6f\n",name,exp(lz),exp(S),exp(C));
  *okS=(lz<=S+1e-9); *okC=(lz<=C+1e-9); *mS=S-lz; *mC=C-lz;
}
int main(int argc,char**argv){
  int a,b; double m,n;
  /* sanity: uniform q=1 counts closed surfaces 2^29, 2^10, 2^3 */
  printf("counts: log2 Zunif(1,1,1)=%.6f  (1,1,0)=%.6f  (1,0,0)=%.6f\n",log2(Zu(1,1,1)),log2(Zu(1,1,0)),log2(Zu(1,0,0)));
  memset(q,0,sizeof q);
  for(int s=0;s<2;s++){ q[0][id(s,0,0)]=1; q[1][id(0,s,0)]=1; q[2][id(0,0,s)]=1; }
  test("one cube, q=1",&a,&b,&m,&n,1); printf("   stated %s, corrected %s\n",a?"holds":"FAILS",b?"holds":"FAILS");
  srand(argc>1?atoi(argv[1]):1);
  int N=argc>2?atoi(argv[2]):300, fS=0,fC=0; double wS=1e9,wC=1e9;
  for(int it=0;it<N;it++){ /* random 0/1 patterns with random density, plus unions of cubes */
    double p=(rand()%100)/100.0; memset(q,0,sizeof q);
    if(it%2) { for(int i=0;i<3;i++)for(int v=0;v<27;v++) q[i][v]=(rand()/(double)RAND_MAX<p); }
    else { int nc=1+rand()%6; for(int c=0;c<nc;c++){ int x=rand()%3,y=rand()%3,z=rand()%3; for(int s=0;s<2;s++){ q[0][id(x+s,y,z)]=1; q[1][id(x,y+s,z)]=1; q[2][id(x,y,z+s)]=1; } } }
    test("",&a,&b,&m,&n,0); fS+=!a; fC+=!b; if(m<wS)wS=m; if(n<wC)wC=n; }
  printf("random 0/1 patterns: %d trials; stated bound fails %d times (worst log margin %.4f); corrected fails %d times (worst log margin %.4f)\n",N,fS,wS,fC,wC);
  return 0;
}
