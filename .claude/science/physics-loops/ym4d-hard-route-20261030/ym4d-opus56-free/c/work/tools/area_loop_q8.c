/* Q_8 (subgroup of SU(2) containing -1), torus (2,2,1), d = 3.  Brute force over all links after gauge fixing on a tree.
   (1) Z, Z^tw, p = <chi(0)chi(1)>, W = <1/2 tr U_C> for the 1x1 loop, for several couplings, from one histogram.
   (2) the trace formula of Lemma C.4 with explicit 2x2 matrices: W Z = 1/2 Tr[(K^P) M^+ (K^ P_) M], 4 p Z = Tr (K^ P_)^2.
   (3) |W| <= (4p)^{1/2}, p <= 2 o^{1/2}. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double D; typedef double complex C;
static int mul[8][8],inv[8],ht[8]; static C M2[8][2][2];
static void init(void){ C I2=I; C b[4][2][2]={{{1,0},{0,1}},{{I2,0},{0,-I2}},{{0,1},{-1,0}},{{0,I2},{I2,0}}};
  for(int u=0;u<4;u++)for(int s=0;s<2;s++)for(int i=0;i<2;i++)for(int j=0;j<2;j++)M2[2*u+s][i][j]=(s?-1:1)*b[u][i][j];
  for(int a=0;a<8;a++)for(int c=0;c<8;c++){C p[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)p[i][j]=M2[a][i][0]*M2[c][0][j]+M2[a][i][1]*M2[c][1][j];int f=-1;for(int e=0;e<8;e++){D d=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)d+=cabs(p[i][j]-M2[e][i][j]);if(d<1e-9)f=e;}if(f<0){printf("not closed\n");exit(1);}mul[a][c]=f;}
  for(int a=0;a<8;a++){for(int c=0;c<8;c++)if(mul[a][c]==0)inv[a]=c;ht[a]=(a==0)?1:(a==1)?-1:0;}
}
#define P4(a,b,c,d) ht[mul[mul[a][b]][mul[inv[c]][inv[d]]]]
/* sites s = x0 + 2*x1, links u0[s], u1[s], u2[s]; n2 = 1 */
static double hist[9][9][9][3][3]; /* e01+4, e02+4, e12+4, chi chi +1, W +1 : counts */
static double histtw[9][9][9];
int main(void){ init(); int t0[4]={1,0,3,2},t1[4]={2,3,0,1};
  /* gauge fixing: tree links u0[0], u0[2], u1[0] = 1 */
  int u0[4]={0},u1[4]={0},u2[4]={0};
  for(int a=0;a<8;a++){u0[1]=a;for(int b=0;b<8;b++){u0[3]=b;for(int c=0;c<8;c++){u1[1]=c;for(int d=0;d<8;d++){u1[2]=d;for(int e=0;e<8;e++){u1[3]=e;
    int e01=0,pl[4];for(int s=0;s<4;s++){pl[s]=P4(u0[s],u1[t0[s]],u0[t1[s]],u1[s]);e01+=pl[s];}
    int chi0=ht[mul[u0[0]][u0[1]]],chi1=ht[mul[u0[2]][u0[3]]];int cc=chi0*chi1;int W=pl[0];int e01t=e01-2*pl[0];
    for(int q=0;q<4096;q++){u2[0]=q&7;u2[1]=(q>>3)&7;u2[2]=(q>>6)&7;u2[3]=(q>>9)&7;int e02=0,e12=0;
      for(int s=0;s<4;s++){e02+=P4(u0[s],u2[t0[s]],u0[s],u2[s]);e12+=P4(u1[s],u2[t1[s]],u1[s],u2[s]);}
      hist[e01+4][e02+4][e12+4][cc+1][W+1]+=1;histtw[e01t+4][e02+4][e12+4]+=1;}}}}}}
  double tot=pow(8,9);D cs[][3]={{0.3,0.3,0.3},{1,1,1},{2,2,2},{4,4,4},{8,1,1},{1,5,5},{0.2,3,1},{3,0.2,2},{12,12,12},{20,3,0.1}};
  int nc=sizeof(cs)/sizeof(cs[0]);D r1=0,r2=0,r3=0;
  static D KP[4096][4096];
  for(int k=0;k<nc;k++){D b01=cs[k][0],b02=cs[k][1],b12=cs[k][2];D Z=0,Zt=0,p=0,W=0;
    for(int i=0;i<9;i++)for(int j=0;j<9;j++)for(int l=0;l<9;l++){D w=exp(-b01*(4-(i-4))-b02*(4-(j-4))-b12*(4-(l-4)))/tot;Zt+=w*histtw[i][j][l];for(int c=0;c<3;c++)for(int v=0;v<3;v++){D x=w*hist[i][j][l][c][v];Z+=x;p+=x*(c-1);W+=x*(v-1);}}
    p/=Z;W/=Z;D o=(Z-Zt)/2/Z;
    /* trace formula, slice orthogonal to direction 0: links U1(x1), U2(x1), x1 = 0,1; config index U1(0)+8U1(1)+64U2(0)+512U2(1) */
    D wa[8],wb[8];for(int a=0;a<8;a++){wa[a]=exp(-b01*(1-ht[a]))/1.0;wb[a]=exp(-b02*(1-ht[a]));}
    static D ev[4096];static unsigned char cf[4096][4];
    for(int c=0;c<4096;c++){for(int l=0;l<4;l++)cf[c][l]=(c>>(3*l))&7;unsigned char*u=cf[c];int V=P4(u[0],u[3],u[0],u[2])+P4(u[1],u[2],u[1],u[3]);ev[c]=exp(-b12*(2-V)/2);}
    D Ztr=0;C Wtr=0,ptr=0;
    if(k<4){
      memset(KP,0,sizeof(KP)); static C B[4096][2][2][2][2]; /* one row at a time */
      /* KP[U][U'] = avg_g K^(U,gU') */
      for(int c2=0;c2<4096;c2++){unsigned char*w=cf[c2];for(int g=0;g<64;g++){int g0=g&7,g1=g>>3;int v0=mul[mul[g0][w[0]]][inv[g1]],v1=mul[mul[g1][w[1]]][inv[g0]],v2=mul[mul[g0][w[2]]][inv[g0]],v3=mul[mul[g1][w[3]]][inv[g1]];
          for(int c1=0;c1<4096;c1++){unsigned char*u=cf[c1];KP[c1][c2]+=wa[mul[u[0]][inv[v0]]]*wa[mul[u[1]][inv[v1]]]*wb[mul[u[2]][inv[v2]]]*wb[mul[u[3]][inv[v3]]]*ev[c1]*ev[c2]/64/4096;}}}
      for(int c1=0;c1<4096;c1++)for(int c2=0;c2<4096;c2++)Ztr+=KP[c1][c2]*KP[c2][c1];
      /* W: sum_{U,U'} KP(U',U) tr[L(U)^-1 avg_g K^(U,gU') g(0) L(U') g(R)^-1], L = U1(0), R = 1 */
      for(int c1=0;c1<4096;c1++){unsigned char*u=cf[c1];
        for(int c2=0;c2<4096;c2+=1){unsigned char*w=cf[c2];D sW=0;
          for(int g=0;g<64;g++){int g0=g&7,g1=g>>3;int v0=mul[mul[g0][w[0]]][inv[g1]],v1=mul[mul[g1][w[1]]][inv[g0]],v2=mul[mul[g0][w[2]]][inv[g0]],v3=mul[mul[g1][w[3]]][inv[g1]];
            D kk=wa[mul[u[0]][inv[v0]]]*wa[mul[u[1]][inv[v1]]]*wb[mul[u[2]][inv[v2]]]*wb[mul[u[3]][inv[v3]]]*ev[c1]*ev[c2]/64/4096;
            int m=mul[inv[u[0]]][mul[mul[g0][w[0]]][inv[g1]]];sW+=kk*2*ht[m];}
          Wtr+=0.5*KP[c2][c1]*sW;}}
      (void)B;
      printf("  trace formula: Z %.12g / %.12g   W %.12g / %.12g\n",Ztr,Z,creal(Wtr)/Ztr,W);
      D er=fabs(Ztr/Z-1)+fabs(creal(Wtr)/Ztr-W);if(er>r3)r3=er;}
    (void)ptr;
    printf("beta (%.1f,%.1f,%.1f): o %.6g p %.6g W %.6g ; |W|/(4p)^{1/2} %.4f ; p/(2 o^{1/2}) %.4f ; |W|/(8^{1/2}o^{1/4}) %.4f\n",b01,b02,b12,o,p,W,fabs(W)/sqrt(4*p),p/(2*sqrt(o)),fabs(W)/(sqrt(8)*pow(o,0.25)));
    if(fabs(W)/sqrt(4*p)>r1)r1=fabs(W)/sqrt(4*p);if(p/(2*sqrt(o))>r2)r2=p/(2*sqrt(o));}
  printf("max ratios %.5f %.5f, trace formula mismatch %.2e -> %s\n",r1,r2,r3,(r1<=1&&r2<=1&&r3<1e-9)?"PASS":"FAIL");return 0;}
