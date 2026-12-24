// Z_2 gauge theory in d=4 on slices with V<=8 sites, electric basis (closed 1-chains in the slice, by homology class).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MM 32
static double t4[4][4];
static unsigned long long rs=88172645463325252ULL; static double rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);} 
typedef struct{ int tau,s[3],tw; double lnc; double z[8][MM+1]; } Sl; static Sl ch[600]; static int nch=0;
static int sid(const int*n,int x,int y,int z){ x%=n[0];y%=n[1];z%=n[2]; return (z*n[1]+y)*n[0]+x; }
// tau: time direction; s: sides of the other three directions in increasing order; tw: 0 none, or bitcode (a,b)+1 for a twist on plaquettes (a,b) at x_a=x_b=0 of the slice
static double *D,*v,*w; static unsigned cp[24]; static double bp[24]; static int np; static size_t dim;
static void apply(double*x,double c){ for(size_t i=0;i<dim;i++)x[i]*=D[i]; for(int p=0;p<np;p++){ double t=bp[p]; unsigned k=cp[p]; if(k==0){ for(size_t i=0;i<dim;i++)x[i]*=(1+t); continue; } if((k&(k-1))==0){ for(size_t hi=0;hi<dim;hi+=2*k){ double*a=x+hi,*b=x+hi+k; for(size_t l=0;l<k;l++){double u=a[l],q=b[l];a[l]=u+t*q;b[l]=q+t*u;} } } else { unsigned h=1u<<(31-__builtin_clz(k)); for(size_t hi=0;hi<dim;hi+=2*h)for(size_t l=0;l<h;l++){ size_t i=hi+l,j=i^k; double u=x[i],q=x[j]; x[i]=u+t*q;x[j]=q+t*u; } } } for(size_t i=0;i<dim;i++)x[i]*=D[i]*c; }
static Sl* get(int tau,const int*s,int tw,int mm){ for(int i=0;i<nch;i++)if(ch[i].tau==tau&&ch[i].tw==tw&&!memcmp(ch[i].s,s,12))return &ch[i]; if(nch>=600){printf("cache\n");exit(1);} Sl*S=&ch[nch++]; memset(S,0,sizeof*S); S->tau=tau;S->tw=tw;memcpy(S->s,s,12); int V=s[0]*s[1]*s[2]; if(V>8){printf("V>8\n");exit(1);} int dirs[3],k=0; for(int i=0;i<4;i++)if(i!=tau)dirs[k++]=i; if(!D){D=malloc(8<<15);v=malloc(8<<15);w=malloc(8<<15);}
  unsigned bd[24]; np=0; double b0[24]; for(int z=0;z<s[2];z++)for(int y=0;y<s[1];y++)for(int x=0;x<s[0];x++)for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){ int c[3]={x,y,z}; int i0=sid(s,x,y,z); int ca[3]={x,y,z},cb[3]={x,y,z}; ca[a]++;cb[b]++; int ia=sid(s,ca[0],ca[1],ca[2]),ib=sid(s,cb[0],cb[1],cb[2]); unsigned m=0; m^=1u<<(3*i0+a); m^=1u<<(3*ia+b); m^=1u<<(3*ib+a); m^=1u<<(3*i0+b); bd[np]=m; double t=t4[dirs[a]][dirs[b]]; if(tw==a*3+b&&tw>0&&c[a]==0&&c[b]==0)t=-t; b0[np++]=t; }
  // basis of the boundary space
  unsigned bas[24],red[24],comb[24]; int nb=0; unsigned coord[24]; for(int p=0;p<np;p++){ unsigned r=bd[p],cc=0; for(int i=0;i<nb;i++){ unsigned hb=1u<<(31-__builtin_clz(red[i])); if(r&hb){r^=red[i];cc^=comb[i];} } if(r){ for(int i=0;i<nb;i++){ unsigned hb=1u<<(31-__builtin_clz(r)); if(red[i]&hb){red[i]^=r;comb[i]^=cc^(1u<<nb);} } red[nb]=r;comb[nb]=cc^(1u<<nb);bas[nb]=bd[p];coord[p]=1u<<nb;nb++; } else coord[p]=cc; }
  for(int p=0;p<np;p++){ unsigned m=0; for(int i=0;i<nb;i++)if(coord[p]>>i&1)m^=bas[i]; if(m!=bd[p]){printf("basis error\n");exit(1);} } dim=(size_t)1<<nb; for(int p=0;p<np;p++){cp[p]=coord[p];bp[p]=b0[p];}
  unsigned*E=malloc(4*dim); char*seen=malloc(dim); unsigned*unred=red; 
  for(int h=0;h<8;h++){ unsigned e0=0; for(int a=0;a<3;a++)if(h>>a&1){ int c[3]={0,0,0}; for(int j=0;j<s[a];j++){c[a]=j; e0^=1u<<(3*sid(s,c[0],c[1],c[2])+a);} } for(size_t i=0;i<dim;i++){ unsigned m=e0; for(int b=0;b<nb;b++)if(i>>b&1)m^=bas[b]; E[i]=m; double x=1; for(int l=0;l<3*V;l++)if(m>>l&1)x*=t4[tau][dirs[l%3]]; D[i]=sqrt(x); }
    if(h==0){ for(size_t i=0;i<dim;i++)v[i]=1; double l=1; for(int it=0;it<300;it++){ apply(v,1); double n=0; for(size_t i=0;i<dim;i++)n+=v[i]*v[i]; n=sqrt(n); for(size_t i=0;i<dim;i++)v[i]/=n; if(it>5&&fabs(n/l-1)<1e-15)break; l=n; } S->lnc=log(l); }
    double c=exp(-S->lnc); memset(seen,0,dim); for(size_t i=0;i<dim;i++)if(!seen[i]){ int mult=0; if(tw){seen[i]=1;mult=1;} else for(int g=0;g<V;g++){ int gx=g%s[0],gy=(g/s[0])%s[1],gz=g/(s[0]*s[1]); unsigned m=0; for(int l=0;l<3*V;l++)if(E[i]>>l&1){ int q=l/3; m|=1u<<(3*sid(s,q%s[0]+gx,(q/s[0])%s[1]+gy,q/(s[0]*s[1])+gz)+l%3);} m^=e0; // coordinates of m in the boundary basis
              unsigned cc=0,r=m; for(int b=0;b<nb;b++){ unsigned hb=1u<<(31-__builtin_clz(unred[b])); if(r&hb){r^=unred[b];cc^=comb[b];} } if(r){printf("coset error\n");exit(1);} if(!seen[cc]){seen[cc]=1;mult++;} }
      memset(v,0,8*dim); v[i]=1; for(int j=0;2*j<=mm;j++){ double x=0; if(j){for(size_t q=0;q<dim;q++)x+=v[q]*v[q]; S->z[h][2*j]+=mult*x;} if(2*j+1<=mm){ memcpy(w,v,8*dim); apply(w,c); x=0; for(size_t q=0;q<dim;q++)x+=w[q]*v[q]; S->z[h][2*j+1]+=mult*x; double*t=v;v=w;w=t; } } } }
  free(E);free(seen); return S; }
static int ord[4]; static int pickt(const int*N){ int b=-1; for(int t=0;t<4;t++){ int V=1; for(int i=0;i<4;i++)if(i!=t)V*=N[i]; if(V<=8&&N[t]<=MM){ if(b<0||N[t]>N[b])b=t; } } return b; }
static int mmof(int V){ return V==8?8:MM; }
static int poss(const int*N){ int t=pickt(N); if(t<0)return 0; int V=1; for(int i=0;i<4;i++)if(i!=t)V*=N[i]; return N[t]<=mmof(V); }
static Sl* sl_t(int t,const int*N,int tw){ int s[3],k=0,V=1; for(int i=0;i<4;i++)if(i!=t){s[k++]=N[i];V*=N[i];} return get(t,s,tw,mmof(V)); }
static double tot(Sl*S,int m){ double x=0; for(int h=0;h<8;h++)x+=S->z[h][m]; return x; }
static double lnZt(int t,const int*N){ Sl*S=sl_t(t,N,0); return log(tot(S,N[t]))+N[t]*S->lnc; }
static double lnZ(const int*N){ return lnZt(pickt(N),N); }
static double di(int i,const int*N){ int M[4]; memcpy(M,N,16); M[i]*=2; return 2*lnZ(N)-lnZ(M); }
static int dp(int i,const int*N){ int M[4]; memcpy(M,N,16); M[i]*=2; return poss(N)&&poss(M); }
static double odd0(const int*N){ // plane (0,1) through T_0 (slice 1,2,3): class bit 0 = winding along direction 1 
  Sl*S=sl_t(0,N,0); double x=0; for(int h=0;h<8;h++)if(h&1)x+=S->z[h][N[0]]; return x/tot(S,N[0]); }
static double worst[40]; static long cnt[40]; static char wst[40][200]; static const char*nm_[40];
static void rec(int c,const char*nm,double v,double b,const char*info){ nm_[c]=nm; cnt[c]++; double r=v/b; if(r>worst[c]||cnt[c]==1){worst[c]=r;snprintf(wst[c],200,"%s",info);} }

int main(){ double bs[]={1.0,2.0,3.0}; for(int q=0;q<3;q++){ nch=0; for(int i=0;i<4;i++)for(int j=0;j<4;j++)t4[i][j]=tanh(bs[q]); int A[4]={1,2,2,2},B[4]={2,2,2,2}; 
  // force slices (1,2,2) for A
  double a=lnZt(1,A),b=lnZt(0,B); printf("d=4 Z2 beta=%.1f eps(1,1,1,1)=%.6f   (d-1)ln2=%.6f\n",bs[q],2*a-b,3*log(2)); fflush(stdout);} return 0; }
