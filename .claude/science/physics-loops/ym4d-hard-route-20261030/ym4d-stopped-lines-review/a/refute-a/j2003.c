/* test of (2003): exact sum over J against the product of vertex norms, on the 3x3 torus (degree 4) and with inflated z,t too */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int ea[18],eb[18];
static int par[9]; static int fnd(int x){while(par[x]!=x)x=par[x];return x;}
int main(){
  int m=0; for(int y=0;y<3;y++)for(int x=0;x<3;x++)for(int x2=x+1;x2<3;x2++){ea[m]=3*y+x;eb[m]=3*y+x2;m++;}
  for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int y2=y+1;y2<3;y2++){ea[m]=3*y+x;eb[m]=3*y2+x;m++;}
  srand(5); double worst=0,worst1=0; int bad=0;
  double zs[3]={0.09,0.3,0.5},ts[3]={0.0076,0.1,0.3};
  for(int tr=0;tr<120;tr++){ int pi=tr%3; double z=zs[pi],t=ts[pi];
    int c; for(;;){ c=rand()&((1<<18)-1); if(rand()&1)c&=rand(); if(rand()&1)c&=rand(); int d[9]={0}; for(int e=0;e<18;e++)if(c>>e&1){d[ea[e]]++;d[eb[e]]++;} int ok=1; for(int v=0;v<9;v++)if(d[v]&1)ok=0; if(ok)break;}
    int B=0; int nb=rand()%6; for(int i=0;i<nb;i++){int e=rand()%18; if(!(c>>e&1))B|=1<<e;}
    int VB=0,sx[9]={0}; for(int e=0;e<18;e++){if(B>>e&1)VB|=1<<ea[e]|1<<eb[e]; if(c>>e&1){sx[ea[e]]++;sx[eb[e]]++;}}
    int freeE=((1<<18)-1)&~B; double S1=0,S2=0;
    for(int J=freeE;;J=(J-1)&freeE){
      int d[9]={0},VJ=0; double w=1; for(int e=0;e<18;e++)if(J>>e&1){d[ea[e]]++;d[eb[e]]++;VJ|=1<<ea[e]|1<<eb[e];w*=(c>>e&1)?z:t;}
      int ok=1; for(int v=0;v<9;v++)if(d[v]==1&&!(VB>>v&1)){ok=0;break;}
      if(ok){ for(int v=0;v<9;v++)par[v]=v; for(int e=0;e<18;e++)if(B>>e&1){int a=fnd(ea[e]),b=fnd(eb[e]);if(a!=b)par[a]=b;} int nf=0; for(int e=0;e<18;e++)if(J>>e&1){int a=fnd(ea[e]),b=fnd(eb[e]);if(a!=b){par[a]=b;nf++;}}
        int nn=__builtin_popcount(VJ&~VB); double a=w*pow(1./3,nf),b=w*pow(.49,nn); S1+=a;S2+=b; if(a>b*(1+1e-12)){bad++;} }
      if(J==0)break; }
    double pr=1; for(int v=0;v<9;v++){double T=pow(1+z,sx[v])*pow(1+t,4-sx[v]); if(VB>>v&1)pr*=sqrt(T); else pr*=sqrt(1+.49*.49*(T-1-sx[v]*z-(4-sx[v])*t));}
    if(S2>pr*(1+1e-12)||S1>pr)bad++; if(S2/pr>worst)worst=S2/pr; if(S1/pr>worst1)worst1=S1/pr;
  }
  printf("violations %d, largest ratio exact/bound: with .49 weights %.5f, with forest weights %.5f\n",bad,worst,worst1);
}
