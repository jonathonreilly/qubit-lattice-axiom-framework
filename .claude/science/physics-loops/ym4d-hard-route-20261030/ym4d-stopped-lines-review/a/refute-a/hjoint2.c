/* joint measure over link signs eps and SU(2) links A on the 3^3 torus with weight prod_p w(s_p,x_p), w(+,x)=e^{2bx}, w(-,x)=1.
   Its total mass is 2^81 * Phi(b)^162 Z_*^2 * E R = ... H_0, and <s_p> = H_{dp}/H_0. Integrate in b to get H_0.
   d/db log(mass) = sum_p <2 x_p 1(s_p=1)>; log H_0(b) = int [ ... ] db - 162 log Phi(b) - 2 log Z_*(b)                      */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static unsigned long long S0=88172645463325252ULL;
static inline double rn(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return ((S0>>11)+0.5)*(1.0/9007199254740992.0);}
static int sid(int x,int y,int z){return (x+3)%3+3*((y+3)%3)+9*((z+3)%3);}
static int nb[27][3][2]; static Q UU[2][27][3]; static Q (*U)[3]; static int ep[27][3];
static inline int splaq(int s,int m,int n){return ep[s][m]*ep[nb[s][m][0]][n]*ep[nb[s][n][0]][m]*ep[s][n];}
static inline double xplaq(int s,int m,int n){Q a=mul(mul(U[s][m],U[nb[s][m][0]][n]),cj(mul(U[s][n],U[nb[s][n][0]][m])));return a.a;}
int main(int argc,char**argv){ long N=argc>1?atol(argv[1]):50000;
  for(int z=0;z<3;z++)for(int y=0;y<3;y++)for(int x=0;x<3;x++){int s=sid(x,y,z);nb[s][0][0]=sid(x+1,y,z);nb[s][0][1]=sid(x-1,y,z);nb[s][1][0]=sid(x,y+1,z);nb[s][1][1]=sid(x,y-1,z);nb[s][2][0]=sid(x,y,z+1);nb[s][2][1]=sid(x,y,z-1);}
  double bs[7]={0.141667,0.283333,0.425,0.566667,0.708333,0.85,0}; double der[7],sp[7];
  for(int ib=0;ib<6;ib++){ double b=bs[ib]; for(int c=0;c<2;c++){U=UU[c];for(int s=0;s<27;s++)for(int m=0;m<3;m++){U[s][m].a=1;U[s][m].b=U[s][m].c=U[s][m].d=0;ep[s][m]=1;}}
    double D=0,SP=0; 
    for(long it=0;it<N+300;it++){
      for(int cp=0;cp<2;cp++){U=UU[cp]; for(int s=0;s<27;s++)for(int mu=0;mu<3;mu++){ Q st={0,0,0,0};
        for(int nu=0;nu<3;nu++)if(nu!=mu){int spm=nb[s][mu][0],spn=nb[s][nu][0],smn=nb[s][nu][1],smnpm=nb[smn][mu][0];
          int m=mu<nu?mu:nu,n=mu<nu?nu:mu; if(splaq(s,m,n)>0){Q a=mul(mul(U[spm][nu],cj(U[spn][mu])),cj(U[s][nu]));st.a+=a.a;st.b+=a.b;st.c+=a.c;st.d+=a.d;}
          if(splaq(smn,m,n)>0){Q a=mul(mul(cj(U[smnpm][nu]),cj(U[smn][mu])),U[smn][nu]);st.a+=a.a;st.b+=a.b;st.c+=a.c;st.d+=a.d;}}
        double k=sqrt(st.a*st.a+st.b*st.b+st.c*st.c+st.d*st.d),t=2*b*k,x; Q nn={1,0,0,0}; if(k>1e-9){nn.a=st.a/k;nn.b=st.b/k;nn.c=st.c/k;nn.d=st.d/k;}
        if(t<1e-9){for(;;){x=2*rn()-1;if(rn()<sqrt(1-x*x))break;}} else for(;;){double e2=exp(-2*t);x=1+log(e2+(1-e2)*rn())/t;if(rn()<sqrt(1-x*x))break;}
        double ct=2*rn()-1,ph=2*M_PI*rn(),r=sqrt(1-x*x),sn=sqrt(1-ct*ct);Q w={x,r*sn*cos(ph),r*sn*sin(ph),r*ct};U[s][mu]=mul(w,cj(nn)); }}
      for(int s=0;s<27;s++)for(int mu=0;mu<3;mu++){ double dl=0; for(int nu=0;nu<3;nu++)if(nu!=mu){int m=mu<nu?mu:nu,n=mu<nu?nu:mu,smn=nb[s][nu][1]; for(int cp=0;cp<2;cp++){U=UU[cp]; dl+= -splaq(s,m,n)*2*b*xplaq(s,m,n); dl+= -splaq(smn,m,n)*2*b*xplaq(smn,m,n);}} if(dl>=0||rn()<exp(dl))ep[s][mu]=-ep[s][mu]; }
      if(it<300)continue; for(int s=0;s<27;s++)for(int m=0;m<3;m++)for(int n=m+1;n<3;n++){int q=splaq(s,m,n);SP+=q;if(q>0)for(int cp=0;cp<2;cp++){U=UU[cp];D+=2*xplaq(s,m,n);}} }
    der[ib]=D/N; sp[ib]=SP/(81.0*N); printf("b=%.4f d/db log mass %.4f  <s_p>=H_dp/H_0=%.4f\n",b,der[ib],sp[ib]); }
  /* Simpson from 0 (derivative 0 at 0) with h=.141667 */
  double h=bs[0]; double In=h/3*(0+4*der[0]+2*der[1]+4*der[2]+2*der[3]+4*der[4]+der[5]);
  printf("log mass(0.85) = %.4f\n",In); double Phi=1.09307257771738; double lnZstar=0.0085; /* from mc3 integration, small */
  double t=exp(In-324*log(Phi)-4*lnZstar); printf("sum_c H_c^2 ~ %.3f (claim <=71.7, first version 110)\n",t); return 0; }
