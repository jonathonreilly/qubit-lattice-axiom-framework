// exact Z2 d=3 test of "(c) for every integer L>=2 n_0": boxes (L,2^m n1,2^p n2), L=3,5,6,7 with n=(1,1,1),(1,1,2),(2,1,1),(3,1,1): o <= .037 q^{2^{m-1}L/n0} at p=k+m+2 and c_R(L; N1 large) decay
#define main main_unused
#include "z2dual.c"
#undef main
int main(void){srand(7);double worst=0;long cnt=0;int bx[][3]={{1,1,1},{1,1,2},{2,1,1},{3,1,1},{1,2,1}};
  for(int t0=0;t0<1500;t0++){int*n=bx[rand()%5];double t[3];for(int i=0;i<3;i++)t[i]=exp(log(3e-3)+rnd()*log(200.0));if(n[0]*n[1]*n[2]>4)continue;
    double e;{int m[3]={2*n[0],2*n[1],2*n[2]};int a[3]={m[0]*m[1],m[0]*m[2],m[1]*m[2]};(void)a;e=eps(n,t);} if(e>0.01||e<1e-7)continue;double q=50*e;
    for(int L=2*n[0];L<=7;L++){int k=0;while((n[0]<<(k+1))<=L)k++; if(k<1)continue;
      for(int m=k;m<=k+1;m++){int p=k+m+2;int b[3]={L,n[1]<<m,n[2]<<p};if(b[0]*b[1]>10)continue; // time = direction 2 (transverse); plane (0,1) odd part = F-odd
        double o=boxt(b,t,2).o[2];if(o<1e-11)continue;double bd=0.037*pow(q,pow(2,m-1)*L/(double)n[0]);cnt++;if(o/bd>worst)worst=o/bd;}}}
  printf("odd/any L: %ld boxes, worst o/(0.037 X_m) = %.3g\n",cnt,worst);return 0;}
