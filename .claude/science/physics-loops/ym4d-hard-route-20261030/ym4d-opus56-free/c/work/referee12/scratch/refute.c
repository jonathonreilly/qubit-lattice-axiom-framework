#include "zn3.h"
// logZ of torus box, choose transfer direction with the smallest slice
static double lZ(const int*n){int a[3]={n[1]*n[2],n[0]*n[2],n[0]*n[1]};int i=0;for(int k=1;k<3;k++)if(a[k]<a[i])i=k;int p=i==0?1:0,q=i==2?1:2;SP s=spec(i,n[p],n[q],0,0);double r=logZ(&s,n[i]);freesp(&s);return r;}
static double eps(const int*n,double*dd){double m=0;int B[3]={2*n[0],2*n[1],2*n[2]};double L=lZ(B);for(int i=0;i<3;i++){int b[3]={B[0],B[1],B[2]};b[i]=n[i];double d=2*lZ(b)-L;if(dd)dd[i]=d;if(d>m)m=d;}return m;}
// free (or periodic in first slice direction with period per) slab of A x Bp plaquettes, infinite in direction k; loops in plane (mu,nu) with links mu along first slice dir
static void slabgs(int mu,int nu,int A,int Bp,int per,double*om,double*lam,double*D){int V=A*Bp,S=1<<V;int k=3-mu-nu;double*am=(mu<k)?af[mu][k]:af[k][mu],*an=(nu<k)?af[nu][k]:af[k][nu];double*ap=(mu<nu)?af[mu][nu]:af[nu][mu];
  for(int s=0;s<S;s++){double p=1;for(int x=0;x<A;x++)for(int y=0;y<=Bp;y++){int u=(y<Bp)?(s>>(x+A*y))&1:0,d=(y>0)?(s>>(x+A*(y-1)))&1:0;p*=am[u^d];}
    for(int y=0;y<Bp;y++){if(per){for(int x=0;x<A;x++){int l=(s>>(x+A*y))&1,r=(s>>(((x+1)%A)+A*y))&1;p*=an[l^r];}}else for(int x=0;x<=A;x++){int l=(x<A)?(s>>(x+A*y))&1:0,r=(x>0)?(s>>(x-1+A*y))&1:0;p*=an[l^r];}}D[s]=sqrt(p);}
  double*v=malloc(sizeof(double)*S);for(int s=0;s<S;s++)om[s]=D[s];double l=0,lo=-1;for(int it=0;it<20000;it++){for(int s=0;s<S;s++)v[s]=om[s]*D[s];
    for(int x=0;x<V;x++)for(int s=0;s<S;s++)if(!((s>>x)&1)){double a=v[s],b=v[s|1<<x];v[s]=ap[0]*a+ap[1]*b;v[s|1<<x]=ap[1]*a+ap[0]*b;}
    double nn=0;for(int s=0;s<S;s++){v[s]*=D[s];nn+=v[s]*v[s];}l=sqrt(nn);for(int s=0;s<S;s++)om[s]=v[s]/l;if(fabs(l-lo)<1e-15*l&&it>50)break;lo=l;}*lam=l;free(v);}
static double loopexp(int A,int Bp,int mask,int mu,int nu,const double*om,double lam,const double*D){int V=A*Bp,S=1<<V;double*ap=(mu<nu)?af[mu][nu]:af[nu][mu];double*v=malloc(sizeof(double)*S);for(int s=0;s<S;s++)v[s]=om[s]*D[s];
  for(int x=0;x<V;x++)for(int s=0;s<S;s++)if(!((s>>x)&1)){double a=v[s],b=v[s|1<<x];v[s]=ap[0]*a+ap[1]*b;v[s|1<<x]=ap[1]*a+ap[0]*b;}
  double r=0;for(int s=0;s<S;s++)r+=om[s]*D[s]*v[s^mask];free(v);return r/lam;}
static int nb0[3];static int AA=3,BB=3;static int mode; // objective
static int PL,TT,RR; static double lastW,lastE;
static double obj(const double*lb){double B[3];for(int i=0;i<3;i++){B[i]=exp(lb[i]);if(B[i]>6)return -1e9;}setb(B[0],B[1],B[2]);double e=eps(nb0,NULL);lastE=e;if(e>0.01)return -100*(e-0.01)-50;if(e<1e-11)return -1e8;
  int mu=PL==2?1:0,nu=PL==0?1:2;static double om[1<<16],D[1<<16];double lam;
  if(mode==0){slabgs(mu,nu,AA,BB,0,om,&lam,D);double best=-1e9;for(int T=1;T<=AA;T++)for(int R=1;R<=BB;R++){int x0=(AA-T)/2,y0=(BB-R)/2,m=0;for(int x=0;x<T;x++)for(int y=0;y<R;y++)m|=1<<(x0+x+AA*(y0+y));double W=loopexp(AA,BB,m,mu,nu,om,lam,D);double f=log(W)/(T*R)-log(50*e)/(2.0*nb0[mu]*nb0[nu]);if(f>best){best=f;TT=T;RR=R;lastW=W;}}return best;}
  else {int L=2*nb0[mu];slabgs(mu,nu,L,BB,1,om,&lam,D);double best=-1e9;for(int R=1;R<=BB;R++){int y0=(BB-R)/2,m=0;for(int x=0;x<L;x++)for(int y=0;y<R;y++)m|=1<<(x+L*(y0+y));double W=loopexp(L,BB,m,mu,nu,om,lam,D);double f=(log(W/2)-(double)L*R*log(50*e)/(2.0*nb0[mu]*nb0[nu]))/(L*R);if(f>best){best=f;TT=L;RR=R;lastW=W;}}return best;}
}
int main(int c,char**v){N=2;int boxes[][3]={{1,1,1},{1,1,2},{1,2,1},{2,1,1},{1,2,2},{2,1,2},{2,2,1},{1,1,3},{1,1,4},{3,1,1}};int nbx=10;SS=atoi(v[1]);int samp=atoi(v[2]);mode=atoi(v[3]);AA=BB=3;
  printf("%s: max over couplings of [log W_lower - log(claimed bound)]/area  (must be <0)\n",mode?"Polyakov, L=2n_mu":"Wilson");
  for(int b=0;b<nbx;b++){memcpy(nb0,boxes[b],sizeof nb0);for(PL=0;PL<3;PL++){double best=-1e9,bl[3]={0},W=0,E=0;int bt=0,br=0;
      if(mode&&2*nb0[PL==2?1:0]>4)continue;
      for(int s=0;s<samp;s++){double l[3];for(int i=0;i<3;i++)l[i]=log(1e-3)+rnd()*(log(5.)-log(1e-3));double f=obj(l);if(f>best){best=f;memcpy(bl,l,sizeof l);W=lastW;E=lastE;bt=TT;br=RR;}}
      double st=0.5;for(int s=0;s<samp;s++){double l[3];for(int i=0;i<3;i++)l[i]=bl[i]+st*(2*rnd()-1);double f=obj(l);if(f>best){best=f;memcpy(bl,l,sizeof l);W=lastW;E=lastE;bt=TT;br=RR;}else if(s%10==9)st*=0.85;}
      printf(" n=(%d,%d,%d) plane %s: max %.4f at b=(%.3g,%.3g,%.3g) eps=%.4g loop %dx%d W>=%.4g\n",nb0[0],nb0[1],nb0[2],PL==0?"01":PL==1?"02":"12",best,exp(bl[0]),exp(bl[1]),exp(bl[2]),E,bt,br,W);fflush(stdout);}}
}
