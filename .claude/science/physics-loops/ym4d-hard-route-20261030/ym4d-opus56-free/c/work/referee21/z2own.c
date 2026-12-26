/* Own simulation of the Z_2 gauge theory on L^4, weight prod (1+u s_p) (not derived from z2_mc.c): links as bits 0/1, plaquette = XOR of four bits,
   Metropolis with random site order replaced by a sweep over plaquette-independent classes (direction, parity), xorshift64* generator.
   Prints E = <s_p>, M = (E-u)/(1-uE), blocked errors (40 blocks).   usage: z2own L u therm meas seed cold */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t x;static inline uint64_t rn(void){x^=x>>12;x^=x<<25;x^=x>>27;return x*2685821657736338717ULL;}
int main(int c,char**v){if(c<7)return 1;int L=atoi(v[1]);double u=atof(v[2]);long th=atol(v[3]),me=atol(v[4]);x=strtoull(v[5],0,10)*0x9E3779B97F4A7C15ULL+12345;for(int i=0;i<100;i++)rn();int cold=atoi(v[6]);
  int V=L*L*L*L;unsigned char*b=malloc(4*V);for(int i=0;i<4*V;i++)b[i]=cold?0:(rn()>>40)&1;
  /* list of the six staples of each link: three links each */
  int*st=malloc(sizeof(int)*18*4*V);int*ord=malloc(sizeof(int)*4*V);int no=0;
#define ID(a,b,c,d) (((((d)+L)%L)*L*L*L)+(((c)+L)%L)*L*L+(((b)+L)%L)*L+(((a)+L)%L))
  for(int m=0;m<4;m++)for(int par=0;par<2;par++)for(int i=0;i<V;i++){int y[4]={i%L,(i/L)%L,(i/L/L)%L,i/L/L/L};if(((y[0]+y[1]+y[2]+y[3])&1)!=par)continue;ord[no++]=4*i+m;int k=0,*s=st+18*(4*i+m);
      for(int n=0;n<4;n++)if(n!=m)for(int sg=0;sg<2;sg++){int a[4]={y[0],y[1],y[2],y[3]};if(sg)a[n]--;int A=ID(a[0],a[1],a[2],a[3]);int q[4]={a[0],a[1],a[2],a[3]};q[m]++;int Q=ID(q[0],q[1],q[2],q[3]);int r[4]={a[0],a[1],a[2],a[3]};r[n]+=sg?0:1;int R=ID(r[0],r[1],r[2],r[3]);
        s[k++]=4*A+n;s[k++]=4*Q+n;s[k++]=4*R+m;}}
  /* flip changes the number of negative plaquettes from w to 6-w: ratio ((1-u)/(1+u))^(6-2w) */
  double t=(1-u)/(1+u);uint64_t acc[7];for(int w=0;w<=6;w++){double r=pow(t,6-2*w);acc[w]=r>=1?UINT64_MAX:(uint64_t)(r*18446744073709551615.0);}
  int nb=40;long bl=me/nb;double B[40]={0},S=0;long neg=0;
  for(int i=0;i<V;i++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){int*s=st+18*(4*i+m);int k=0;for(int nn=0;nn<n;nn++)if(nn!=m)k++;s+=6*k;neg+=b[4*i+m]^b[s[0]]^b[s[1]]^b[s[2]];}
  long np=6L*V;
  for(long q=0;q<th+me;q++){for(int j=0;j<no;j++){int l=ord[j],*s=st+18*l;int w=0,g=b[l];for(int k=0;k<18;k+=3)w+=g^b[s[k]]^b[s[k+1]]^b[s[k+2]];if(rn()<=acc[w]){b[l]^=1;neg+=6-2*w;}}
    if(q>=th){double E=1-2.0*neg/np;S+=E;B[(q-th)/bl<nb?(q-th)/bl:nb-1]+=E/bl;}}
  long chk=0;for(int i=0;i<V;i++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){int*s=st+18*(4*i+m);int k=0;for(int nn=0;nn<n;nn++)if(nn!=m)k++;s+=6*k;chk+=b[4*i+m]^b[s[0]]^b[s[1]]^b[s[2]];}
  double E=S/me,var=0;for(int i=0;i<nb;i++)var+=(B[i]-E)*(B[i]-E);double e=sqrt(var/nb/(nb-1));
  printf("L=%d u=%.4f %s sweeps %ld E=%.6f(%.6f) M=%.6f(%.6f) counter check %s\n",L,u,cold?"cold":"hot",me,E,e,(E-u)/(1-u*E),e*(1-u*u)/((1-u*E)*(1-u*E)),chk==neg?"ok":"WRONG");return 0;}
