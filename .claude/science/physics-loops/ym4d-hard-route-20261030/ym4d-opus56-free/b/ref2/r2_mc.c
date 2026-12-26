// Referee 2: SU(2) Wilson heat bath + over-relaxation on n1*n2*n3*n4 with sigma_p=-1 on (1,2)-plaquettes at (x1,x2)=(0,0).
// usage: r2_mc n1 n2 n3 n4 seed  < lines "beta ncycles" ; prints beta <S> err(binned) ncycles
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct {double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r; r.a=p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d; r.b=p.a*q.b+p.b*q.a-(p.c*q.d-p.d*q.c); r.c=p.a*q.c+p.c*q.a-(p.d*q.b-p.b*q.d); r.d=p.a*q.d+p.d*q.a-(p.b*q.c-p.c*q.b); return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d}; return r;}
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=s[0]+s[3],t=s[1]<<17; s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rotl(s[3],45); return r;}
static inline double U01(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31);}
static int D[4],V; static Q *U; static int *up,*dn; static double *sg; // sg[site*16+mu*4+nu]
static inline Q staple(int x,int m){ Q A={0,0,0,0};
  for(int r=0;r<4;r++) if(r!=m){ int xm=up[4*x+m],xr=up[4*x+r];
    // plaquette at x: U_m(x) U_r(x+m) U_m(x+r)^-1 U_r(x)^-1
    Q t=mul(mul(U[4*xm+r],cj(U[4*xr+m])),cj(U[4*x+r])); double f=sg[16*x+4*m+r];
    A.a+=f*t.a;A.b+=f*t.b;A.c+=f*t.c;A.d+=f*t.d;
    int y=dn[4*x+r],ym=up[4*y+m];
    // plaquette at y=x-r: U_m(x) U_r(x-r+m)^-1 U_m(x-r)^-1 U_r(x-r)
    t=mul(mul(cj(U[4*ym+r]),cj(U[4*y+m])),U[4*y+r]); f=sg[16*y+4*m+r];
    A.a+=f*t.a;A.b+=f*t.b;A.c+=f*t.c;A.d+=f*t.d; }
  return A; }
static double action(void){ double S=0; for(int x=0;x<V;x++) for(int m=0;m<4;m++) for(int r=m+1;r<4;r++){
   Q p=mul(mul(U[4*x+m],U[4*up[4*x+m]+r]),mul(cj(U[4*up[4*x+r]+m]),cj(U[4*x+r]))); S+=1-sg[16*x+4*m+r]*p.a;} return S;}
static void hb(int x,int m,double beta){ Q A=staple(x,m); double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d); double al=beta*k,x0;
  if(al<1.7){ double e=exp(-2*al); do{ double r=U01(); x0=al>1e-12? 1+log(r+(1-r)*e)/al : 2*r-1; }while(U01()>sqrt(fabs(1-x0*x0))); }
  else { double d; do{ double c=cos(2*M_PI*U01()); d=-(log(U01())+log(U01())*c*c)/al; double w=U01(); if(d<=2 && w*w<=1-0.5*d) break; }while(1); x0=1-d; }
  double r=sqrt(fabs(1-x0*x0)),z=2*U01()-1,ph=2*M_PI*U01(),q=sqrt(1-z*z); Q X={x0,r*q*cos(ph),r*q*sin(ph),r*z};
  if(k<1e-14){U[4*x+m]=X;return;} Q Ai={A.a/k,-A.b/k,-A.c/k,-A.d/k}; U[4*x+m]=mul(X,Ai); }
static void orx(int x,int m){ Q A=staple(x,m); double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d); if(k<1e-14)return; Q Ai={A.a/k,-A.b/k,-A.c/k,-A.d/k}; U[4*x+m]=mul(mul(Ai,cj(U[4*x+m])),Ai); }
int main(int ac,char**av){ for(int i=0;i<4;i++)D[i]=atoi(av[1+i]); uint64_t sd=strtoull(av[5],0,10); V=D[0]*D[1]*D[2]*D[3];
  U=malloc(4*V*sizeof(Q));up=malloc(4*V*sizeof(int));dn=malloc(4*V*sizeof(int));sg=malloc(16*V*sizeof(double));
  for(int x=0;x<V;x++){ int c[4],t=x; for(int i=0;i<4;i++){c[i]=t%D[i];t/=D[i];}
    for(int m=0;m<4;m++){ int st=1; for(int i=0;i<m;i++)st*=D[i]; up[4*x+m]=x+(((c[m]+1)%D[m])-c[m])*st; dn[4*x+m]=x+(((c[m]+D[m]-1)%D[m])-c[m])*st;
      for(int r=0;r<4;r++) sg[16*x+4*m+r]=((m+r==1)&&c[0]==0&&c[1]==0)?-1:1; }}
  double beta; double nc; while(scanf("%lf %lf",&beta,&nc)==2){ uint64_t z=sd+(uint64_t)(beta*1e6); for(int i=0;i<4;i++)s[i]=sm(&z);
    // start at the twist eater
    for(int x=0;x<V;x++){ int c0=x%D[0],c1=(x/D[0])%D[1]; for(int m=0;m<4;m++){Q o={1,0,0,0};U[4*x+m]=o;} if(c0==0){Q o={0,1,0,0};U[4*x]=o;} if(c1==0){Q o={0,0,1,0};U[4*x+1]=o;} }
    if(beta==0){double S0=action(); (void)S0;}
    long N=(long)nc,th=2000,nb=64,bl=N/nb; double tot=0,t2=0;
    for(long i=0;i<th;i++) for(int x=0;x<V;x++)for(int m=0;m<4;m++) hb(x,m,beta);
    for(long b=0;b<nb;b++){ double a=0; for(long i=0;i<bl;i++){ for(int x=0;x<V;x++)for(int m=0;m<4;m++) hb(x,m,beta); for(int x=0;x<V;x++)for(int m=0;m<4;m++) orx(x,m); a+=action(); } a/=bl; tot+=a; t2+=a*a; }
    // renormalisation of rounding is not needed at these lengths; check unitarity
    double dev=0; for(int l=0;l<4*V;l++){Q q=U[l]; double e=fabs(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d-1); if(e>dev)dev=e;}
    tot/=nb; t2=t2/nb-tot*tot; printf("%.8f %.8f %.8f %ld %.1e\n",beta,tot,sqrt(t2/(nb-1)),N,dev); fflush(stdout); }
  return 0; }
