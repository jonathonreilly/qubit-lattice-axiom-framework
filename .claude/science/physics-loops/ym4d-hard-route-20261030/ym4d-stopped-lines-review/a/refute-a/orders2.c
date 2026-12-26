/* Order-by-order brute-force test of the pairing/path bound behind (2006),(2007),(2010).
   For a given c, sum over ALL edge sets B disjoint from c with |B|=m<=M whose odd vertices lie in V(c), an even number on each
   component of c, of the exact weight of (2003) (without the common prefactor): q^m R^{r(B)} prod_{x in V(B)} d_{s_x}.
   Compare with the coefficient of lambda^m in the price of the text when y -> lambda y. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MM 5
static int KM=8,SAMPLE=0; static int later[27][6],nl[27],ldir[27][6]; static int deg[27],dir[3]; static unsigned cadj[27],full[27];
static double q=0.04261,R=4.01; static long tested[40]; static double worst[40][MM+1]; static long bad=0;
typedef unsigned __int128 U; static int eid[27][27]; static unsigned char emap[1296][81]; static U canon[400000]; static long orbsz[400000]; static int norb=0; static int korb[400000];
static void maps(){ int n=0; int perms[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}}; int pw[3]={1,3,9}; int c=0; for(int x=0;x<27;x++)for(int y=x+1;y<27;y++)if(full[x]>>y&1){eid[x][y]=eid[y][x]=c++;}
  int ex[81],ey[81]; for(int x=0;x<27;x++)for(int y=x+1;y<27;y++)if(full[x]>>y&1){ex[eid[x][y]]=x;ey[eid[x][y]]=y;}
  for(int a=0;a<6;a++)for(int p0=0;p0<6;p0++)for(int p1=0;p1<6;p1++)for(int p2=0;p2<6;p2++){ int im[27]; int pp[3]={p0,p1,p2}; for(int v=0;v<27;v++){int t[3]={v%3,v/3%3,v/9}; int w=0; for(int i=0;i<3;i++)w+=perms[pp[i]][t[perms[a][i]]]*pw[i]; im[v]=w;} for(int e=0;e<81;e++)emap[n][e]=eid[im[ex[e]]][im[ey[e]]]; n++; } }
static int neworbit(int k){ int el[40],m=0; for(int x=0;x<27;x++)for(int y=x+1;y<27;y++)if(cadj[x]>>y&1)el[m++]=eid[x][y]; U best=~(U)0; for(int g=0;g<1296;g++){U b=0; for(int i=0;i<m;i++)b|=(U)1<<emap[g][el[i]]; if(b<best)best=b;} for(int i=0;i<norb;i++)if(canon[i]==best){orbsz[i]++;return 0;} canon[norb]=best; korb[norb]=k; orbsz[norb++]=1; return 1; }
static void walkcounts(unsigned tgt,unsigned st,double*out,int L){ static double w0[27],w1[27],w2[27],wn[27]; int d[27];
  for(int v=0;v<27;v++){w0[v]=tgt>>v&1; d[v]=6-__builtin_popcount(cadj[v]);}
  for(int l=1;l<=L;l++){ double*p=(l==1)?w0:w1; for(int v=0;v<27;v++){double s=0; unsigned m=full[v]&~cadj[v]; while(m){int x=__builtin_ctz(m);m&=m-1;s+=p[x];}
      if(l==2) s-=d[v]*w0[v]; else if(l>2) s-=(d[v]-1)*w2[v]; wn[v]=s;} double t=0; for(int v=0;v<27;v++) if(st>>v&1)t+=wn[v]; out[l]=t;
    if(l==1){memcpy(w1,wn,sizeof wn);memcpy(w2,w0,sizeof w0);} else {memcpy(w2,w1,sizeof w1);memcpy(w1,wn,sizeof wn);} } }
static void pexp(double*e,double*g){ /* g=exp(e), e[0]=0 */ g[0]=1; for(int n=1;n<=MM;n++){double s=0; for(int i=1;i<=n;i++)s+=i*e[i]*g[n-i]; g[n]=s/n;} }
static int ea[81],eb[81],ne; static double d[7]; static int sx[27]; static unsigned Vc,comp[14]; static int p;
static double sumB[MM+1],sumOpen3; static long cntB[MM+1];
static void take(int*id,int m){ unsigned V=0; for(int i=0;i<m;i++)V|=(1u<<ea[id[i]])|(1u<<eb[id[i]]); int cc=0; unsigned rem=V; while(rem){unsigned c=rem&-rem,o=0; while(c!=o){o=c; for(int i=0;i<m;i++){unsigned b=(1u<<ea[id[i]])|(1u<<eb[id[i]]); if(b&c)c|=b;}} cc++; rem&=~c;}
  int r=m-__builtin_popcount(V)+cc; double w=pow(R,r); unsigned t=V; while(t){int x=__builtin_ctz(t);t&=t-1;w*=d[sx[x]];} sumB[m]+=w; cntB[m]++; if(m==3&&r==0)sumOpen3+=w; }
static int okp(unsigned par){ if(par&~Vc)return 0; for(int i=0;i<p;i++) if(__builtin_popcount(par&comp[i])&1)return 0; return 1; }
static void enumB(int M){ static unsigned b[81]; for(int i=0;i<ne;i++)b[i]=(1u<<ea[i])|(1u<<eb[i]); int id[5];
  for(id[0]=0;id[0]<ne;id[0]++){ unsigned a=b[id[0]]; if(okp(a))take(id,1);
    for(id[1]=id[0]+1;id[1]<ne;id[1]++){ unsigned a2=a^b[id[1]]; if(okp(a2))take(id,2);
      for(id[2]=id[1]+1;id[2]<ne;id[2]++){ unsigned a3=a2^b[id[2]]; if(okp(a3))take(id,3); if(M<4)continue;
        for(id[3]=id[2]+1;id[3]<ne;id[3]++){ unsigned a4=a3^b[id[3]]; if(!(a4&~Vc)&&okp(a4))take(id,4); if(M<5)continue;
          for(id[4]=id[3]+1;id[4]<ne;id[4]++){ unsigned a5=a4^b[id[4]]; if(!(a5&~Vc)&&okp(a5))take(id,5); } } } } } }
static void process(int k){
  if(SAMPLE&&k>8&&rand()%SAMPLE)return;
  Vc=0; for(int v=0;v<27;v++) if(cadj[v])Vc|=1u<<v; int v=__builtin_popcount(Vc); unsigned rem=Vc; p=0; while(rem){unsigned c=rem&-rem,o=0; while(c!=o){o=c; unsigned m=c; while(m){int x=__builtin_ctz(m);m&=m-1;c|=cadj[x];}} comp[p++]=c; rem&=~c;}
  int h=k-v,r=h+p; double w[8],P1=0,P2=0,wc[8]; walkcounts(Vc,Vc,w,6); for(int i=0;i<p;i++){walkcounts(comp[i],comp[i],wc,2);P1+=wc[1]/2;P2+=wc[2]/2;} double O1=w[1]/2-P1,O2=w[2]/2-P2;
  if(!neworbit(k))return;
  for(int x=0;x<27;x++)sx[x]=__builtin_popcount(cadj[x]);
  ne=0; for(int x=0;x<27;x++)for(int y=x+1;y<27;y++) if((full[x]&~cadj[x])>>y&1){ea[ne]=x;eb[ne]=y;ne++;}
  for(int s=0;s<=6;s+=2){double T=pow(1.09,s)*pow(1.0076,6-s); double f2=1+.49*.49*(T-1-s*.09-(6-s)*.0076); d[s]=sqrt(T/f2);}
  memset(sumB,0,sizeof sumB); memset(cntB,0,sizeof cntB); sumOpen3=0; int M=k<=8?5:(k<=10?5:4); enumB(M);
  double A=h==0?1.217:h==1?1.263:1.307,J=h==0?1.106:h==1?1.190:1.275; if(k>10)A=1.307; double y=A*q,cl[6]={0,0,0,27,81,324}; double e[MM+1]={0},g[MM+1];
  double lim[MM+1];
  if(k<=10){ double n3=w[3]/2-(k==4?4:0); double xs[6]={0,A*(P1+O1),A*(P2+O2),A*n3,A*w[4]/2,A*w[5]/2}; for(int m=1;m<=5;m++)e[m]=pow(y,m)*(xs[m]+R*cl[m]); pexp(e,g);
    double z1=A*O1*y,z2=A*O2*y*y,a[6]={1,A*P1*y,A*P2*y*y,R*27*pow(y,3),R*81*pow(y,4),R*324*pow(y,5)}; for(int m=1;m<=5;m++){double s=0; if(m>=1)s+=z1*a[m-1]; if(m>=2)s+=z2*a[m-2]; lim[m]=g[m]-s;}
    if(k==4){ lim[1]=0; lim[2]=0; lim[3]=n3*pow(q,3)*pow(J,4); if(cntB[1])printf("k=4 has a chord?\n"); if(cntB[2]!=4)printf("k=4: |B|=2 count %ld\n",cntB[2]); sumB[1]=0; sumB[2]=0; sumB[3]=sumOpen3; }
    if(k==6){ if(cntB[1]!=P1)printf("k=6 single-edge count\n"); sumB[1]=0; lim[1]=0; lim[2]=q*q*(P2*J*J*J+(P1*(P1-1)/2+O1*(O1-1)/2)*pow(J,4)); lim[3]+=-R*27*pow(y,3)+27*R*pow(q*J,3); }
    if(k==8){ if(cntB[1]!=P1)printf("k=8 single-edge count\n"); lim[1]=q*P1*J*J; }
  } else { double b0=6*v-2*k,a1=P1+O1; e[1]=A*y*a1; e[2]=A*y*y*(2.5*b0-2*a1); for(int i=3;i<=5;i++)e[i]=A*pow(y,i)*b0*pow(5,i-1)/2+R*cl[i]*pow(y,i); pexp(e,g); for(int m=1;m<=5;m++)lim[m]=g[m]; }
  tested[k]++; for(int m=1;m<=M;m++){ double b=sumB[m]*pow(q,m); if(b==0)continue; double ra=b/lim[m]; if(ra>worst[k][m])worst[k][m]=ra; if(ra>1+1e-12){bad++; if(bad<20)printf("VIOLATION k=%d m=%d v=%d p=%d ratio %.6f count %ld\n",k,m,v,p,ra,cntB[m]);} }
}
static void rec(int v,int k){ if(v==27){ if(k>0&&!(dir[0]&1)&&!(dir[1]&1)&&!(dir[2]&1)) process(k); return; }
  int odd=0; for(int x=v;x<27;x++)odd+=deg[x]&1; if(k+(odd+1)/2>KM) return; int n=nl[v]; for(int s=0;s<(1<<n);s++){ int c=__builtin_popcount(s); if((deg[v]+c)&1) continue; if(k+c>KM) continue;
    for(int i=0;i<n;i++) if(s>>i&1){int x=later[v][i];deg[x]++;dir[ldir[v][i]]++;cadj[v]|=1u<<x;cadj[x]|=1u<<v;} rec(v+1,k+c);
    for(int i=0;i<n;i++) if(s>>i&1){int x=later[v][i];deg[x]--;dir[ldir[v][i]]--;cadj[v]&=~(1u<<x);cadj[x]&=~(1u<<v);} } }
int main(int argc,char**argv){ if(argc>1)KM=atoi(argv[1]); if(argc>2)SAMPLE=atoi(argv[2]); srand(7);
  int pw[3]={1,3,9}; for(int v=0;v<27;v++){int n=0; full[v]=0; for(int dd=0;dd<3;dd++){int t=v/pw[dd]%3; for(int j=1;j<3;j++){int x=v+(((t+j)%3)-t)*pw[dd]; full[v]|=1u<<x; if(x>v){later[v][n]=x;ldir[v][n]=dd;n++;}}} nl[v]=n;}
  maps(); rec(0,0); { long no[40]={0},tot[40]={0}; for(int i=0;i<norb;i++){no[korb[i]]++;tot[korb[i]]+=orbsz[i];} for(int k=4;k<=KM;k+=2)printf("k=%d: %ld orbits, %ld graphs\n",k,no[k],tot[k]); } for(int k=4;k<=KM;k+=2){ printf("k=%2d: %ld classes tested; worst ratio exact/price at |B|=1..5:",k,tested[k]); for(int m=1;m<=MM;m++)printf(" %.4f",worst[k][m]); printf("\n"); } printf("violations: %ld\n",bad); }
