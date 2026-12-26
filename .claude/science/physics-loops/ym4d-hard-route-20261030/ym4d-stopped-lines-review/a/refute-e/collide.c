// exact six-slot squared norms of the r-transition arms  sum_{a0} sum_{(b,mark)} F_r(a0->b,mark)^2  on Z^4
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef struct{int v,t,d[4],c1,e1[4],c2,e2[4],par;}R; static R r[192]; static int rev[192];
static u64 mix(u64 h){h^=h>>33;h*=0xff51afd7ed558ccdULL;h^=h>>33;h*=0xc4ceb9fe1a85ec53ULL;h^=h>>33;return h;}
static u64 zob(int type,const int*c,const int*e){u64 h=type+77;for(int i=0;i<4;i++)h=mix(h*1000003ULL+(u64)(c[i]+e[i]+500));return h;}
static u64*K[3]; static size_t n; static int RR;
static void rec(int a,const int*c,int depth,u64 m,unsigned res){ // a: current arc, c: tail cell
  if(depth==RR){ u64 pos=a+1000; for(int i=0;i<4;i++)pos=mix(pos*1000003ULL+(u64)(c[i]+500)); K[0][n]=pos;K[1][n]=mix(pos^mix(m+1));K[2][n]=mix(pos^mix((u64)res+12345));n++;return;}
  R*q=&r[a]; u64 mm=m^zob(q->c1,c,q->e1)^zob(q->c2,c,q->e2); unsigned rr=res^(1u<<q->c1)^(1u<<q->c2); int nc[4];for(int i=0;i<4;i++)nc[i]=c[i]+q->d[i];
  for(int e=6*q->t;e<6*q->t+6;e++)if(e!=rev[a])rec(e,nc,depth+1,mm,rr);
}
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){int mx=atoi(argv[1]);FILE*f=fopen("arcs.txt","r");for(int a=0;a<192;a++){R*q=&r[a];if(fscanf(f,"%d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d",&q->v,&q->t,q->d,q->d+1,q->d+2,q->d+3,&q->c1,q->e1,q->e1+1,q->e1+2,q->e1+3,&q->c2,q->e2,q->e2+1,q->e2+2,q->e2+3,&q->par)!=17)return 1;}fclose(f);
 for(int a=0;a<192;a++){rev[a]=-1;for(int b=6*r[a].t;b<6*r[a].t+6;b++){if(r[b].t!=r[a].v)continue;int ok=1;for(int i=0;i<4;i++)if(r[b].d[i]!=-r[a].d[i])ok=0;if(ok&&r[a].c1==r[b].c1&&r[a].c2==r[b].c2)rev[a]=b;}}
 size_t cap=1;for(int i=0;i<mx;i++)cap*=5; for(int k=0;k<3;k++)K[k]=malloc(8*cap);
 for(RR=1;RR<=mx;RR++){ u64 S[3]={0,0,0}; for(int a=0;a<6;a++){n=0;int c[4]={0,0,0,0};rec(a,c,0,0,0); for(int k=0;k<3;k++){qsort(K[k],n,8,cmp);u64 run=0;for(size_t i=0;i<n;i++){ if(i&&K[k][i]==K[k][i-1])run++; else {S[k]+=run*run;run=1;} }S[k]+=run*run;} }
   printf("%d %llu %llu %llu\n",RR,S[0],S[1],S[2]);fflush(stdout);} return 0;}
