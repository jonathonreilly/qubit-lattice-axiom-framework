// recompute folded (2048 cells), wrap (axis circles mod 127), residue (257 cells, 256 XOR bins), marked (256 cells, 8 bit)
// linear nonbacktracking returns at vertex type 0; multi-modular (primes < 2^61); output residues for CRT in python
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64;
static const u64 P[5]={2305843009213693951ULL,2305843009213693921ULL,2305843009213693907ULL,2305843009213693723ULL,2305843009213693693ULL};
typedef struct{int v,t,d[4],c1,e1[4],c2,e2[4],par;}R; static R r[192]; static int tag[32];
static u64 key(u64 i,int bits){u64 x=(i+23)*0x94d049bb133111ebULL; x=(x^(x>>27))*0xbf58476d1ce4e5b9ULL; return (x^(x>>31))%(1ULL<<bits);}
static int md(int a,int m){a%=m;return a<0?a+m:a;}
static void load(){FILE*f=fopen("arcs.txt","r");for(int a=0;a<192;a++){R*q=&r[a];if(fscanf(f,"%d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d %d",&q->v,&q->t,q->d,q->d+1,q->d+2,q->d+3,&q->c1,q->e1,q->e1+1,q->e1+2,q->e1+3,&q->c2,q->e2,q->e2+1,q->e2+2,q->e2+3,&q->par)!=17)exit(1);}fclose(f);
 f=fopen("tag.txt","r");for(int i=0;i<32;i++)if(fscanf(f,"%d",&tag[i])!=1)exit(1);fclose(f);}
// generic: cells C, bins B, linear form w, per-arc xor label depending on source cell parity class (phase 2) or not
static void run(const char*name,int C,const int*w,int B,int mode,int last,int np,int axisout){
  size_t S=(size_t)32*C*B; u64*A[3]; for(int k=0;k<3;k++)A[k]=malloc(8*S);
  for(int pi=0;pi<np;pi++){ u64 p=P[pi]; memset(A[0],0,8*S);memset(A[1],0,8*S); A[1][0]=1; // A[1] = now at t=0, start type0 cell0 bin0
    u64*old=A[0],*now=A[1],*nx=A[2];
    for(int n=0;n<=last;n++){
      if(n%2==0){ if(!axisout) printf("%s %d %d %llu\n",name,pi,n,now[0]); else { printf("%s %d %d",name,pi,n); for(int c=0;c<C;c++) printf(" %llu",now[(size_t)c*B]); printf("\n"); } }
      if(n==last)break;
      u64 fac=(n==1)?6:5;
      // next[v][c][b] = sum over arcs a out of v : now[target][c+jump][b ^ label] - fac*old
      for(int v=0;v<32;v++) for(int c=0;c<C;c++){ u64*o=nx+((size_t)v*C+c)*B; u64*ol=old+((size_t)v*C+c)*B;
        const u64*src[6]; int lab[6]; int k=0; for(int a=6*v;a<6*v+6;a++){R*q=&r[a]; int j=0,j1=0,j2=0; for(int i=0;i<4;i++){j+=w[i]*q->d[i];j1+=w[i]*q->e1[i];j2+=w[i]*q->e2[i];}
          int cc=md(c+j,C); src[k]=now+((size_t)q->t*C+cc)*B;
          if(mode==0)lab[k]=0; else if(mode==1)lab[k]=tag[q->c1]^tag[q->c2]; else { lab[k]=(int)(key(32*md(c+j1,2)+q->c1,8)^key(32*md(c+j2,2)+q->c2,8)); }
          k++; }
        for(int b=0;b<B;b++){ u64 s=0; for(k=0;k<6;k++){ s+=src[k][b^lab[k]]; if(s>=p)s-=p; } unsigned __int128 t=(unsigned __int128)fac*ol[b]; u64 m=(u64)(t%p); s=s>=m?s-m:s+p-m; o[b]=s; } }
      u64*t=old;old=now;now=nx;nx=t; }
  }
  for(int k=0;k<3;k++)free(A[k]);
}
int main(){ load(); int f[4]={1,17,149,751}; run("O",2048,f,1,0,118,5,0);
  for(int ax=0;ax<4;ax++){int w[4]={0,0,0,0};w[ax]=1;char nm[4];sprintf(nm,"W%d",ax);run(nm,127,w,1,0,118,5,1);}
  int g[4]={1,7,19,43}; run("R",257,g,256,1,46,2,0); run("M",256,g,256,2,46,2,0); return 0; }
