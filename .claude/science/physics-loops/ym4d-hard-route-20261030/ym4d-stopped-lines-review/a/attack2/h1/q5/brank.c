/* Rank over F_2 of the perimeters B_v of the 2x2 patches centred at the sites v (plane = the two selected directions at v),
   for all sites of an L^4 torus and for boxes l^4 inside a larger torus; tests the cited lemma rank >= (12/13) h (MT CCIII.2). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static const int J[4]={0,2,3,1};
static int col(int i,const int*v){int c=i;for(int j=0;j<4;j++)if(v[j]&1)c^=J[i^j];return c;}
int main(int c,char**a){int L=atoi(a[1]),l=c>2?atoi(a[2]):L;long V=(long)L*L*L*L,E=4*V;int wd=(E+63)/64;long h=0;uint64_t**piv=calloc(E,sizeof(*piv));long rank=0;
 int v[4];
 for(long s=0;s<V;s++){long t=s;int in=1;for(int i=0;i<4;i++){v[i]=t%L;t/=L;if(v[i]>=l)in=0;}if(!in)continue;h++;
  int d[2],n=0;for(int i=0;i<4;i++){int k=col(i,v);if(k<2){if(n<2)d[n]=i;n++;}}if(n!=2){printf("plane failure\n");return 1;}
  uint64_t*r=calloc(wd,8);
  /* perimeter of the patch [v-e_i,v+e_i]x[v-e_j,v+e_j]: links along i at offsets j=+-1, i from -1 and 0; and vice versa */
  for(int q=0;q<2;q++){int i=d[q],j=d[1-q];for(int sg=-1;sg<=1;sg+=2)for(int o=-1;o<=0;o++){int w[4];memcpy(w,v,sizeof v);w[j]=(w[j]+sg+L)%L;w[i]=(w[i]+o+L)%L;
    long ix=((long)w[3]*L*L*L+(long)w[2]*L*L+w[1]*L+w[0])*4+i;r[ix>>6]^=1ULL<<(ix&63);}}
  int ok=0;for(int k=0;k<wd;k++)while(r[k]){int b=__builtin_ctzll(r[k]);long ix=64L*k+b;if(!piv[ix]){piv[ix]=r;rank++;ok=1;k=wd;break;}for(int m=k;m<wd;m++)r[m]^=piv[ix][m];}
  if(!ok)free(r);}
 printf("torus %d, box side %d: sites %ld rank %ld relations %ld  rank/h = %.5f (12/13 = %.5f)\n",L,l,h,rank,h-rank,(double)rank/h,12./13);return 0;}
