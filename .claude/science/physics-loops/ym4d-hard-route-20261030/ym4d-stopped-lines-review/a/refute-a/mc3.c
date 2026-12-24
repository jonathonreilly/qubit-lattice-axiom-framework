/* SU(2) Wilson measure on the spatial 3^3 torus, exp(b x_p), x=tr/2. Tests (1982),(1988),(1996) numerically. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
static unsigned long long S0=88172645463325252ULL;
static inline double rn(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return ((S0>>11)+0.5)*(1.0/9007199254740992.0);}
static int sid(int x,int y,int z){return (x+3)%3+3*((y+3)%3)+9*((z+3)%3);}
static int nb[27][3][2];
static Q U[27][3];
static double beta=0.85;
static void hb(int s,int mu){ /* heat bath: density exp(beta * x(U*St)) */
  Q st={0,0,0,0};
  for(int nu=0;nu<3;nu++) if(nu!=mu){
    int spm=nb[s][mu][0],spn=nb[s][nu][0],smn=nb[s][nu][1],smnpm=nb[smn][mu][0];
    Q a=mul(mul(U[spm][nu],cj(U[spn][mu])),cj(U[s][nu]));
    Q b=mul(mul(cj(U[smnpm][nu]),cj(U[smn][mu])),U[smn][nu]);
    st.a+=a.a+b.a;st.b+=a.b+b.b;st.c+=a.c+b.c;st.d+=a.d+b.d;}
  double k=sqrt(st.a*st.a+st.b*st.b+st.c*st.c+st.d*st.d),t=beta*k; Q n={st.a/k,st.b/k,st.c/k,st.d/k};
  double x; /* sample x with density sqrt(1-x^2) e^{t x} by rejection from sqrt weight w.r.t. exp */
  for(;;){ double e2=exp(-2*t); x=1+log(e2+(1-e2)*rn())/t; if(rn()<sqrt(1-x*x)) break; }
  double ct=2*rn()-1,ph=2*M_PI*rn(),r=sqrt(1-x*x),sn=sqrt(1-ct*ct); Q w={x,r*sn*cos(ph),r*sn*sin(ph),r*ct};
  U[s][mu]=mul(w,cj(n));
}
/* loops: list of (site,mu,dir) */
typedef struct{int len; int s[5],m[5],d[5]; int type,wd,pl,tr;} L; /* type 3,4,5; wd winding dir; */
static L lp[500]; static int nl=0;
static double val[500];
static double chi(L*l){Q r={1,0,0,0}; for(int i=0;i<l->len;i++){ if(l->d[i]>0) r=mul(r,U[l->s[i]][l->m[i]]); else r=mul(r,cj(U[nb[l->s[i]][l->m[i]][1]][l->m[i]]));} return 2*r.a;}
static void addloop(int start,int len,int*mu,int*dir,int type){L l; l.len=len;l.type=type; int s=start; for(int i=0;i<len;i++){l.s[i]=s;l.m[i]=mu[i];l.d[i]=dir[i]; s=nb[s][mu[i]][dir[i]>0?0:1];} if(s!=start){printf("not closed\n");exit(1);} lp[nl++]=l;}
int main(int argc,char**argv){
  long N=argc>1?atol(argv[1]):100000; if(argc>2) S0^=(unsigned long long)atol(argv[2])*2654435761ULL; if(argc>3) beta=atof(argv[3]);
  for(int z=0;z<3;z++)for(int y=0;y<3;y++)for(int x=0;x<3;x++){int s=sid(x,y,z);nb[s][0][0]=sid(x+1,y,z);nb[s][0][1]=sid(x-1,y,z);nb[s][1][0]=sid(x,y+1,z);nb[s][1][1]=sid(x,y-1,z);nb[s][2][0]=sid(x,y,z+1);nb[s][2][1]=sid(x,y,z-1);}
  for(int s=0;s<27;s++)for(int m=0;m<3;m++){U[s][m].a=1;U[s][m].b=U[s][m].c=U[s][m].d=0;}
  int ntri,nsq,npt;
  for(int m=0;m<3;m++)for(int s=0;s<27;s++){int c[3]={s%3,s/3%3,s/9}; if(c[m]) continue; int mu[3]={m,m,m},d[3]={1,1,1}; addloop(s,3,mu,d,3); lp[nl-1].wd=m;}
  ntri=nl;
  for(int m=0;m<3;m++)for(int n=m+1;n<3;n++)for(int s=0;s<27;s++){int mu[4]={m,n,m,n},d[4]={1,1,-1,-1}; addloop(s,4,mu,d,4); lp[nl-1].pl=3-m-n;}
  nsq=nl-ntri;
  /* pentagons: winding m, transverse n; row pair r0 -> r0+1; single step row sets: strings nonconstant of 3 bits */
  for(int m=0;m<3;m++)for(int n=0;n<3;n++) if(n!=m) for(int s=0;s<27;s++){ int c[3]={s%3,s/3%3,s/9}; if(c[m]) continue; /* row site s (row r), other row r+1; strings b0b1b2 nonconstant = which row for steps 0,1,2 */
     for(int b=1;b<7;b++){ int mu[5],d[5],k=0,cur=b&1; int start=cur?nb[s][n][0]:s; for(int i=0;i<3;i++){int w=b>>i&1; if(w!=cur){mu[k]=n;d[k]=w?1:-1;k++;cur=w;} mu[k]=m;d[k]=1;k++;} if(cur!=(b&1)){mu[k]=n;d[k]=(b&1)?1:-1;k++;} if(k!=5){printf("len %d\n",k);exit(1);} addloop(start,5,mu,d,5); lp[nl-1].wd=m; lp[nl-1].tr=n; lp[nl-1].pl=3-m-n; } }
  npt=nl-ntri-nsq; printf("tri %d sq %d pent %d\n",ntri,nsq,npt);
  int M=nl; static double cc[500][500],av[500]; 
  static double pt2[2]; double m_pT2dis=0,m_pT2meet=0; long ndis=0,nmeet=0; /* E chi_p*chi_T^2 classes */
  for(long it=0;it<N+200;it++){
    for(int s=0;s<27;s++)for(int m=0;m<3;m++)hb(s,m);
    if(it<200) continue;
    for(int i=0;i<M;i++){val[i]=chi(&lp[i]);av[i]+=val[i];}
    for(int i=0;i<M;i++){double v=val[i]; double*c=cc[i]; for(int j=i;j<M;j++)c[j]+=v*val[j];}
    /* a plaquette in plane (0,1) at site 0 with lines */
    L*p=&lp[ntri]; double vp=val[ntri]; (void)p;
    for(int t=0;t<ntri;t++){ L*l=&lp[t]; /* skip lines sharing an edge */
       int share=0,meet=0; int ps[4]={0,nb[0][0][0],nb[0][1][0],nb[nb[0][0][0]][1][0]}; int cnt=0; for(int i=0;i<3;i++)for(int j=0;j<4;j++) if(l->s[i]==ps[j])cnt++; share=cnt>=2; meet=cnt==1; if(share)continue; if(meet){m_pT2meet+=vp*val[t]*val[t];nmeet++;} else {m_pT2dis+=vp*val[t]*val[t];ndis++;} }
  }
  for(int i=0;i<M;i++){av[i]/=N; for(int j=i;j<M;j++)cc[i][j]/=N;}
  double mp=0,mp2=0,mT2=0,mP2=0; for(int i=0;i<ntri;i++)mT2+=cc[i][i]/ntri; for(int i=ntri;i<ntri+nsq;i++){mp+=av[i]/nsq;mp2+=cc[i][i]/nsq;} for(int i=ntri+nsq;i<M;i++)mP2+=cc[i][i]/npt;
  printf("beta %.3f N %ld: <chi_p>=%.5f (claim .395...431)  <chi_p^2>=%.5f (<=1.125)  <chi_T^2>=%.5f <chi_P^2>=%.5f (<=1.02)\n",beta,N,mp,mp2,mT2,mP2);
  double mxpq=0,sumsq=0; for(int i=ntri;i<ntri+nsq;i++)for(int j=i+1;j<ntri+nsq;j++){if(fabs(cc[i][j])>mxpq)mxpq=fabs(cc[i][j]); }
  printf("max |<chi_p chi_q>| = %.5f (<=0.207)\n",mxpq);
  double mxWW=0,mxTP=0,mxPP=0,mxTTsame=0; double mxx=0;
  /* same direction windings on different parallel layers: any pair separated by a plane */
  double cop[4]={0,0,0,0};
  for(int i=0;i<M;i++) if(lp[i].type!=4) for(int j=i+1;j<M;j++) if(lp[j].type!=4){ double v=fabs(cc[i][j]); if(lp[i].wd!=lp[j].wd){ if(v>mxx)mxx=v; continue;} 
     /* coordinates sets transverse */
     int w=lp[i].wd; int sep=0; for(int d=0;d<3;d++) if(d!=w){ int A=0,B=0; for(int k=0;k<lp[i].len;k++){int s=lp[i].s[k];int c[3]={s%3,s/3%3,s/9};A|=1<<c[d];} for(int k=0;k<lp[j].len;k++){int s=lp[j].s[k];int c[3]={s%3,s/3%3,s/9};B|=1<<c[d];} if(__builtin_popcount(A)==1&&__builtin_popcount(B)==1&&A!=B) sep=1; }
     if(sep){ if(v>mxWW)mxWW=v; } else { if(lp[i].type==3&&lp[j].type==5) {if(v>mxTP)mxTP=v;} else if(lp[i].type==5&&lp[j].type==5){ if(v>mxPP)mxPP=v;} else if(v>mxTTsame)mxTTsame=v; } }
  printf("same direction, separated layers: max %.5f (<=0.044); triangle-pentagon coplanar max %.5f (<=0.243); pentagon-pentagon not separated max %.5f ; different directions max (should be 0, noise) %.5f; triangle-triangle unseparated %.5f\n",mxWW,mxTP,mxPP,mxx,mxTTsame);
  /* E K_L^2 and E K_L with r_1 */
  double r1=0.2063784700; if(fabs(beta-.85)>1e-9){ double s=0,t=beta/2,I1=0,I2=0; double f=1; for(int k=0;k<40;k++){ double ft=1; for(int q=1;q<=k;q++)ft*=q; double ft1=ft*(k+1),ft2=ft1*(k+2); I1+=pow(t,2*k+1)/(ft*ft1); I2+=pow(t,2*k+2)/(ft*ft2);} r1=I2/I1; (void)s;(void)f; }
  double EK=0,EK2=0,c33=0,c44=0,c35=0,c55=0; for(int i=0;i<M;i++){EK+=pow(r1,lp[i].len)*av[i]*av[i]; for(int j=0;j<M;j++){ double c=i<=j?cc[i][j]:cc[j][i]; if(lp[i].type==4 && lp[j].type!=4)continue; if(lp[j].type==4&&lp[i].type!=4)continue; if(lp[i].type!=4&&lp[i].wd!=lp[j].wd)continue; double q=pow(r1,lp[i].len+lp[j].len)*c*c; EK2+=q; if(lp[i].type==3&&lp[j].type==3)c33+=q; else if(lp[i].type==4)c44+=q; else if(lp[i].type==5&&lp[j].type==5)c55+=q; else c35+=q;}}
  printf("r1=%.7f E K_L=%.6f (>0.0228) E K_L^2 = %.6e: tri %.4e (<2.205e-3) sq %.4e (minus (EK)^2: %.4e <7.27e-4) mixed %.4e (<1.79e-4) pent %.4e (<2.08e-4)  Var=%.5e (<3.317e-3)\n",r1,EK,EK2,c33,c44,c44-EK*EK,c35,c55,EK2-EK*EK);
  printf("E chi_p chi_T^2 no common vertex %.5f (<= .5086)  meeting %.5f (<=.7237, only one component)\n",m_pT2dis/ndis,m_pT2meet/nmeet);
  return 0;
}
