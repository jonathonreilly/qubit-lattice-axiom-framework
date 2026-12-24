/* Integration test of B.9 (1)-(3): s=2, spins sigma in SU(2) (unit quaternions), action = left multiplication by e^{kappa J3},
   weights w_e(s,s')=exp(b <s, s' v_e>) with a random background v_e (invariant under common left rotation, no other symmetry).
   One interior site per cell: int dsigma exp(b<sigma,h>) = 2 I_1(b|h|)/(b|h|).
   alpha in (4pi/m)Z_m, theta in the same group.  Checks for random omega on Gamma:
   (a) prod_k u_k^theta(alpha,omega) = seam-twisted weight of sigma=Phi_alphahat omega (interior integrated)
   (b) u_k^theta does not depend on the lift; min_alpha u_k^theta = min_alpha u_k
   (c) alpha-average of prod_{k in S}(u_k^theta-m_k) equal to the untwisted one for non-winding S; not for all winding S */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a[4];}Qt;
static Qt mulq(Qt x,Qt y){Qt r;double*p=x.a,*q=y.a;r.a[0]=p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3];r.a[1]=p[0]*q[1]+p[1]*q[0]+p[2]*q[3]-p[3]*q[2];r.a[2]=p[0]*q[2]-p[1]*q[3]+p[2]*q[0]+p[3]*q[1];r.a[3]=p[0]*q[3]+p[1]*q[2]-p[2]*q[1]+p[3]*q[0];return r;}
static Qt rnd(){Qt r;double n;do{n=0;for(int i=0;i<4;i++){r.a[i]=2.*rand()/RAND_MAX-1;n+=r.a[i]*r.a[i];}}while(n>1||n<.01);n=sqrt(n);for(int i=0;i<4;i++)r.a[i]/=n;return r;}
static Qt rot(double k){Qt r={{cos(k/2),0,0,-sin(k/2)}};return r;} /* e^{kJ3}, J3=-i sigma3/2 */
static double dot(Qt x,Qt y){double s=0;for(int i=0;i<4;i++)s+=x.a[i]*y.a[i];return s;}
static double I1x(double r){double t=1,s=1,z=r*r/4;for(int k=1;k<60;k++){t*=z/(k*(k+1.));s+=t;}return s;} /* 2I_1(r)/r */
static int N0,N1,n0,n1,N,m;static double b=1.3,PI4;
static Qt om[16][16],v[2][16][16];static double th[2];static int al[8][8];
static int md(int a,int n){a%=n;return a<0?a+n:a;}static int fl(int a,int n){return(a-md(a,n))/n;}
static double ell(double d){double z=fmod(d,PI4);if(z<0)z+=PI4;/* [0,4pi) */ if(z>PI4-1e-9)z=0;if(z>=PI4/2-1e-9)z-=PI4;return z;}
static double ahat(int I,int J){return PI4*al[md(I,N0)][md(J,N1)]/m+fl(I,N0)*th[0]+fl(J,N1)*th[1];}
static Qt phi(int x,int y){ /* covering site on Gamma */ if(!(x&1)&&!(y&1))return rot(ahat(x/2,y/2)); /* x,y even also for negatives */
  if(x&1){double p=ahat((x-1)/2,y/2),q=ahat((x+1)/2,y/2);return rot(p+.5*ell(q-p));}
  double p=ahat(x/2,(y-1)/2),q=ahat(x/2,(y+1)/2);return rot(p+.5*ell(q-p));}
static Qt sig(int x,int y){return mulq(phi(x,y),om[md(x,n0)][md(y,n1)]);}
static double edge(Qt a,Qt c,int mu,int x,int y){return dot(a,mulq(c,v[mu][md(x,n0)][md(y,n1)]));}
static Qt conjq(Qt x){Qt r={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}};return r;}
static double ucell(int I,int J){int x=2*I,y=2*J;double e=0; /* boundary edges with weight 1/2 */
  for(int t=0;t<2;t++){e+=edge(sig(x+t,y),sig(x+t+1,y),0,x+t,y)+edge(sig(x+t,y+2),sig(x+t+1,y+2),0,x+t,y+2);
    e+=edge(sig(x,y+t),sig(x,y+t+1),1,x,y+t)+edge(sig(x+2,y+t),sig(x+2,y+t+1),1,x+2,y+t);}
  /* interior site c=(x+1,y+1): <c, right v> + <left, c v> + ... */
  int cx=x+1,cy=y+1;Qt h={{0,0,0,0}},z;
  z=mulq(sig(cx+1,cy),v[0][md(cx,n0)][md(cy,n1)]);for(int i=0;i<4;i++)h.a[i]+=z.a[i];
  z=mulq(sig(cx,cy+1),v[1][md(cx,n0)][md(cy,n1)]);for(int i=0;i<4;i++)h.a[i]+=z.a[i];
  z=mulq(sig(cx-1,cy),conjq(v[0][md(cx-1,n0)][md(cy,n1)]));for(int i=0;i<4;i++)h.a[i]+=z.a[i];
  z=mulq(sig(cx,cy-1),conjq(v[1][md(cx,n0)][md(cy-1,n1)]));for(int i=0;i<4;i++)h.a[i]+=z.a[i];
  return exp(b*e/2)*I1x(b*sqrt(dot(h,h)));}
/* seam twisted weight on the torus of sigma on the fundamental domain, interior integrated */
static double direct(){static Qt s[16][16];for(int x=0;x<n0;x++)for(int y=0;y<n1;y++)if(!((x&1)&&(y&1)))s[x][y]=sig(x,y);
  Qt g[2]={rot(th[0]),rot(th[1])};double e=0,W=1;
  for(int x=0;x<n0;x++)for(int y=0;y<n1;y++)for(int mu=0;mu<2;mu++){int X=mu?x:x+1,Y=mu?y+1:y;int seam=mu?(y==n1-1):(x==n0-1);X%=n0;Y%=n1;
     if(((x&1)&&(y&1))||((X&1)&&(Y&1)))continue;Qt q=s[X][Y];if(seam)q=mulq(g[mu],q);e+=edge(s[x][y],q,mu,x,y);}
  for(int x=1;x<n0;x+=2)for(int y=1;y<n1;y+=2){Qt h={{0,0,0,0}},z,q;
     q=s[(x+1)%n0][y];if(x==n0-1)q=mulq(g[0],q);z=mulq(q,v[0][x][y]);for(int i=0;i<4;i++)h.a[i]+=z.a[i];
     q=s[x][(y+1)%n1];if(y==n1-1)q=mulq(g[1],q);z=mulq(q,v[1][x][y]);for(int i=0;i<4;i++)h.a[i]+=z.a[i];
     z=mulq(s[x-1][y],conjq(v[0][x-1][y]));for(int i=0;i<4;i++)h.a[i]+=z.a[i];
     z=mulq(s[x][y-1],conjq(v[1][x][y-1]));for(int i=0;i<4;i++)h.a[i]+=z.a[i];
     W*=I1x(b*sqrt(dot(h,h)));}
  return W*exp(b*e);}
static int di[8]={-1,-1,-1,0,0,1,1,1},dj[8]={-1,0,1,-1,1,-1,0,1};
static int perm(unsigned S){int p0[32],p1[32],cl[32],st[32],pm=0;for(int c=0;c<N;c++)cl[c]=-1;
  for(int c=0;c<N;c++)if(((S>>c)&1)&&cl[c]<0){int h=0,t=0;st[t++]=c;cl[c]=1;p0[c]=c/N1;p1[c]=c%N1;while(h<t){int k=st[h++];for(int s=0;s<8;s++){int a=p0[k]+di[s],d=p1[k]+dj[s],e=md(a,N0)*N1+md(d,N1);if(!((S>>e)&1))continue;if(cl[e]<0){cl[e]=1;p0[e]=a;p1[e]=d;st[t++]=e;}}}}
  for(int c=0;c<N;c++)if((S>>c)&1)for(int s=0;s<8;s++){int a=p0[c]+di[s],d=p1[c]+dj[s],e=md(a,N0)*N1+md(d,N1);if(!((S>>e)&1))continue;if(a!=p0[e])pm|=1;if(d!=p1[e])pm|=2;}return pm;}
int main(int argc,char**argv){PI4=16*atan(1.0);N0=atoi(argv[1]);N1=atoi(argv[2]);m=atoi(argv[3]);srand(atoi(argv[4]));b=atof(argv[5]);int reps=atoi(argv[6]);N=N0*N1;n0=2*N0;n1=2*N1;
  long A=1;for(int i=0;i<N;i++)A*=m;unsigned NS=1u<<N;double*T0=malloc(NS*8),*T=malloc(NS*8),*pr=malloc(NS*8),*U=malloc(A*N*8);
  double ea=0,el=0,em=0,ec=0,mw=1e9;double dmax=0;
  for(int r=0;r<reps;r++){for(int x=0;x<n0;x++)for(int y=0;y<n1;y++){om[x][y]=rnd();v[0][x][y]=rnd();v[1][x][y]=rnd();}
    double mk[32];
    for(int t=0;t<m*m;t++){th[0]=PI4*(t/m)/m;th[1]=PI4*(t%m)/m;double mm[32];for(int k=0;k<N;k++)mm[k]=1e300;
      for(long a=0;a<A;a++){long z=a;for(int i=0;i<N;i++){al[i/N1][i%N1]=z%m;z/=m;}double P=1;
        for(int k=0;k<N;k++){double u=ucell(k/N1,k%N1);U[a*N+k]=u;P*=u;if(u<mm[k])mm[k]=u;
           if(a%97==0){double u2=ucell(k/N1+N0*(rand()%5-2),k%N1+N1*(rand()%5-2));double e=fabs(u2/u-1);if(e>el)el=e;}}
        if(a%7==0){double e=fabs(direct()/P-1);if(e>ea)ea=e;}}
      double*TT=t?T:T0;if(!t)memcpy(mk,mm,sizeof mk);else for(int k=0;k<N;k++){double e=fabs(mm[k]/mk[k]-1);if(e>em)em=e;}
      memset(TT,0,NS*8);
      for(long a=0;a<A;a++){pr[0]=1;for(int k=0;k<N;k++){double u=U[a*N+k]-mk[k];if(u<0)u=0;unsigned B=1u<<k;for(unsigned S=0;S<B;S++){pr[S|B]=pr[S]*u;pr[S]*=mk[k];}}for(unsigned S=0;S<NS;S++)TT[S]+=pr[S]/A;}
      if(t){int D=((t/m)!=0)|(((t%m)!=0)<<1);double Z0=0,Z=0,Zn=0;for(unsigned S=0;S<NS;S++){Z0+=T0[S];Z+=T[S];double e=fabs(T[S]/T0[S]-1);if(!(perm(S)&D)){Zn+=T0[S];if(e>ec)ec=e;}else if(e>dmax)dmax=e;}
        if(Z/Zn<mw)mw=Z/Zn;}}}
  printf("%dx%d m=%d b=%.1f: (a) prod u = seam weight, err %.1e; (b) lift %.1e, min %.1e; (c) non-winding terms err %.1e; largest rel. change of a winding term %.2f; min Z(theta)/(sum of non-winding terms) %.4f\n",N0,N1,m,b,ea,el,em,ec,dmax,mw);return 0;}
