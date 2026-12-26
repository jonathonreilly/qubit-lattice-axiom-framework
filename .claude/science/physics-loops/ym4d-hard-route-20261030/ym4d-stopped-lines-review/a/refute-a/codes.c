/* brute-force enumeration of all Eulerian subgraphs of K3xK3xK3 with even directional counts, k<=KM edges,
   own path statistics on the complement, and evaluation of the price formula (2003)-(2007) from the TEXT. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int KM=10;
static int adjv[27][6],adjd[27][6]; /* neighbours and direction */
static int later[27][6],nl[27],ldir[27][6];
static unsigned cadj[27]; /* bitmask of c-neighbours */
static unsigned full[27];
static int deg[27]; static int cnt[40]; static double sumF2[40],sumF[40],maxF[40],Fmin[40];
static long N[40]; static long statmax[40];
static double q=0.04261,u=0.2064,Rr=4.01;
static double sumT12=0, maxdiff=-1e9; static long nviol=0; static double maxBk=0;
static int box[28]={0,0,1,3,4,6,9,11,14,18,19,21,24,26,29,33,36,40,45,47,50,54,57,61,66,70,75,81};
static int printfirst=0;
static void walkcounts(unsigned tgt,unsigned startset,double*out,int L){ /* number of directed nonbacktracking walks in complement from startset to tgt, lengths 1..L */
  static double w0[27],w1[27],w2[27],wn[27]; int d[27];
  for(int v=0;v<27;v++){w0[v]=tgt>>v&1; d[v]=6-__builtin_popcount(cadj[v]);}
  for(int l=1;l<=L;l++){
    double*p=(l==1)?w0:w1; double*res=wn;
    for(int v=0;v<27;v++){double s=0; unsigned m=full[v]&~cadj[v]; while(m){int x=__builtin_ctz(m);m&=m-1;s+=p[x];}
      if(l==2) s-=d[v]*w0[v]; else if(l>2) s-=(d[v]-1)*w2[v]; res[v]=s;}
    double t=0; for(int v=0;v<27;v++) if(startset>>v&1)t+=res[v]; out[l]=t;
    if(l==1){memcpy(w1,wn,sizeof wn);} else {memcpy(w2,w1,sizeof w1);memcpy(w1,wn,sizeof wn);} 
    if(l==1){memcpy(w2,w0,sizeof w0);} 
  }
}
static void process(int k){
  N[k]++;
  unsigned V=0; int mxd=0; for(int v=0;v<27;v++) if(cadj[v]){V|=1u<<v; int dd=__builtin_popcount(cadj[v]); if(dd>mxd)mxd=dd;}
  int v=__builtin_popcount(V); /* components */
  unsigned rem=V; int p=0; unsigned comp[14]; while(rem){unsigned c=rem&-rem,o=0; while(c!=o){o=c; unsigned m=c; while(m){int x=__builtin_ctz(m);m&=m-1;c|=cadj[x];}} comp[p++]=c; rem&=~c;}
  int h=k-v,r=h+p;
  double A=h==0?1.217:h==1?1.263:1.307,J=h==0?1.106:h==1?1.190:1.275;
  double f=pow(1.00011,27-v)*pow(1.00171,v)*pow(1.008,h),y=A*q;
  double w[8]; walkcounts(V,V,w,6);
  double P1=0,P2=0; double wc[8]; for(int i=0;i<p;i++){walkcounts(comp[i],comp[i],wc,2);P1+=wc[1]/2;P2+=wc[2]/2;}
  double O1=w[1]/2-P1,O2=w[2]/2-P2,n3=w[3]/2,n4=w[4]/2,n5=w[5]/2,n6=w[6]/2;
  double y3=y*y*y; double tri=Rr*27*y3; double tau=tri+Rr*(81*y3*y+324*pow(y,5)+1148*pow(y,6)+5508*pow(y,7)+26366*pow(y,8)+108405*pow(y,9)+81*pow(5,8)*pow(y,10)/(10*(1-5*y)));
  if(k<=10){
    double lng=8*v*3125.*A*pow(y,7)/(1-5*y); if(k==4)n3-=4;
    double x=A*y*P1,z=A*y*O1,X=A*y*y*P2,Z=A*y*y*O2,e=tau+lng+x+z+X+Z+A*(n3*y3+n4*y3*y+n5*pow(y,5)+n6*pow(y,6));
    double G=exp(e)-(z+Z)*(1+x+X+tau),rest,W=0;
    if(k==4){rest=G-1-X-A*y3*n3-tri; W=2*f*pow(u,10)*pow(J,4)*n3;}
    else if(k==6){rest=G-1-x-X-(x*x+z*z)/2-tri+q*q*(P2*J*J*J+(P1*(P1-1)/2+O1*(O1-1)/2)*pow(J,4))+27*Rr*pow(q*J,3); W=2*((r==2?0.0012:0)*pow(u,6)+0.121*pow(u,8)*P1);}
    else if(k==8){rest=G-1-x+q*P1*J*J; W=r==2?2*0.121*pow(u,8):0;}
    else rest=G-2/pow(2,r);
    double F=pow(2,r)*rest*f*pow(u,k)+W; sumF[k]+=F; sumF2[k]+=F*F; if(F>maxF[k])maxF[k]=F;
    if((k==6||k==8)&&r>2) printf("r=%d at k=%d!\n",r,k);
    if(rest<0) printf("negative rest\n");
  } else {
    /* tail bound (2010): compare e_k(v) with a direct exponent */
    A=1.307; y=A*q; y3=y*y*y; tri=Rr*27*y3; tau=tri+Rr*(81*y3*y+324*pow(y,5)+1148*pow(y,6)+5508*pow(y,7)+26366*pow(y,8)+108405*pow(y,9)+81*pow(5,8)*pow(y,10)/(10*(1-5*y)));
    double b0=6*v-2*k; double ek=tau+A*((y-2*y*y)*(box[v]-k)+5*y*y*b0/(2*(1-5*y)));
    double tailgeo=0; for(int i=7;i<200;i++)tailgeo+=b0/2*pow(5,i-1)*pow(y,i);
    double e=tau+A*(y*(P1+O1)+y*y*(P2+O2)+y3*n3+y3*y*n4+pow(y,5)*n5+pow(y,6)*n6+tailgeo);
    if(e-ek>maxdiff)maxdiff=e-ek; if(e>ek+1e-12)nviol++;
    double F2=pow(4,r)*pow(q,k)*f*f*exp(2*e); sumF2[k]+=F2;
    double Bk=pow(4./3,k-v)*f*f*exp(2*ek); if(Bk>maxBk)maxBk=Bk;
  }
}
static int dir[3];
static void rec(int v,int k){
  if(v==27){ if(k>0&&!(dir[0]&1)&&!(dir[1]&1)&&!(dir[2]&1)) process(k); return; }
  /* prune: odd vertices among >=v need at least odd/2 more edges */
  int odd=0; for(int x=v;x<27;x++)odd+=deg[x]&1; if(k+(odd+1)/2>KM) return;
  int n=nl[v]; for(int s=0;s<(1<<n);s++){ int c=__builtin_popcount(s); if((deg[v]+c)&1) continue; if(k+c>KM) continue;
    for(int i=0;i<n;i++) if(s>>i&1){int x=later[v][i];deg[x]++;dir[ldir[v][i]]++;cadj[v]|=1u<<x;cadj[x]|=1u<<v;}
    rec(v+1,k+c);
    for(int i=0;i<n;i++) if(s>>i&1){int x=later[v][i];deg[x]--;dir[ldir[v][i]]--;cadj[v]&=~(1u<<x);cadj[x]&=~(1u<<v);}
  }
}
int main(int argc,char**argv){ if(argc>1)KM=atoi(argv[1]);
  int pw[3]={1,3,9}; for(int v=0;v<27;v++){int n=0; full[v]=0; for(int d=0;d<3;d++){int t=v/pw[d]%3; for(int j=1;j<3;j++){int x=v+(((t+j)%3)-t)*pw[d]; full[v]|=1u<<x; if(x>v){later[v][n]=x;ldir[v][n]=d;n++;}}} nl[v]=n;}
  rec(0,0);
  for(int k=1;k<=KM;k++) if(N[k]) printf("k=%d N=%ld  sum F=%.6g sum F^2=%.6e max F=%.6e\n",k,N[k],sumF[k],sumF2[k],maxF[k]);
  if(KM>=12) printf("tail: max(e_direct-e_k(v))=%.3g violations %ld maxB=%g\n",maxdiff,nviol,maxBk);
}
