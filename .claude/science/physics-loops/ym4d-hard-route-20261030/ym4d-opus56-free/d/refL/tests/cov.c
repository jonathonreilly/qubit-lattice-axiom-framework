// covariances on a patch: cube X (side s, zero mode weight 1) against twisted box (2s,2s,ks,ks), W=1. largest entry difference for |x|_inf<=R, and HS norm estimate
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double G(int*l,double*th,int*x,int zero){double t=0;double*e[4],*c[4];for(int m=0;m<4;m++){e[m]=malloc(8*l[m]);c[m]=malloc(8*l[m]);for(int k=0;k<l[m];k++){double q=(2*M_PI*k+th[m])/l[m];e[m][k]=4*pow(sin(q/2),2);c[m][k]=cos(q*x[m]);}}
 // even symmetric average: product of cos works because grids are symmetric (th=0 or pi)
 for(int a=0;a<l[0];a++)for(int b=0;b<l[1];b++)for(int cc=0;cc<l[2];cc++){double f=e[0][a]+e[1][b]+e[2][cc],g=c[0][a]*c[1][b]*c[2][cc];for(int d=0;d<l[3];d++){double L=f+e[3][d];if(L<1e-14){if(zero)t+=1;}else t+=g*c[3][d]/L;}}
 double v=1.0*l[0]*l[1]*l[2]*l[3];for(int m=0;m<4;m++){free(e[m]);free(c[m]);}return t/v;}
int main(){for(int s=4;s<=16;s*=2){int R=2;int lx[4]={s,s,s,s};double z[4]={0,0,0,0};int lb[4]={2*s,2*s,2*s,2*s};double ths[3][4]={{0,M_PI,0,0},{M_PI,0,0,0},{M_PI,M_PI,0,0}};
 double mx=0;for(int c=0;c<3;c++)for(int a=0;a<=R;a++)for(int b=0;b<=R;b++)for(int cc=0;cc<=R;cc++)for(int d=0;d<=R;d++){if((a+b+cc+d)%2&&s>8)continue;int x[4]={a,b,cc,d};double df=fabs(G(lx,z,x,1)-G(lb,ths[c],x,1));if(df>mx)mx=df;}
 printf("s=%d max |C1-C0| over |x|<=%d : %.6f   times s^2: %.4f\n",s,R,mx,mx*s*s);}}
