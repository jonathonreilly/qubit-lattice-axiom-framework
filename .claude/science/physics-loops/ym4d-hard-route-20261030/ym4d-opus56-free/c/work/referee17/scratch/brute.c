// brute force check of the dual representation: Z2 gauge theory on formal tori n, all 2^(3V) link configurations, directly from the definition in "Setting"
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n[3]; static int id(int x0,int x1,int x2,int mu){ return 3*(((x0+n[0])%n[0])+n[0]*(((x1+n[1])%n[1])+n[1]*((x2+n[2])%n[2])))+mu; }
int main(int c,char**v){ for(int i=0;i<3;i++)n[i]=atoi(v[1+i]); double t[3]; for(int i=0;i<3;i++)t[i]=atof(v[4+i]); // t[rho]=tanh beta_{plane orth to rho}
  int mu=atoi(v[7]),nu=atoi(v[8]),T=atoi(v[9]),R=atoi(v[10]); int rho=3-mu-nu; double be[3];for(int i=0;i<3;i++)be[i]=atanh(t[i]); int V=n[0]*n[1]*n[2],L=3*V;
  // plaquette masks, using parity (a link that occurs twice cancels)
  int np=0; unsigned pm[64*3]; int pr[64*3]; int tw[64*3]; for(int x2=0;x2<n[2];x2++)for(int x1=0;x1<n[1];x1++)for(int x0=0;x0<n[0];x0++)for(int r=0;r<3;r++){ int a=r==0?1:0,b=r==2?1:2; int e[3][3]={{1,0,0},{0,1,0},{0,0,1}}; unsigned m=0; m^=1u<<id(x0,x1,x2,a); m^=1u<<id(x0+e[a][0],x1+e[a][1],x2+e[a][2],b); m^=1u<<id(x0+e[b][0],x1+e[b][1],x2+e[b][2],a); m^=1u<<id(x0,x1,x2,b); int X[3]={x0,x1,x2}; pm[np]=m;pr[np]=r;tw[np]=(r==rho&&X[mu]==0&&X[nu]==0);np++; }
  // loop: T links in direction mu, R links in direction nu ; if T==n[mu]: pair of closed lines at distance R (then the nu-links cancel)
  unsigned lm=0; for(int s=0;s<T;s++){int X[3]={0,0,0};X[mu]=s;lm^=1u<<id(X[0],X[1],X[2],mu);X[nu]=R;lm^=1u<<id(X[0],X[1],X[2],mu);} for(int s=0;s<R;s++){int X[3]={0,0,0};X[nu]=s;lm^=1u<<id(X[0],X[1],X[2],nu);X[mu]=T;lm^=1u<<id(X[0],X[1],X[2],nu);}
  double wp[3],wm[3]; for(int i=0;i<3;i++){wp[i]=1+t[i];wm[i]=1-t[i];} // exp(b s) = cosh b (1 + s t)
  double Z=0,Zt=0,W=0; for(unsigned u=0;u<(1u<<L);u++){ double w=1,wt=1; for(int p=0;p<np;p++){ int neg=__builtin_parity(u&pm[p]); double f=neg?wm[pr[p]]:wp[pr[p]]; w*=f; if(tw[p]){f=neg?wp[pr[p]]:wm[pr[p]];} wt*=f; } Z+=w;Zt+=wt; W+=__builtin_parity(u&lm)?-w:w; }
  printf("brute: logZ/2^L=%.14f  o=%.14e  W=%.14e\n",log(Z)-L*log(2.),(1-Zt/Z)/2,W/Z); }
