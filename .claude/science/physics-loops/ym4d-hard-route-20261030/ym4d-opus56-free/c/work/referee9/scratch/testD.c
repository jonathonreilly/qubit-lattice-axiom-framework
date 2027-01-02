/* Test D: S_3 spin model on Z_{N0} x Z_{N1}, weight w=exp(-b(1-chi(s^-1 s'))) times a random central-type symmetric perturbation,
   spins in G=S_3 with left action, cells = plaquettes (s=1), orientation variables in H=Z_3={0,1,2} or Z_2={0,3}.
   Z(a) for flat a with holonomies h^{t0},h^{t1} is computed (i) directly, (ii) as sum over S of the terms of B.9.
   Checks: (i)=(ii); non-winding S: equal terms; Z(a)/Z(1) >= P(S does not wind); for theta_1=0: only winding with p_0!=0 matters. */
#include "group.h"
static int N0,N1,nc;
static int off0[16],off1[16];
/* bit0: winds with some p!=0 ; bit1: winds with p_0 != 0 */
static int winds(int S,int*minl,int*minl0){ /* literal BFS on covering, window +-6 periods */
  enum{W=6}; static int d[(2*W+1)*4][(2*W+1)*4]; static int qx[4000],qy[4000]; int A=(2*W+1)*N0,B=(2*W+1)*N1; int r=0; *minl=*minl0=999;
  for(int k=0;k<nc;k++)if(S>>k&1){ for(int a=0;a<A;a++)for(int b=0;b<B;b++)d[a][b]=-1; int sx=W*N0+k%N0,sy=W*N1+k/N0,h=0,t=0; d[sx][sy]=0;qx[t]=sx;qy[t++]=sy;
    while(h<t){int x=qx[h],y=qy[h++]; for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++){int X=x+dx,Y=y+dy; if((!dx&&!dy)||X<0||Y<0||X>=A||Y>=B||d[X][Y]>=0)continue; int c=X%N0+N0*(Y%N1); if(!(S>>c&1))continue; d[X][Y]=d[x][y]+1;qx[t]=X;qy[t++]=Y;
      if(c==k){r|=1; if(d[X][Y]<*minl)*minl=d[X][Y]; if(X!=sx){r|=2; if(d[X][Y]<*minl0)*minl0=d[X][Y];}}}}}
  return r;}
int main(int argc,char**argv){
  group_S3(); for(int a=0;a<NG;a++)for(int b=0;b<NG;b++)if(mul[a][b]==0)inv[a]=b;
  N0=atoi(argv[1]);N1=atoi(argv[2]);int qH=atoi(argv[3]);double b=atof(argv[4]); nc=N0*N1; int H[3]={0,qH==3?1:3,2};
  double W[6][6]; for(int s=0;s<6;s++)for(int t=0;t<6;t++)W[s][t]=sqrt(exp(-b*(1-chi[mul[inv[s]][t]]))); /* left-invariant, symmetric; square root: each edge lies in two cells */
  int nS=1<<nc; int*wd=malloc(nS*sizeof(int)); int bad=0,bad0=0; int m=N0<N1?N0:N1; for(int S=0;S<nS;S++){int l,l0; wd[S]=winds(S,&l,&l0); if((wd[S]&1)&&l<m)bad++; if((wd[S]&2)&&l0<N0)bad0++;}
  printf("S_3 spins, torus %dx%d, H=Z_%d, b=%g ; sets with minimal l below bound: %d ; direction-0 winding with l<N_0: %d\n",N0,N1,qH,b,bad,bad0);
  int nco=6/qH; int rep[3]; /* right cosets H\G : representatives */
  int nr=0,seen[6]={0}; for(int g=0;g<6;g++)if(!seen[g]){rep[nr++]=g;for(int i=0;i<qH;i++)seen[mul[H[i]][g]]=1;}
  long nw=1,na=1;for(int i=0;i<nc;i++){nw*=nco;na*=qH;}
  double*T=calloc(nS,8),*T0=calloc(nS,8),*pr=malloc(nS*8);
  for(int t0=0;t0<qH;t0++)for(int t1=0;t1<qH;t1++){ memset(T,0,nS*8); double Zd=0;
    for(long o=0;o<nw;o++){ int om[16];long y=o;for(int i=0;i<nc;i++){om[i]=rep[y%nco];y/=nco;}
      /* u_k as function of the four alphas */
      static double u[16][81]; double mk[16]; for(int k=0;k<nc;k++){int i=k%N0,j=k/N0,i1=(i+1)%N0,j1=(j+1)%N1; int c[4]={i+N0*j,i1+N0*j,i1+N0*j1,i+N0*j1}; mk[k]=1e300;
        int id=0; for(int a=0;a<qH;a++)for(int bb=0;bb<qH;bb++)for(int cc=0;cc<qH;cc++)for(int dd=0;dd<qH;dd++,id++){int s0=mul[H[a]][om[c[0]]],s1=mul[H[bb]][om[c[1]]],s2=mul[H[cc]][om[c[2]]],s3=mul[H[dd]][om[c[3]]]; u[k][id]=W[s0][s1]*W[s1][s2]*W[s3][s2]*W[s0][s3]; if(u[k][id]<mk[k])mk[k]=u[k][id];}}
      for(long x=0;x<na;x++){int al[16];long z=x;for(int i=0;i<nc;i++){al[i]=z%qH;z/=qH;} pr[0]=1; double full=1;
        for(int k=0;k<nc;k++){int i=k%N0,j=k/N0,i1=(i+1)%N0,j1=(j+1)%N1; int s0=(i+1>=N0)?t0:0,s1=(j+1>=N1)?t1:0; int a=al[i+N0*j],bb=(al[i1+N0*j]+s0)%qH,cc=(al[i1+N0*j1]+s0+s1)%qH,dd=(al[i+N0*j1]+s1)%qH;
          double v=u[k][((a*qH+bb)*qH+cc)*qH+dd]; full*=v; int hf=1<<k; for(int s=0;s<hf;s++){pr[hf+s]=pr[s]*(v-mk[k]);pr[s]*=mk[k];}}
        for(int s=0;s<nS;s++)T[s]+=pr[s]; Zd+=full;}}
    double Zs=0,mx=0; for(int s=0;s<nS;s++)Zs+=T[s]; if(!t0&&!t1)memcpy(T0,T,nS*8); double Z0=0,pw=0,pw0=0; for(int s=0;s<nS;s++){Z0+=T0[s]; if(wd[s]&1)pw+=T0[s]; if(wd[s]&2)pw0+=T0[s];}
    double mx0=0; for(int s=0;s<nS;s++){double df=fabs(T[s]-T0[s])/Z0; if(!(wd[s]&1)&&df>mx)mx=df; if(!(wd[s]&2)&&df>mx0)mx0=df;}
    /* direct computation: all 6^nc spins with the seam twist on the edges, w = W^2 */
    double Zdir=-1; if(nc<=8){ long ns=1;for(int i=0;i<nc;i++)ns*=6; Zdir=0; int h0=t0?(t0==1?H[1]:H[2]):0,h1=t1?(t1==1?H[1]:H[2]):0; for(long x=0;x<ns;x++){int s[16];long z=x;for(int i=0;i<nc;i++){s[i]=z%6;z/=6;} double p=1; for(int k=0;k<nc;k++){int i=k%N0,j=k/N0; int r=s[(i+1)%N0+N0*j]; if(i+1>=N0)r=mul[h0][r]; double v=W[s[k]][r]; p*=v*v; r=s[i+N0*((j+1)%N1)]; if(j+1>=N1)r=mul[h1][r]; v=W[s[k]][r]; p*=v*v;} Zdir+=p;} /* cosets: sum over 6^nc = sum over reps x H^nc */ }
    printf("  theta=(%d,%d): Z/Z(1)=%.12f  direct/expansion=%.12f  P(no winding)=%.12f  slack=%.3e  max dev non-winding %.1e",t0,t1,Zs/Z0,Zdir>0?Zdir/Zs:0.0,1-pw/Z0,Zs/Z0-(1-pw/Z0),mx);
    if(!t1)printf("  | P(no 0-winding)=%.12f max dev %.1e",1-pw0/Z0,mx0); printf("\n");}
  return 0;}
