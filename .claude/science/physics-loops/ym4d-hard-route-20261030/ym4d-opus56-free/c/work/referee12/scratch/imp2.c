#include "zn3.h"
int main(int c,char**v){N=atoi(v[1]);int amax=atoi(v[2]);SS=atoi(v[3]);int tr=atoi(v[4]);long n1=0,bad=0;double w=-1e9,w3=-1e9;
  for(int t=0;t<tr;t++){double B[3];for(int i=0;i<3;i++){double u=rnd();B[i]=u<0.1?0:(u<0.5?0.4*rnd():1.6*rnd());}setb(B[0],B[1],B[2]);int a,b;do{a=1+(int)(4*rnd());b=1+(int)(4*rnd());}while(a*b>amax);
    SP s=spec(2,a,b,0,0);double t0=top(&s);for(int l=1;l<N;l++){SP q=spec(2,a,b,l,0);
     for(int n2=1;n2<=6;n2++){double g[3];for(int r=0;r<3;r++){double m=n2<<r,z=0;for(int x=0;x<q.ns*q.dim;x++)z+=pow(q.ev[x]/t0,m);g[r]=log1p(Ssum(&s,m))-log(z);}
       double d=2*log1p(Ssum(&s,n2))-log1p(Ssum(&s,2*n2));if(d+g[1]>0.1)continue;n1++;double rhs=2*g[1]+0.6*(d+g[1])*(d+g[1]);if(g[2]>rhs+1e-13)bad++;if(g[1]>1e-6){double x=(g[2]-2*g[1])/(0.6*(d+g[1])*(d+g[1]));if(x>w)w=x;double y=g[2]/g[1];if(y>w3)w3=y;}}
     freesp(&q);}freesp(&s);}
  printf("Z%d improved C.1(d): %ld checks, violations %ld, max (g(4)-2g(2))/(0.6(d+g(2))^2)=%.3f, max g(4)/g(2)=%.3f\n",N,n1,bad,w,w3);}
