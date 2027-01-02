/* Referee K: weight list A_d of the 2^29 closed surfaces of the 3^3 torus (= cocycles of the dual torus), total weight only */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
static int m3(int a){return ((a%3)+3)%3;}
int main(void){
  static uint64_t A[82]; int w[4][512];
  for(int n=0;n<4;n++)for(int s=0;s<512;s++){int k=0;for(int a=0;a<3;a++)for(int b=0;b<3;b++){
    int c=(s>>(a+3*b))&1,l=(s>>(m3(a-1)+3*b))&1,d=(s>>(a+3*m3(b-1)))&1; k+=c^l^((a==0)&&(n&1)); k+=c^d^((b==0)&&(n>>1));} w[n][s]=k;}
  for(int n=0;n<4;n++)for(int s0=0;s0<512;s0++)for(int s1=0;s1<512;s1++){int q=w[n][s0]+w[n][s1]+__builtin_popcount(s0^s1);
    for(int s2=0;s2<512;s2++){int r=q+w[n][s2]+__builtin_popcount(s1^s2),e=__builtin_popcount(s2^s0);A[r+e]++;A[r+9-e]++;}}
  for(int d=0;d<82;d++)printf("%llu\n",(unsigned long long)(A[d]/2));
  return 0;
}
