/* Test of the identity behind B.9 (2),(3),(4): angles in Z_m, F_k random functions of the four corner values,
   invariant under common shift. term_S(theta)=sum_alpha prod_{k notin S} m_k prod_{k in S}(F_k(alpha^ at corners of k^)-m_k).
   winding decided by the period lattice (checked against the definition in comb.c). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int N0,N1,N,m;
static int md(int a,int n){a%=n;return a<0?a+n:a;}
static double F[16][8][8][8],mk[16];
static int di[8]={-1,-1,-1,0,0,1,1,1},dj[8]={-1,0,1,-1,1,-1,0,1};
static int perm(unsigned S){int phi0[32],phi1[32],cls[32],st[32],pm=0;for(int c=0;c<N;c++)cls[c]=-1;
  for(int c=0;c<N;c++)if(((S>>c)&1)&&cls[c]<0){int h=0,t=0;st[t++]=c;cls[c]=1;phi0[c]=c/N1;phi1[c]=c%N1;
    while(h<t){int k=st[h++];for(int s=0;s<8;s++){int a=phi0[k]+di[s],b=phi1[k]+dj[s],e=md(a,N0)*N1+md(b,N1);if(!((S>>e)&1))continue;if(cls[e]<0){cls[e]=1;phi0[e]=a;phi1[e]=b;st[t++]=e;}}}}
  for(int c=0;c<N;c++)if((S>>c)&1)for(int s=0;s<8;s++){int a=phi0[c]+di[s],b=phi1[c]+dj[s],e=md(a,N0)*N1+md(b,N1);if(!((S>>e)&1))continue;if(a!=phi0[e])pm|=1;if(b!=phi1[e])pm|=2;}
  return pm;}
int main(int argc,char**argv){N0=atoi(argv[1]);N1=atoi(argv[2]);m=atoi(argv[3]);srand(atoi(argv[4]));double sharp=atof(argv[5]);N=N0*N1;
  for(int k=0;k<N;k++){mk[k]=1e300;for(int a=0;a<m;a++)for(int b=0;b<m;b++)for(int c=0;c<m;c++){double r=exp(sharp*(rand()/(double)RAND_MAX));F[k][a][b][c]=r;if(r<mk[k])mk[k]=r;}}
  unsigned NS=1u<<N;double*T0=calloc(NS,8),*T=calloc(NS,8),*pr=malloc(NS*8);
  long A=1;for(int i=0;i<N;i++)A*=m;
  double worst=0,minw=1e300,mindiffw=1e300;int viol=0,negs=0;long tight=0;double minratio=1e300;int moved=0;long windingcount=0,equalwinding=0;
  for(int th=0;th<m*m;th++){int t0=th/m,t1=th%m;double*TT=th?T:T0;memset(TT,0,NS*8);
    for(long al=0;al<A;al++){int v[16];long z=al;for(int i=0;i<N;i++){v[i]=z%m;z/=m;}
      pr[0]=1;for(int k=0;k<N;k++){int i=k/N1,j=k%N1;int i2=(i+1)%N0,j2=(j+1)%N1;int s0=(i+1==N0)?t0:0,s1=(j+1==N1)?t1:0;
        int c1=v[i*N1+j],c2=v[i2*N1+j]+s0,c3=v[i*N1+j2]+s1,c4=v[i2*N1+j2]+s0+s1;
        double u=F[k][md(c2-c1,m)][md(c3-c1,m)][md(c4-c1,m)]-mk[k];
        unsigned b=1u<<k;for(unsigned S=0;S<b;S++){pr[S|b]=pr[S]*u;pr[S]*=mk[k];}}
      for(unsigned S=0;S<NS;S++)TT[S]+=pr[S];}
    if(!th)continue;int D=(t0!=0)|((t1!=0)<<1);double Z0=0,Z=0,Znw=0;
    for(unsigned S=0;S<NS;S++){Z0+=T0[S];Z+=T[S];if(T[S]<0)negs++;int w=(perm(S)&D)!=0;
      double rel=fabs(T[S]-T0[S])/(T0[S]+1e-300);
      if(!w){Znw+=T0[S];if(rel>worst)worst=rel;}else{windingcount++;if(rel<1e-9)equalwinding++;}}
    if(Z<Znw*(1-1e-12))viol++; if(Z/Z0<minratio)minratio=Z/Z0;}
  printf("%dx%d m=%d: max rel. difference of the terms of non-winding S: %.2e; winding (S,theta) pairs %ld, of these with equal terms %ld; Z(theta)<Z(0)P(no wind) violations %d; negative terms %d; min Z(theta)/Z(0)=%.4f\n",N0,N1,m,worst,windingcount,equalwinding,viol,negs,minratio);
  return 0;}
