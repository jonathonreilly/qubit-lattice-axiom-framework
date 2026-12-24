
#define NOMAIN
#include "cross.c"
static double valid(Slab*a,Slab*b,Slab*A,Slab*B,const Slab*wa,const Slab*wb,const Q*x,double ea,double eb,int gz){ int u; double bA=ea,bB=eb,F; copy(A,wa); copy(B,wb);
 for(int m=0;m<2;m++){ start(a,x,0.1,m); double e=minimize(a,1500,1e-3,&u); if(e<bA){bA=e;copy(A,a);} start(b,x,0.1,m); double f=minimize(b,1500,1e-3,&u); if(f<bB){bB=f;copy(B,b);} }
 for(int r=0;r<2;r++){ for(int q=0;q<gz;q++){ double e=fromfree(a,B,q>0||r>0,1500,&u,&F); if(e<bA-1e-3){bA=e;copy(A,a);} } double f=frompinned(b,A,1500,&u); if(f<bB-1e-3){bB=f;copy(B,b);} }
 return 2*(bA-bB); }
int main(int c,char**v){ if(c<8){fprintf(stderr,"asc2 L type alpha pinnoise iters eta seed\n");return 1;}
 int L=atoi(v[1]),type=atoi(v[2]); double al=atof(v[3]),pn=atof(v[4]); int its=atoi(v[5]); double eta=atof(v[6]); rs+=1000003ULL*atoi(v[7]);
 int k=L/2,h=k/2,V=L*L*L; Q*x=malloc(sizeof(Q)*3*V); setpin(x,L,type,al); for(int i=0;i<3*V;i++) x[i]=mul(rq(pn),x[i]);
 Slab*a=mk(L,k,1),*b=mk(L,h,0),*a2=mk(L,k,1),*b2=mk(L,h,0),*A=mk(L,k,1),*B=mk(L,h,0); int u; start(a,x,0.1,0); start(b,x,0.1,0); double ea=minimize(a,1500,1e-3,&u),eb=minimize(b,1500,1e-3,&u);
 double best=valid(a2,b2,A,B,a,b,x,ea,eb,3),first=best; int bi=0; double w=2.0/(1+2.2/L); if(w<1.5)w=1.5; int nv=1;
 for(int it=1;it<=its;it++){
  for(int i=0;i<3;i++)for(int n=0;n<V;n++){ Q A1=stT(a,0,i,n),A2=stT(b,0,i,n); Q g=dag(add(A1,sca(-1,A2))); Q r=add(x[i*V+n],sca(-eta,g)); double m=nrm(r); if(m>1e-6) x[i*V+n]=sca(1/m,r); }
  for(int i=0;i<3*V;i++){ a->U[i]=x[i]; b->U[i]=x[i]; }
  if(it%25){ for(int q=0;q<20;q++){ sweep(a,w); sweep(b,w);} }
  else { ea=minimize(a,600,1e-2,&u); eb=minimize(b,600,1e-2,&u); double d=2*(ea-eb); if(d>best+0.2||it%100==0){ double f=valid(a2,b2,A,B,a,b,x,ea,eb,3); nv++; if(f>best){best=f;bi=it;}
     if(f<d-0.5){ copy(a,A); copy(b,B);} /* go on from the true minimisers */ } } }
 printf("L=%d type=%d al=%.2f seed=%s eta=%.2f start=%.2f  best validated Delta=%.3f at it=%d (%d validations)\n",L,type,al,v[7],eta,first,best,bi,nv); return 0; }
