/* Exact test of the random-forest lemma (1980)-(1981) in the U(1) version, where the inner sums are explicit.
   Gauge-invariant functions on links = integer flows n; <F_n, f F_m> = Fourier coefficient of f at n-m. Taking f=e^{i k theta} (H=1) the contribution of the
   parity pair (a,b') is  LHS = sum over flows m with odd(m)=b', odd(m+k)=a of r(m+k) r(m).   The proof of (1981) uses nothing about the group except the
   one-edge product norm, here p(I,J)=sup_k sum_{i-j=k} r_i r_j, monotone ratios and r_2<=1/24.  RHS = formula (1981) with a greedy spanning forest.
   Graphs: K4, K5, 3x3 torus.  Coefficients: Wilson type and a stress choice with r_2=1/24. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int V,E,ea[20],eb[20]; static double r[16]; static double poo,poe,pee,u,r2;
static int tree[20],nt,cot[20],nc; static int coef[20][20]; /* tree edge label = sum coef*cotree labels */
static void setup(){ int par[9],pe[9],ps[9],seen[9]={0},q[9],h=0,t=0; q[t++]=0; seen[0]=1; par[0]=-1; int intree[20]={0}; while(h<t){int x=q[h++]; for(int e=0;e<E;e++){int y=ea[e]==x?eb[e]:eb[e]==x?ea[e]:-1; if(y>=0&&!seen[y]){seen[y]=1;par[y]=x;pe[y]=e;ps[y]=(eb[e]==x)?1:-1;intree[e]=1;q[t++]=y;}}} /* ps=+1: edge oriented from y to parent */
  nt=nc=0; for(int e=0;e<E;e++) if(intree[e])tree[nt++]=e; else cot[nc++]=e; memset(coef,0,sizeof coef);
  for(int j=0;j<nc;j++){ int e=cot[j]; /* unit flow on e from ea to eb returns through the tree eb -> ... -> ea */ int x=eb[e]; while(par[x]>=0){coef[pe[x]][j]+=ps[x];x=par[x];} x=ea[e]; while(par[x]>=0){coef[pe[x]][j]-=ps[x];x=par[x];} coef[e][j]=1; } }
static double sup(int I,int J){ /* 1 odd, 2 nonzero even */ double b=0; for(int k=-30;k<=30;k++){double s=0; for(int i=-15;i<=15;i++){int j=i-k; if(j<-15||j>15)continue; int oi=i&1,oj=j&1; if((I==1)!=(oi!=0)||(J==1)!=(oj!=0)||i==0||j==0)continue; s+=r[abs(i)]*r[abs(j)];} if(s>b)b=s;} return b; }
static int uf[9]; static int fnd(int x){while(uf[x]!=x)x=uf[x];return x;}
static double J0; static double rhs(int c,int B){ J0=0; int VB=0; for(int e=0;e<E;e++)if(B>>e&1)VB|=1<<ea[e]|1<<eb[e]; int fr=((1<<E)-1)&~B; double tot=0; for(int J=fr;;J=(J-1)&fr){ int dg[9]={0},ok=1; for(int e=0;e<E;e++)if(J>>e&1){dg[ea[e]]++;dg[eb[e]]++;} for(int v=0;v<V;v++)if(dg[v]==1&&!(VB>>v&1)){ok=0;break;}
    if(ok){ for(int v=0;v<V;v++)uf[v]=v; double p=pow(u,__builtin_popcount(c&~J)); for(int ps=0;ps<2;ps++)for(int e=0;e<E;e++){ int inB=B>>e&1,inJ=J>>e&1; if(ps==0?!inB:!inJ)continue; int x=fnd(ea[e]),y=fnd(eb[e]); int f=x!=y; if(f)uf[x]=y; if(inB)p*=f?u*u:poo; else if(c>>e&1)p*=f?u*r2:poe; else p*=f?r2*r2:pee; } tot+=p; if(!J)J0=p; }
    if(!J)break; } return tot; }
static double *lhs; static double wex=0; static long nex=0;
static double run(int L,int nk,int maxkey,long*cnt){ double worst=0; for(int it=0;it<nk;it++){ int kc[20],k[20]; for(int j=0;j<nc;j++)kc[j]=it==0?0:(rand()%3)-1; if(it%4==3)kc[rand()%nc]=2; for(int e=0;e<E;e++){k[e]=0;for(int j=0;j<nc;j++)k[e]+=coef[e][j]*kc[j];}
    int big=0; for(int e=0;e<E;e++)if(abs(k[e])>5)big=1; if(big)continue; int c=0; for(int e=0;e<E;e++)if(k[e]&1)c|=1<<e; memset(lhs,0,sizeof(double)<<nc); int m[20]; int x[20]; for(int j=0;j<nc;j++)x[j]=-L; for(int e=0;e<E;e++){m[e]=0;for(int j=0;j<nc;j++)m[e]-=coef[e][j]*L;}
    for(;;){ double p=1; int key=0; for(int e=0;e<E&&p>0;e++){int a=abs(m[e]),b=abs(m[e]+k[e]); p*=(a<16?r[a]:0)*(b<16?r[b]:0);} for(int j=0;j<nc;j++)key|=(x[j]&1)<<j; lhs[key]+=p; int j=0; while(j<nc){ if(x[j]<L){x[j]++; for(int e=0;e<E;e++)m[e]+=coef[e][j]; break;} for(int e=0;e<E;e++)m[e]-=coef[e][j]*2*L; x[j]=-L; j++; } if(j==nc)break; }
    for(int s=0;s<maxkey;s++){ int key=(maxkey>=(1<<nc))?s:rand()&((1<<nc)-1); if(key>=(1<<nc))break; int bp=0; for(int e=0;e<E;e++){int t=0; for(int j=0;j<nc;j++)t+=coef[e][j]*(key>>j&1); if(t&1)bp|=1<<e;} int a=bp^c; double R=rhs(c,a&bp),q=lhs[key]/R; (*cnt)++; if(q>worst)worst=q; if(lhs[key]>J0*(1+1e-13)){double w2=(lhs[key]-J0)/(R-J0); nex++; if(w2>wex)wex=w2;} if(q>1+1e-9)printf("VIOLATION\n"); } } return worst; }
int main(){ lhs=malloc(sizeof(double)<<12); srand(5); for(int g=0;g<3;g++){ E=0; if(g<2){V=4+g; for(int i=0;i<V;i++)for(int j=i+1;j<V;j++){ea[E]=i;eb[E++]=j;}} else {V=9; for(int v=0;v<9;v++){int x=v%3,y=v/3; int w=(x+1)%3+3*y,z=x+3*((y+1)%3); ea[E]=v;eb[E++]=w;ea[E]=v;eb[E++]=z;}} setup();
    for(int t=0;t<4;t++){ if(t<2){double b=t==0?.41:.57; for(int n=0;n<16;n++)r[n]=0; double I[16]; for(int n=0;n<16;n++){double s=0,f=1; for(int i=1;i<=n;i++)f*=b/2/i; for(int i=0;i<30;i++){s+=f;f*=b*b/4/((i+1)*(double)(i+1+n));} I[n]=s;} for(int n=0;n<16;n++)r[n]=I[n]/I[0];} else {double u0=t==2?.2:.45; r[0]=1;r[1]=u0;r[2]=1./24;for(int n=3;n<16;n++)r[n]=r[n-1]/24;}
      u=r[1];r2=r[2];poo=sup(1,1);poe=sup(1,2);pee=sup(2,2); long cnt=0; double w=g==0?run(4,40,8,&cnt):g==1?run(3,25,64,&cnt):run(1,4,6,&cnt); printf("%s r1=%.4f r2=%.4f p_oo/r1^2=%.3f: %ld parity pairs, worst LHS/RHS = %.6f; beyond the leading term (%ld pairs) worst ratio %.4f\n",g==0?"K4   ":g==1?"K5   ":"3x3  ",u,r2,poo/u/u,cnt,w,nex,wex); wex=0;nex=0; fflush(stdout);} } }
