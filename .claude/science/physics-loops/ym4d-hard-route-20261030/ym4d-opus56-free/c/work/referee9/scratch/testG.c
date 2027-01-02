/* Test G: third derivative of log Z(a), a_e=exp(A_e), A_e in su(2), for spins in the binary icosahedral group 2I (120 elements) on the 2x2 torus,
   weights exp(b_e sigma_x.(a_e V_e-dressed sigma_y)) with different b_e and a right 'background' V_e (breaks the right symmetry), plus the plaquette factor exp(bL(1/2 tr a_p-1)).
   Compares finite differences with E X_e X_e' X_e'' and checks tensor structure t*eps_abc, |t| = 1/2 |E X(J+)X(J-)X(J3)|, and zero for coinciding edges. */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <complex.h>
typedef struct{double a,b,c,d;}Q;
static Q mulq(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};return r;}
static double dot(Q p,Q q){return p.a*q.a+p.b*q.b+p.c*q.c+p.d*q.d;}
static Q G[120]; static int ng=0;
static void add(double x[4]){Q q={x[0],x[1],x[2],x[3]};for(int i=0;i<ng;i++)if(dot(G[i],q)>1-1e-9)return;G[ng++]=q;}
static void gen(void){double p=(1+sqrt(5))/2; for(int i=0;i<4;i++)for(int s=-1;s<=1;s+=2){double x[4]={0,0,0,0};x[i]=s;add(x);} for(int m=0;m<16;m++){double x[4];for(int i=0;i<4;i++)x[i]=(m>>i&1)?.5:-.5;add(x);}
  int perm[4]; for(perm[0]=0;perm[0]<4;perm[0]++)for(perm[1]=0;perm[1]<4;perm[1]++)for(perm[2]=0;perm[2]<4;perm[2]++)for(perm[3]=0;perm[3]<4;perm[3]++){int seen=0;for(int i=0;i<4;i++)seen|=1<<perm[i];if(seen!=15)continue;int inv=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(perm[i]>perm[j])inv++;if(inv&1)continue;
    double v[4]={p/2,0.5,1/(2*p),0};for(int m=0;m<8;m++){double x[4];for(int i=0;i<4;i++)x[perm[i]]=v[i]*((i<3&&(m>>i&1))?-1:1);add(x);}}}
/* edges: 0:0->1 1:1->0 2:1->3 3:3->1 (part A, middle site 1) ; 4:0->2 5:2->0 6:2->3 7:3->2 (part B, middle site 2).
   sites 0=(0,0),1=(1,0),2=(0,1),3=(1,1); directions: 0,1,6,7 are mu=0 ; 2,3,4,5 are mu=1 */
static double be[8]={0.9,1.3,0.7,1.1,1.4,0.6,1.0,1.2}; static Q Vb[8]; static double bL=0.8;
static Q expv(double x,double y,double z){double t=sqrt(x*x+y*y+z*z);if(t<1e-300){Q q={1,0,0,0};return q;}double c=cos(t/2),s=-sin(t/2)/t; /* e^{A}, A=x J1+y J2+z J3, J=-i sigma/2, quaternion units i=-i sigma1.. => e^A = cos + sin * unit */ s=-s; Q q={c,s*x,s*y,s*z};return q;}
/* with quaternion units qi=-i sigma_i one has J_k = q_k/2 ; [J1,J2]=J3 */
static Q Jq[3]={{0,.5,0,0},{0,0,.5,0},{0,0,0,.5}};
static double sumZ(const Q*a,const int*insn,const double (*ins)[3][3]){ /* sum over spins; edge e gets factor prod_{i<insn[e]} X_e(ins[e][i]) */
  static double W[8][120][120]; int s0[8]={0,1,1,3,0,2,2,3},dummy=0;(void)s0;(void)dummy;
  for(int e=0;e<8;e++)for(int i=0;i<120;i++){for(int j=0;j<120;j++){Q r=mulq(mulq(a[e],G[j]),Vb[e]);double x=exp(be[e]*dot(G[i],r)); if(insn)for(int k=0;k<insn[e];k++){Q B={0,ins[e][k][0]/2,ins[e][k][1]/2,ins[e][k][2]/2}; Q rr=mulq(mulq(B,G[j]),Vb[e]); x*=be[e]*dot(G[i],rr);} W[e][i][j]=x;}}
  double S=0; for(int i=0;i<120;i++)for(int l=0;l<120;l++){double A=0,B=0;for(int k=0;k<120;k++){A+=W[0][i][k]*W[1][k][i]*W[2][k][l]*W[3][l][k];B+=W[4][i][k]*W[5][k][i]*W[6][k][l]*W[7][l][k];}S+=A*B;} return S;}
static Q cj(Q q){Q r={q.a,-q.b,-q.c,-q.d};return r;}
static double plaqE(const Q*a){ /* four plaquettes (x): U0(x)U1(x+e0)U0(x+e1)^-1U1(x)^-1 */ int p[4][4]={{0,2,6,4},{1,4,7,2},{6,3,0,5},{7,5,1,3}};double E=0;for(int i=0;i<4;i++){Q q=mulq(mulq(a[p[i][0]],a[p[i][1]]),mulq(cj(a[p[i][2]]),cj(a[p[i][3]])));E+=bL*(q.a-1);}return E;}
static double logZ(double A[8][3]){Q a[8];for(int e=0;e<8;e++)a[e]=expv(A[e][0],A[e][1],A[e][2]);return log(sumZ(a,NULL,NULL))+plaqE(a);}
static double fd3(int e1,int a1,int e2,int a2,int e3,int a3,double h){double S=0;for(int m=0;m<8;m++){double A[8][3];memset(A,0,sizeof A);double s1=(m&1)?1:-1,s2=(m&2)?1:-1,s3=(m&4)?1:-1;A[e1][a1]+=h*s1;A[e2][a2]+=h*s2;A[e3][a3]+=h*s3;S+=s1*s2*s3*logZ(A);}return S/(8*h*h*h);}
int main(void){ gen(); printf("group order %d\n",ng); srand(3); for(int e=0;e<8;e++){double x[4],n=0;for(int i=0;i<4;i++){x[i]=rand()/(double)RAND_MAX-.5;n+=x[i]*x[i];}n=sqrt(n);Q q={x[0]/n,x[1]/n,x[2]/n,x[3]/n};Vb[e]=q;}
  Q one[8];for(int e=0;e<8;e++){Q q={1,0,0,0};one[e]=q;} double Z=sumZ(one,NULL,NULL);
  int tr[6][3]={{0,2,5},{0,3,7},{1,2,4},{0,2,6},{0,4,7},{1,5,6}}; const char*nm[6]={"0,2,5","0,3,7","1,2,4 (all in one plaquette? 1,4,7,2: yes)","0,2,6 (all in plaquette 0,2,6,4)","0,4,7","1,5,6"};
  for(int t=0;t<6;t++){int e1=tr[t][0],e2=tr[t][1],e3=tr[t][2]; double T[3][3][3],mxs=0; 
    for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++){int n[8]={0};double ins[8][3][3];memset(ins,0,sizeof ins);n[e1]=1;ins[e1][0][a]=1;n[e2]=1;ins[e2][0][b]=1;n[e3]=1;ins[e3][0][c]=1;T[a][b][c]=sumZ(one,n,(const double(*)[3][3])ins)/Z;}
    double tt=T[0][1][2]; for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++){double ep=(a-b)*(b-c)*(c-a)/2.0;double d=fabs(T[a][b][c]-tt*ep);if(d>mxs)mxs=d;}
    /* E X(J+)X(J-)X(J3) with J+-=J1 +- iJ2 */ double complex F=(T[0][0][2]+T[1][1][2])+I*(T[1][0][2]-T[0][1][2]);
    double f1=fd3(e1,0,e2,1,e3,2,0.04),f2=fd3(e1,0,e2,1,e3,2,0.02); double g=fd3(e1,0,e2,0,e3,2,0.02);
    printf("edges %-42s t=E X1X2X3 %+.8e  max|T-t eps| %.1e  half|E X(J+)X(J-)X(J3)| %.8e  | finite difference of log Z incl. plaquettes %+.8e ; (J1,J1,J3) %+.1e\n",nm[t],tt,mxs,0.5*cabs(F),(4*f2-f1)/3,g);}
  int co[4][3]={{0,0,2},{0,0,7},{5,5,5},{2,2,0}}; for(int t=0;t<4;t++){double mx=0;for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++){double f=fabs(fd3(co[t][0],a,co[t][1],b,co[t][2],c,0.03));if(f>mx)mx=f;}printf("coinciding edges (%d,%d,%d): largest |third derivative| over 27 components %.2e\n",co[t][0],co[t][1],co[t][2],mx);}
  /* first and second derivatives */
  double m1=0;for(int e=0;e<8;e++)for(int a=0;a<3;a++){int n[8]={0};double ins[8][3][3];memset(ins,0,sizeof ins);n[e]=1;ins[e][0][a]=1;double v=fabs(sumZ(one,n,(const double(*)[3][3])ins)/Z);if(v>m1)m1=v;}printf("largest |E X_e(J_a)| %.1e\n",m1);
  return 0;}
