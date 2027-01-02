// Monte Carlo sanity check of the conclusion: magnetisation (or quadrupole) at the centre of the box |u|<R with pinned boundary |u|=R.
// model 0: XY beta ; 1: O(3) beta ferro ; 2: O(3) with random signs +-beta, boundary = boundary of an annealed (cold) configuration ;
// 3: O(3) nonlinear beta((1+s.s')/2)^p ; 4: RP^2 K (s.s')^2 (quadrupole (3 z^2-1)/2)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long S0=1234567ULL,S1=987654321ULL;static inline double U(void){unsigned long long a=S0,b=S1;S0=b;a^=a<<23;S1=a^b^(a>>17)^(b>>26);return ((S1+b)>>11)*(1.0/9007199254740992.0);}
typedef struct{double x,y,z;}V;static inline double d3(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static V rnd(int m){if(m==0){double t=2*M_PI*U();V r={cos(t),sin(t),0};return r;}double z=2*U()-1,t=2*M_PI*U(),s=sqrt(1-z*z);V r={s*cos(t),s*sin(t),z};return r;}
int main(int c,char**v){int m=atoi(v[1]);double b=atof(v[2]);int R=atoi(v[3]);long sw=atol(v[4]);int seed=atoi(v[5]);double p=c>6?atof(v[6]):0;S0^=seed*0x9E3779B97F4A7C15ULL;for(int i=0;i<50;i++)U();
 int L=2*R+1;V*s=malloc(L*L*sizeof(V));double*J=malloc(2*L*L*sizeof(double));for(int i=0;i<2*L*L;i++)J[i]=(m==2&&U()<0.5)?-b:b;
 #define ID(x,y) ((x)*L+(y))
 for(int i=0;i<L*L;i++){if(m==0){V r={1,0,0};s[i]=r;}else{V r={0,0,1};s[i]=r;}}
 int anneal=m==2;V acc={0,0,0};double sum=0;int nb=40;double bin[64]={0};V vb[64];memset(vb,0,sizeof vb);
 if(anneal){for(int i=0;i<L*L;i++)s[i]=rnd(m);for(int k=0;k<4000;k++){double fac=0.2+5.0*k/4000.0;for(int x=0;x<L;x++)for(int y=0;y<L;y++){V h={0,0,0};
   #define ADD(XX,YY,JJ) {double jj=(JJ);V q=s[ID(XX,YY)];h.x+=jj*q.x;h.y+=jj*q.y;h.z+=jj*q.z;}
   if(x+1<L)ADD(x+1,y,J[2*ID(x,y)]);if(x>0)ADD(x-1,y,J[2*ID(x-1,y)]);if(y+1<L)ADD(x,y+1,J[2*ID(x,y)+1]);if(y>0)ADD(x,y-1,J[2*ID(x,y-1)+1]);
   double hn=sqrt(d3(h,h))*fac+1e-300;double u=U();double ct=1+log(u+(1-u)*exp(-2*hn))/hn;if(ct<-1)ct=-1;double st=sqrt(fmax(0,1-ct*ct)),ph=2*M_PI*U();double n0=sqrt(d3(h,h))+1e-300;V e={h.x/n0,h.y/n0,h.z/n0};V a=fabs(e.x)<0.9?(V){1,0,0}:(V){0,1,0};double ae=d3(a,e);a.x-=ae*e.x;a.y-=ae*e.y;a.z-=ae*e.z;double an=sqrt(d3(a,a));a.x/=an;a.y/=an;a.z/=an;V bb={e.y*a.z-e.z*a.y,e.z*a.x-e.x*a.z,e.x*a.y-e.y*a.x};double c1=st*cos(ph),c2=st*sin(ph);V r={ct*e.x+c1*a.x+c2*bb.x,ct*e.y+c1*a.y+c2*bb.y,ct*e.z+c1*a.z+c2*bb.z};s[ID(x,y)]=r;}}}
 long th=sw/5;for(long k=-th;k<sw;k++){for(int x=1;x<L-1;x++)for(int y=1;y<L-1;y++){int i=ID(x,y);
   V nbv[4]={s[ID(x+1,y)],s[ID(x-1,y)],s[ID(x,y+1)],s[ID(x,y-1)]};double jv[4]={J[2*i],J[2*ID(x-1,y)],J[2*i+1],J[2*ID(x,y-1)+1]};
   if(m==1||m==2){V h={0,0,0};for(int q=0;q<4;q++){h.x+=jv[q]*nbv[q].x;h.y+=jv[q]*nbv[q].y;h.z+=jv[q]*nbv[q].z;}double hn=sqrt(d3(h,h))+1e-300;V e={h.x/hn,h.y/hn,h.z/hn};
     if(k&1){double d=2*d3(s[i],e);s[i].x=d*e.x-s[i].x;s[i].y=d*e.y-s[i].y;s[i].z=d*e.z-s[i].z;}else{double u=U();double ct=1+log(u+(1-u)*exp(-2*hn))/hn;if(ct<-1)ct=-1;double st=sqrt(fmax(0,1-ct*ct)),ph=2*M_PI*U();V a=fabs(e.x)<0.9?(V){1,0,0}:(V){0,1,0};double ae=d3(a,e);a.x-=ae*e.x;a.y-=ae*e.y;a.z-=ae*e.z;double an=sqrt(d3(a,a));a.x/=an;a.y/=an;a.z/=an;V bb={e.y*a.z-e.z*a.y,e.z*a.x-e.x*a.z,e.x*a.y-e.y*a.x};double c1=st*cos(ph),c2=st*sin(ph);V r={ct*e.x+c1*a.x+c2*bb.x,ct*e.y+c1*a.y+c2*bb.y,ct*e.z+c1*a.z+c2*bb.z};s[i]=r;}}
   else for(int rep=0;rep<3;rep++){V n;if(U()<0.3)n=rnd(m);else{V r=rnd(m);double w=0.6;if(m==0){n.x=s[i].x+w*r.x;n.y=s[i].y+w*r.y;n.z=0;}else{n.x=s[i].x+w*r.x;n.y=s[i].y+w*r.y;n.z=s[i].z+w*r.z;}double q=sqrt(d3(n,n));n.x/=q;n.y/=q;n.z/=q;}
     double dE=0;for(int q=0;q<4;q++){double a=d3(n,nbv[q]),o=d3(s[i],nbv[q]);if(m==0)dE+=b*(a-o);else if(m==3)dE+=b*(pow((1+a)/2,p)-pow((1+o)/2,p));else dE+=b*(a*a-o*o);}if(dE>=0||U()<exp(dE))s[i]=n;}}
  if(k>=0){V z=s[ID(R,R)];int B=(int)(k*nb/sw);double val=m==0?z.x:(m==4?1.5*z.z*z.z-0.5:z.z);sum+=val;bin[B]+=val;acc.x+=z.x;acc.y+=z.y;acc.z+=z.z;vb[B].x+=z.x;vb[B].y+=z.y;vb[B].z+=z.z;}}
 double mean=sum/sw,var=0;for(int i=0;i<nb;i++){double d=bin[i]/(sw/(double)nb)-mean;var+=d*d;}double err=sqrt(var/nb/(nb-1));
 if(m==2){ // unbiased estimate of |E sigma|^2 from two halves of bins
  double dot=0;int cnt=0;for(int i=0;i<nb;i++)for(int j=i+1;j<nb;j++){dot+=d3(vb[i],vb[j]);cnt++;}dot/=cnt*(sw/(double)nb)*(sw/(double)nb);printf("model 2 beta %.2f R %d seed %d |E sigma_0|^2 (unbiased) = %.6f  |E sigma_0| ~ %.4f\n",b,R,seed,dot,dot>0?sqrt(dot):0);}
 else printf("model %d beta %.2f p %.0f R %d : centre = %.5f +- %.5f\n",m,b,p,R,mean,err);return 0;}
