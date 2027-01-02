/* (A.2) for the system (E2) itself, quenched form: s_e(u)=g(u)t_e(u), 2r sheets at x0, t_e(u) = arbitrary frozen neutral environment.
   G=SU(2) acts by left multiplication, generators a=i/2,b=j/2,c=k/2. w_(u,u') = beta sum_e <s_e(u),s_e(u')>.  2 free sites, 3 pins. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd; typedef struct{double w,x,y,z;}Q4;
static Q4 mul(Q4 p,Q4 q){Q4 r={p.w*q.w-p.x*q.x-p.y*q.y-p.z*q.z,p.w*q.x+p.x*q.w+p.y*q.z-p.z*q.y,p.w*q.y-p.x*q.z+p.y*q.w+p.z*q.x,p.w*q.z+p.x*q.y-p.y*q.x+p.z*q.w};return r;}
static double dot4(Q4 p,Q4 q){return p.w*q.w+p.x*q.x+p.y*q.y+p.z*q.z;}
static Q4 gen(int g){Q4 r={0,g==0?.5:0,g==1?.5:0,g==2?.5:0};return r;}
static void gl(int n,double*x,double*w){for(int i=0;i<n;i++){double z=cos(M_PI*(i+0.75)/(n+0.5)),pp,z1;do{double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=z;w[i]=2/((1-z*z)*pp*pp);}}
static Q4 rnd(){Q4 q;double n;do{q.w=2*drand48()-1;q.x=2*drand48()-1;q.y=2*drand48()-1;q.z=2*drand48()-1;n=dot4(q,q);}while(n>1||n<.01);n=sqrt(n);q.w/=n;q.x/=n;q.y/=n;q.z/=n;return q;}
static int P4[24][4],nP=0;
#define NE 6
#define NS 5
int main(int argc,char**argv){int r=argc>1?atoi(argv[1]):2,n=argc>2?atoi(argv[2]):6;srand48(argc>3?atoi(argv[3]):1);double beta=argc>4?atof(argv[4]):0.8;int nsh=2*r,m=2*n;
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int c=0;c<4;c++)for(int d=0;d<4;d++)if(a!=b&&a!=c&&a!=d&&b!=c&&b!=d&&c!=d){int q[4]={a,b,c,d};memcpy(P4[nP++],q,sizeof q);}
  double x[64],w[64];gl(n,x,w);int np=n*m*m;Q4*pt=malloc(np*sizeof(Q4));double*pw=malloc(np*8);int k=0;
  for(int i=0;i<n;i++){double s2=0.5*(x[i]+1),s=sqrt(s2),c=sqrt(1-s2);for(int a=0;a<m;a++)for(int b=0;b<m;b++){double p=2*M_PI*(a+.2)/m,q=2*M_PI*(b+.4)/m;Q4 g={c*cos(p),c*sin(p),s*cos(q),s*sin(q)};pt[k]=g;pw[k++]=w[i]/2/m/m;}}
  int ex[NE]={0,2,0,1,4,1},ey[NE]={1,0,3,3,1,2};Q4 t[NS][8],s[NS][8],g[NS];for(int v=0;v<NS;v++){g[v]=rnd();for(int e=0;e<nsh;e++){t[v][e]=rnd();s[v][e]=mul(g[v],t[v][e]);}}
  enum{NF=3};cd f[NF][NS];memset(f,0,sizeof f);for(int i=0;i<NF;i++)for(int v=0;v<2;v++)f[i][v]=(2*drand48()-1)+I*(2*drand48()-1);
  cd u[NF][NE],S[NF][NF][NE],Q[NE]={0};for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ey[e]]-f[i][ex[e]];
  for(int i=0;i<NF;i++)for(int e=0;e<NE;e++){for(int j=0;j<NF;j++)S[i][j][e]=.5*(f[i][ex[e]]*f[j][ey[e]]-f[j][ex[e]]*f[i][ey[e]]);Q[e]+=.5*(f[i][ex[e]]*conj(f[i][ey[e]])-conj(f[i][ex[e]])*f[i][ey[e]]);}
  /* symmetrised generator products G(g1..gk) as quaternions */
  Q4 G1[3],G2[3][3],G3a={0},G3b={0},G4={0};for(int a=0;a<3;a++)G1[a]=gen(a);for(int a=0;a<3;a++)for(int b=0;b<3;b++){Q4 p=mul(G1[a],G1[b]),q=mul(G1[b],G1[a]);Q4 z={.5*(p.w+q.w),.5*(p.x+q.x),.5*(p.y+q.y),.5*(p.z+q.z)};G2[a][b]=z;}
  int l3[3]={0,1,0},l3b[3]={0,1,1},l4[4]={0,1,0,1};int c3=0;for(int p=0;p<24;p++){if(P4[p][3]==3){c3++;Q4 A=mul(mul(G1[l3[P4[p][0]]],G1[l3[P4[p][1]]]),G1[l3[P4[p][2]]]),B=mul(mul(G1[l3b[P4[p][0]]],G1[l3b[P4[p][1]]]),G1[l3b[P4[p][2]]]);
      G3a.w+=A.w/6;G3a.x+=A.x/6;G3a.y+=A.y/6;G3a.z+=A.z/6;G3b.w+=B.w/6;G3b.x+=B.x/6;G3b.y+=B.y/6;G3b.z+=B.z/6;}
    Q4 D=mul(mul(G1[l4[P4[p][0]]],G1[l4[P4[p][1]]]),mul(G1[l4[P4[p][2]]],G1[l4[P4[p][3]]]));G4.w+=D.w/24;G4.x+=D.x/24;G4.y+=D.y/24;G4.z+=D.z/24;}
  double Z=0,Jm[5]={0};cd D4=0;double H2[NE]={0},XX[NE][NE]={{0}};
  for(int A=0;A<np;A++)for(int B=0;B<np;B++){g[0]=pt[A];g[1]=pt[B];for(int v=0;v<2;v++)for(int e=0;e<nsh;e++)s[v][e]=mul(g[v],t[v][e]);
    double J1[NE][3]={{0}},J2[NE][3][3]={{{0}}},J3a[NE]={0},J3b[NE]={0},J4[NE]={0},en=0;
    for(int e=0;e<NE;e++){Q4 M={0};for(int h=0;h<nsh;h++){Q4 c=s[ey[e]][h];c.x=-c.x;c.y=-c.y;c.z=-c.z;Q4 p=mul(s[ex[e]][h],c);M.w+=beta*p.w;M.x+=beta*p.x;M.y+=beta*p.y;M.z+=beta*p.z;}/* <s,G s'> = <s s'^*,G> */
      en+=M.w;for(int a=0;a<3;a++){J1[e][a]=dot4(M,G1[a]);for(int b=0;b<3;b++)J2[e][a][b]=dot4(M,G2[a][b]);}J3a[e]=dot4(M,G3a);J3b[e]=dot4(M,G3b);J4[e]=dot4(M,G4);
      for(int a=0;a<3;a++){Jm[1]=fmax(Jm[1],fabs(J1[e][a]));for(int b=0;b<3;b++)Jm[2]=fmax(Jm[2],fabs(J2[e][a][b]));}Jm[3]=fmax(Jm[3],fmax(fabs(J3a[e]),fabs(J3b[e])));Jm[4]=fmax(Jm[4],fabs(J4[e]));}
    double W=pw[A]*pw[B]*exp(en);Z+=W;for(int e=0;e<NE;e++){H2[e]+=W*J2[e][2][2];for(int l=0;l<NE;l++)XX[e][l]+=W*J1[e][2]*J1[l][2];}
    for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){cd X1=0,X2=0,X3=0,X4=0,H12=0,H13=0,H14=0,H23=0,H24=0,H34=0,H123=0,H124=0,H134=0,H234=0,H1234=0;
      for(int e=0;e<NE;e++){cd h1=u[i][e],h2=conj(h1),h4=u[j][e],h3=conj(h4);X1+=J1[e][0]*h1;X2+=J1[e][1]*h2;X3+=J1[e][0]*h3;X4+=J1[e][1]*h4;H12+=J2[e][0][1]*h1*h2;H13+=J2[e][0][0]*h1*h3;H14+=J2[e][0][1]*h1*h4;H23+=J2[e][0][1]*h2*h3;H24+=J2[e][1][1]*h2*h4;H34+=J2[e][0][1]*h3*h4;H123+=J3a[e]*h1*h2*h3;H124+=J3b[e]*h1*h2*h4;H134+=J3a[e]*h1*h3*h4;H234+=J3b[e]*h2*h3*h4;H1234+=J4[e]*h1*h2*h3*h4;}
      D4+=W*(X1*X2*X3*X4+H12*X3*X4+H34*X1*X2+H12*H34+H13*X2*X4+H14*X2*X3+H23*X1*X4+H24*X1*X3+H13*H24+H14*H23+H123*X4+H124*X3+H134*X2+H234*X1+H1234);}}
  D4/=Z;for(int e=0;e<NE;e++){H2[e]/=Z;for(int l=0;l<NE;l++)XX[e][l]/=Z;}
  #define RR(h,q) ({cd _r=0;for(int e=0;e<NE;e++){_r-=H2[e]*(h)[e]*(q)[e];for(int l=0;l<NE;l++)_r-=XX[e][l]*(h)[e]*(q)[l];}_r;})
  cd Qc[NE];for(int e=0;e<NE;e++)Qc[e]=conj(Q[e]);cd L=RR(Q,Qc),R1=0;for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){cd q[NE];for(int e=0;e<NE;e++)q[e]=conj(S[i][j][e]);R1+=RR(S[i][j],q);}
  printf("r=%d beta=%.2f n=%d: R(Q,Q*)=%.10f  RHS of (A.2)=%.10f  diff %.1e | max|J_k| k=1..4: %.3f %.3f %.3f %.3f  <= r beta=%.3f %s\n",r,beta,n,creal(L),creal(R1-D4),cabs(L-R1+D4),Jm[1],Jm[2],Jm[3],Jm[4],r*beta,(Jm[1]<=r*beta+1e-12&&Jm[2]<=r*beta&&Jm[3]<=r*beta&&Jm[4]<=r*beta)?"ok":"VIOLATED");
  return 0;}
