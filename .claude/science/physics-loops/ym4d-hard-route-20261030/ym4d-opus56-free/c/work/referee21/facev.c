/* Own program for the FACE model (beta_L = infinity): SU(2) links U_2, U_3 at the sites (x,y), x in Z_L0 x Z_L1, y in Z_L2 x Z_L3, weight
     exp( bM * sum (1/2) tr U_i(x+e_mu,y) U_i(x,y)^+  +  bT * sum (1/2) tr U_23(x,y) ).
   Kennedy-Pendleton heat bath, optional overrelaxation sweeps, float32, loops written so that clang vectorizes over x (checkerboard in x).
   State can be saved and continued, so that single runs stay short.
   usage: facev L0 L1 L2 L3 bM bT start(hot|cold|file) nblocks blocksweeps nor seed savefile|-      prints one line per block: mean eM, sd, eT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#define RL 16
static uint32_t S[4][RL];
static uint64_t sm(uint64_t*z){uint64_t r=(*z+=0x9e3779b97f4a7c15ULL);r=(r^(r>>30))*0xbf58476d1ce4e5b9ULL;r=(r^(r>>27))*0x94d049bb133111ebULL;return r^(r>>31);}
static void seedr(uint64_t z){for(int i=0;i<RL;i++)for(int k=0;k<4;k++)S[k][i]=(uint32_t)(sm(&z)>>32)|(k==0);}
#define MH 64
static float RB[8][MH] __attribute__((aligned(64)));
static inline void rfill(float*o,int n){ /* n multiple of RL or smaller; xoshiro128+ in RL lanes, upper 24 bits */
  for(int b=0;b<n;b+=RL){uint32_t r[RL];for(int i=0;i<RL;i++){r[i]=S[0][i]+S[3][i];uint32_t t=S[1][i]<<9;S[2][i]^=S[0][i];S[3][i]^=S[1][i];S[1][i]^=S[2][i];S[0][i]^=S[3][i];S[2][i]^=t;S[3][i]=(S[3][i]<<11)|(S[3][i]>>21);}
    int m=n-b<RL?n-b:RL;for(int i=0;i<m;i++)o[b+i]=((float)(r[i]>>8)+0.5f)*(1.0f/16777216.0f);}}
static inline float mlog(float x){ /* natural logarithm for x in (0,1), cephes polynomial */
  union{float f;int32_t i;}u={x};int32_t e=((u.i>>23)&255)-126;u.i=(u.i&0x007fffff)|0x3f000000;float m=u.f;int32_t lt=m<0.70710678f;e-=lt;m=lt?m+m-1.0f:m-1.0f;float z=m*m;
  float y=7.0376836292e-2f;y=y*m-1.1514610310e-1f;y=y*m+1.1676998740e-1f;y=y*m-1.2420140846e-1f;y=y*m+1.4249322787e-1f;y=y*m-1.6668057665e-1f;y=y*m+2.0000714765e-1f;y=y*m-2.4999993993e-1f;y=y*m+3.3333331174e-1f;
  y=y*m*z;float fe=(float)e;y+=-2.12194440e-4f*fe;y+=-0.5f*z;return m+y+0.693359375f*fe;}
static inline void sc4(float a,float*s,float*c){ /* sin, cos on [-pi/4,pi/4] */float z=a*a;*s=((-1.9515295891e-4f*z+8.3321608736e-3f)*z-1.6666654611e-1f)*z*a+a;*c=((2.443315711809948e-5f*z-1.388731625493765e-3f)*z+4.166664568298827e-2f)*z*z-0.5f*z+1.0f;}
static int L0,L1,L2,L3,H,NY; static float*U; static double bM,bT;
/* U[((y*2+k)*2+par)*L1 + j][comp][col] */
static inline float*R(int y,int k,int par,int j){return U+(size_t)((((y*2+k)*2+par)*L1+j)*4)*H;}
static double tmp_acc=0,tmp_tot=0;
typedef float V4[4][MH];
static inline void ld(V4 a,const float*p){for(int c=0;c<4;c++)memcpy(a[c],p+c*H,sizeof(float)*H);}
static inline void ldshift(V4 a,const float*p,int s){ /* a[col]=p[(col+s) mod H] */for(int c=0;c<4;c++)for(int i=0;i<H;i++)a[c][i]=p[c*H+((i+s+H)&(H-1))];}
/* r = a*b , conj variants */
static inline void mulcc(V4 r,const V4 a,const V4 b,float ca,float cb){ /* imaginary parts multiplied by ca, cb */
  for(int i=0;i<H;i++){float a0=a[0][i],a1=ca*a[1][i],a2=ca*a[2][i],a3=ca*a[3][i],b0=b[0][i],b1=cb*b[1][i],b2=cb*b[2][i],b3=cb*b[3][i];
    r[0][i]=a0*b0-a1*b1-a2*b2-a3*b3;r[1][i]=a0*b1+a1*b0+a2*b3-a3*b2;r[2][i]=a0*b2-a1*b3+a2*b0+a3*b1;r[3][i]=a0*b3+a1*b2-a2*b1+a3*b0;}}
static int *yp[2],*ym[2];
static inline void force(V4 w,int y,int k,int par,int j){ /* w with weight exp((1/2) tr(U w)) */
  V4 a,b,c,t;int o=1-par;int s=(par+j)&1; /* i = 2 col + s */
  ld(a,R(y,k,o,(j+1)%L1));ld(b,R(y,k,o,(j+L1-1)%L1));float f=(float)bM;
  for(int m=0;m<4;m++)for(int i=0;i<H;i++)w[m][i]=a[m][i]+b[m][i];
  const float*row=R(y,k,o,j);ldshift(a,row,s?1:0);ldshift(b,row,s?0:-1);
  for(int m=0;m<4;m++)for(int i=0;i<H;i++)w[m][i]=f*(w[m][i]+a[m][i]+b[m][i]);
  for(int m=1;m<4;m++)for(int i=0;i<H;i++)w[m][i]=-w[m][i];
  if(bT>0){int q=1-k,ypi=yp[k][y],ypj=yp[q][y],ymj=ym[q][y],ypimj=ym[q][ypi];float g=(float)bT;
    ld(a,R(ypi,q,par,j));ld(b,R(ypj,k,par,j));mulcc(t,a,b,1,-1);ld(c,R(y,q,par,j));mulcc(a,t,c,1,-1);for(int m=0;m<4;m++)for(int i=0;i<H;i++)w[m][i]+=g*a[m][i];
    ld(a,R(ypimj,q,par,j));ld(b,R(ymj,k,par,j));mulcc(t,a,b,-1,-1);ld(c,R(ymj,q,par,j));mulcc(a,t,c,1,1);for(int m=0;m<4;m++)for(int i=0;i<H;i++)w[m][i]+=g*a[m][i];}}
static void sweep_hb(void){V4 w,v,h,r;float n[MH],d[MH];
  for(int y=0;y<NY;y++)for(int k=0;k<2;k++)for(int par=0;par<2;par++)for(int j=0;j<L1;j++){force(w,y,k,par,j);
    for(int m=0;m<6;m++)rfill(RB[m],H);int rej=0;unsigned char bad[MH];
    for(int i=0;i<H;i++){n[i]=sqrtf(w[0][i]*w[0][i]+w[1][i]*w[1][i]+w[2][i]*w[2][i]+w[3][i]*w[3][i])+1e-20f;
      float e1=-mlog(RB[0][i]),e2=-mlog(RB[2][i]);float q=2*RB[1][i];float fl=q>=1.0f?1.0f:0.0f;float sn,cs;sc4(1.57079632679f*(q-fl-0.5f),&sn,&cs);float c2=fl>0.5f?sn*sn:cs*cs;
      d[i]=(e1+c2*e2)/n[i];float rr=RB[3][i];bad[i]=!(rr*rr<=1.0f-0.5f*d[i]);}
    for(int i=0;i<H;i++)rej+=bad[i];tmp_tot+=H;tmp_acc+=H-rej;
    if(rej)for(int i=0;i<H;i++)while(bad[i]){float z[4];rfill(z,4);double e=-(log(z[0])+pow(cos(2*M_PI*z[1]),2)*log(z[2]))/n[i];if((double)z[3]*z[3]<=1-0.5*e){d[i]=(float)e;bad[i]=0;}}
    for(int i=0;i<H;i++){float x0=1.0f-d[i],r1=sqrtf(fmaxf(0.0f,d[i]*(2.0f-d[i])));float ct=2*RB[4][i]-1,st=sqrtf(fmaxf(0.0f,1-ct*ct));float q=4*RB[5][i];float fl=floorf(q);float sn,cs;sc4(1.57079632679f*(q-fl-0.5f),&sn,&cs);
      float cx=fl<0.5f?cs:fl<1.5f?-sn:fl<2.5f?-cs:sn,sx=fl<0.5f?sn:fl<1.5f?cs:fl<2.5f?-sn:-cs;
      v[0][i]=x0;v[1][i]=r1*st*cx;v[2][i]=r1*st*sx;v[3][i]=r1*ct;float g=1.0f/n[i];h[0][i]=w[0][i]*g;h[1][i]=w[1][i]*g;h[2][i]=w[2][i]*g;h[3][i]=w[3][i]*g;}
    mulcc(r,v,h,1,-1);float*o=R(y,k,par,j);
    for(int i=0;i<H;i++){float g=1.0f/sqrtf(r[0][i]*r[0][i]+r[1][i]*r[1][i]+r[2][i]*r[2][i]+r[3][i]*r[3][i]);r[0][i]*=g;r[1][i]*=g;r[2][i]*=g;r[3][i]*=g;}
    for(int m=0;m<4;m++)memcpy(o+m*H,r[m],sizeof(float)*H);}}
static void sweep_or(void){V4 w,u;
  for(int y=0;y<NY;y++)for(int k=0;k<2;k++)for(int par=0;par<2;par++)for(int j=0;j<L1;j++){force(w,y,k,par,j);float*o=R(y,k,par,j);ld(u,o);
    for(int i=0;i<H;i++){ /* reflect U in the direction conj(w): U -> 2 (U.h) h - U, h = conj(w)/|w| */
      float h0=w[0][i],h1=-w[1][i],h2=-w[2][i],h3=-w[3][i];float n2=h0*h0+h1*h1+h2*h2+h3*h3+1e-20f;float t=2*(u[0][i]*h0+u[1][i]*h1+u[2][i]*h2+u[3][i]*h3)/n2;
      float a=t*h0-u[0][i],b=t*h1-u[1][i],c=t*h2-u[2][i],d=t*h3-u[3][i];float g=1.5f-0.5f*(a*a+b*b+c*c+d*d);u[0][i]=a*g;u[1][i]=b*g;u[2][i]=c*g;u[3][i]=d*g;}
    for(int m=0;m<4;m++)memcpy(o+m*H,u[m],sizeof(float)*H);}}
static void energies(double*eM,double*eT){double A=0,T=0;V4 a,b,c,d,t,s;
  for(int y=0;y<NY;y++)for(int k=0;k<2;k++)for(int j=0;j<L1;j++){ /* bonds from parity 0 sites in all four directions = all bonds */
      ld(a,R(y,k,0,j));int sft=j&1;const float*row=R(y,k,1,j);float z=0;
      ld(b,R(y,k,1,(j+1)%L1));for(int m=0;m<4;m++)for(int i=0;i<H;i++)z+=a[m][i]*b[m][i];ld(b,R(y,k,1,(j+L1-1)%L1));for(int m=0;m<4;m++)for(int i=0;i<H;i++)z+=a[m][i]*b[m][i];
      ldshift(b,row,sft?1:0);for(int m=0;m<4;m++)for(int i=0;i<H;i++)z+=a[m][i]*b[m][i];ldshift(b,row,sft?0:-1);for(int m=0;m<4;m++)for(int i=0;i<H;i++)z+=a[m][i]*b[m][i];A+=z;}
  for(int y=0;y<NY;y++)for(int par=0;par<2;par++)for(int j=0;j<L1;j++){ld(a,R(y,0,par,j));ld(b,R(yp[0][y],1,par,j));ld(c,R(yp[1][y],0,par,j));ld(d,R(y,1,par,j));mulcc(t,a,b,1,1);mulcc(s,d,c,1,1);float z=0;for(int m=0;m<4;m++)for(int i=0;i<H;i++)z+=t[m][i]*s[m][i];T+=z;}
  double Vv=(double)L0*L1*NY;*eM=A/(4*Vv);*eT=T/Vv;}
int main(int c,char**v){if(c<13){fprintf(stderr,"usage\n");return 1;}
  L0=atoi(v[1]);L1=atoi(v[2]);L2=atoi(v[3]);L3=atoi(v[4]);bM=atof(v[5]);bT=atof(v[6]);const char*st=v[7];int nb=atoi(v[8]),bs=atoi(v[9]),nor=atoi(v[10]);seedr(strtoull(v[11],0,10));const char*sf=v[12];
  H=L0/2;NY=L2*L3;if(H>MH||(H&(H-1))){fprintf(stderr,"L0/2 must be a power of 2, at most %d\n",MH);return 1;}
  size_t nf=(size_t)NY*2*2*L1*4*H;U=aligned_alloc(64,nf*sizeof(float));for(int q=0;q<2;q++){yp[q]=malloc(sizeof(int)*NY);ym[q]=malloc(sizeof(int)*NY);}
  for(int b=0;b<L3;b++)for(int a=0;a<L2;a++){int y=b*L2+a;yp[0][y]=b*L2+(a+1)%L2;ym[0][y]=b*L2+(a+L2-1)%L2;yp[1][y]=((b+1)%L3)*L2+a;ym[1][y]=((b+L3-1)%L3)*L2+a;}
  if(!strcmp(st,"hot")||!strcmp(st,"cold")){for(int y=0;y<NY;y++)for(int k=0;k<2;k++)for(int p=0;p<2;p++)for(int j=0;j<L1;j++){float*o=R(y,k,p,j);for(int i=0;i<H;i++){float q[4]={1,0,0,0};
        if(st[0]=='h'){float z[4],n;do{rfill(z,4);n=0;for(int m=0;m<4;m++){z[m]=2*z[m]-1;n+=z[m]*z[m];}}while(n>1||n<1e-4f);for(int m=0;m<4;m++)q[m]=z[m]/sqrtf(n);}for(int m=0;m<4;m++)o[m*H+i]=q[m];}}}
  else{FILE*f=fopen(st,"rb");if(!f||fread(U,sizeof(float),nf,f)!=nf){fprintf(stderr,"cannot read %s\n",st);return 1;}fclose(f);}
  clock_t t0=clock();
  for(int b=0;b<nb;b++){double A=0,B=0,T=0;for(int t=0;t<bs;t++){sweep_hb();for(int k=0;k<nor;k++)sweep_or();double x,z;energies(&x,&z);A+=x;B+=x*x;T+=z;}A/=bs;B=B/bs-A*A;T/=bs;
    printf("face %dx%dx%dx%d bM=%.4f bT=%g %s block %d (%d sweeps, nor %d) eM=%.5f sd=%.5f eT=%.5f  [%.0f s]\n",L0,L1,L2,L3,bM,bT,st,b+1,bs,nor,A,sqrt(fmax(0,B)),T,(double)(clock()-t0)/CLOCKS_PER_SEC);fflush(stdout);}
  if(strcmp(sf,"-")){FILE*f=fopen(sf,"wb");fwrite(U,sizeof(float),nf,f);fclose(f);}
  fprintf(stderr,"acceptance %.4f\n",tmp_acc/tmp_tot);return 0;}
