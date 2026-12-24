// Identity and inequality of Lemma A.4 for SU(2) spins with edge dependent, non symmetric weights
// w_e(s,s') = exp( sum_c beta_{e,c} * 1/2 tr( s' V_{e,c} s^-1 ) ),  V = random background. Two free vertices, six pinned ones.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd; typedef struct{double q[4];} Q;
static Q mul(Q a,Q b){Q c;double*A=a.q,*B=b.q;
 c.q[0]=A[0]*B[0]-A[1]*B[1]-A[2]*B[2]-A[3]*B[3]; c.q[1]=A[0]*B[1]+A[1]*B[0]+A[2]*B[3]-A[3]*B[2];
 c.q[2]=A[0]*B[2]-A[1]*B[3]+A[2]*B[0]+A[3]*B[1]; c.q[3]=A[0]*B[3]+A[1]*B[2]-A[2]*B[1]+A[3]*B[0]; return c;}
static Q inv(Q a){Q c={{a.q[0],-a.q[1],-a.q[2],-a.q[3]}};return c;}
static double rnd(void){return (random()+0.5)/2147483648.0;}
static double gs(void){return sqrt(-2*log(rnd()))*cos(2*M_PI*rnd());}
static Q rq(void){Q a;double n=0;for(int i=0;i<4;i++){a.q[i]=gs();n+=a.q[i]*a.q[i];}n=sqrt(n);for(int i=0;i<4;i++)a.q[i]/=n;return a;}
#define NE 7
#define NV 8
static int ex[NE],ey[NE]; static double bt[NE][2]; static Q V[NE][2]; static Q sp[NV];
static Q cur[NE]; // sum_c beta * s_y V s_x^-1
// j_e(axes) = (1/k!) sum_perm Re( J_{p1}...J_{pk} * cur )
static Q Jk[4];
static double jperm(int k,const int*ax,Q c){ // average over all orderings
  int id[4]={0,1,2,3}; double s=0; int cnt=0;
  int p[4]; int N=1; for(int i=2;i<=k;i++)N*=i;
  for(int r=0;r<N;r++){ int av[4]={0,1,2,3},rr=r,m=k; for(int i=0;i<k;i++){int f=1;for(int t=2;t<m;t++)f*=t; int d=rr/f; rr%=f; p[i]=av[d]; for(int t=d;t<m-1;t++)av[t]=av[t+1]; m--; }
    Q a=Jk[ax[p[0]]]; for(int i=1;i<k;i++)a=mul(a,Jk[ax[p[i]]]); a=mul(a,c); s+=a.q[0]; cnt++; }
  (void)id; return s/cnt; }
static double J1t[NE][4],J2t[NE][4][4],J3t[NE][4][4][4],J4t[NE]; // tables, axes 1..3
static void tables(void){ for(int e=0;e<NE;e++){ for(int a=1;a<4;a++){int x[4]={a};J1t[e][a]=jperm(1,x,cur[e]);
   for(int b=1;b<4;b++){int y[4]={a,b};J2t[e][a][b]=jperm(2,y,cur[e]); for(int c=1;c<3&&a<3&&b<3;c++){int z[4]={a,b,c};J3t[e][a][b][c]=jperm(3,z,cur[e]);}}}
   int z[4]={1,2,1,2};J4t[e]=jperm(4,z,cur[e]);}}
static cd X(const cd*u,int a){cd s=0;for(int e=0;e<NE;e++)s+=u[e]*J1t[e][a];return s;}
static cd H2(const cd*u,int a,const cd*v,int b){cd s=0;for(int e=0;e<NE;e++)s+=u[e]*v[e]*J2t[e][a][b];return s;}
static cd H3(const cd*u,int a,const cd*v,int b,const cd*w,int c){cd s=0;for(int e=0;e<NE;e++)s+=u[e]*v[e]*w[e]*J3t[e][a][b][c];return s;}
int main(int argc,char**argv){ srandom(atoi(argv[1])); double bmax=atof(argv[2]); int nI=atoi(argv[3]); int nt=atoi(argv[4]),na=atoi(argv[5]);
  for(int k=1;k<4;k++){Q z={{0,0,0,0}};z.q[k]=0.5;Jk[k]=z;}
  // gauss legendre on [0,1]
  double tn[32],tw[32]; for(int i=0;i<nt;i++){double x=cos(M_PI*(i+0.75)/(nt+0.5)),dp=0;for(int it=0;it<100;it++){double p0=1,p1=x;for(int k=2;k<=nt;k++){double p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;}dp=nt*(x*p1-p0)/(x*x-1);double dx=p1/dp;x-=dx;if(fabs(dx)<1e-15)break;}tn[i]=(1+x)/2;tw[i]=1/((1-x*x)*dp*dp);}
  int NN=nt*na*na; Q*nd=malloc(NN*sizeof(Q));double*nw=malloc(NN*sizeof(double));int c0=0;
  for(int i=0;i<nt;i++)for(int a=0;a<na;a++)for(int g=0;g<na;g++){double al=2*M_PI*a/na,ga=2*M_PI*g/na;Q q={{sqrt(1-tn[i])*cos(al),sqrt(1-tn[i])*sin(al),sqrt(tn[i])*cos(ga),sqrt(tn[i])*sin(ga)}};nd[c0]=q;nw[c0]=tw[i]/(na*na);c0++;}
  // graph: free 0,1 ; pinned 2..7
  ex[0]=0;ey[0]=1; for(int k=0;k<3;k++){ if(rnd()<.5){ex[1+k]=0;ey[1+k]=2+k;}else{ex[1+k]=2+k;ey[1+k]=0;} if(rnd()<.5){ex[4+k]=1;ey[4+k]=5+k;}else{ex[4+k]=5+k;ey[4+k]=1;} }
  double b=0; for(int e=0;e<NE;e++){ for(int c=0;c<2;c++){bt[e][c]=bmax*rnd();V[e][c]=rq();} double s=(bt[e][0]+bt[e][1])/2; if(s>b)b=s; }
  for(int v=2;v<NV;v++)sp[v]=rq();
  cd f[8][NV],u[8][NE],ub[8][NE]; for(int i=0;i<nI;i++){for(int v=0;v<NV;v++)f[i][v]=v<2?gs()+_Complex_I*gs():0; for(int e=0;e<NE;e++){u[i][e]=f[i][ey[e]]-f[i][ex[e]];ub[i][e]=conj(u[i][e]);}}
  cd Qe[NE],Qb[NE]; static cd Sij[8][8][NE],Sb[8][8][NE];
  for(int e=0;e<NE;e++){Qe[e]=0;for(int i=0;i<nI;i++)Qe[e]+=.5*(f[i][ex[e]]*conj(f[i][ey[e]])-conj(f[i][ex[e]])*f[i][ey[e]]);Qb[e]=conj(Qe[e]);
    for(int i=0;i<nI;i++)for(int j=0;j<nI;j++){Sij[i][j][e]=.5*(f[i][ex[e]]*f[j][ey[e]]-f[j][ex[e]]*f[i][ey[e]]);Sb[i][j][e]=conj(Sij[i][j][e]);}}
  double Z=0; cd RQ=0,RS=0,D4=0; double sq=0; cd gauge=0; // gauge = D2W((df)J3,(kk)J3)
  for(int n1=0;n1<NN;n1++){ sp[0]=nd[n1]; for(int n2=0;n2<NN;n2++){ sp[1]=nd[n2]; double E=0;
     for(int e=0;e<NE;e++){Q s={{0,0,0,0}};for(int c=0;c<2;c++){Q t=mul(mul(sp[ey[e]],V[e][c]),inv(sp[ex[e]]));for(int i=0;i<4;i++)s.q[i]+=bt[e][c]*t.q[i];}cur[e]=s;E+=s.q[0];}
     double w=nw[n1]*nw[n2]*exp(E); if(w<1e-18)continue; tables(); Z+=w;
     RQ-=w*(H2(Qe,3,Qb,3)+X(Qe,3)*X(Qb,3)); gauge+=w*(H2(u[0],3,Qb,3)+X(u[0],3)*X(Qb,3));
     cd Si=0; for(int i=0;i<nI;i++)Si+=X(u[i],1)*X(ub[i],2)+H2(u[i],1,ub[i],2); sq+=w*creal(Si*conj(Si));
     for(int i=0;i<nI;i++)for(int j=0;j<nI;j++){ RS-=w*(H2(Sij[i][j],3,Sb[i][j],3)+X(Sij[i][j],3)*X(Sb[i][j],3));
       const cd*A1=u[i],*A2=ub[i],*A3=ub[j],*A4=u[j]; cd x1=X(A1,1),x2=X(A2,2),x3=X(A3,1),x4=X(A4,2);
       cd h12=H2(A1,1,A2,2),h34=H2(A3,1,A4,2),h13=H2(A1,1,A3,1),h24=H2(A2,2,A4,2),h14=H2(A1,1,A4,2),h23=H2(A2,2,A3,1);
       cd h4=0;for(int e=0;e<NE;e++)h4+=A1[e]*A2[e]*A3[e]*A4[e]*J4t[e];
       cd s=(x1*x2+h12)*(x3*x4+h34)+h13*x2*x4+h14*x2*x3+h23*x1*x4+h24*x1*x3+h13*h24+h14*h23
         +H3(A1,1,A2,2,A3,1)*x4+H3(A1,1,A2,2,A4,2)*x3+H3(A1,1,A3,1,A4,2)*x2+H3(A2,2,A3,1,A4,2)*x1+h4; D4+=w*s; } } }
  RQ/=Z;RS/=Z;D4/=Z;sq/=Z;gauge/=Z;
  double T2=0;for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){cd t=0;for(int i=0;i<nI;i++)t+=u[i][e]*ub[i][l];T2+=creal(t*conj(t));}
  double mins=0;for(int i=0;i<nI;i++)for(int j=0;j<nI;j++){double a=0,bb=0,da=0,db=0;for(int v=0;v<2;v++){a=fmax(a,creal(f[i][v]*conj(f[i][v])));bb=fmax(bb,creal(f[j][v]*conj(f[j][v])));}for(int e=0;e<NE;e++){da+=creal(u[i][e]*ub[i][e]);db+=creal(u[j][e]*ub[j][e]);}mins+=fmin(a*db,bb*da);}
  double rhs=(6*b*b+4*pow(b,1.5)+b)*T2+b*mins;
  printf("seed %s b=%.3f: R(Q,Qb)=%.10f  sum R(S,Sb)-sum D4W=%.10f  diff %.1e (im %.1e)  |D2W(df,Qb)|=%.1e  bound(A.2)=%.4f ratio %.4f\n",argv[1],b,creal(RQ),creal(RS-D4),cabs(RQ-(RS-D4)),fabs(cimag(D4)),cabs(gauge),rhs,creal(RQ)/rhs);
}
