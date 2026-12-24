/* U(1) with hard-constraint weight 1(|t|<=t0), exact single-variable heat bath. usage: cons DIM(2 spin,4 gauge) L t0a t0b n therm meas start seed
   start 0 cold, 1 random relaxed, 2 half/half relaxed. 2D prints m^2, m^2 L^(1/4); 4D prints |P| ; both print <1-cos> and defect density
   (vortices per plaquette, monopole currents per cube). Angles are integers mod 65536. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define NT 65536
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double rnd(void){return (nxt()>>11)*0x1.0p-53;}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
static int D,L,nl;static long V,str[4];static int(*up)[4],(*dn)[4];static uint16_t*A;static double cs[NT];
static inline int sg(uint16_t a){return a<NT/2?a:(int)a-NT;}
/* the angle of interaction k is A + P[k] */
static inline int stap(long x,int m,uint16_t*P){int k=0;if(D==2){for(int n=0;n<2;n++){P[k++]=(uint16_t)(-A[up[x][n]]);P[k++]=(uint16_t)(-A[dn[x][n]]);}return k;}
 for(int n=0;n<4;n++){if(n==m)continue;long xm=up[x][m],xn=up[x][n],y=dn[x][n],ym=dn[xm][n];P[k++]=(uint16_t)(A[4*xm+n]-A[4*xn+m]-A[4*x+n]);P[k++]=(uint16_t)(-A[4*ym+n]-A[4*y+m]+A[4*y+n]);}return k;}
static void heat(int T){uint16_t P[6];for(long x=0;x<V;x++)for(int m=0;m<nl;m++){int k=stap(x,m,P);uint16_t o=A[nl*x+m];int lo[6],hi[6];
  for(int q=0;q<k;q++){int a=sg((uint16_t)(o+P[q]));lo[q]=T-a;hi[q]=NT-T-a;} /* shift c is forbidden for lo<c<hi */
  for(int i=1;i<k;i++)for(int j=i;j>0&&lo[j]<lo[j-1];j--){int t=lo[j];lo[j]=lo[j-1];lo[j-1]=t;t=hi[j];hi[j]=hi[j-1];hi[j-1]=t;}
  int seg[14],ns=0,cur=0;long tot=0;for(int q=0;q<k;q++){if(lo[q]>=cur){seg[2*ns]=cur;seg[2*ns+1]=lo[q];tot+=lo[q]-cur+1;ns++;cur=hi[q];}else if(hi[q]>cur)cur=hi[q];}
  if(cur<=NT-1){seg[2*ns]=cur;seg[2*ns+1]=NT-1;tot+=NT-cur;ns++;}
  long u=(long)(rnd()*tot);for(int i=0;i<ns;i++){long len=seg[2*i+1]-seg[2*i]+1;if(u<len){A[nl*x+m]=(uint16_t)(o+seg[2*i]+u);break;}u-=len;}}}
static long relax(int T,double pen){uint16_t P[6];for(long x=0;x<V;x++)for(int m=0;m<nl;m++){int k=stap(x,m,P);for(int h=0;h<4;h++){uint16_t o=A[nl*x+m],c=h&1?(uint16_t)(nxt()>>40):(uint16_t)(o+(int)((2*rnd()-1)*NT/8));double d=0;
   for(int q=0;q<k;q++){int a=abs(sg((uint16_t)(o+P[q]))),b=abs(sg((uint16_t)(c+P[q])));d-=pen*(fmax(0,b-T)-fmax(0,a-T))*2*M_PI/NT;}if(d>=0||rnd()<exp(d))A[nl*x+m]=c;}}
 long bad=0;for(long x=0;x<V;x++)for(int m=0;m<nl;m++){int k=stap(x,m,P);for(int q=0;q<k;q++)if(abs(sg((uint16_t)(A[nl*x+m]+P[q])))>T)bad++;}return bad;}
static inline int plaq(long x,int m,int n){return sg((uint16_t)(A[4*x+m]+A[4*up[x][m]+n]-A[4*up[x][n]+m]-A[4*x+n]));}
int main(int ac,char**av){D=atoi(av[1]);L=atoi(av[2]);double a0=atof(av[3]),a1=atof(av[4]);int n=atoi(av[5]),th=atoi(av[6]),me=atoi(av[7]),st=atoi(av[8]);seed(strtoull(av[9],0,10));
 nl=D==2?1:4;V=1;for(int k=0;k<D;k++){str[k]=V;V*=L;}up=malloc(V*sizeof*up);dn=malloc(V*sizeof*dn);A=malloc(nl*V*sizeof*A);for(int i=0;i<NT;i++)cs[i]=cos(2*M_PI*i/NT);
 for(long x=0;x<V;x++)for(int m=0;m<D;m++){int c=(x/str[m])%L;up[x][m]=(int)(x+((c+1)%L-c)*str[m]);dn[x][m]=(int)(x+((c+L-1)%L-c)*str[m]);}
 printf("# constraint DIM=%d L=%d start=%d therm=%d meas=%d\n",D,L,st,th,me);
 for(int it=0;it<n;it++){double t0=n>1?a0+(a1-a0)*it/(n-1):a0;int T=(int)(t0*NT/(2*M_PI));
  for(long x=0;x<V;x++){int hot=st==1||(st==2&&((x/str[D-1])%L)>=L/2);for(int m=0;m<nl;m++)A[nl*x+m]=hot?(uint16_t)(nxt()>>40):0;}
  if(st){double pen=1;long bad=1;for(int r=0;r<20000&&bad;r++){bad=relax(T,pen);pen=fmin(1e4,pen*1.01);}if(bad){printf("%.3f relaxation failed\n",t0);continue;}}
  double E=0,El=0,M=0,W=0;int nlast=0;
  for(int t=0;t<th+me;t++){heat(T);if(t<th||(D==2&&t%4))continue;double e=0,o=0;long df=0;
   if(D==2){double c=0,q=0;for(long x=0;x<V;x++){c+=cs[A[x]];q+=cs[(uint16_t)(A[x]-NT/4)];int b1=sg((uint16_t)(A[up[x][0]]-A[x])),b2=sg((uint16_t)(A[up[up[x][0]][1]]-A[up[x][0]])),b3=sg((uint16_t)(A[up[x][1]]-A[up[up[x][0]][1]])),b4=sg((uint16_t)(A[x]-A[up[x][1]]));
      e+=2-cs[(uint16_t)b1]-cs[(uint16_t)b4];if(b1+b2+b3+b4)df++;}e/=2.0*V;o=(c*c+q*q)/((double)V*V);W+=(double)df/V;}
   else{for(long x=0;x<V;x++)for(int m=0;m<4;m++)for(int k=m+1;k<4;k++){e+=1-cs[(uint16_t)plaq(x,m,k)];for(int r=k+1;r<4;r++){int c=plaq(up[x][r],m,k)-plaq(x,m,k)-plaq(up[x][k],m,r)+plaq(x,m,r)+plaq(up[x][m],k,r)-plaq(x,k,r);if(c)df++;}}
     e/=6.0*V;W+=df/(4.0*V);for(int m=0;m<4;m++){double c=0,q=0;for(long x=0;x<V;x++){if((x/str[m])%L)continue;uint16_t p=0;long y=x;for(int k=0;k<L;k++){p+=A[4*y+m];y=up[y][m];}c+=cs[p];q+=cs[(uint16_t)(p-NT/4)];}o+=sqrt(c*c+q*q)*L/V/4;}}
   E+=e;M+=o;if(t>=th+me*3/4){El+=e;nlast++;}}
  double nm=D==2?(double)((th+me-1)/4-(th+3)/4+1):me;
  if(D==2)printf("%.3f <1-cos>=%.5f m2=%.6f m2L^.25=%.5f vort=%.6f\n",t0,E/nm,M/nm,M/nm*pow(L,.25),W/nm);else printf("%.3f <1-cos>=%.5f last=%.5f |P|=%.4f mono=%.6f\n",t0,E/nm,El/nlast,M/nm,W/nm);fflush(stdout);}
 return 0;}
