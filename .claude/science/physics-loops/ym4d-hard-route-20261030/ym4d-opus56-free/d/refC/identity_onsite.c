/* Identity (A.2) with a nontrivial on-site factor rho_0 (the (E2) situation): two longitudinal sites u=0,1, two sheets s_1,s_2 in S^2,
   on-site term lam*s_1(u).s_2(u), the generators rotate BOTH sheets, each site has 3 pinned neighbours (pins arbitrary, adjacent to each other is irrelevant).
   s_1(1) and s_2(0) are integrated in closed form, s_1(0) and s_2(1) by quadrature.  Exact derivatives by nilpotent variables. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd; typedef struct{cd c[16];}P;
static P pz(void){P r;memset(&r,0,sizeof r);return r;} static P pc(cd a){P r=pz();r.c[0]=a;return r;}
static P padd(P a,P b){for(int i=0;i<16;i++)a.c[i]+=b.c[i];return a;} static P psc(P a,cd s){for(int i=0;i<16;i++)a.c[i]*=s;return a;}
static P pmul(const P*a,const P*b){P r;for(int s=0;s<16;s++){cd v=0;for(int q=s;;q=(q-1)&s){v+=a->c[q]*b->c[s^q];if(!q)break;}r.c[s]=v;}return r;}
typedef struct{P m[3][3];}M; static double G[3][3][3];
static M mexp(const cd co[4],const int g[4]){M A,R,T;for(int r=0;r<3;r++)for(int c=0;c<3;c++){A.m[r][c]=pz();for(int i=0;i<4;i++)A.m[r][c].c[1<<i]+=co[i]*G[g[i]][r][c];R.m[r][c]=pc(r==c);}T=R;double f=1;for(int k=1;k<=4;k++){M U;for(int r=0;r<3;r++)for(int c=0;c<3;c++){U.m[r][c]=pz();for(int l=0;l<3;l++){P q=pmul(&T.m[r][l],&A.m[l][c]);U.m[r][c]=padd(U.m[r][c],q);}}T=U;f/=k;for(int r=0;r<3;r++)for(int c=0;c<3;c++)R.m[r][c]=padd(R.m[r][c],psc(T.m[r][c],f));}return R;}
static void site(cd z,cd out[5]){for(int k=0;k<5;k++)out[k]=0;double coef=1;cd zp[60];zp[0]=1;for(int m=1;m<60;m++)zp[m]=zp[m-1]*z;for(int m=0;m<60;m++){if(m>0)coef/=(4.0*m*(m+0.5));double ff=1;for(int k=0;k<5&&k<=m;k++){out[k]+=coef*ff*zp[m-k];ff*=(m-k);}}}
static P comp(P z){cd d[5];site(z.c[0],d);P e=z;e.c[0]=0;P r=pc(d[0]),pw=pc(1);double f=1;for(int k=1;k<=4;k++){pw=pmul(&pw,&e);f/=k;r=padd(r,psc(pw,d[k]*f));}return r;}
static P pexp(P z){cd e0=cexp(z.c[0]);P e=z;e.c[0]=0;P r=pc(1),pw=pc(1);double f=1;for(int k=1;k<=4;k++){pw=pmul(&pw,&e);f/=k;r=padd(r,psc(pw,f));}return psc(r,e0);}
static double rnd(void){return rand()/(RAND_MAX+1.0);} static double gs(void){return sqrt(-2*log(rnd()+1e-300))*cos(2*M_PI*rnd());}
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5));for(int it=0;it<100;it++){double p0=1,p1=0;for(int j=0;j<n;j++){double p2=p1;p1=p0;p0=((2*j+1)*z*p1-j*p2)/(j+1);}double dp=n*(z*p0-p1)/(z*z-1);double dz=p0/dp;z-=dz;if(fabs(dz)<1e-15)break;}double p0=1,p1=0;for(int j=0;j<n;j++){double p2=p1;p1=p0;p0=((2*j+1)*z*p1-j*p2)/(j+1);}double dp=n*(z*p0-p1)/(z*z-1);x[i]=z;w[i]=2/((1-z*z)*dp*dp);}}
#define NE 7
static double Q[2000][3],W[2000];static int NQ;static double be,lam,pin[6][2][3];static int ori[NE]; /* edge 0: (0,1); edges 1..3: site 0-pin; 4..6: site 1-pin */
static int B; /* blocks not used */
static P Zp(cd co[4][NE],const int g[4]){M E[NE];for(int e=0;e<NE;e++){cd c4[4]={co[0][e],co[1][e],co[2][e],co[3][e]};E[e]=mexp(c4,g);}
  P V[2][2][3];for(int u=0;u<2;u++)for(int s=0;s<2;s++)for(int r=0;r<3;r++){V[u][s][r]=pz();for(int k=0;k<3;k++){int e=1+3*u+k;for(int c=0;c<3;c++){P*en=ori[e]?&E[e].m[r][c]:&E[e].m[c][r];V[u][s][r]=padd(V[u][s][r],psc(*en,be*pin[3*u+k][s][c]));}}}
  /* precompute exp(s_1(0).V) , exp(s_2(1).V) */
  static P e1[2000],e2[2000];static P f1[2000][3],f2[2000][3];
  for(int q=0;q<NQ;q++){P a=pz(),b=pz();for(int r=0;r<3;r++){a=padd(a,psc(V[0][0][r],Q[q][r]));b=padd(b,psc(V[1][1][r],Q[q][r]));}e1[q]=pexp(a);e2[q]=pexp(b);
    for(int r=0;r<3;r++){P w=V[1][0][r];P w2=V[0][1][r];for(int c=0;c<3;c++){ /* bond 0: ori=1: s(0).(E s(1)) */
        P*t=ori[0]?&E[0].m[c][r]:&E[0].m[r][c]; P*t2=ori[0]?&E[0].m[r][c]:&E[0].m[c][r]; w=padd(w,psc(*t,be*Q[q][c])); w2=padd(w2,psc(*t2,be*Q[q][c]));}f1[q][r]=w;f2[q][r]=w2;}}
  P tot=pz();
  for(int q=0;q<NQ;q++)for(int p=0;p<NQ;p++){P z1=pz(),z2=pz();for(int r=0;r<3;r++){P w=f1[q][r];w.c[0]+=lam*Q[p][r];P w2=f2[p][r];w2.c[0]+=lam*Q[q][r];P a=pmul(&w,&w),b=pmul(&w2,&w2);z1=padd(z1,a);z2=padd(z2,b);}
    P I1=comp(z1),I2=comp(z2);P v=pmul(&I1,&I2);v=pmul(&v,&e1[q]);v=pmul(&v,&e2[p]);tot=padd(tot,psc(v,W[q]*W[p]));}
  return tot;}
static cd val(const cd*f,int s){return s<0?0:f[s];}
static void ends(int e,int*x,int*y){int a,b;if(e==0){a=0;b=1;}else{a=(e-1)/3;b=-1;}if(ori[e]){*x=a;*y=b;}else{*x=b;*y=a;}}
int main(int argc,char**argv){srand(argc>1?atoi(argv[1]):3);for(int g=0;g<3;g++){int j=(g+1)%3,k=(g+2)%3;G[g][k][j]=1;G[g][j][k]=-1;}
  int n=11,m=22;double x[32],wx[32];gl(n,x,wx);NQ=0;for(int i=0;i<n;i++)for(int j=0;j<m;j++){double s=sqrt(1-x[i]*x[i]);Q[NQ][0]=s*cos(2*M_PI*j/m);Q[NQ][1]=s*sin(2*M_PI*j/m);Q[NQ][2]=x[i];W[NQ]=wx[i]/2/m;NQ++;}
  double lams[4]={0,1.5,-2.0,3.0};
  for(int t=0;t<4;t++){be=0.7;lam=lams[t];for(int k=0;k<6;k++)for(int s=0;s<2;s++){double r2=0;for(int r=0;r<3;r++){pin[k][s][r]=gs();r2+=pin[k][s][r]*pin[k][s][r];}for(int r=0;r<3;r++)pin[k][s][r]/=sqrt(r2);}for(int e=0;e<NE;e++)ori[e]=rand()&1;
    int NF=2;cd f[2][2],u[2][NE],uc[2][NE];for(int i=0;i<NF;i++){for(int s=0;s<2;s++)f[i][s]=gs()+I*gs();for(int e=0;e<NE;e++){int a,b;ends(e,&a,&b);u[i][e]=val(f[i],b)-val(f[i],a);uc[i][e]=conj(u[i][e]);}}
    cd co[4][NE];int g0[4]={2,2,2,2},gg[4]={0,1,0,1};memset(co,0,sizeof co);cd Z0=Zp(co,g0).c[0];
    cd S[2][2][NE];cd Qf[NE];memset(Qf,0,sizeof Qf);for(int i=0;i<NF;i++)for(int j=0;j<NF;j++)for(int e=0;e<NE;e++){int a,b;ends(e,&a,&b);S[i][j][e]=0.5*(val(f[i],a)*val(f[j],b)-val(f[j],a)*val(f[i],b));}
    for(int i=0;i<NF;i++)for(int e=0;e<NE;e++){int a,b;ends(e,&a,&b);Qf[e]+=0.5*(val(f[i],a)*conj(val(f[i],b))-conj(val(f[i],a))*val(f[i],b));}
    memset(co,0,sizeof co);for(int e=0;e<NE;e++){co[0][e]=Qf[e];co[1][e]=conj(Qf[e]);}cd lhs=-Zp(co,g0).c[3]/Z0;
    cd sR=0,sD=0;for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){memset(co,0,sizeof co);for(int e=0;e<NE;e++){co[0][e]=S[i][j][e];co[1][e]=conj(S[i][j][e]);}sR+=-Zp(co,g0).c[3]/Z0;for(int e=0;e<NE;e++){co[0][e]=u[i][e];co[1][e]=uc[i][e];co[2][e]=uc[j][e];co[3][e]=u[j][e];}sD+=Zp(co,gg).c[15]/Z0;}
    memset(co,0,sizeof co);for(int e=0;e<NE;e++){co[0][e]=u[0][e];co[1][e]=uc[0][e];}double lem=cabs(Zp(co,g0).c[3]/Z0);
    printf("lambda=%5.1f: R(Q,Q*)=%.9f  sumR-sumD4=%.9f  diff %.1e ; Lemma A.1(i): |<H2>+<|X|^2>| = %.1e\n",lam,creal(lhs),creal(sR-sD),cabs(lhs-(sR-sD)),lem);}
  return 0;}
