// Referee T. The chessboard step behind (B.27) in the 2-d Ising model with field and anisotropic couplings (reflections through sites):
//  E_{8x8}[X] <= (Z_0 Z_1^{-1/4})^{1/4} (E_{4x4}[X^4])^{1/4} for all X>=0 on a closed 2x2 square (3x3 spins).
//  The worst X is (p1/p0)^{1/3}; print sup ratio (must be <=1), and also for exponent 3 instead of 4 (must be violated somewhere if the exponent matters).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static double T8[256][256],T4[16][16],Pw[256][256],tmp[256][256];
static int sp(int r,int i){return (r>>i)&1?1:-1;}
static double row(int r,int W,double Jh,double h){double e=0;for(int i=0;i<W;i++)e+=Jh*sp(r,i)*sp(r,(i+1)%W)+h*sp(r,i);return e;}
int main(){srand(3);double worst=0,worst3=0,lim=0;int ntest=0;
 for(int tr=0;tr<24;tr++){double Jh=1.0*rand()/RAND_MAX-(tr%4==3?0.5:0),Jv=1.0*rand()/RAND_MAX-(tr%4==2?0.5:0),h=(tr%3)?0.6*rand()/RAND_MAX:0;
  for(int a=0;a<256;a++)for(int b=0;b<256;b++){double e=0.5*(row(a,8,Jh,h)+row(b,8,Jh,h));for(int i=0;i<8;i++)e+=Jv*sp(a,i)*sp(b,i);T8[a][b]=exp(e);}
  for(int a=0;a<16;a++)for(int b=0;b<16;b++){double e=0.5*(row(a,4,Jh,h)+row(b,4,Jh,h));for(int i=0;i<4;i++)e+=Jv*sp(a,i)*sp(b,i);T4[a][b]=exp(e);}
  // T8^6
  static double S2[256][256];
  for(int a=0;a<256;a++)for(int b=0;b<256;b++){double x=0;for(int c=0;c<256;c++)x+=T8[a][c]*T8[c][b];S2[a][b]=x;}
  for(int a=0;a<256;a++)for(int b=0;b<256;b++){double x=0;for(int c=0;c<256;c++)x+=S2[a][c]*S2[c][b];tmp[a][b]=x;}
  for(int a=0;a<256;a++)for(int b=0;b<256;b++){double x=0;for(int c=0;c<256;c++)x+=tmp[a][c]*S2[c][b];Pw[a][b]=x;}
  double Z1=0;for(int a=0;a<256;a++)for(int c=0;c<256;c++)Z1+=Pw[a][c]*S2[c][a];
  static double p1[512],p0[512];memset(p1,0,sizeof p1);memset(p0,0,sizeof p0);
  for(int a=0;a<256;a++)for(int b=0;b<256;b++)for(int c=0;c<256;c++){p1[(a&7)|((b&7)<<3)|((c&7)<<6)]+=T8[a][b]*T8[b][c]*Pw[c][a]/Z1;}
  double Z0=0;static double S4[16][16];for(int a=0;a<16;a++)for(int b=0;b<16;b++){double x=0;for(int c=0;c<16;c++)x+=T4[a][c]*T4[c][b];S4[a][b]=x;}
  for(int a=0;a<16;a++)for(int c=0;c<16;c++)Z0+=S4[a][c]*S4[c][a];
  for(int a=0;a<16;a++)for(int b=0;b<16;b++)for(int c=0;c<16;c++)p0[(a&7)|((b&7)<<3)|((c&7)<<6)]+=T4[a][b]*T4[b][c]*S4[c][a]/Z0;
  double s=0,s3=0;for(int i=0;i<512;i++){s+=pow(p1[i],4./3)*pow(p0[i],-1./3);s3+=pow(p1[i],1.5)*pow(p0[i],-0.5);}
  double pref=pow(Z0*pow(Z1,-0.25),0.25);double r=pow(s,0.75)/pref;double r3=pow(s3,2./3)/pref;
  if(r>worst)worst=r;if(r3>worst3)worst3=r3;ntest++;
  printf("Jh=%.3f Jv=%.3f h=%.3f  prefactor=%.4f  sup ratio (exponent 4)=%.6f  [exponent 3: %.4f]\n",Jh,Jv,h,pref,r,r3);}
 printf("worst ratio over %d models: %.6f (must be <=1)\n",ntest,worst);
}
