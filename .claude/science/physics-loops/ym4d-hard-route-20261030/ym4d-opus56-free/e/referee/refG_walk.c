/* independent: nonbacktracking matrices on the tori K3^d (d=2,3), traces by direct matrix powers (exact int64) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t I;
int main(void){
 for(int d=2;d<=3;d++){
  int V=1;for(int i=0;i<d;i++)V*=3; int A=V*2*d;
  int *src=malloc(A*sizeof(int)),*dst=malloc(A*sizeof(int)),*dir=malloc(A*sizeof(int)); int na=0;
  for(int v=0;v<V;v++){int c=v,p=1;for(int i=0;i<d;i++){int t=(v/p)%3;for(int s=1;s<3;s++){int w=v+(((t+s)%3)-t)*p;src[na]=v;dst[na]=w;dir[na]=i;na++;}p*=3;}}
  for(int sg=0;sg<(1<<d);sg++){
   I *N=calloc((size_t)A*A,sizeof(I)),*P=calloc((size_t)A*A,sizeof(I)),*Q=calloc((size_t)A*A,sizeof(I));
   for(int a=0;a<A;a++)for(int b=0;b<A;b++) if(dst[a]==src[b]&&dst[b]!=src[a]) N[a*A+b]=(sg>>dir[b]&1)?-1:1;
   memcpy(P,N,sizeof(I)*A*A);
   printf("d=%d sigma=%d :",d,sg);
   int J= (d==3)?20:14;
   for(int j=1;j<=J;j++){ I t=0; for(int a=0;a<A;a++)t+=P[a*A+a]; printf(" %lld",(long long)t);
     if(j<J){ /* Q=P*N, sparse */ memset(Q,0,sizeof(I)*A*A);
       for(int k=0;k<A;k++)for(int b=0;b<A;b++) if(N[k*A+b]){I s=N[k*A+b]; for(int a=0;a<A;a++)Q[a*A+b]+=s*P[a*A+k];}
       I*x=P;P=Q;Q=x; } }
   printf("\n"); free(N);free(P);free(Q);
   if(d==2&&sg==0){}
  }
 }
 return 0;}
