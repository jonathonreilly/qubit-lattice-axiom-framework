/* SU(2) thermal lattice Nt x Ns^3, one-plaquette action exp f(c), c = (1/2) tr U, f tabulated.
   usage: th mode b beta Nt Ns nequil nmeas seed     mode 0: Wilson, mode 1: image of Wilson(beta) under R_b */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{float a,b,c,d;} Q;
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U01(void){return (nx()>>11)*0x1.0p-53;}
static inline Q mul(Q x,Q y){Q r;r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d;r.b=x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c;r.c=x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b;r.d=x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a;return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static int Nt,Ns,V;static int *up,*dn;static Q *L;
#define NT 20000
static double T[NT+2];
static inline double f(double c){double x=(c+1)*0.5*NT;if(x<0)x=0;if(x>NT-1e-9)x=NT-1e-9;int i=(int)x;double w=x-i;return T[i]*(1-w)+T[i+1]*w;}
static void bess(double x,int n,double*r){/* r[k]=I_k/I_1 */int N=n+60+(int)(2*sqrt(x*40)+10);double *v=calloc(N+2,8);v[N]=1e-280;
 for(int k=N;k>0;k--){v[k-1]=v[k+1]+2.0*k/x*v[k];if(v[k-1]>1e250){for(int j=k-1;j<=N;j++)v[j]*=1e-250;}}
 for(int k=0;k<=n;k++)r[k]=v[k]/v[1];free(v);}
int main(int c,char**v){
 int mode=atoi(v[1]),b=atoi(v[2]);double beta=atof(v[3]);Nt=atoi(v[4]);Ns=atoi(v[5]);int ne=atoi(v[6]),nm=atoi(v[7]);uint64_t sd=atoll(v[8]);
 for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 if(mode==0){for(int i=0;i<=NT;i++)T[i]=beta*(-1+2.0*i/NT);}
 else if(mode==2){FILE*fp=fopen(v[9],"r");for(int i=0;i<=NT;i++)if(fscanf(fp,"%lf",&T[i])!=1){fprintf(stderr,"table\n");return 1;}fclose(fp);}
 else{int n=60;double r[128];bess(b*b*beta,n,r);
  for(int i=0;i<=NT;i++){double co=-1+2.0*i/NT;double ph=acos(co>1?1:co<-1?-1:co),w=0;
   for(int k=1;k<=n;k++){double ch;if(ph<1e-9)ch=k;else if(M_PI-ph<1e-9)ch=(k&1)?k:-k;else ch=sin(k*ph)/sin(ph);double q=pow(r[k],b*b);w+=k*q*ch;if(q<1e-18)break;}
   if(w<=0){fprintf(stderr,"nonpositive weight %g at c=%g\n",w,co);w=1e-300;}T[i]=log(w);}
 }
 T[NT+1]=T[NT];
 V=Nt*Ns*Ns*Ns;up=malloc(4*V*sizeof(int));dn=malloc(4*V*sizeof(int));L=malloc(4*V*sizeof(Q));
 int D[4]={Nt,Ns,Ns,Ns},x[4];
 #define IDX(x) ((x)[0]+Nt*((x)[1]+Ns*((x)[2]+Ns*(x)[3])))
 for(int i=0;i<V;i++){int r=i;x[0]=r%Nt;r/=Nt;x[1]=r%Ns;r/=Ns;x[2]=r%Ns;r/=Ns;x[3]=r;for(int m=0;m<4;m++){int y[4];memcpy(y,x,sizeof x);y[m]=(x[m]+1)%D[m];up[4*i+m]=IDX(y);y[m]=(x[m]+D[m]-1)%D[m];dn[4*i+m]=IDX(y);}}
 for(int i=0;i<4*V;i++){Q q={1,0,0,0};L[i]=q;}
 double eps=0.35;long acc=0,tot=0;long oacc=0,otot=0;int NOR=c>10?atoi(v[10]):4;int HIT=c>11?atoi(v[11]):3;double pl=0;
 FILE*ts=c>12?fopen(v[12],"w"):0;double m2=0,m4=0,m1=0;int nb=20;double B2[64]={0},B4[64]={0},B1[64]={0};long Bn[64]={0};
 for(int sw=0;sw<ne+nm;sw++){
  for(int o=0;o<=NOR;o++)
  for(int i=0;i<V;i++)for(int m=0;m<4;m++){
   Q st[6];int k=0;int im=up[4*i+m];
   for(int n=0;n<4;n++)if(n!=m){
     st[k++]=mul(mul(L[4*im+n],dag(L[4*up[4*i+n]+m])),dag(L[4*i+n]));
     int j=dn[4*i+n];st[k++]=mul(mul(dag(L[4*dn[4*im+n]+n]),dag(L[4*j+m])),L[4*j+n]);}
   Q u=L[4*i+m];double S=0;
   #define RT(u,w) ((u).a*(w).a-(u).b*(w).b-(u).c*(w).c-(u).d*(w).d)
   for(int q=0;q<6;q++)S+=f(RT(u,st[q]));
   if(o<NOR){ /* reflection u -> A^+ u^+ A^+ / |A|^2, A = sum of staples; an involution that keeps Haar measure; Metropolis test with the full action */
     Q A={0,0,0,0};for(int q=0;q<6;q++){A.a+=st[q].a;A.b+=st[q].b;A.c+=st[q].c;A.d+=st[q].d;}
     float k2=A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d;if(k2<1e-8f)continue;
     Q w=mul(mul(dag(A),dag(u)),dag(A));float z=1/sqrtf(w.a*w.a+w.b*w.b+w.c*w.c+w.d*w.d);w.a*=z;w.b*=z;w.c*=z;w.d*=z;
     double S2=0;for(int q=0;q<6;q++)S2+=f(RT(w,st[q]));otot++;
     if(S2>=S||U01()<exp(S2-S)){L[4*i+m]=w;oacc++;}
     continue;}
   for(int h=0;h<HIT;h++){
     double r1=eps*(2*U01()-1),r2=eps*(2*U01()-1),r3=eps*(2*U01()-1);double n2=r1*r1+r2*r2+r3*r3;double a0=n2<1?sqrt(1-n2):0;if(n2>=1){double z=1/sqrt(n2);r1*=z;r2*=z;r3*=z;}
     Q g={a0,r1,r2,r3};Q w=mul(g,u);double S2=0;for(int q=0;q<6;q++)S2+=f(RT(w,st[q]));tot++;
     if(S2>=S||U01()<exp(S2-S)){u=w;S=S2;acc++;}}
   float z=1/sqrtf(u.a*u.a+u.b*u.b+u.c*u.c+u.d*u.d);u.a*=z;u.b*=z;u.c*=z;u.d*=z;L[4*i+m]=u;}
  if(sw<ne&&sw%20==19){double ar=(double)acc/tot;if(ar<0.45)eps*=0.93;if(ar>0.55&&eps<0.95)eps*=1.07;acc=tot=0;}
  if(sw>=ne){double P=0;for(int y=0;y<Ns*Ns*Ns;y++){int i=y*Nt;Q q=L[4*i];int j=i;for(int t=1;t<Nt;t++){j=up[4*j];q=mul(q,L[4*j]);}P+=q.a;}
   P/=Ns*Ns*Ns;double p2=P*P;if(ts){fprintf(ts,"%.6f\n",P);if((sw&63)==0)fflush(ts);}m1+=fabs(P);m2+=p2;m4+=p2*p2;int B=(long)(sw-ne)*nb/nm;B1[B]+=fabs(P);B2[B]+=p2;B4[B]+=p2*p2;Bn[B]++;
   /* centre flip of the time links on one slice: exact symmetry, helps ergodicity */
   if(U01()<0.5)for(int y=0;y<Ns*Ns*Ns;y++){int i=4*(y*Nt);L[i].a=-L[i].a;L[i].b=-L[i].b;L[i].c=-L[i].c;L[i].d=-L[i].d;}
  }}
 for(int i=0;i<V;i++){int j=up[4*i],k=up[4*i+1];Q q=mul(mul(L[4*i],L[4*j+1]),mul(dag(L[4*k]),dag(L[4*i+1])));pl+=q.a;}pl/=V;
 m1/=nm;m2/=nm;m4/=nm;double g=1-m4/(3*m2*m2);double jm=0,jv=0,J[64];
 for(int B=0;B<nb;B++){double a=(m2*nm-B2[B])/(nm-Bn[B]),d=(m4*nm-B4[B])/(nm-Bn[B]);J[B]=1-d/(3*a*a);jm+=J[B]/nb;}
 for(int B=0;B<nb;B++)jv+=(J[B]-jm)*(J[B]-jm);
 printf("mode %d b %d beta %.4f Nt %d Ns %d n %d  |P| %.5f  U4 %.4f +- %.4f  plaq(last) %.4f eps %.2f acc %.2f refl %.2f NOR %d\n",mode,b,beta,Nt,Ns,nm,m1,g,sqrt(jv*(nb-1)/nb),pl,eps,(double)acc/tot,otot?(double)oacc/otot:0.,NOR);
 return 0;}
