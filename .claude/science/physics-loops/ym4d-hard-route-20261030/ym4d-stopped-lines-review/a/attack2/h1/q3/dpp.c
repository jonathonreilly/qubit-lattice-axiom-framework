/* DP for the smallest D that follows from one start cap S(2;s0^3) <= x0 (or S(a0;s0^3)),
   using only (i) S(t;B) <= S(a;B)^{t/a}, t>=a, and (ii) MT (1957):
   b log(1+x) - a log(1+x^{b/a}) <= h log(1+y),  one side b -> h, a<=b<=h.
   U[a][i<=j<=k] = best cap. Phi(D) <= 16 g(D;D^3)+8 g(D;2D,D,D)+4 g(D;2D,2D,D)+2 g(D;(2D)^3), g=log(1+S). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 72
static double *U; static int *Pq,*Pb; static int A,N;
static inline long id(int a,int i,int j,int k){return ((((long)a*(N+1)+i)*(N+1)+j)*(N+1)+k);}
static double get(int a,int i,int j,int k){int t; if(i>j){t=i;i=j;j=t;} if(j>k){t=j;j=k;k=t;} if(i>j){t=i;i=j;j=t;} return U[id(a,i,j,k)];}
static double solvex(int a,int b,int h,double y){ /* largest x with b log(1+x)-a log(1+x^{b/a}) <= h log(1+y) */
  double R=h*log1p(y); double r=(double)b/a;
  if(b==a) return 1e9;
  if(R>=(b-a)*log(2.0)) return 1e9;
  double lo=0,hi=1; for(int it=0;it<60;it++){double x=0.5*(lo+hi); double f=b*log1p(x)-a*log1p(pow(x,r)); if(f<=R) lo=x; else hi=x;} return hi; }
int main(int c,char**v){
  int s0=atoi(v[1]); int a0=atoi(v[2]); double x0=atof(v[3]); A=atoi(v[4]); N=2*A; double target=atof(v[5]);
  long sz=((long)(A+1))*(N+1)*(N+1)*(N+1); U=malloc(sz*sizeof(double)); for(long i=0;i<sz;i++)U[i]=1e9;
  Pq=malloc(sz*sizeof(int));Pb=malloc(sz*sizeof(int));
  for(int a=a0;a<=A;a++) for(int i=s0;i<=N;i++) for(int j=i;j<=N;j++) for(int k=j;k<=N;k++){
     double best=1e9; int bq=-1,bb=0;
     if(a==a0&&i==s0&&j==s0&&k==s0) best=x0;
     if(a>a0){double u=U[id(a-1,i,j,k)]; if(u<1) {double w=pow(u,(double)a/(a-1)); if(w<best){best=w;bq=9;}}}
     int L[3]={i,j,k};
     for(int q=0;q<3;q++){ if(q&&L[q]==L[q-1])continue; int o1=L[(q+1)%3],o2=L[(q+2)%3];
        int lo = a+1>s0?a+1:s0;
        for(int b=lo;b<L[q];b++){ double y=get(a,b,o1,o2); if(y>=1) continue; 
            /* quick skip: x >= about (L/b) log(1+y) */
            if(best<1 && (double)L[q]/b*log1p(y) > best*1.0000001) continue;
            double x=solvex(a,b,L[q],y); if(x<best){best=x;bq=L[q];bb=b;} } }
     U[id(a,i,j,k)]=best; Pq[id(a,i,j,k)]=bq; Pb[id(a,i,j,k)]=bb; }
  int first=0;
  for(int D=(s0>a0?s0:a0);D<=A;D++){ double s1=get(D,D,D,D),s2=get(D,D,D,2*D),s3=get(D,D,2*D,2*D),s4=get(D,2*D,2*D,2*D);
     double p = (s1<1&&s2<1&&s3<1&&s4<1)? 16*log1p(s1)+8*log1p(s2)+4*log1p(s3)+2*log1p(s4):1e9;
     if(D%4==0||(p<=target&&!first)|| (p<10*target && !first)) printf("D=%d S(D;D^3)<=%.3g S(D;2D,D,D)<=%.3g S(D;2D,2D,D)<=%.3g S(D;(2D)^3)<=%.3g  Phi<=%.4g%s\n",D,s1,s2,s3,s4,p,(p<=target)?"  OK":"");
     if(p<=target&&!first)first=D; else if(first&&p>target) printf("   (D=%d fails again)\n",D); }
  printf("first D with Phi<=%g : %d\n",target,first);
    if(first){ int T[4][3]={{first,first,first},{first,first,2*first},{first,2*first,2*first},{2*first,2*first,2*first}};
    for(int m=0;m<4;m++){ int a=first,L[3]={T[m][0],T[m][1],T[m][2]}; printf("PATH");
      while(1){ for(int p=0;p<2;p++)for(int r=0;r<2;r++) if(L[r]>L[r+1]){int t=L[r];L[r]=L[r+1];L[r+1]=t;}
        long q=id(a,L[0],L[1],L[2]); printf(" %d:%d,%d,%d",a,L[0],L[1],L[2]); if(Pq[q]==-1)break; if(Pq[q]==9&&Pb[q]==0){a--;continue;} for(int r=0;r<3;r++) if(L[r]==Pq[q]){L[r]=Pb[q];break;} }
      printf("\n"); } }
  return 0; }
