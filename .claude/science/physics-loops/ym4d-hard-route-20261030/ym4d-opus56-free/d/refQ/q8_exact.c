/* Independent exact test of (5.11), (5.12) and Proposition 7.4 on an interacting model:
   gauge group Q8 in SU(2) (contains -1), thin side n = 1, base M3 x M4, twist n12 = 1 always.
   Only positivity and the flips are used in the proof of Prop. 7.4, so it must hold for this group too.
   Frame 3, cross-section M4 = 1, 2 : all eigenvalues in the 8 sectors of (C1,C2,C).
   Frame 4, cross-section M3 = 1, 2 with the twist g = (a,b) in the slices : traces, to test (5.11).
   Prop 7.4 with M = 1: hypothesis Phi_+(1) <= 1/50, conclusion at M4 = 2 (exact spectrum).            */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define G 8
static int mulT[G][G], invT[G], neg[G]; static double re[G];
static double q[G][4];
static int find(double*x){for(int i=0;i<G;i++){double d=0;for(int k=0;k<4;k++)d+=fabs(x[k]-q[i][k]);if(d<1e-9)return i;}return -1;}
static void setup(void){
  int n=0; for(int k=0;k<4;k++)for(int s=1;s>=-1;s-=2){for(int j=0;j<4;j++)q[n][j]=0;q[n][k]=s;n++;}
  for(int i=0;i<G;i++)for(int j=0;j<G;j++){double*a=q[i],*b=q[j],c[4]={a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
     a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]};mulT[i][j]=find(c);}
  for(int i=0;i<G;i++){re[i]=q[i][0];for(int j=0;j<G;j++)if(mulT[i][j]==0)invT[i]=j;double m[4];for(int k=0;k<4;k++)m[k]=-q[i][k];neg[i]=find(m);}
}
static inline int m3(int a,int b,int c){return mulT[mulT[a][b]][c];}
static double beta;
/* a slice of L sites; site state s = a + 8 b + 64 c, c = link to the next site.
   sa, sb = signs of the (thin, base) plaquettes that cross the last link (twist g in frame 4; +1 in frame 3) */
static double Vslice(int L,const int*s,int sa,int sb){
  double v=0;
  for(int x=0;x<L;x++){int a=s[x]&7,b=(s[x]>>3)&7,c=s[x]>>6;int y=(x+1)%L;int a2=s[y]&7,b2=(s[y]>>3)&7;
    int comm=mulT[mulT[a][b]][mulT[invT[a]][invT[b]]];
    v+=1+re[comm];
    double ea=(x==L-1)?sa:1,eb=(x==L-1)?sb:1;
    v+=1-ea*re[m3(mulT[a][c],invT[a2],invT[c])];
    v+=1-eb*re[m3(mulT[b][c],invT[b2],invT[c])];}
  return v;}
/* symmetric eigenvalues: Householder + QL (eigenvalues only) */
static void tred(double*a,int n,double*d,double*e){
  for(int i=n-1;i>0;i--){int l=i-1;double h=0,scale=0;
    if(l>0){for(int k=0;k<=l;k++)scale+=fabs(a[i*(long)n+k]);
      if(scale==0)e[i]=a[i*(long)n+l];
      else{for(int k=0;k<=l;k++){a[i*(long)n+k]/=scale;h+=a[i*(long)n+k]*a[i*(long)n+k];}
        double f=a[i*(long)n+l];double g=f>=0?-sqrt(h):sqrt(h);e[i]=scale*g;h-=f*g;a[i*(long)n+l]=f-g;f=0;
        for(int j=0;j<=l;j++){g=0;for(int k=0;k<=j;k++)g+=a[j*(long)n+k]*a[i*(long)n+k];for(int k=j+1;k<=l;k++)g+=a[k*(long)n+j]*a[i*(long)n+k];e[j]=g/h;f+=e[j]*a[i*(long)n+j];}
        double hh=f/(h+h);
        for(int j=0;j<=l;j++){f=a[i*(long)n+j];e[j]=g=e[j]-hh*f;for(int k=0;k<=j;k++)a[j*(long)n+k]-=(f*e[k]+g*a[i*(long)n+k]);}}}
    else e[i]=a[i*(long)n+l];
    d[i]=h;}
  e[0]=0;for(int i=0;i<n;i++)d[i]=a[i*(long)n+i];}
static void tqli(double*d,double*e,int n){
  for(int i=1;i<n;i++)e[i-1]=e[i];e[n-1]=0;
  for(int l=0;l<n;l++){int iter=0,m;do{for(m=l;m<n-1;m++){double dd=fabs(d[m])+fabs(d[m+1]);if(fabs(e[m])<=1e-17*dd||fabs(e[m])<1e-300)break;}
    if(m!=l){if(iter++==200)break;double g=(d[l+1]-d[l])/(2*e[l]);double r=hypot(g,1);g=d[m]-d[l]+e[l]/(g+(g>=0?fabs(r):-fabs(r)));double s=1,c=1,p=0;int i;
      for(i=m-1;i>=l;i--){double f=s*e[i],b=c*e[i];e[i+1]=(r=hypot(f,g));if(r==0){d[i+1]-=p;e[m]=0;break;}s=f/r;c=g/r;g=d[i+1]-p;r=(d[i]-g)*s+2*c*b;d[i+1]=g+(p=s*r);g=c*r-b;}
      if(r==0&&i>=l)continue;d[l]-=p;e[l]=g;e[m]=0;}}while(m!=l);}}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?1:x>y?-1:0;}
static double (*k3)[512];
static void mkkernel(void){static double kk[G][G];for(int i=0;i<G;i++)for(int j=0;j<G;j++)kk[i][j]=exp(-beta*(1-re[mulT[i][invT[j]]]))/8.0;
  for(int s=0;s<512;s++)for(int t=0;t<512;t++)k3[s][t]=kk[s&7][t&7]*kk[(s>>3)&7][(t>>3)&7]*kk[s>>6][t>>6];}
/* gauge action on site states */
static int gact(int L,int*s,const int*h,int*o){for(int x=0;x<L;x++){int a=s[x]&7,b=(s[x]>>3)&7,c=s[x]>>6;int y=(x+1)%L;
   a=m3(h[x],a,invT[h[x]]);b=m3(h[x],b,invT[h[x]]);c=m3(h[x],c,invT[h[y]]);o[x]=a|(b<<3)|(c<<6);}return 0;}
static void flip(int L,int f,const int*s,int*o){ /* bit0: C1 (a->-a everywhere), bit1: C2, bit2: C (last c) */
  for(int x=0;x<L;x++){int a=s[x]&7,b=(s[x]>>3)&7,c=s[x]>>6;if(f&1)a=neg[a];if(f&2)b=neg[b];if((f&4)&&x==L-1)c=neg[c];o[x]=a|(b<<3)|(c<<6);}}
/* eigenvalues of the slice operator with cross-section L (1 or 2) and slice twist signs sa, sb, in the 8 sectors */
static int spectrum(int L,int sa,int sb,double**ev,int*nev){
  long NS=1;for(int i=0;i<L;i++)NS*=512;
  int*orb=malloc(NS*sizeof(int));for(long i=0;i<NS;i++)orb[i]=-1;
  long Ng=1;for(int i=0;i<L;i++)Ng*=G;
  int cap=20000,no=0;long*rep=malloc(cap*sizeof(long));
  /* f_chi(u') for u' = e.u_O : sum over e with e u = u' of chi(e): store for every u' and every flip f the count */
  unsigned char (*cnt)[8]=calloc(NS,8);
  for(long i=0;i<NS;i++)if(orb[i]<0){rep[no]=i;int s[2]={i%512,i/512};
    for(int f=0;f<8;f++){int s1[2];flip(L,f,s,s1);
      for(long g=0;g<Ng;g++){int h[2]={g%G,g/G};int o[2]={0,0};gact(L,s1,h,o);long j=o[0]+(L==2?512L*o[1]:0);orb[j]=no;cnt[j][f]++;}}
    no++;}
  double*D=malloc(NS*sizeof(double));
  for(long i=0;i<NS;i++){int s[2]={i%512,i/512};D[i]=exp(-0.5*beta*Vslice(L,s,sa,sb));}
  for(int chi=0;chi<8;chi++){
    double*val=malloc(NS*sizeof(double));double*nrm=calloc(no,sizeof(double));
    for(long i=0;i<NS;i++){double v=0;for(int f=0;f<8;f++){int sg=__builtin_popcount(f&chi)&1;v+=(sg?-1:1)*(double)cnt[i][f];}val[i]=v;nrm[orb[i]]+=v*v;}
    int*idx=malloc(no*sizeof(int));int n=0;for(int o=0;o<no;o++)idx[o]=(nrm[o]>1e-9)?n++:-1;
    double*A=calloc((long)n*n,sizeof(double));double*row=malloc(n*sizeof(double));
    for(int o=0;o<no;o++)if(idx[o]>=0){int s[2]={rep[o]%512,rep[o]/512};memset(row,0,n*sizeof(double));
      if(L==1){for(int t=0;t<512;t++)if(idx[orb[t]]>=0)row[idx[orb[t]]]+=k3[s[0]][t]*val[t]*D[t];}
      else for(int t1=0;t1<512;t1++){double kk=k3[s[1]][t1];const double*k0=k3[s[0]];for(int t0=0;t0<512;t0++){long t=t0+512L*t1;int j=idx[orb[t]];if(j>=0)row[j]+=kk*k0[t0]*val[t]*D[t];}}
      for(int p=0;p<no;p++)if(idx[p]>=0)A[(long)idx[o]*n+idx[p]]=D[rep[o]]*row[idx[p]]*(8.0*Ng)/sqrt(nrm[o]*nrm[p])*((val[rep[o]]>0)?1:-1);
    }
    /* <f_O,K f_O'>/(|f_O||f_O'|) = |E| (K f_O')(u_O) / norms, up to the sign of val at the representative = +|stab| > 0 */
    double as=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)as=fmax(as,fabs(A[(long)i*n+j]-A[(long)j*n+i]));
    if(as>1e-12)printf("   asymmetry %g in sector %d\n",as,chi);
    double*d=malloc(n*sizeof(double)),*e=malloc(n*sizeof(double));tred(A,n,d,e);tqli(d,e,n);qsort(d,n,sizeof(double),cmp);
    ev[chi]=d;nev[chi]=n;free(e);free(A);free(row);free(val);free(nrm);free(idx);
  }
  free(orb);free(rep);free(cnt);free(D);return 0;}
static double tr(double*d,int n,int p){double s=0;for(int i=n-1;i>=0;i--)s+=pow(fabs(d[i]),p)*((d[i]<0&&(p&1))?-1:1);return s;}
int main(int argc,char**argv){
  setup();k3=malloc(512*512*sizeof(double));
  double betas[]={0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4,0.5};
  int nb=sizeof(betas)/sizeof(double);
  for(int ib=0;ib<nb;ib++){beta=betas[ib];mkkernel();
    double*e1[8],*e2[8];int n1[8],n2[8];spectrum(1,1,1,e1,n1);spectrum(2,1,1,e2,n2);
    /* Z^{g,k}(M3,M4) in frame 3; sector chi bits: 1 = odd under C1, 2 = odd under C2, 4 = odd under C */
    double Z[4][2][5][3];
    for(int g=0;g<4;g++)for(int k=0;k<2;k++)for(int M3=1;M3<=4;M3++)for(int M4=1;M4<=2;M4++){double z=0;int f=g|(k<<2);
      for(int c=0;c<8;c++){double t=tr(M4==1?e1[c]:e2[c],M4==1?n1[c]:n2[c],M3);z+=((__builtin_popcount(f&c)&1)?-1:1)*t;}Z[g][k][M3][M4]=z;}
    /* frame 4: cross-section M3 with the twist g in the slice */
    double worst=0;
    for(int g=0;g<4;g++){for(int M3=1;M3<=2;M3++){double*f4[8];int nf[8];spectrum(M3,(g&1)?-1:1,(g&2)?-1:1,f4,nf);
        for(int k=0;k<2;k++)for(int M4=1;M4<=2;M4++){double z=0;for(int c=0;c<8;c++)z+=((k&&(c&4))?-1:1)*tr(f4[c],nf[c],M4);
          worst=fmax(worst,fabs(z/Z[g][k][M3][M4]-1));}
        for(int c=0;c<8;c++)free(f4[c]);}}
    double Zp[4][5][3];for(int g=0;g<4;g++)for(int a=1;a<=4;a++)for(int b=1;b<=2;b++)Zp[g][a][b]=0.5*(Z[g][0][a][b]+Z[g][1][a][b]);
    double Phi=4*log(Zp[0][1][1])-log(Zp[0][2][2]);double th=13*Phi;
    double l1=e2[0][0];double N=0;for(int i=n2[0]-1;i>=1;i--)N+=e2[0][i]/l1;
    double Kc[4]={0};for(int c=1;c<4;c++)for(int i=n2[c]-1;i>=0;i--)Kc[c]+=e2[c][i]/l1;
    double av=0,av2=0;for(int g=0;g<4;g++){double y=Zp[g][1][2]/l1;av+=y/4;av2+=y*y/4;}
    double u=fmax(th*th,16*N);
    double chg=0;for(int c=1;c<4;c++)chg=fmax(chg,e2[c][0]/l1);
    double foi=e2[4][0]/l1;
    printf("beta %.2f  frames agree to %.1e | Phi_+(1) %.3e theta %.3e | N(1,2) %.3e sumK %.3e | (5.12): %.1e %.1e | u %.3e  lam2/lam1 neutral %.3e charged %.3e (flip-odd neutral %.3e) %s\n",
      beta,worst,Phi,th,N,Kc[1]+Kc[2]+Kc[3],av-1-N,av2-(1+N)*(1+N)-Kc[1]*Kc[1]-Kc[2]*Kc[2]-Kc[3]*Kc[3],u,e2[0][1]/l1,chg,foi,
      Phi<=0.02?(e2[0][1]/l1<=u?"Prop 7.4 OK":"*** VIOLATED ***"):"(hypothesis not satisfied)");
    /* one step: N(M3,2M4) with the constants: 1+N(1,2) <= r((1+N(1,1)..) is the k=-1 analogue; check the general inequality */
    double la=e1[0][0];double N11=0;for(int i=1;i<n1[0];i++)N11+=e1[0][i]/la;double K2=0;for(int c=1;c<4;c++){double t=0;for(int i=0;i<n1[c];i++)t+=e1[c][i]/la;K2+=t*t;}
    double r=la*la/l1;printf("      doubling in direction 4 : 1+N(1,2) = %.8f <= r((1+N(1,1))^2+sum K^2) = %.8f  %s\n",1+N,r*((1+N11)*(1+N11)+K2),1+N<=r*((1+N11)*(1+N11)+K2)*(1+1e-12)?"ok":"VIOLATED");
    fflush(stdout);
    for(int c=0;c<8;c++){free(e1[c]);free(e2[c]);}
  }
  return 0;}
