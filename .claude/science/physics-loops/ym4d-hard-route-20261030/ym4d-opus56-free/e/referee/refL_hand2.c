/* Referee L: independent recomputation of the finite sums in CCXC-CCXCV of run 2456 (hand proof behind section 4.5).
   A Bessel caps.  B walk determinants and their tails.  C signed coefficients d_k (2011).  D crowding m(v), caps B_k, tail (2009).
   E all parity classes c with 4..10 links, their statistics and the prices F_c of (2007), sums (2001).  Nothing is taken from the author's or the record's programs. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef long double ld;
static ld Phi(ld b){ ld v=b*b/4,t=1,s=1; for(int j=1;j<60;j++){ t*=v/(j*(j+1.0L)); s+=t; } return s; }
static ld In(int n,ld b){ ld t=1; for(int i=1;i<=n;i++) t*=(b/2)/i; ld s=t; for(int j=1;j<80;j++){ t*=(b*b/4)/(j*(ld)(j+n)); s+=t; } return s; }
static ld rr(int n,ld b){ return In(n+1,b)/In(1,b); }
/* ---------- traces of N^j : sum over the roots of the quadratic factors, sign s = number of negative directions */
static void traces(int d,int neg,int J,ld*T){ /* det(1-xN)=(1-x^2)^{(d-1)V} prod(1-a x+q x^2)^{m_a} */
  int V=1; for(int i=0;i<d;i++)V*=3; int q=2*d-1; for(int j=1;j<=J;j++) T[j]=(j%2==0)?2.0L*(d-1)*V:0;
  int val[2]={2,-1}, mul[2]={1,2}; for(int c=0;c<(1<<d);c++){ int a=0,m=1; for(int i=0;i<d;i++){ int z=c>>i&1; a+=(i<neg?-1:1)*val[z]; m*=mul[z]; } ld p0=2,p1=a; for(int j=1;j<=J;j++){ T[j]+=m*p1; ld p2=a*p1-q*p0; p0=p1;p1=p2; } } }
static void coeffs(ld*T,int J,ld*c){ c[0]=1; for(int n=1;n<=J;n++){ ld s=0; for(int i=1;i<=n;i++) s+=T[i]*c[n-i]; c[n]=2*s/n; } }
/* ---------- the 3^3 graph */
static int ex[81],ey[81],ed[81]; static int adjE[27][6],adjV[27][6];
static void graph(){ int n=0,cnt[27]={0}; int st[3]={1,3,9}; for(int v=0;v<27;v++)for(int i=0;i<3;i++){ int t=v/st[i]%3; int w=t==2?v-2*st[i]:v+st[i]; ex[n]=v;ey[n]=w;ed[n]=i; adjE[v][cnt[v]]=n;adjV[v][cnt[v]++]=w; adjE[w][cnt[w]]=n;adjV[w][cnt[w]++]=v; n++; } }
typedef struct{u128 m; unsigned char par;} Cyc; static Cyc*C[11]; static long nC[11];
static int path[12],start,used[27];
static void dfs(int v,int len,u128 m,int par,int second,int Lmax){ for(int a=0;a<6;a++){ int w=adjV[v][a],e=adjE[v][a]; if(m>>e&1) continue; if(w==start){ if(len+1>=3&&second<v){ int L=len+1; C[L][nC[L]].m=m|((u128)1<<e); C[L][nC[L]++].par=par^(1<<ed[e]); } continue; } if(w<start||used[w]||len+1>=Lmax) continue; used[w]=1; dfs(w,len+1,m|((u128)1<<e),par^(1<<ed[e]),len==0?w:second,Lmax); used[w]=0; } }
#define HS (1u<<22)
static u128*H; static long nH; static int insert(u128 k){ uint64_t h=(uint64_t)(k)*0x9E3779B97F4A7C15ull^(uint64_t)(k>>41)*0xC2B2AE3D27D4EB4Full; h^=h>>31; unsigned p=h&(HS-1); while(H[p]){ if(H[p]==k) return 0; p=(p+1)&(HS-1);} H[p]=k; nH++; return 1; }
static int pc(u128 x){ return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64)); }
static void unions(int Lmin,long imin,int left,u128 m,int par){ /* add cycles of length>=Lmin */ if(m&&par==0) insert(m); for(int L=Lmin;L<=left&&L<=10;L++) for(long i=(L==Lmin?imin:0);i<nC[L];i++) if(!(m&C[L][i].m)) { if(m==0&&0) continue; unions(L,i+1,left-L,m|C[L][i].m,par^C[L][i].par); } }
static const double u=0.2064,q=0.04261,R=4.01;
static double Atab(int h){return h==0?1.217:h==1?1.263:1.307;} static double Jtab(int h){return h==0?1.106:h==1?1.190:1.275;}
static double tau(double y){ return R*(27*pow(y,3)+81*pow(y,4)+324*pow(y,5)+1148*pow(y,6)+5508*pow(y,7)+26366*pow(y,8)+108405*pow(y,9)+81*pow(5,8)*pow(y,10)/(10*(1-5*y))); }
int main(){
  printf("A. Bessel caps\n"); ld b=0.85L; printf(" b=0.85: Phi %.6Lf r1 %.7Lf (in [.20637,.2064]) r2 %.7Lf (<=.02881) r3 %.7Lf (<=.00304) r4 %.8Lf (<=.000257)\n",Phi(b),rr(1,b),rr(2,b),rr(3,b),rr(4,b));
  printf(" 2b: Phi %.6Lf (<=1.40747; >1.40746) r1 %.6Lf (<=.38158) r2 %.6Lf (<=.10218) r3 %.6Lf (<=.021) r4 %.6Lf (<=.0035)\n",Phi(2*b),rr(1,2*b),rr(2,2*b),rr(3,2*b),rr(4,2*b));
  printf(" 4b: Phi %.6Lf r1 %.6Lf (<.61) r2 %.6Lf (<.29) r3/r2 %.4Lf (<.43); int g^2 <= %.4Lf (<=112)\n",Phi(4*b),rr(1,4*b),rr(2,4*b),rr(3,4*b)/rr(2,4*b),powl(Phi(4*b)/(Phi(2*b)*Phi(2*b)),9)*(1+powl(rr(1,4*b),9)+powl(rr(2,4*b),9)*1.01L));
  printf(" sixth norm: int cosh^6 / Phi^6 = %.6Lf (<=1.13);  cosh(b)/Phi = %.6Lf (<=1.27);  (Phi(2b)-1)/(2Phi^2) = %.6Lf (<.171)\n",(10+15*Phi(2*b)+6*Phi(4*b)+Phi(6*b))/32/powl(Phi(b),6),coshl(b)/Phi(b),(Phi(2*b)-1)/(2*Phi(b)*Phi(b)));
  double worst=-1; for(int i=0;i<=100000;i++){ double t=0.85*i/100000; double g=sinh(t)*sinh(t)/cosh(t)-(17.0/4000+0.95*t*t); if(i==0||g>worst) worst=g; } printf(" one-face bound sinh^2/cosh - (d+.95 t^2): max %.3e (must be <=0)\n",worst);
  ld T2[401],T3[401],c2[401],c3[401]; traces(2,0,400,T2); traces(3,0,400,T3); coeffs(T2,400,c2); coeffs(T3,400,c3);
  printf("B. Tr N^j/(2j): d=2:"); for(int j=3;j<=5;j++)printf(" %.1Lf",T2[j]/(2*j)); printf("  d=3:"); for(int j=3;j<=9;j++)printf(" %.1Lf",T3[j]/(2*j)); printf("\n");
  ld s2=0,s3=0,s2n=0,sz=0,y=0.04261L,z=0.0354L; for(int l=6;l<=400;l++){ s2+=c2[l]*powl(y,l); s3+=c3[l]*powl(y,l); s2n+=c2[l]*powl(y,l)*l*l/54; if(l>=10) sz+=c3[l]*powl(z,l); }
  printf(" tails l>=6 at y: d=2 %.4Le (<=4.07e-6)  d=3 %.5Le (<=8.2e-5)  marked d=2 %.3Le (<3e-6);  even labels, l>=10 at z (degrees 6 and 8 are paid separately, odd degrees do not occur): %.4Le ; then |K_E| <= sqrt(2.62*(9(27w^6+81w^8)+tail)) = %.3Le (<.00069)\n",s2,s3,s2n,sz,sqrtl(2.62L*(9*(27*powl(.02881L,6)+81*powl(.02881L,8))+sz)));
  ld Ts[401],c1[401]; traces(3,1,400,Ts); coeffs(Ts,400,c1); printf("C. d_k = c_k(0 neg)/4 + 3 c_k(1 neg)/4:"); ld dk[41]; for(int k=0;k<=40;k++) dk[k]=0.25L*c3[k]+0.75L*c1[k]; for(int k=12;k<=20;k+=2) printf(" d%d=%.0Lf",k,dk[k]); printf("\n");
  int m1[4]={0,0,1,3},m2[10],m3[28]; for(int v=0;v<=9;v++){ m2[v]=0; for(int i=0;i<=3;i++)for(int j=0;j<=i;j++){int l=v-i-j; if(l<0||l>j)continue; int t=m1[i]+m1[j]+m1[l]+j+2*l; if(t>m2[v])m2[v]=t;} } for(int v=0;v<=27;v++){ m3[v]=0; for(int i=0;i<=9;i++)for(int j=0;j<=i;j++){int l=v-i-j; if(l<0||l>j)continue; int t=m2[i]+m2[j]+m2[l]+j+2*l; if(t>m3[v])m3[v]=t;} }
  printf("D. m(v):"); for(int v=0;v<=27;v++)printf(" %d",m3[v]); printf("\n   B_k:"); ld tail=0; for(int k=12;k<=20;k+=2){ double A=1.307,yy=A*q,best=0;int bv=0; for(int v=4;v<=27&&v<=k;v++) if(m3[v]>=k){ double b0=6*v-2*k; double e=tau(yy)+A*((yy-2*yy*yy)*(m3[v]-k)+5*yy*yy*b0/(2*(1-5*yy))); double f=pow(1.00011,27-v)*pow(1.00171,v)*pow(1.008,k-v); double B=pow(4.0/3,k-v)*f*f*exp(2*e); if(B>best){best=B;bv=v;} } printf(" %d:%.2f(v=%d)",k,best,bv); tail+=powl(q,k)*dk[k]*ceill(best); } printf("\n   sum k=12..20 = %.4Le (<65e-9)",tail);
  { double A=1.307,yy=A*q; double M=A*((yy-2*yy*yy)+5*yy*yy/(1-5*yy)); printf("; tau=%.5f (<=.023) M=%.5f (<=.093)",tau(yy),M); ld x=0.18L; ld det=powl(1-x*x,54)*(1-6*x+5*x*x)*powl(1-3*x+5*x*x,6)*powl(1+5*x*x,12)*powl(1+3*x+5*x*x,8); ld rest=1.16L*powl(1.46L*q/x,22)/(det*det); printf("; k>=22: %.3Le (<2e-9); total %.4Le (<67e-9)\n",rest,tail+rest); }
  graph(); for(int L=3;L<=10;L++){ C[L]=malloc(sizeof(Cyc)*1500000); } for(start=0;start<27;start++){ used[start]=1; dfs(start,0,0,0,-1,10); used[start]=0; }
  printf("E. simple cycles of K3xK3xK3 by length:"); for(int L=3;L<=10;L++)printf(" %d:%ld",L,nC[L]); printf("\n"); H=calloc(HS,sizeof(u128)); unions(3,0,10,0,0);
  long N[11]={0}; double sumF2[11]={0},maxF[11]={0},F4=0; int rmax[11]={0}; long rcount[11][6]={{0}};
  for(unsigned p=0;p<HS;p++) if(H[p]){ u128 c=H[p]; int k=pc(c); N[k]++; int deg[27]={0},comp[27]; for(int i=0;i<27;i++)comp[i]=-1; char rem[27][27]; memset(rem,0,sizeof rem); int D0[27]={0};
    for(int e=0;e<81;e++){ if(c>>e&1){deg[ex[e]]++;deg[ey[e]]++;} else {rem[ex[e]][ey[e]]=rem[ey[e]][ex[e]]=1;D0[ex[e]]++;D0[ey[e]]++;} }
    int v=0,pn=0; for(int i=0;i<27;i++) if(deg[i])v++; for(int i=0;i<27;i++) if(deg[i]&&comp[i]<0){ int stk[27],sp=0; stk[sp++]=i;comp[i]=pn; while(sp){int a=stk[--sp]; for(int t=0;t<6;t++) if(c>>adjE[a][t]&1){int w=adjV[a][t]; if(comp[w]<0){comp[w]=pn;stk[sp++]=w;}}} pn++; }
    int h=k-v,r=h+pn; if(r>rmax[k])rmax[k]=r; if(r<6)rcount[k][r]++;
    long P1=0,O1=0,P2=0,O2=0; for(int a=0;a<27;a++)for(int w=0;w<27;w++) if(rem[a][w]&&deg[a]&&deg[w]&&a<w){ if(comp[a]==comp[w])P1++; else O1++; }
    for(int w=0;w<27;w++)for(int a=0;a<27;a++) if(rem[w][a]&&deg[a]) for(int g=a+1;g<27;g++) if(rem[w][g]&&deg[g]){ if(comp[a]==comp[g])P2++; else O2++; }
    double w0[27],w1[27],w2[27],Np[7]; for(int a=0;a<27;a++)w0[a]=deg[a]?1:0; for(int a=0;a<27;a++){w1[a]=0;for(int g=0;g<27;g++)if(rem[a][g])w1[a]+=w0[g];} for(int a=0;a<27;a++){w2[a]=-D0[a]*w0[a];for(int g=0;g<27;g++)if(rem[a][g])w2[a]+=w1[g];}
    double pa[27],pb[27]; memcpy(pa,w1,sizeof w1); memcpy(pb,w2,sizeof w2); for(int l=3;l<=6;l++){ double n[27]; for(int a=0;a<27;a++){ n[a]=-(D0[a]-1)*pa[a]; for(int g=0;g<27;g++) if(rem[a][g]) n[a]+=pb[g]; } double s=0; for(int a=0;a<27;a++) if(deg[a]) s+=n[a]; Np[l]=s/2; memcpy(pa,pb,sizeof pa); memcpy(pb,n,sizeof pb); }
    if(k==4) Np[3]-=4;
    double A=Atab(h),Js=Jtab(h),yy=A*q,t=tau(yy); double x=A*yy*P1,zz=A*yy*O1,X=A*yy*yy*P2,Z=A*yy*yy*O2,L=8*v*pow(5,5)*A*pow(yy,7)/(1-5*yy); double e=t+L+x+zz+X+Z; for(int i=3;i<=6;i++) e+=A*Np[i]*pow(yy,i); double Gx=exp(e)-(zz+Z)*(1+x+X+t); double fs=pow(1.00011,27-v)*pow(1.00171,v)*pow(1.008,h); double TT=27*R*pow(yy,3),UU=A*pow(yy,3)*Np[3]; double Gk=Gx,Wk=0;
    if(k==4){ Gk=Gx-1-X-UU-TT; Wk=2*fs*pow(u,10)*pow(Js,4)*Np[3]; }
    if(k==6){ Gk=Gx-1-x-X-(x*x+zz*zz)/2-TT+q*q*(P2*pow(Js,3)+(P1*(P1-1)/2.0+O1*(O1-1)/2.0)*pow(Js,4))+27*R*pow(q*Js,3); Wk=2*(0.0012*pow(u,6)*(r==2)+0.121*pow(u,8)*P1); }
    if(k==8){ Gk=Gx-1-x+q*P1*Js*Js; Wk=2*0.121*pow(u,8)*(r==2); }
    if(k==10){ Gk=Gx-2/pow(2,r); }
    double F=pow(2,r)*pow(u,k)*fs*Gk+Wk; sumF2[k]+=F*F; if(F>maxF[k])maxF[k]=F; if(k==4)F4=F; }
  printf(" classes N_4,6,8,10 = %ld %ld %ld %ld ; largest r: %d %d %d %d\n",N[4],N[6],N[8],N[10],rmax[4],rmax[6],rmax[8],rmax[10]);
  printf(" F at the square = %.9e (record 2.4444944e-5); 81*0.45*F = %.6e (<.000892)\n",F4,81*0.45*F4);
  printf(" sum F^2: k=6 %.4e  k=8 %.4e  k=10 %.4e ; total %.4e (<144e-9)\n",sumF2[6],sumF2[8],sumF2[10],sumF2[6]+sumF2[8]+sumF2[10]);
  double tot=0.003317+0.000219+0.000312+0.000892+7.9*sqrt(211e-9); printf("F. (2012): Var(K') < %.7f, sqrt %.7f (<.0915); S < %.7f\n",tot,sqrt(tot),pow((sqrt(tot)+0.00069)/1.0228,2));
  return 0; }
