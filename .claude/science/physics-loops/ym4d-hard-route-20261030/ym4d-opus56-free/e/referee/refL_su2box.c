/* Referee L: simulation of the SU(2) Wilson measure nu on the 3x3x3 torus (81 links, weight exp(b tr U_p/2), b=0.85), to test the constants (1982),(1988)
   on which section 4.5 rests, and to estimate the leading part of S(2;3^3).  Heat bath; two independent streams. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q inv(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q add(Q x,Q y){Q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return r;}
typedef struct{Q U[27][3]; uint64_t s;} St;
static double rnd(St*S){S->s^=S->s<<13;S->s^=S->s>>7;S->s^=S->s<<17;return ((S->s>>11)+0.5)*(1.0/9007199254740992.0);}
static int nb[27][3],pb[27][3]; static int id(int a,int b,int c){return (a+3)%3+3*((b+3)%3)+9*((c+3)%3);}
static Q unit4(St*S){Q q;double n;do{q.a=2*rnd(S)-1;q.b=2*rnd(S)-1;q.c=2*rnd(S)-1;q.d=2*rnd(S)-1;n=q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d;}while(n>1||n<1e-12);n=1/sqrt(n);q.a*=n;q.b*=n;q.c*=n;q.d*=n;return q;}
static Q hb(St*S,double k){ /* density sqrt(1-x^2) exp(kx) */ double x; if(k<1e-9) return unit4(S); double e=exp(-2*k); do{ double u=rnd(S); x=1+log(u+(1-u)*e)/k; }while(rnd(S)*rnd(S)*0+ (rnd(S)>sqrt(1-x*x))); double r=sqrt(1-x*x),z=2*rnd(S)-1,p=2*M_PI*rnd(S),t=sqrt(1-z*z); Q q={x,r*t*cos(p),r*t*sin(p),r*z}; return q;}
static void sweep(St*S,double b){ for(int x=0;x<27;x++)for(int m=0;m<3;m++){ Q s={0,0,0,0}; for(int n=0;n<3;n++) if(n!=m){ int xm=nb[x][m],xn=nb[x][n],y=pb[x][n],ym=nb[y][m];
        s=add(s,mul(mul(S->U[xm][n],inv(S->U[xn][m])),inv(S->U[x][n]))); s=add(s,mul(mul(inv(S->U[ym][n]),inv(S->U[y][m])),S->U[y][n])); }
      double k=sqrt(s.a*s.a+s.b*s.b+s.c*s.c+s.d*s.d); if(k<1e-12){S->U[x][m]=unit4(S);continue;} Q v={s.a/k,s.b/k,s.c/k,s.d/k}; Q w=hb(S,b*k); S->U[x][m]=mul(w,inv(v)); } }
#define NC 432
static int nl[NC]; static struct{int x,m,sg;} L[NC][5]; static int nc=0;
static void addloop(int x,const int*st,int n){ int y=x; for(int i=0;i<n;i++){int m=abs(st[i])-1; if(st[i]>0){L[nc][i].x=y;L[nc][i].m=m;L[nc][i].sg=1;y=nb[y][m];}else{y=pb[y][m];L[nc][i].x=y;L[nc][i].m=m;L[nc][i].sg=-1;}} if(y!=x){printf("open loop\n");exit(1);} nl[nc]=n;nc++; }
static int W3,P4,P5;
static void loops(){ for(int m=0;m<3;m++)for(int x=0;x<27;x++){int z[3]={x%3,(x/3)%3,x/9}; if(z[m]==0){int st[3]={m+1,m+1,m+1};addloop(x,st,3);}} W3=nc; for(int m=0;m<3;m++)for(int n=m+1;n<3;n++)for(int x=0;x<27;x++){int st[4]={m+1,n+1,-(m+1),-(n+1)};addloop(x,st,4);} P4=nc;
  /* pentagons: winding in m, detour in direction n (either sign) on one or two of the three columns; count 324: choose m, n!=m, base row x (transverse), which row carries the single step */
  for(int m=0;m<3;m++)for(int n=0;n<3;n++)if(n!=m)for(int x=0;x<27;x++){ /* start at x, one step m, then +n, two steps m, then -n : single step on row of x, two steps on row x+n */ int s1[5]={m+1,n+1,m+1,m+1,-(n+1)}; addloop(x,s1,5); int s2[5]={m+1,-(n+1),m+1,m+1,(n+1)}; addloop(x,s2,5);} P5=nc; }
static double chi(St*S,int c){Q q={1,0,0,0}; for(int i=0;i<nl[c];i++){Q u=S->U[L[c][i].x][L[c][i].m]; q=mul(q,L[c][i].sg>0?u:inv(u));} return 2*q.a;}
static double C[2][NC][NC],mean[2][NC];
int main(int argc,char**argv){ long n=argc>1?atol(argv[1]):20000; double b=0.85; for(int c=0;c<3;c++)for(int bb=0;bb<3;bb++)for(int a=0;a<3;a++){int i=id(a,bb,c);nb[i][0]=id(a+1,bb,c);nb[i][1]=id(a,bb+1,c);nb[i][2]=id(a,bb,c+1);pb[i][0]=id(a-1,bb,c);pb[i][1]=id(a,bb-1,c);pb[i][2]=id(a,bb,c-1);}
  loops(); printf("loops: triangles %d, squares %d, pentagons %d\n",W3,P4-W3,P5-P4);
  double I1=0,I2=0,t=b/2; for(int j=0;j<25;j++){ double f=1; for(int i=1;i<=j;i++)f*=t*t/(i*(double)(i+1)); I1+=t*f; double g=1; for(int i=1;i<=j;i++)g*=t*t/(i*(double)(i+2)); I2+=t*t/2*g; } double u=I2/I1; printf("r_1(0.85) = %.6f (run 2456 uses 0.20637 <= r_1 <= 0.2064)\n",u);
  double batchV[20]; int nbt=20; static double Cb[2][NC][NC]; double sumV=0,sumV2=0,sumM=0;
  St S[2]; for(int s=0;s<2;s++){S[s].s=987654321ull+7777777ull*s; for(int x=0;x<27;x++)for(int m=0;m<3;m++)S[s].U[x][m]=unit4(&S[s]); for(int i=0;i<300;i++)sweep(&S[s],b);}
  double x2sum=0; for(int bt=0;bt<nbt;bt++){ memset(Cb,0,sizeof Cb); double mb[2][NC]; memset(mb,0,sizeof mb); for(long i=0;i<n;i++) for(int s=0;s<2;s++){ for(int r=0;r<2;r++)sweep(&S[s],b); double v[NC]; for(int c=0;c<NC;c++)v[c]=chi(&S[s],c); for(int c=0;c<NC;c++){mb[s][c]+=v[c]; double vc=v[c]; double*row=Cb[s][c]; for(int d=0;d<NC;d++)row[d]+=vc*v[d];} }
    double V=0,Mn=0; for(int c=0;c<NC;c++){ mb[0][c]/=n;mb[1][c]/=n; Mn+=pow(u,nl[c])*mb[0][c]*mb[1][c]; for(int d=0;d<NC;d++){ C[0][c][d]+=Cb[0][c][d]/n/nbt; C[1][c][d]+=Cb[1][c][d]/n/nbt; } }
    for(int c=0;c<NC;c++)for(int d=0;d<NC;d++) V+=pow(u,nl[c]+nl[d])*(Cb[0][c][d]/n)*(Cb[1][c][d]/n); V-=Mn*Mn; sumV+=V;sumV2+=V*V;sumM+=Mn; for(int s=0;s<2;s++)for(int c=0;c<NC;c++)mean[s][c]+=mb[s][c]/nbt; }
  double V=sumV/nbt,eV=sqrt((sumV2/nbt-V*V)/(nbt-1)); printf("E K_L = %.5f (run: > 0.0228);  Var K_L = %.6f +- %.6f (run: < 0.003317);  Var K_L/(1+E K_L)^2 = %.6f\n",sumM/nbt,V,eV,V/pow(1+sumM/nbt,2));
  #define CC(c,d) (0.5*(C[0][c][d]+C[1][c][d]))
  double mp=0,mp2=0,mw2=0; for(int c=W3;c<P4;c++){mp+=0.5*(mean[0][c]+mean[1][c])/81;mp2+=CC(c,c)/81;} for(int c=0;c<W3;c++)mw2+=CC(c,c)/27; double mxpq=0,mxww=0,mxpent=0; for(int c=W3;c<P4;c++)for(int d=W3;d<P4;d++)if(c!=d&&fabs(CC(c,d))>mxpq)mxpq=fabs(CC(c,d)); for(int c=0;c<W3;c++)for(int d=0;d<W3;d++)if(c!=d&&fabs(CC(c,d))>mxww)mxww=fabs(CC(c,d)); for(int c=P4;c<P5;c++)if(CC(c,c)>mxpent)mxpent=CC(c,c);
  double mxwp=0; for(int c=0;c<W3;c++)for(int d=P4;d<P5;d++)if(fabs(CC(c,d))>mxwp)mxwp=fabs(CC(c,d)); double mxpp=0; for(int c=P4;c<P5;c++)for(int d=P4;d<P5;d++)if(c!=d&&fabs(CC(c,d))>mxpp)mxpp=fabs(CC(c,d));
  printf("<chi_p> = %.4f (run: 0.395..0.431); <chi_p^2> = %.4f (<= 1.125); <chi_W^2> = %.4f (<= 1.02); max |<chi_p chi_q>| = %.4f (<= 0.207)\n",mp,mp2,mw2,mxpq);
  printf("max |<chi_W chi_W'>| = %.4f (<= 0.044 on parallel layers); max |<chi_W chi_pentagon>| = %.4f (<= 0.243); max |<pent pent'>| = %.4f (<= 0.47); max <pent^2> = %.4f (<= 1.02)\n",mxww,mxwp,mxpp,mxpent);
  return 0;}
