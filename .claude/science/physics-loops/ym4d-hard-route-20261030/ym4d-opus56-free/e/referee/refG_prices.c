/* Independent enumeration of the code C (Eulerian subgraphs of K3xK3xK3 with an even number of links in every direction)
   up to KMAX links, and evaluation of the prices (2004)-(2007) of transfer.md, written from the text (not from the Lean files). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 M;
static int EV[81][2], ED[81], inc[27][6], onb[27][6], eid[27][27];
static int KMAX=10;
/* hash set */
static M *H; static size_t HS; static size_t HN=0;
static int ins(M m){ uint64_t h=(uint64_t)(m)*0x9E3779B97F4A7C15ull ^ (uint64_t)(m>>64)*0xC2B2AE3D27D4EB4Full; h^=h>>29; size_t i=h&(HS-1);
  while(H[i]){ if(H[i]==m) return 0; i=(i+1)&(HS-1);} H[i]=m; HN++; if(HN*10>HS*7){fprintf(stderr,"hash full\n");exit(1);} return 1;}
static uint64_t calls=0;
static void rec(M used,int len,int start,int cur,int emin);
static void closed(M used,int len,int emin){ if(!ins(used)) {/* graph seen: its continuations depend on emin too, so continue anyway */}
  /* start another trail with an edge > emin */
  for(int e=emin+1;e<81;e++) if(!(used>>e&1) && len+3<=KMAX) rec(used|((M)1<<e),len+1,EV[e][0],EV[e][1],e); }
static void rec(M used,int len,int start,int cur,int emin){ calls++;
  if(cur==start){ closed(used,len,emin); return; }
  if(len>=KMAX) return;
  for(int j=0;j<6;j++){int e=inc[cur][j]; if(e<=emin||(used>>e&1)) continue; rec(used|((M)1<<e),len+1,start,onb[cur][j],emin);} }
static double u=0.2064,q=0.04261,R=4.01,w=0.02881;
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){
  if(argc>1)KMAX=atoi(argv[1]);
  HS=(size_t)1<<(KMAX>=12?25:22); H=calloc(HS,sizeof(M)); if(!H){puts("mem");return 1;}
  int ne=0; memset(eid,-1,sizeof eid); int cnt[27]={0}; int p3[3]={1,3,9};
  for(int i=0;i<3;i++)for(int v=0;v<27;v++){int t=(v/p3[i])%3; for(int s=t+1;s<3;s++){int z=v+(s-t)*p3[i]; EV[ne][0]=v;EV[ne][1]=z;ED[ne]=i;eid[v][z]=eid[z][v]=ne;
     inc[v][cnt[v]]=ne;onb[v][cnt[v]++]=z;inc[z][cnt[z]]=ne;onb[z][cnt[z]++]=v;ne++;}}
  if(ne!=81){puts("edges");return 1;}
  closed(0,0,-1);
  long N[40]={0},EU[40]={0}; double S2[40]={0},Fmax[40]={0}; double Fsq[40]={0}; int rmax[40]={0};
  double Fsquare=0; int emaxk[40]={0}; double emax=0;
  static double *all; 
  for(size_t h=0;h<HS;h++) if(H[h]){ M m=H[h]; int k=0,dc[3]={0},dg[27]={0}; for(int e=0;e<81;e++)if(m>>e&1){k++;dc[ED[e]]++;dg[EV[e][0]]++;dg[EV[e][1]]++;}
    if(k==0)continue; EU[k]++; if((dc[0]|dc[1]|dc[2])&1)continue; N[k]++;
    int v=0; int comp[27]; for(int x=0;x<27;x++){comp[x]=dg[x]?x:-1; if(dg[x])v++;}
    /* components */ int ch=1; while(ch){ch=0;for(int e=0;e<81;e++)if(m>>e&1){int a=comp[EV[e][0]],b=comp[EV[e][1]];if(a!=b){int l=a<b?a:b,g=a<b?b:a;for(int x=0;x<27;x++)if(comp[x]==g)comp[x]=l;ch=1;}}}
    int p=0; for(int x=0;x<27;x++) if(comp[x]==x)p++;
    int r=k-v+p, hh=k-v; if(r>rmax[k])rmax[k]=r;
    /* walks in the complement */
    long P1=0,O1=0,P2=0,O2=0,Nw[7]={0};
    for(int s=0;s<27;s++) if(dg[s]){
      /* state: directed edges (a->b) ; count walks */
      static long cur[27][6],nx[27][6]; memset(cur,0,sizeof cur);
      for(int j=0;j<6;j++) if(!(m>>inc[s][j]&1)){ cur[s][j]=1; int t=onb[s][j]; if(dg[t]){ if(comp[t]==comp[s])P1++; else O1++; } }
      for(int L=2;L<=6;L++){ memset(nx,0,sizeof nx);
        for(int a=0;a<27;a++)for(int j=0;j<6;j++)if(cur[a][j]){int b=onb[a][j]; for(int i=0;i<6;i++){ if(m>>inc[b][i]&1)continue; if(onb[b][i]==a)continue; nx[b][i]+=cur[a][j]; }}
        memcpy(cur,nx,sizeof nx);
        for(int a=0;a<27;a++)for(int j=0;j<6;j++)if(cur[a][j]){int t=onb[a][j]; if(dg[t]){ if(L==2){ if(comp[t]==comp[s])P2+=cur[a][j]; else O2+=cur[a][j]; } else Nw[L]+=cur[a][j]; }} }
    }
    P1/=2;O1/=2;P2/=2;O2/=2; double Np[7]; for(int L=3;L<=6;L++)Np[L]=Nw[L]/2.0; if(k==4)Np[3]-=4;
    double A=hh==0?1.217:hh==1?1.263:1.307, J=hh==0?1.106:hh==1?1.190:1.275;
    double fs=pow(1.00011,27-v)*pow(1.00171,v)*pow(1.008,hh); double y=A*q;
    double tau=R*(27*pow(y,3)+81*pow(y,4)+324*pow(y,5)+1147.5*pow(y,6)+5508*pow(y,7)+26365.5*pow(y,8)+108405*pow(y,9)+81*pow(5,8)*pow(y,10)/(10*(1-5*y)));
    double x=A*y*P1,z=A*y*O1,X=A*y*y*P2,Z=A*y*y*O2,Lt=8*v*pow(5,5)*A*pow(y,7)/(1-5*y);
    double e=tau+Lt+x+z+X+Z; for(int L=3;L<=6;L++)e+=A*Np[L]*pow(y,L);
    double G=exp(e)-(z+Z)*(1+x+X+tau); double T=27*R*pow(y,3),U=A*pow(y,3)*Np[3];
    double Gk,W=0; int two=1<<r;
    if(k==4){Gk=G-1-X-U-T; W=2*fs*pow(u,10)*pow(J,4)*Np[3];}
    else if(k==6){Gk=G-1-x-X-(x*x+z*z)/2-T+q*q*(P2*pow(J,3)+(P1*(P1-1)/2.0+O1*(O1-1)/2.0)*pow(J,4))+27*R*pow(q*J,3); W=2*(0.0012*pow(u,6)*(r==2)+0.121*pow(u,8)*P1);}
    else if(k==8){Gk=G-1-x+q*P1*J*J; W=2*0.121*pow(u,8)*(r==2);}
    else if(k==10){Gk=G-2.0/two;}
    else Gk=G;
    double Fc=two*pow(u,k)*fs*Gk+W;
    if(e>emax)emax=e;
    S2[k]+=Fc*Fc; if(Fc>Fmax[k])Fmax[k]=Fc; if(k==4)Fsquare=Fc;
    if(k==4&&N[4]==1)printf("square: v=%d p=%d P1=%ld O1=%ld P2=%ld O2=%ld N3'=%g N4'=%g N5'=%g N6'=%g  F=%.6e (claimed cap 24444944e-12)\n",v,p,P1,O1,P2,O2,Np[3],Np[4],Np[5],Np[6],Fc);
  }
  printf("Eulerian graphs by size:"); for(int k=3;k<=KMAX;k++)printf(" %d:%ld",k,EU[k]); printf("\nC words by size:");for(int k=3;k<=KMAX;k++)printf(" %d:%ld",k,N[k]); printf("\nmax r:");for(int k=4;k<=KMAX;k+=2)printf(" %d:%d",k,rmax[k]);
  printf("\nmax exponent e %.4f\n",emax);
  double tot=0; for(int k=6;k<=KMAX;k+=2){printf("k=%d: sum F^2 = %.6e   max F = %.4e\n",k,S2[k],Fmax[k]); if(k<=10)tot+=S2[k];}
  printf("sum_{6<=k<=10} F_c^2 = %.6e (claimed < 1.44e-7)\n",tot);
  printf("sum_{k=4} .45 * 81 * F = %.6e (claimed < 8.92e-4)\n",.45*81*Fsquare);
  printf("calls %llu, distinct graphs %zu\n",(unsigned long long)calls,HN);
  return 0;}
