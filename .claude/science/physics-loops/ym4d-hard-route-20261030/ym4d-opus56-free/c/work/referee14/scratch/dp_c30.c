// Independent check of C.2-C.4: propagate ONLY the inequalities of the lemmas
//  R1 (1.2c) d_i[E_i a] <= 0.6 d_i[a]^2 if d_i[a]<=0.1
//  R2 (1.3)  d_i[E_j a] <= 2 d_i[a] + d_j[E_i a]
//  R3 (Cb)   d_i[E_i a] <= d_i[a]
//  G1 (C.1a) g<=2.2 o if o<=.08 ; o<=g
//  G2 (C.1b,1.2b) o[a] <= .54 d_0[a], .54 d_1[a] if d<=.1
//  G3 (C.1c) o[E_i a] <= o[a]^2 exp(d_i[a]) i=0,1
//  G4 (C.1d) g[E_i^2 a] <= 3 g[E_i a] + d_i[a], i>=2
// all numbers stored as log2 (long double). Start: d_i[0 in i,1 else] <= q/50.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define INF 1e300
static int D,M; static long sz; static long st[4];
static double *U[4],*O,*Gg;
static double ladd(double x,double y){ if(x<y){double t=x;x=y;y=t;} if(y<-1e299) return x; if(x>1e299) return INF; double z=y-x; if(z<-200) return x+1e-15*fabs(x)*0; return x+log2(1+exp2(z)); }
static long idx(const int*a){long r=0;for(int i=0;i<D;i++) r+=a[i]*st[i];return r;}
int main(int c,char**v){
  D=atoi(v[1]); M=atoi(v[2]); double q=atof(v[3]); double lq=log2(q);
  sz=1; for(int i=0;i<D;i++){st[i]=sz;sz*=(M+1);}
  for(int i=0;i<D;i++){U[i]=malloc(sz*8);for(long s=0;s<sz;s++)U[i][s]=INF;}
  O=malloc(sz*8);Gg=malloc(sz*8);for(long s=0;s<sz;s++){O[s]=-1;/* o<1/2 */Gg[s]=INF;}
  for(int i=0;i<D;i++){int a[4]={1,1,1,1};a[i]=0;U[i][idx(a)]=lq-log2(50);}
  const double L01=log2(0.1);
  int ch=1,it=0;
  while(ch){ch=0;it++;
    for(long s=0;s<sz;s++){int a[4];long r=s;for(int i=0;i<D;i++){a[i]=r%(M+1);r/=(M+1);}
      for(int i=0;i<D;i++){
        double b=U[i][s];
        if(a[i]>=1){double p=U[i][s-st[i]]; if(p<b)b=p; if(p<=L01){double z=log2(0.6)+2*p;if(z<b)b=z;}}
        for(int j=0;j<D;j++)if(j!=i&&a[j]>=1&&a[i]<M){double z=ladd(1+U[i][s-st[j]],U[j][s-st[j]+st[i]]);if(U[i][s-st[j]]>1e299||U[j][s-st[j]+st[i]]>1e299)z=INF; if(z<b)b=z;}
        if(b<U[i][s]-1e-13*fabs(U[i][s])){U[i][s]=b;ch=1;}
      }}
  }
  int ch2=1,it2=0;
  while(ch2){ch2=0;it2++;
    for(long s=0;s<sz;s++){int a[4];long r=s;for(int i=0;i<D;i++){a[i]=r%(M+1);r/=(M+1);}
      double o=O[s],g=Gg[s];
      for(int i=0;i<2;i++){ if(U[i][s]<=L01){double z=log2(0.54)+U[i][s];if(z<o)o=z;}
        if(a[i]>=1&&U[i][s-st[i]]<1e299&&U[i][s-st[i]]<10){double z=2*O[s-st[i]]+exp2(U[i][s-st[i]])/M_LN2;if(z<o)o=z;}}
      for(int i=2;i<D;i++)if(a[i]>=2&&Gg[s-st[i]]<1e299&&U[i][s-2*st[i]]<1e299){double z=ladd(log2(3)+Gg[s-st[i]],U[i][s-2*st[i]]);if(z<g)g=z;}
      if(g<o)o=g; if(o<=log2(0.08)){double z=log2(2.2)+o;if(z<g)g=z;}
      if(o<O[s]-1e-13*fabs(O[s])){O[s]=o;ch2=1;} if(Gg[s]>1e299?g<1e299:g<Gg[s]-1e-13*fabs(Gg[s])){Gg[s]=g;ch2=1;}
    }}
  double e0=q/50; double w=-1e9; int n2=0; for(int k=1;k<=M;k++)for(int m=1;m<=M;m++){int p=k+m+2;if(p>M)continue;int a[4]={k,m,p,p};double r=O[idx(a)]-(log2(0.0941)+log2(30*e0)*exp2(k+m-1));n2++;if(r>w)w=r;}
  double w3=-1e9;for(int k=1;k<=M;k++)for(int m=1;m<=M;m++)for(int p=(k>m?k:m);p<=k+m+2&&p<=M;p++){int a[4]={k,m,p,p};double r=O[idx(a)]-(log2(0.0941)+log2(30*e0)*exp2(k+m-1));if(r>w3)w3=r;}
  printf("d=%d eps=%.4g: o[k,m;k+m+2] vs .0941 (30 eps)^{2^{k+m-1}}: %d boxes, max ratio %.4f ; all max(k,m)<=p<=k+m+2: %.4f\n",D,e0,n2,exp2(w),exp2(w3));
  return 0;}
