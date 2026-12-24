// cyclic nonbacktracking words through a directed arc: arc-state evolution on folds.  n<=22 -> counts < 5^21 < 2^49
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef struct{int v,t,d[4],c1,e1[4],c2,e2[4],par;}R; static R r[192]; static int rev[192];
static u64 key(u64 i,int bits){u64 x=(i+23)*0x94d049bb133111ebULL; x=(x^(x>>27))*0xbf58476d1ce4e5b9ULL; return (x^(x>>31))%(1ULL<<bits);}
static int md(int a,int m){a%=m;return a<0?a+m:a;}
static int W[4]={1,7,19,43};
static int L(int*d){int j=0;for(int i=0;i<4;i++)j+=W[i]*d[i];return j;}
int main(){FILE*f=fopen("arcs.txt","r");for(int a=0;a<192;a++){R*q=&r[a];if(fscanf(f,"%d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d",&q->v,&q->t,q->d,q->d+1,q->d+2,q->d+3,&q->c1,q->e1,q->e1+1,q->e1+2,q->e1+3,&q->c2,q->e2,q->e2+1,q->e2+2,q->e2+3,&q->par)!=17)return 1;}fclose(f);
 for(int a=0;a<192;a++){rev[a]=-1; for(int b=6*r[a].t;b<6*r[a].t+6;b++){ if(r[b].t!=r[a].v)continue; int ok=1; for(int i=0;i<4;i++) if(r[b].d[i]!=-r[a].d[i])ok=0; if(!ok)continue; int s1=(r[a].c1==r[b].c1&&r[a].c2==r[b].c2); if(s1){ if(rev[a]>=0){puts("dup");return 1;} rev[a]=b;} } if(rev[a]<0){puts("norev");return 1;} }
 for(int cfg=0;cfg<2;cfg++){ int C=cfg?41:257,B=cfg?256:1,last=cfg?20:22; size_t S=(size_t)192*C*B;
  for(int par=0;par<2;par++){ int a0=-1; for(int a=0;a<6;a++)if(r[a].par==par){a0=a;break;}
   u64*now=calloc(S,8),*nx=calloc(S,8); // state: current arc a, tail cell c, bin = marks of arcs before a
   now[((size_t)a0*C+0)*B]=1; printf("cfg C=%d B=%d arc %s:",C,B,par?"parallel":"square");
   for(int n=1;n<=last;n++){ memset(nx,0,8*S); for(int a=0;a<192;a++)for(int c=0;c<C;c++){ R*q=&r[a]; int lab=cfg?(int)(key(32*md(c+L(q->e1),C)+q->c1,8)^key(32*md(c+L(q->e2),C)+q->c2,8)):0; int nc=md(c+L(q->d),C); u64*s=now+((size_t)a*C+c)*B; int nz=0; for(int b=0;b<B;b++)if(s[b]){nz=1;break;} if(!nz)continue;
       for(int k=0;k<6;k++){int e=6*q->t+k; if(e==rev[a])continue; u64*o=nx+((size_t)e*C+nc)*B; for(int b=0;b<B;b++)o[b^lab]+=s[b]; } }
     u64*t=now;now=nx;nx=t; if(n%2==0){ u64*s=now+((size_t)a0*C)*B; u64 mx=0; for(int b=0;b<B;b++)if(s[b]>mx)mx=s[b]; printf(" (%llu,%llu)",s[0],mx);} }
   printf("\n"); free(now);free(nx);} }
 return 0;}
