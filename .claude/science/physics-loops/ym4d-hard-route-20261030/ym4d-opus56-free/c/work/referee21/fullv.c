/* Own program for the FULL theory with six finite couplings: SU(2) Wilson weight exp( sum_p b_p (1/2) tr U_p ), b = bL on (0,1), bM on the four mixed planes,
   bT on (2,3).  Kennedy-Pendleton heat bath + overrelaxation, float32, vectorized over the direction 0 (checkerboard in x = (x0,x1)).
   usage: fullv L0 L1 L2 L3 bL bM bT start(hot|cold|file) nblocks blocksweeps nor seed savefile|-     prints one line per block: eM, sd, eL, eT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#define RL 16
#define MH 64
static uint32_t S[4][RL];
static uint64_t sm(uint64_t*z){uint64_t r=(*z+=0x9e3779b97f4a7c15ULL);r=(r^(r>>30))*0xbf58476d1ce4e5b9ULL;r=(r^(r>>27))*0x94d049bb133111ebULL;return r^(r>>31);}
static void seedr(uint64_t z){for(int i=0;i<RL;i++)for(int k=0;k<4;k++)S[k][i]=(uint32_t)(sm(&z)>>32)|(k==0);}
static float RB[8][MH] __attribute__((aligned(64)));
static inline void rfill(float*o,int n){for(int b=0;b<n;b+=RL){uint32_t r[RL];for(int i=0;i<RL;i++){r[i]=S[0][i]+S[3][i];uint32_t t=S[1][i]<<9;S[2][i]^=S[0][i];S[3][i]^=S[1][i];S[1][i]^=S[2][i];S[0][i]^=S[3][i];S[2][i]^=t;S[3][i]=(S[3][i]<<11)|(S[3][i]>>21);}
    int m=n-b<RL?n-b:RL;for(int i=0;i<m;i++)o[b+i]=((float)(r[i]>>8)+0.5f)*(1.0f/16777216.0f);}}
static inline float mlog(float x){union{float f;int32_t i;}u={x};int32_t e=((u.i>>23)&255)-126;u.i=(u.i&0x007fffff)|0x3f000000;float m=u.f;int32_t lt=m<0.70710678f;e-=lt;m=lt?m+m-1.0f:m-1.0f;float z=m*m;
  float y=7.0376836292e-2f;y=y*m-1.1514610310e-1f;y=y*m+1.1676998740e-1f;y=y*m-1.2420140846e-1f;y=y*m+1.4249322787e-1f;y=y*m-1.6668057665e-1f;y=y*m+2.0000714765e-1f;y=y*m-2.4999993993e-1f;y=y*m+3.3333331174e-1f;
  y=y*m*z;float fe=(float)e;y+=-2.12194440e-4f*fe;y+=-0.5f*z;return m+y+0.693359375f*fe;}
static inline void sc4(float a,float*s,float*c){float z=a*a;*s=((-1.9515295891e-4f*z+8.3321608736e-3f)*z-1.6666654611e-1f)*z*a+a;*c=((2.443315711809948e-5f*z-1.388731625493765e-3f)*z+4.166664568298827e-2f)*z*z-0.5f*z+1.0f;}
static int L0,L1,L2,L3,H,NY;static float*U;static double B[4][4];static int *yp[2],*ym[2];
static inline float*R(int y,int mu,int par,int j){return U+(size_t)((((y*4+mu)*2+par)*L1+j)*4)*H;}
typedef float V4[4][MH];
/* links of direction mu at (x+d, y') for the base sites x of parity P in row j */
static inline void get(V4 a,int mu,int y,int P,int j,int di,int dj){int s=(P+j)&1,pp=(P+di+dj)&1,jj=(j+dj+L1)%L1,sh=(s+di)>=0?(s+di)>>1:-1;const float*p=R(y,mu,pp,jj);
  if(sh==0){for(int c=0;c<4;c++)memcpy(a[c],p+c*H,sizeof(float)*H);}
  else if(sh==1){for(int c=0;c<4;c++){memcpy(a[c],p+c*H+1,sizeof(float)*(H-1));a[c][H-1]=p[c*H];}}
  else{for(int c=0;c<4;c++){memcpy(a[c]+1,p+c*H,sizeof(float)*(H-1));a[c][0]=p[c*H+H-1];}}}
static inline void mulcc(V4 r,const V4 a,const V4 b,float ca,float cb){for(int i=0;i<H;i++){float a0=a[0][i],a1=ca*a[1][i],a2=ca*a[2][i],a3=ca*a[3][i],b0=b[0][i],b1=cb*b[1][i],b2=cb*b[2][i],b3=cb*b[3][i];
    r[0][i]=a0*b0-a1*b1-a2*b2-a3*b3;r[1][i]=a0*b1+a1*b0+a2*b3-a3*b2;r[2][i]=a0*b2-a1*b3+a2*b0+a3*b1;r[3][i]=a0*b3+a1*b2-a2*b1+a3*b0;}}
typedef struct{int di,dj,y;}D; static inline D sh(D d,int m,int s){if(m==0)d.di+=s;else if(m==1)d.dj+=s;else d.y=s>0?yp[m-2][d.y]:ym[m-2][d.y];return d;}
static inline void g2(V4 a,int mu,D d,int P,int j){get(a,mu,d.y,P,j,d.di,d.dj);}
static inline void force(V4 w,int y,int mu,int P,int j){V4 a,b,c,t;memset(w,0,sizeof(V4));D o={0,0,y};
  for(int nu=0;nu<4;nu++)if(nu!=mu&&B[mu][nu]!=0){float g=(float)B[mu][nu];
    g2(a,nu,sh(o,mu,1),P,j);g2(b,mu,sh(o,nu,1),P,j);mulcc(t,a,b,1,-1);g2(c,nu,o,P,j);mulcc(a,t,c,1,-1);for(int m=0;m<4;m++)for(int i=0;i<H;i++)w[m][i]+=g*a[m][i];
    D dn=sh(o,nu,-1);g2(a,nu,sh(dn,mu,1),P,j);g2(b,mu,dn,P,j);mulcc(t,a,b,-1,-1);g2(c,nu,dn,P,j);mulcc(a,t,c,1,1);for(int m=0;m<4;m++)for(int i=0;i<H;i++)w[m][i]+=g*a[m][i];}}
static void sweep_hb(void){V4 w,v,h,r;float n[MH],d[MH];
  for(int mu=0;mu<4;mu++)for(int y=0;y<NY;y++)for(int P=0;P<2;P++)for(int j=0;j<L1;j++){force(w,y,mu,P,j);
    for(int m=0;m<6;m++)rfill(RB[m],H);int rej=0;unsigned char bad[MH];
    for(int i=0;i<H;i++){n[i]=sqrtf(w[0][i]*w[0][i]+w[1][i]*w[1][i]+w[2][i]*w[2][i]+w[3][i]*w[3][i])+1e-20f;
      float e1=-mlog(RB[0][i]),e2=-mlog(RB[2][i]);float q=2*RB[1][i];float fl=q>=1.0f?1.0f:0.0f;float sn,cs;sc4(1.57079632679f*(q-fl-0.5f),&sn,&cs);float c2=fl>0.5f?sn*sn:cs*cs;
      d[i]=(e1+c2*e2)/n[i];float rr=RB[3][i];bad[i]=!(rr*rr<=1.0f-0.5f*d[i]);}
    for(int i=0;i<H;i++)rej+=bad[i];
    if(rej)for(int i=0;i<H;i++)while(bad[i]){float z[4];rfill(z,4);double e=-(log(z[0])+pow(cos(2*M_PI*z[1]),2)*log(z[2]))/n[i];if((double)z[3]*z[3]<=1-0.5*e){d[i]=(float)e;bad[i]=0;}}
    for(int i=0;i<H;i++){float x0=1.0f-d[i],r1=sqrtf(fmaxf(0.0f,d[i]*(2.0f-d[i])));float ct=2*RB[4][i]-1,st=sqrtf(fmaxf(0.0f,1-ct*ct));float q=4*RB[5][i];float fl=floorf(q);float sn,cs;sc4(1.57079632679f*(q-fl-0.5f),&sn,&cs);
      float cx=fl<0.5f?cs:fl<1.5f?-sn:fl<2.5f?-cs:sn,sx=fl<0.5f?sn:fl<1.5f?cs:fl<2.5f?-sn:-cs;
      v[0][i]=x0;v[1][i]=r1*st*cx;v[2][i]=r1*st*sx;v[3][i]=r1*ct;float g=1.0f/n[i];h[0][i]=w[0][i]*g;h[1][i]=w[1][i]*g;h[2][i]=w[2][i]*g;h[3][i]=w[3][i]*g;}
    mulcc(r,v,h,1,-1);float*o=R(y,mu,P,j);
    for(int i=0;i<H;i++){float g=1.0f/sqrtf(r[0][i]*r[0][i]+r[1][i]*r[1][i]+r[2][i]*r[2][i]+r[3][i]*r[3][i]);r[0][i]*=g;r[1][i]*=g;r[2][i]*=g;r[3][i]*=g;}
    for(int m=0;m<4;m++)memcpy(o+m*H,r[m],sizeof(float)*H);}}
static void sweep_or(void){V4 w,u;for(int mu=0;mu<4;mu++)for(int y=0;y<NY;y++)for(int P=0;P<2;P++)for(int j=0;j<L1;j++){force(w,y,mu,P,j);float*o=R(y,mu,P,j);for(int m=0;m<4;m++)memcpy(u[m],o+m*H,sizeof(float)*H);
    for(int i=0;i<H;i++){float h0=w[0][i],h1=-w[1][i],h2=-w[2][i],h3=-w[3][i];float n2=h0*h0+h1*h1+h2*h2+h3*h3+1e-20f;float t=2*(u[0][i]*h0+u[1][i]*h1+u[2][i]*h2+u[3][i]*h3)/n2;
      float a=t*h0-u[0][i],b=t*h1-u[1][i],c=t*h2-u[2][i],d=t*h3-u[3][i];float g=1.5f-0.5f*(a*a+b*b+c*c+d*d);u[0][i]=a*g;u[1][i]=b*g;u[2][i]=c*g;u[3][i]=d*g;}
    for(int m=0;m<4;m++)memcpy(o+m*H,u[m],sizeof(float)*H);}}
static void energies(double*e){double E[3]={0,0,0};V4 a,b,c,d,t,s;for(int y=0;y<NY;y++)for(int P=0;P<2;P++)for(int j=0;j<L1;j++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){D o={0,0,y};
      g2(a,m,o,P,j);g2(b,n,sh(o,m,1),P,j);g2(c,m,sh(o,n,1),P,j);g2(d,n,o,P,j);mulcc(t,a,b,1,1);mulcc(s,d,c,1,1);float z=0;for(int k=0;k<4;k++)for(int i=0;i<H;i++)z+=t[k][i]*s[k][i];E[(m==0&&n==1)?0:(m==2)?2:1]+=z;}
  double V=(double)L0*L1*NY;e[0]=E[0]/V;e[1]=E[1]/(4*V);e[2]=E[2]/V;}
int main(int c,char**v){if(c<14){fprintf(stderr,"usage\n");return 1;}
  L0=atoi(v[1]);L1=atoi(v[2]);L2=atoi(v[3]);L3=atoi(v[4]);double bL=atof(v[5]),bM=atof(v[6]),bT=atof(v[7]);const char*st=v[8];int nb=atoi(v[9]),bs=atoi(v[10]),nor=atoi(v[11]);seedr(strtoull(v[12],0,10));const char*sf=v[13];
  for(int m=0;m<4;m++)for(int n=0;n<4;n++)B[m][n]=bM;B[0][1]=B[1][0]=bL;B[2][3]=B[3][2]=bT;
  H=L0/2;NY=L2*L3;if(H>MH)return 1;size_t nf=(size_t)NY*4*2*L1*4*H;U=aligned_alloc(64,(nf*sizeof(float)+63)/64*64);for(int q=0;q<2;q++){yp[q]=malloc(sizeof(int)*NY);ym[q]=malloc(sizeof(int)*NY);}
  for(int b=0;b<L3;b++)for(int a=0;a<L2;a++){int y=b*L2+a;yp[0][y]=b*L2+(a+1)%L2;ym[0][y]=b*L2+(a+L2-1)%L2;yp[1][y]=((b+1)%L3)*L2+a;ym[1][y]=((b+L3-1)%L3)*L2+a;}
  if(!strcmp(st,"hot")||!strcmp(st,"cold")){for(int y=0;y<NY;y++)for(int k=0;k<4;k++)for(int p=0;p<2;p++)for(int j=0;j<L1;j++){float*o=R(y,k,p,j);for(int i=0;i<H;i++){float q[4]={1,0,0,0};
        if(st[0]=='h'){float z[4],n;do{rfill(z,4);n=0;for(int m=0;m<4;m++){z[m]=2*z[m]-1;n+=z[m]*z[m];}}while(n>1||n<1e-4f);for(int m=0;m<4;m++)q[m]=z[m]/sqrtf(n);}for(int m=0;m<4;m++)o[m*H+i]=q[m];}}}
  else{FILE*f=fopen(st,"rb");if(!f||fread(U,sizeof(float),nf,f)!=nf){fprintf(stderr,"cannot read %s\n",st);return 1;}fclose(f);}
  clock_t t0=clock();
  for(int b=0;b<nb;b++){double A=0,Q=0,X=0,T=0;for(int t=0;t<bs;t++){sweep_hb();for(int k=0;k<nor;k++)sweep_or();double e[3];energies(e);X+=e[0];A+=e[1];Q+=e[1]*e[1];T+=e[2];}A/=bs;Q=Q/bs-A*A;
    printf("full %dx%dx%dx%d bL=%g bM=%.4f bT=%g %s block %d (%d sweeps, nor %d) eM=%.5f sd=%.5f eL=%.5f eT=%.5f  [%.0f s]\n",L0,L1,L2,L3,bL,bM,bT,st,b+1,bs,nor,A,sqrt(fmax(0,Q)),X/bs,T/bs,(double)(clock()-t0)/CLOCKS_PER_SEC);fflush(stdout);}
  if(strcmp(sf,"-")){FILE*f=fopen(sf,"wb");fwrite(U,sizeof(float),nf,f);fclose(f);}return 0;}
