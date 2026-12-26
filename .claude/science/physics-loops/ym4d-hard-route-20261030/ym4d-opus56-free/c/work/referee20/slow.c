/* slow.c -- second, independently written program for tests.
   x runs over a graph G1, y over a graph G2 (edge lists, multi-edges allowed), g(x,y) stored as 2x2 complex double.
   Update: plain Metropolis only, action difference computed from the full products of 2x2 matrices (no staple).
   mode "haar": no Markov chain at all, independent Haar matrices and reweighting exp(b sum).
   Graphs: cN = cycle of N sites (c2 = two sites, double edge), pN = open path, tN = N x N torus.              */
#include <complex.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef double complex Z; typedef struct{Z a,b,c,d;} M;   /* (a b; c d) */
static uint64_t st=88172645463325252ULL;
static double rnd(void){ st^=st<<13; st^=st>>7; st^=st<<17; return (double)((st*2685821657736338717ULL)>>11)*0x1.0p-53; }
static M mm(M p,M q){M r={p.a*q.a+p.b*q.c,p.a*q.b+p.b*q.d,p.c*q.a+p.d*q.c,p.c*q.b+p.d*q.d};return r;}
static M dg(M p){M r={conj(p.a),conj(p.c),conj(p.b),conj(p.d)};return r;}
static double gs(void){double u=1-rnd(),v=rnd();return sqrt(-2*log(u))*cos(2*M_PI*v);}
static M haar(void){double q[4],n=0;for(int i=0;i<4;i++){q[i]=gs();n+=q[i]*q[i];}n=1/sqrt(n);for(int i=0;i<4;i++)q[i]*=n;
  M r={q[0]+I*q[3],q[2]+I*q[1],-q[2]+I*q[1],q[0]-I*q[3]};return r;}
static M nearone(double eps){double v[3];for(int i=0;i<3;i++)v[i]=eps*gs();double t=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);double c=cos(t),s=t>1e-12?sin(t)/t:1;
  M r={c+I*s*v[2],s*v[1]+I*s*v[0],-s*v[1]+I*s*v[0],c-I*s*v[2]};return r;}
typedef struct{int n,ne;int e[4096][2];} G;
static void graph(const char*s,G*g){int N=atoi(s+1);g->ne=0;
  if(s[0]=='c'){g->n=N;for(int i=0;i<N;i++){g->e[g->ne][0]=i;g->e[g->ne++][1]=(i+1)%N;}}
  else if(s[0]=='p'){g->n=N;for(int i=0;i+1<N;i++){g->e[g->ne][0]=i;g->e[g->ne++][1]=i+1;}}
  else {g->n=N*N;for(int i=0;i<N;i++)for(int j=0;j<N;j++){g->e[g->ne][0]=i*N+j;g->e[g->ne++][1]=((i+1)%N)*N+j;g->e[g->ne][0]=i*N+j;g->e[g->ne++][1]=i*N+(j+1)%N;}}}
static G X,Y; static M*g; 
static double fac(int k,int l){ int x=X.e[k][0],xx=X.e[k][1],y=Y.e[l][0],yy=Y.e[l][1];
  M u=mm(mm(g[x*Y.n+y],dg(g[xx*Y.n+y])),mm(g[xx*Y.n+yy],dg(g[x*Y.n+yy]))); return 0.5*creal(u.a+u.d); }
static double total(void){double S=0;for(int k=0;k<X.ne;k++)for(int l=0;l<Y.ne;l++)S+=fac(k,l);return S;}
static double local(int x,int y){double S=0;for(int k=0;k<X.ne;k++)if(X.e[k][0]==x||X.e[k][1]==x)for(int l=0;l<Y.ne;l++)if(Y.e[l][0]==y||Y.e[l][1]==y)S+=fac(k,l);return S;}
int main(int c,char**v){
  if(c<7){fprintf(stderr,"slow G1 G2 b metro|haar nsweeps seed [cold] [eps]\n");return 1;}
  graph(v[1],&X);graph(v[2],&Y);double b=atof(v[3]);long n=atol(v[5]);st^=strtoull(v[6],0,10)*0x9e3779b97f4a7c15ULL;for(int i=0;i<50;i++)rnd();
  int V=X.n*Y.n;long P=(long)X.ne*Y.ne;g=malloc(sizeof(M)*V);int cold=c>7&&!strcmp(v[7],"cold");double eps=c>8?atof(v[8]):0.6;
  for(int i=0;i<V;i++){if(cold){M r={1,0,0,1};g[i]=r;}else g[i]=haar();}
  int NB=20;double b0[20]={0},b1[20]={0};
  if(!strcmp(v[4],"haar")){ for(long t=0;t<n;t++){for(int i=0;i<V;i++)g[i]=haar();double S=total();double w=exp(b*S);int k=(int)(t*NB/n);b0[k]+=w;b1[k]+=w*S/P;} }
  else { long th=n/10;long acc=0,tr=0;for(long t=-th;t<n;t++){for(int x=0;x<X.n;x++)for(int y=0;y<Y.n;y++){M old=g[x*Y.n+y];double o=local(x,y);g[x*Y.n+y]=mm(nearone(eps),old);double d=local(x,y)-o;tr++;
        if(d<0&&rnd()>=exp(b*d))g[x*Y.n+y]=old;else acc++;}
      if((t&63)==0)for(int i=0;i<V;i++){M m=g[i];Z a=(m.a+conj(m.d))/2,bb=(m.b-conj(m.c))/2;double q=1/sqrt(creal(a*conj(a)+bb*conj(bb)));a*=q;bb*=q;M r={a,bb,-conj(bb),conj(a)};g[i]=r;}
      if(t>=0){int k=(int)(t*NB/n);b0[k]+=1;b1[k]+=total()/P;} } printf("acc %.3f ",(double)acc/tr); }
  double s0=0,s1=0;for(int k=0;k<NB;k++){s0+=b0[k];s1+=b1[k];}double m=s1/s0,er=0;
  for(int k=0;k<NB;k++){double j=(s1-b1[k])/(s0-b0[k]);er+=(j-m)*(j-m);}er=sqrt(er*(NB-1.0)/NB);
  printf("slow %s x %s b %g %s n %ld : e = %.6f +- %.6f  (%ld factors, %d sites)\n",v[1],v[2],b,v[4],n,m,er,P,V);return 0;}
