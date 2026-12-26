/* Referee B, independent check of section 5.3 (written from scratch; does not share code with work/subgroups/sub.c).
   Finite subgroups of SU(2) as index tables.  4D gauge theory: heat bath over all elements.
   2D G x G chiral model: heat bath sweeps plus Wolff clusters with the reflections s -> - r s^* r, r in G (needs -1 in G).
   usage: refB_freeze MODEL GROUP L beta0 dbeta nbeta ntherm nmeas start seed nwolff
     GROUP: 2T 2O 2I, Dn = binary dihedral group of order 4n (D2 = Q8), Zn = cyclic group of order n (n even)
     start: 0 cold, 1 hot, 2 half cold / half hot (along the last axis), 3 continue from the previous coupling (first one cold)
   output per coupling: beta, 1-e, its error (binned), specific heat, and
     2D: <m^2>, Binder ratio <m^4>/<m^2>^2, second-moment correlation length over L, autocorrelation time of e
     4D: 1-e averaged over the first and the last fifth of the run */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MAXN 256
static double q[MAXN][4]; static int n=0; static int mu[MAXN][MAXN], inv_[MAXN];
static float qa[MAXN],qb[MAXN],qc[MAXN],qd[MAXN];
static uint64_t st0,st1;
static inline uint64_t rn(void){ /* xorshift128+ */ uint64_t a=st0,b=st1; st0=b; a^=a<<23; st1=a^b^(a>>18)^(b>>5); return st1+b; }
static inline double ru(void){return (rn()>>11)*(1.0/9007199254740992.0);}
static void sd(uint64_t x){ uint64_t z; x+=0x9E3779B97F4A7C15ULL; z=x; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; st0=z^(z>>31);
  x+=0x9E3779B97F4A7C15ULL; z=x; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; st1=z^(z>>31); for(int i=0;i<50;i++)rn(); }
static void qm(const double*x,const double*y,double*r){ /* (x0+xv)(y0+yv) = x0y0-xv.yv + x0 yv + y0 xv + xv x yv */
  r[0]=x[0]*y[0]-(x[1]*y[1]+x[2]*y[2]+x[3]*y[3]);
  r[1]=x[0]*y[1]+y[0]*x[1]+(x[2]*y[3]-x[3]*y[2]);
  r[2]=x[0]*y[2]+y[0]*x[2]+(x[3]*y[1]-x[1]*y[3]);
  r[3]=x[0]*y[3]+y[0]*x[3]+(x[1]*y[2]-x[2]*y[1]); }
static int findq(const double*x){ for(int i=0;i<n;i++){double d=0;for(int k=0;k<4;k++)d+=fabs(q[i][k]-x[k]); if(d<1e-8)return i;} return -1; }
static void addq(double a,double b,double c,double d){ double x[4]={a,b,c,d}; if(findq(x)<0){ if(n>=MAXN){fprintf(stderr,"group too big\n");exit(1);} memcpy(q[n++],x,sizeof x);} }
static void group(const char*g){
  addq(1,0,0,0);
  if(g[0]=='Z'||g[0]=='D'){ int m=atoi(g+1); int N=g[0]=='Z'?m:2*m; for(int k=0;k<N;k++){double t=2*M_PI*k/N; addq(cos(t),sin(t),0,0); if(g[0]=='D')addq(0,0,cos(t),sin(t));} }
  else { /* list the elements explicitly instead of generating them */
    for(int k=0;k<4;k++)for(int s=-1;s<=1;s+=2){double x[4]={0,0,0,0};x[k]=s;addq(x[0],x[1],x[2],x[3]);}
    for(int b=0;b<16;b++)addq((b&1)?.5:-.5,(b&2)?.5:-.5,(b&4)?.5:-.5,(b&8)?.5:-.5);
    if(!strcmp(g,"2O")){double r=sqrt(.5);for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int b=0;b<4;b++){double x[4]={0,0,0,0};x[i]=(b&1)?r:-r;x[j]=(b&2)?r:-r;addq(x[0],x[1],x[2],x[3]);}}
    if(!strcmp(g,"2I")){ double p=(1+sqrt(5))/2; double v[4]={p/2,.5,1/(2*p),0}; int P[4]; /* even permutations */
      for(P[0]=0;P[0]<4;P[0]++)for(P[1]=0;P[1]<4;P[1]++)for(P[2]=0;P[2]<4;P[2]++)for(P[3]=0;P[3]<4;P[3]++){ int ok=1,sg=0;
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){if(P[i]==P[j])ok=0; if(P[i]>P[j])sg++;} if(!ok||(sg&1))continue;
        for(int b=0;b<8;b++){double x[4];for(int i=0;i<4;i++){int c=P[i];double y=v[c]; if(c<3&&((b>>c)&1))y=-y; x[i]=y;} addq(x[0],x[1],x[2],x[3]);}}}
  }
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){double r[4];qm(q[i],q[j],r);int k=findq(r);if(k<0){fprintf(stderr,"not closed\n");exit(1);}mu[i][j]=k;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(mu[i][j]==0)inv_[i]=j;
  for(int i=0;i<n;i++){qa[i]=q[i][0];qb[i]=q[i][1];qc[i]=q[i][2];qd[i]=q[i][3];}
}
static inline void fexp(const float*x,float*y,int m){ /* vectorisable exp, relative error < 2e-7 */
  for(int i=0;i<m;i++){ float z=x[i]*1.44269504f; float k=floorf(z+0.5f); float f=(x[i]-k*0.693359375f)+k*2.12194440e-4f;
    float p=1.9875691500e-4f; p=p*f+1.3981999507e-3f; p=p*f+8.3334519073e-3f; p=p*f+4.1665795894e-2f; p=p*f+1.6666665459e-1f; p=p*f+5.0000001201e-1f; p=p*f*f+f+1.0f;
    union{int32_t i;float f;}u; u.i=((int32_t)k+127)<<23; y[i]=p*u.f; } }
static inline int hb(const double*A,double b){ float x[MAXN],y[MAXN]; float a0=b*A[0],a1=b*A[1],a2=b*A[2],a3=b*A[3];
  float m=-1e30f; for(int i=0;i<n;i++){x[i]=a0*qa[i]+a1*qb[i]+a2*qc[i]+a3*qd[i];} for(int i=0;i<n;i++)if(x[i]>m)m=x[i];
  for(int i=0;i<n;i++){x[i]-=m; if(x[i]<-80.f)x[i]=-80.f;} fexp(x,y,n); double t=0;for(int i=0;i<n;i++)t+=y[i]; double u=ru()*t; double c=0; for(int i=0;i<n;i++){c+=y[i]; if(u<c)return i;} return n-1; }
int main(int ac,char**av){
  if(ac<12){fprintf(stderr,"args\n");return 1;}
  int model=atoi(av[1]); group(av[2]); int L=atoi(av[3]); double b0=atof(av[4]),db=atof(av[5]); int nb=atoi(av[6]),nt=atoi(av[7]),nm=atoi(av[8]),start=atoi(av[9]); sd(strtoull(av[10],0,10)); int nw=atoi(av[11]);
  printf("# model %d group %s order %d L %d therm %d meas %d start %d seed %s wolff/sweep %d\n",model,av[2],n,L,nt,nm,start,av[10],nw);
  int d=model==2?2:4; long V=1; for(int i=0;i<d;i++)V*=L;
  int*up=malloc(sizeof(int)*V*d),*dn=malloc(sizeof(int)*V*d); long s=1; for(int m=0;m<d;m++){for(long x=0;x<V;x++){long c=(x/s)%L; up[x*d+m]=x+(c==L-1?-(L-1)*s:s); dn[x*d+m]=x+(c==0?(L-1)*s:-s);} s*=L;}
  long nl=model==2?V:4*V; unsigned char*U=malloc(nl); double*es=malloc(sizeof(double)*nm); int*stack=malloc(sizeof(int)*V); char*mark=calloc(V,1);
  int minus=-1; {double x[4]={-1,0,0,0}; minus=findq(x);} if(nw&&minus<0){fprintf(stderr,"no -1\n");return 1;}
  double*cs=malloc(sizeof(double)*L),*sn=malloc(sizeof(double)*L); for(int i=0;i<L;i++){cs[i]=cos(2*M_PI*i/L);sn[i]=sin(2*M_PI*i/L);}
  for(int ib=0;ib<nb;ib++){ double b=b0+ib*db;
    if(!(start==3&&ib>0)) for(long i=0;i<nl;i++){ long x=model==2?i:i/4; long c=x/(V/L); int hot=(start==1)||(start==2&&c>=L/2); U[i]=hot?(int)(ru()*n):0; }
    double m2=0,m4=0,F1=0,acc=0; 
    for(int t=0;t<nt+nm;t++){ double e=0;
      if(model==2){
        for(long x=0;x<V;x++){ double A[4]={0,0,0,0}; int j[4]={U[up[2*x]],U[dn[2*x]],U[up[2*x+1]],U[dn[2*x+1]]}; for(int k=0;k<4;k++)for(int c=0;c<4;c++)A[c]+=q[j[k]][c]; U[x]=hb(A,b); }
        for(int w=0;w<nw;w++){ int r=(int)(ru()*n); int map[MAXN]; double pr[MAXN]; for(int i=0;i<n;i++){ map[i]=mu[minus][mu[r][mu[inv_[i]][r]]]; pr[i]=q[i][0]*q[r][0]+q[i][1]*q[r][1]+q[i][2]*q[r][2]+q[i][3]*q[r][3]; }
          int x0=(int)(ru()*V); int sp=0,cnt=0; if(fabs(pr[U[x0]])<1e-9)continue; stack[sp++]=x0; mark[x0]=1; static int*list=0; if(!list)list=malloc(sizeof(int)*V);
          while(sp){ int x=stack[--sp]; list[cnt++]=x; int nbh[4]={up[2*x],dn[2*x],up[2*x+1],dn[2*x+1]}; for(int k=0;k<4;k++){int y=nbh[k]; if(mark[y])continue; double a=2*b*pr[U[x]]*pr[U[y]]; if(a>0&&ru()<1-exp(-a)){mark[y]=1;stack[sp++]=y;}} }
          for(int k=0;k<cnt;k++){U[list[k]]=map[U[list[k]]];mark[list[k]]=0;} }
        if(t>=nt){ double M[4]={0,0,0,0},C[2][4],S[2][4]; memset(C,0,sizeof C);memset(S,0,sizeof S);
          for(long x=0;x<V;x++){const double*a=q[U[x]],*p1=q[U[up[2*x]]],*p2=q[U[up[2*x+1]]]; int cx=x%L,cy=x/L; for(int c=0;c<4;c++){e+=a[c]*(p1[c]+p2[c]);M[c]+=a[c];C[0][c]+=a[c]*cs[cx];S[0][c]+=a[c]*sn[cx];C[1][c]+=a[c]*cs[cy];S[1][c]+=a[c]*sn[cy];}}
          e/=2.0*V; double mm=0,ff=0; for(int c=0;c<4;c++){mm+=M[c]*M[c]; for(int k=0;k<2;k++)ff+=C[k][c]*C[k][c]+S[k][c]*S[k][c];} mm/=(double)V*V; ff/=2.0*(double)V*V; m2+=mm;m4+=mm*mm;F1+=ff; }
      } else {
        for(long x=0;x<V;x++)for(int m=0;m<4;m++){ double A[4]={0,0,0,0}; long xm=up[4*x+m];
          for(int v=0;v<4;v++){ if(v==m)continue; long xv=up[4*x+v],y=dn[4*x+v],ym=up[4*y+m];
            int a=mu[mu[U[4*x+v]][U[4*xv+m]]][inv_[U[4*xm+v]]]; int c=mu[mu[inv_[U[4*y+v]]][U[4*y+m]]][U[4*ym+v]]; for(int k=0;k<4;k++)A[k]+=q[a][k]+q[c][k]; }
          U[4*x+m]=hb(A,b); }
        if(t>=nt){ for(long x=0;x<V;x++)for(int m=0;m<4;m++)for(int v=m+1;v<4;v++){ int p=mu[mu[mu[U[4*x+m]][U[4*up[4*x+m]+v]]][inv_[U[4*up[4*x+v]+m]]]][inv_[U[4*x+v]]]; e+=q[p][0]; } e/=6.0*V; }
      }
      if(t>=nt)es[t-nt]=e; }
    double E=0,E2=0; for(int i=0;i<nm;i++){E+=es[i];E2+=es[i]*es[i];} E/=nm;E2/=nm; double var=E2-E*E; int NB=20,bl=nm/NB; double eb=0; for(int k=0;k<NB;k++){double z=0;for(int i=0;i<bl;i++)z+=es[k*bl+i];z=z/bl-E;eb+=z*z;} double err=sqrt(eb/(NB*(NB-1)));
    double np=model==2?2.0:6.0; double C=b*b*np*V*var; (void)acc;
    if(model==2){ m2/=nm;m4/=nm;F1/=nm; double xi=0; if(m2/F1>1)xi=sqrt(m2/F1-1)/(2*sin(M_PI/L)); printf("%.4f  1-e %.6f(%.6f)  C %.3f  m2 %.5f  R4 %.4f  xi/L %.4f  tau_e %.0f\n",b,1-E,err,C,m2,m4/(m2*m2),xi/L,0.5*err*err*nm/(var>0?var:1)); }
    else { double f=0,l=0; int k=nm/5; for(int i=0;i<k;i++){f+=es[i];l+=es[nm-1-i];} printf("%.4f  1-e %.6f(%.6f)  C %.3f  first %.5f last %.5f\n",b,1-E,err,C,1-f/k,1-l/k); }
    fflush(stdout); }
  return 0; }
