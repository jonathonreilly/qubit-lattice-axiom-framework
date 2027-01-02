/* SU(2) Wilson measure on the 3x3 two-dimensional torus. Tests the planar numbers used in CCLXXXVIII.2, CCXC.2-3, CCXCI.1 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static unsigned long long S0=88172645463325252ULL;
static inline double rn(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return ((S0>>11)+0.5)*(1.0/9007199254740992.0);}
static int nb[9][2][2]; static Q U[9][2]; static double beta=0.85;
static void hb(int s,int mu){ int nu=1-mu; int spm=nb[s][mu][0],spn=nb[s][nu][0],smn=nb[s][nu][1],smnpm=nb[smn][mu][0];
  Q a=mul(mul(U[spm][nu],cj(U[spn][mu])),cj(U[s][nu])),b=mul(mul(cj(U[smnpm][nu]),cj(U[smn][mu])),U[smn][nu]); Q st={a.a+b.a,a.b+b.b,a.c+b.c,a.d+b.d};
  double k=sqrt(st.a*st.a+st.b*st.b+st.c*st.c+st.d*st.d),t=beta*k; Q n={st.a/k,st.b/k,st.c/k,st.d/k}; double x;
  if(t<1e-9){ for(;;){x=2*rn()-1; if(rn()<sqrt(1-x*x))break;} } else for(;;){double e2=exp(-2*t); x=1+log(e2+(1-e2)*rn())/t; if(rn()<sqrt(1-x*x))break;}
  double ct=2*rn()-1,ph=2*M_PI*rn(),r=sqrt(1-x*x),sn=sqrt(1-ct*ct); Q w={x,r*sn*cos(ph),r*sn*sin(ph),r*ct}; U[s][mu]=mul(w,cj(n)); }
typedef struct{int len,s[6],m[6],d[6],type,wd,row,b;}L; static L lp[100]; static int nl=0; static double val[100];
static double chi(L*l){Q r={1,0,0,0}; for(int i=0;i<l->len;i++){ if(l->d[i]>0) r=mul(r,U[l->s[i]][l->m[i]]); else r=mul(r,cj(U[nb[l->s[i]][l->m[i]][1]][l->m[i]]));} return 2*r.a;}
static void add(int st,int len,int*mu,int*d,int type){L l;l.len=len;l.type=type;int s=st;for(int i=0;i<len;i++){l.s[i]=s;l.m[i]=mu[i];l.d[i]=d[i];s=nb[s][mu[i]][d[i]>0?0:1];} if(s!=st){printf("open\n");exit(1);} lp[nl++]=l;}
int main(int argc,char**argv){ long N=argc>1?atol(argv[1]):100000; if(argc>2)beta=atof(argv[2]);
  for(int y=0;y<3;y++)for(int x=0;x<3;x++){int s=3*y+x;nb[s][0][0]=3*y+(x+1)%3;nb[s][0][1]=3*y+(x+2)%3;nb[s][1][0]=3*((y+1)%3)+x;nb[s][1][1]=3*((y+2)%3)+x;U[s][0].a=U[s][1].a=1;}
  for(int m=0;m<2;m++)for(int k=0;k<3;k++){int s=m==0?3*k:k;int mu[3]={m,m,m},d[3]={1,1,1};add(s,3,mu,d,3);lp[nl-1].wd=m;lp[nl-1].row=k;}
  int i4=nl; for(int s=0;s<9;s++){int mu[4]={0,1,0,1},d[4]={1,1,-1,-1};add(s,4,mu,d,4);} int i5=nl;
  for(int m=0;m<2;m++)for(int k=0;k<3;k++)for(int b=1;b<7;b++){int s=m==0?3*k:k,n=1-m,mu[5],d[5],q=0,cur=b&1;int st=cur?nb[s][n][0]:s;for(int i=0;i<3;i++){int w=b>>i&1;if(w!=cur){mu[q]=n;d[q]=w?1:-1;q++;cur=w;}mu[q]=m;d[q]=1;q++;}if(cur!=(b&1)){mu[q]=n;d[q]=(b&1)?1:-1;q++;}add(st,5,mu,d,5);lp[nl-1].wd=m;lp[nl-1].row=k;lp[nl-1].b=b;}
  int i6=nl; for(int s=0;s<9;s++){int mu[6]={0,0,1,0,0,1},d[6]={1,1,1,-1,-1,-1};add(s,6,mu,d,6);int mv[6]={0,1,1,0,1,1},e[6]={1,1,1,-1,-1,-1};add(s,6,mv,e,6);} int M=nl;
  static double av[100],cc[100][100],q22[100]; 
  for(long it=0;it<N+100;it++){for(int s=0;s<9;s++)for(int m=0;m<2;m++)hb(s,m); if(it<100)continue; for(int i=0;i<M;i++){val[i]=chi(&lp[i]);av[i]+=val[i];double v2=(val[i]*val[i]-1);q22[i]+=v2*v2;} for(int i=0;i<M;i++)for(int j=i;j<M;j++)cc[i][j]+=val[i]*val[j];}
  for(int i=0;i<M;i++){av[i]/=N;q22[i]/=N;for(int j=i;j<M;j++){cc[i][j]/=N;cc[j][i]=cc[i][j];}}
  double a=0,b=0,mx=0; for(int i=i4;i<i5;i++){a+=av[i]/9;b+=cc[i][i]/9;for(int j=i+1;j<i5;j++)if(fabs(cc[i][j])>mx)mx=fabs(cc[i][j]);}
  printf("beta %.3f: mu chi_p=%.4f mu chi_p^2=%.4f max|chi_p chi_q|=%.4f\n",beta,a,b,mx);
  a=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)a+=cc[i][j]/6+cc[i+3][j+3]/6; b=0; for(int i=0;i<6;i++)b+=cc[i][i]/6; double qq=0;for(int i=0;i<6;i++)qq+=q22[i]/6; printf(" parallel triangles product %.4f; chi_W^2 %.4f; chi_2(W)^2 %.4f\n",a,b,qq);
  double s6=0,s62=0;for(int i=i6;i<M;i++){s6+=av[i]/18;s62+=cc[i][i]/18;} printf(" domino mean %.4f second moment %.4f\n",s6,s62);
  /* pentagon with three lines of own direction */
  double t0=0,t1=0,t2=0;long n0=0,n1=0,n2=0; for(int i=i5;i<i6;i++)for(int j=0;j<6;j++)if(lp[i].wd==lp[j].wd){int k=lp[i].row,r=lp[j].row,ones=__builtin_popcount(lp[i].b);int ar; if(r==k)ar=ones;else if(r==(k+1)%3)ar=3-ones;else ar=0; if(ar==1){t1+=cc[i][j];n1++;}else if(ar==2){t2+=cc[i][j];n2++;}else {t0+=cc[i][j];n0++;}}
  printf(" pentagon-line: area1 %.4f area2 %.4f disjoint %.4f\n",t1/n1,t2/n2,t0/n0);
  double m1=0,mo=0; int c1=0; for(int i=i5;i<i5+18;i++){int c=0;for(int j=i5;j<i5+18;j++)if(i!=j){double v=fabs(cc[i][j]); if(v>(beta<1?0.15:0.3)){c++;if(v>m1)m1=v;}else if(v>mo)mo=v;} if(c>c1)c1=c;}
  printf(" pentagon pairs: large class max %.4f (at most %d per loop), the rest max %.4f\n",m1,c1,mo); return 0; }
