/* Monte Carlo of the three-dimensional SU(2) Wilson measure nu_b on the 3^3 torus (81 links, 81 plaquettes), b=beta (weight exp(b x_p)).
   Measures the moments of (1988) and the variance of the short kernel K_L of (1982). Heat bath, unit quaternions. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static uint64_t s[4]; static inline uint64_t rotl(uint64_t x,int k){return x<<k|x>>(64-k);}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double U01(void){return ((nx()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t x){for(int i=0;i<4;i++){x+=0x9E3779B97F4A7C15ull;uint64_t z=x;z=(z^z>>30)*0xBF58476D1CE4E5B9ull;z=(z^z>>27)*0x94D049BB133111EBull;s[i]=z^z>>31;}}
/* sample g with density exp(k * <g,v>) where v is a unit quaternion */
static Q hb(double k,Q v){ double x; if(k<1e-12){do{x=2*U01()-1;}while(U01()*U01()>1-x*x&&0);} 
  for(;;){ double r=U01(); if(k<1e-6)x=2*r-1; else x=1+log(r+(1-r)*exp(-2*k))/k; double t=U01(); if(t*t<=1-x*x)break; }
  double z=2*U01()-1,ph=2*M_PI*U01(),rr=sqrt(1-x*x),q=sqrt(1-z*z); Q h={x,rr*q*cos(ph),rr*q*sin(ph),rr*z}; return mul(h,v); }
static int nb(int v,int i,int s){int p[3]={1,3,9};int t=(v/p[i])%3;return v+(((t+s+3)%3)-t)*p[i];}
static Q L[27][3];
static double b=.85;
static void sweep(void){ for(int v=0;v<27;v++)for(int i=0;i<3;i++){ Q W={0,0,0,0}; for(int j=0;j<3;j++)if(j!=i){ int vi=nb(v,i,1),vj=nb(v,j,1),vm=nb(v,j,2),vim=nb(vi,j,2);
      /* plaquette L(v,i)L(vi,j)L(vj,i)^-1 L(v,j)^-1 ; staple S with x = Re(L S) */
      Q a=mul(L[vi][j],mul(cj(L[vj][i]),cj(L[v][j]))); Q c=mul(cj(L[vim][j]),mul(cj(L[vm][i]),L[vm][j]));
      W.a+=a.a+c.a;W.b+=a.b+c.b;W.c+=a.c+c.c;W.d+=a.d+c.d; }
    double n=sqrt(W.a*W.a+W.b*W.b+W.c*W.c+W.d*W.d); Q u={W.a/n,-W.b/n,-W.c/n,-W.d/n}; L[v][i]=hb(b*n,u); } }
/* link between a and b along an axis, in the direction a->b */
static Q step(int a,int c,int i){ if(nb(a,i,1)==c) return L[a][i]; return cj(L[c][i]); }
typedef struct{int n; int v[6]; int ax[6]; int cls; int dc[3];}Loop;
static Loop lp[500]; static int nl=0;
static int cmpset(int*e,int n,uint64_t*lo,uint64_t*hi){*lo=*hi=0;for(int k=0;k<n;k++){if(e[k]<64)*lo|=1ull<<e[k];else *hi|=1ull<<(e[k]-64);}return 0;}
static int lineid(int a,int c,int i){ /* id of the link joining a and c in axis i */ if(nb(a,i,1)==c) return 3*a+i; return 3*c+i; }
static uint64_t K1[500],K2[500];
static void rec(int*pv,int*pa,int n,int len){ int cur=pv[n-1];
  if(n==len){ for(int i=0;i<3;i++)for(int s=1;s<3;s++) if(nb(cur,i,s)==pv[0]){ int e[6]; pa[n-1]=i; for(int k=0;k<n;k++)e[k]=lineid(pv[k],pv[(k+1)%n],pa[k]); uint64_t lo,hi;cmpset(e,n,&lo,&hi);
        for(int k=0;k<nl;k++)if(K1[k]==lo&&K2[k]==hi)return; K1[nl]=lo;K2[nl]=hi; lp[nl].n=n; int d[3]={0,0,0}; for(int k=0;k<n;k++){lp[nl].v[k]=pv[k];lp[nl].ax[k]=pa[k];d[pa[k]]++;} memcpy(lp[nl].dc,d,sizeof d); lp[nl].cls=(d[0]&1)|((d[1]&1)<<1)|((d[2]&1)<<2); nl++; return;} return; }
  for(int i=0;i<3;i++)for(int s=1;s<3;s++){int w=nb(cur,i,s); int bad=w<pv[0]; for(int k=0;k<n;k++)if(pv[k]==w)bad=1; if(bad)continue; pv[n]=w;pa[n-1]=i;rec(pv,pa,n+1,len);} }
int main(int argc,char**argv){
  long N=argc>1?atol(argv[1]):200000; b=argc>2?atof(argv[2]):.85; int skip=argc>3?atoi(argv[3]):2; seed(argc>4?atol(argv[4]):1);
  for(int len=3;len<=5;len++)for(int v=0;v<27;v++){int pv[6],pa[6];pv[0]=v;rec(pv,pa,1,len);}
  int c3=0,c4=0,c5=0;for(int k=0;k<nl;k++){if(lp[k].n==3)c3++;if(lp[k].n==4)c4++;if(lp[k].n==5)c5++;} printf("loops %d %d %d, b=%g N=%ld\n",c3,c4,c5,b,N);
  /* u = r_1(b) */ double h=b/2,i1=0,i2=0,t=1; for(int k=0;k<40;k++){ double f=1;for(int q=1;q<=k;q++)f*=q; double g=f*(k+1); i1+=pow(h,2*k+1)/(f*g); i2+=pow(h,2*k+2)/(f*g*(k+2)); } double u=i2/i1; printf("r1=%.10f\n",u);
  for(int v=0;v<27;v++)for(int i=0;i<3;i++){Q one={1,0,0,0};L[v][i]=one;} for(int k=0;k<200;k++)sweep();
  int cl[8][500],nc[8]={0}; for(int k=0;k<nl;k++)cl[lp[k].cls][nc[lp[k].cls]++]=k;
  static double *G[8][2]; for(int c=0;c<8;c++)for(int h_=0;h_<2;h_++)G[c][h_]=calloc((size_t)nc[c]*nc[c]+1,sizeof(double));
  static double m1[500][2],x[500];
  double sx=0,sx2=0;
  for(long n=0;n<N;n++){ for(int k=0;k<skip;k++)sweep(); int half=n*2/N;
    for(int k=0;k<nl;k++){Q p={1,0,0,0};for(int q=0;q<lp[k].n;q++)p=mul(p,step(lp[k].v[q],lp[k].v[(q+1)%lp[k].n],lp[k].ax[q])); x[k]=2*p.a; m1[k][half]+=x[k];}
    for(int c=0;c<8;c++){int M=nc[c]; double*g=G[c][half]; static double y[500]; for(int i=0;i<M;i++)y[i]=x[cl[c][i]]; for(int i=0;i<M;i++){double yi=y[i];double*gi=g+(size_t)i*M;for(int j=i;j<M;j++)gi[j]+=yi*y[j];}} }
  long hN=N/2; double EK2=0,EK=0; double part[3][3]={{0}};
  /* symmetry averages by class of pair are not used: products of the two halves are unbiased */
  for(int c=0;c<8;c++){int M=nc[c];for(int i=0;i<M;i++)for(int j=i;j<M;j++){double a=G[c][0][(size_t)i*M+j]/hN,d=G[c][1][(size_t)i*M+j]/(N-hN);int A=lp[cl[c][i]].n,B=lp[cl[c][j]].n;double w=pow(u,A+B)*a*d*(i==j?1:2);EK2+=w;part[A-3][B-3]+=w;}}
  for(int k=0;k<nl;k++)EK+=pow(u,lp[k].n)*m1[k][0]/hN*m1[k][1]/(N-hN);
  printf("E K_L = %.6f   E K_L^2 = %.7f   Var K_L = %.7f   (E K_L)^2=%.7f\n",EK,EK2,EK2-EK*EK,EK*EK);
  printf("parts: tri-tri %.4e  sq-sq %.4e  pent-pent %.4e  tri-pent(both) %.4e\n",part[0][0],part[1][1],part[2][2],part[0][2]+part[2][0]);
  /* moments */
  double mp=0,mp2=0,mW3=0,mW5=0;int nW3=0,nW5=0,np=0; double maxsq=0,maxpar3=0,maxsqd=0;
  for(int k=0;k<nl;k++)if(lp[k].n==4){mp+=(m1[k][0]+m1[k][1])/N;np++;}
  int c=0;{int M=nc[0]; for(int i=0;i<M;i++){mp2+=(G[0][0][(size_t)i*M+i]+G[0][1][(size_t)i*M+i])/N; for(int j=i+1;j<M;j++){double a=(G[0][0][(size_t)i*M+j]+G[0][1][(size_t)i*M+j])/N; if(fabs(a)>maxsqd)maxsqd=fabs(a);}}}
  double maxtt=0,maxtp=0,maxpp1=0,maxpp2=0,maxppd=0; 
  for(c=1;c<8;c++){int M=nc[c];for(int i=0;i<M;i++)for(int j=i;j<M;j++){double a=fabs((G[c][0][(size_t)i*M+j]+G[c][1][(size_t)i*M+j])/N);Loop*p=&lp[cl[c][i]],*q=&lp[cl[c][j]];
     if(i==j){if(p->n==3){mW3+=a;nW3++;}else{mW5+=a;nW5++;}} else if(p->n==3&&q->n==3){if(a>maxtt)maxtt=a;} else if(p->n!=q->n){if(a>maxtp)maxtp=a;} else {if(a>maxpp1)maxpp1=a;} }}
  printf("<chi_p>=%.5f (claimed .395..0.431)  <chi_p^2>=%.5f (<=1.125)  max<chi_p chi_q>=%.4f (<=.207)\n",mp/np,mp2/np,maxsqd);
  printf("<chi_T^2>=%.5f <chi_P^2>=%.5f (<=1.02)  max tri-tri %.4f (<=.044)  max tri-pent %.4f (<=.243)  max pent-pent %.4f (<=.47)\n",mW3/nW3,mW5/nW5,maxtt,maxtp,maxpp1);
  printf("statistical error of one two-point entry about %.4f\n",1/sqrt((double)N));
  return 0;}
