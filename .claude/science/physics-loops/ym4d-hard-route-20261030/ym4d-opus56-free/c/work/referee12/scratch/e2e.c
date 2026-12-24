#include "zn3.h"
static double lZ(const int*n){int a[3]={n[1]*n[2],n[0]*n[2],n[0]*n[1]};int i=0;for(int k=1;k<3;k++)if(a[k]<a[i])i=k;int p=i==0?1:0,q=i==2?1:2;SP s=spec(i,n[p],n[q],0,0);double r=logZ(&s,n[i]);freesp(&s);return r;}
static double epsf(const int*n){double m=0;int B[3]={2*n[0],2*n[1],2*n[2]};double L=lZ(B);for(int i=0;i<3;i++){int b[3]={B[0],B[1],B[2]};b[i]=n[i];double d=2*lZ(b)-L;if(d>m)m=d;}return m;}
// o(n) in plane 01: exact via direction 0 or 1 when the slice is small, else difference in direction 2
static double odd(const int*n,int amax,double*errest){if(n[1]*n[2]<=amax){SP s=spec(0,n[1],n[2],0,0);double r=Osum(&s,n[0],0)/(1+Ssum(&s,n[0]));freesp(&s);*errest=0;return r;}
  if(n[0]*n[2]<=amax){SP s=spec(1,n[0],n[2],0,0);double r=Osum(&s,n[1],0)/(1+Ssum(&s,n[1]));freesp(&s);*errest=0;return r;}
  SP s=spec(2,n[0],n[1],0,0),q=spec(2,n[0],n[1],1,0);double t=top(&s),z=0;for(int a=0;a<q.ns*q.dim;a++)z+=pow(q.ev[a]/t,n[2]);double r=0.5*(1-z/(1+Ssum(&s,n[2])));freesp(&s);freesp(&q);*errest=2e-15*n[2];return r;}
int main(int c,char**v){N=2;SS=atoi(v[1]);int tr=atoi(v[2]);int boxes[][3]={{1,1,1},{1,1,2},{1,2,1},{2,1,1}};double w[4][3];int cnt[4][3]={{0}};for(int i=0;i<4;i++)for(int j=0;j<3;j++)w[i][j]=-1e9;int bad=0,used=0;double thm1=-1e9;
  for(int t=0;t<tr;t++){double B[3];for(int i=0;i<3;i++)B[i]=exp(log(1e-3)+rnd()*(log(2.)-log(1e-3)));setb(B[0],B[1],B[2]);
    for(int b=0;b<4;b++){int*n=boxes[b];
      // move the couplings along a ray to eps = 0.01 (largest admissible): bisection on a common factor
      double lo=0,hi=1;setb(B[0],B[1],B[2]);if(epsf(n)>0.01){for(int it=0;it<18;it++){double m=0.5*(lo+hi);setb(m*B[0],m*B[1],m*B[2]);if(epsf(n)>0.01)hi=m;else lo=m;}setb(lo*B[0],lo*B[1],lo*B[2]);}
      double e=epsf(n);if(e<1e-9)continue;used++;double q=50*e;
      int km[3][2]={{1,1},{1,2},{2,1}};for(int r=0;r<3;r++){int k=km[r][0],m=km[r][1];int bx[3]={n[0]<<k,n[1]<<m,n[2]<<(k+m+1)};if(bx[0]*bx[1]>8)continue;double er;double o=odd(bx,8,&er);double bd=0.01*pow(q,1<<(k+m-1));cnt[b][r]++;if(o>bd+er)bad++;if(o>er*3){double x=log(o/bd);if(x>w[b][r])w[b][r]=x;}}
      // Theorem 1: eps(2n)<=50 eps^2 where computable (n=(1,1,1) needs slices (4,4): skip) ; direction 2 part d_2(2n2;4,..) skipped
    }}
  printf("couplings used %d, violations of C.4 bound: %d\n",used,bad);for(int b=0;b<4;b++)for(int r=0;r<3;r++)if(cnt[b][r])printf(" n=(%d,%d,%d) (k,m)=%s: %d boxes, max log(o/bound)=%.2f\n",boxes[b][0],boxes[b][1],boxes[b][2],r==0?"(1,1)":r==1?"(1,2)":"(2,1)",cnt[b][r],w[b][r]);
}
