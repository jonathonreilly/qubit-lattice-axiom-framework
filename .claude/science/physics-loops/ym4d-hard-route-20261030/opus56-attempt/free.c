/* Tree level: log Z(D) = -3 * sum'_k log khat^2 + (zero-mode part, exact power of D). F(D) = 16 log Z(D) - log Z(2D).
   Step gap at beta -> infinity, D fixed: Phi2[MK](D) - Phi2[beta](bD) -> F(D) - F(bD) after the scale-invariant normalisation. */
#include <stdio.h>
#include <math.h>
static double S(int D){double e[128];for(int i=0;i<D;i++)e[i]=4*pow(sin(M_PI*i/D),2);double s=0,c=0;
 for(int a=0;a<D;a++)for(int b=0;b<D;b++)for(int g=0;g<D;g++)for(int d=0;d<D;d++)if(a|b|g|d){double y=log(e[a]+e[b]+e[g]+e[d])-c,t=s+y;c=(t-s)-y;s=t;}return s;}
int main(void){double s[65]={0};int L[]={1,2,3,4,5,6,8,9,10,12,16,18,20,24,32,36,40,48};for(int i=0;i<18;i++)s[L[i]]=S(L[i]);
 double prev=0;int pd=0;for(int i=0;i<18;i++){int D=L[i];if(2*D>48)continue;if(!s[2*D]&&2*D>1)continue;
  double r=16*s[D]-s[2*D];                      /* sum' = f D^4 + 2 log D + const => r = 30 log D - 2 log 2 + 15 const */
  double g=-3*(r-30*log(D));printf("D=%2d  F(D)=%.6f  D^2*(F(D)-F(24))\n",D,g);prev=g;pd=D;}
 return 0;}
