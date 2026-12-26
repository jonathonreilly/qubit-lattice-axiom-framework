/* Section 5.1/6.1 for a finite group, d=4, Y=(1,1), n=N=2.
  Z  = Tr_phys (P K e^{-V})^2 ;  LT = Tr_phys(P^2 T^2) ;  ROW = Tr_inv(P'^{1/2}T'P'^{1/2})^2 */
#include "grp.h"
static double bM,bT,wM[16],wT[16],p1[16],p2[16];
int main(int c,char**v){ setG(v[1][0]); bM=atof(v[2]);bT=atof(v[3]); double eps=atof(v[4]); int G=NG;
  for(int g=0;g<G;g++){wM[g]=exp(-bM*(1-HT[g]));wT[g]=exp(-bT*(1-HT[g]));}
  /* p: heat-kernel like, p ~ w_{bL}, chosen by 'eps'=bL */ double s=0; for(int g=0;g<G;g++){p1[g]=exp(-eps*(1-HT[g]));s+=p1[g];} for(int g=0;g<G;g++)p1[g]*=G/s;
  for(int g=0;g<G;g++){p2[g]=0;for(int h=0;h<G;h++)p2[g]+=p1[m2(g,INV[h])]*p1[h]/G;}
  long U=ipow(G,4); /* (U2(0),U2(1),U3(0),U3(1)) over x or t */
  /* matter weight for fixed (A0,A1): bonds x->x+1, y'=y */
  static double WA[8][8][4096]; static unsigned char sp[4096][4]; for(long u=0;u<U;u++){long r=u;for(int i=0;i<4;i++){sp[u][i]=r%G;r/=G;}}
  for(int A0=0;A0<G;A0++)for(int A1=0;A1<G;A1++)for(long u=0;u<U;u++){ unsigned char*q=sp[u]; double w=1; for(int i=0;i<2;i++){ w*=wM[m4(A0,q[2*i+1],INV[A0],INV[q[2*i]])]*wM[m4(A1,q[2*i],INV[A1],INV[q[2*i+1]])]; }
     for(int x=0;x<2;x++) w*=wT[m4(q[x],q[2+x],INV[q[x]],INV[q[2+x]])]; WA[A0][A1][u]=w; }
  double*KU=malloc(U*U*8); for(long a=0;a<U;a++)for(long b=0;b<U;b++){double w=1;for(int i=0;i<4;i++)w*=wM[m2(sp[a][i],INV[sp[b][i]])];KU[a*U+b]=w;}
  /* gauge transform of U by (g0,g1) at x=0,1 */
  static int gu[64][4096]; for(int g0=0;g0<G;g0++)for(int g1=0;g1<G;g1++)for(long u=0;u<U;u++){unsigned char*q=sp[u]; int a0=m3(g0,q[0],INV[g0]),a1=m3(g1,q[1],INV[g1]),b0=m3(g0,q[2],INV[g0]),b1=m3(g1,q[3],INV[g1]); gu[g0*G+g1][u]=a0+G*(a1+G*(b0+(long)G*b1));}
  /* Z: fix A(0)=1 in the first slice (gauge), A'(0),A'(1) free */
  double Z=0; { double*PK=malloc(U*8);
   for(int A1=0;A1<G;A1++)for(long u=0;u<U;u++){ double wS=WA[0][A1][u]; if(wS<1e-14)continue;
    for(int B0=0;B0<G;B0++)for(int B1=0;B1<G;B1++){ double pp=p1[m2(B0,INV[0])]*p1[m2(B1,INV[A1])]; 
      memset(PK,0,U*8); /* avg over g of [PK](S^g , S') */
      for(int g0=0;g0<G;g0++)for(int g1=0;g1<G;g1++){ int a0=m3(g0,0,INV[g1]),a1=m3(g1,A1,INV[g0]); double q=p1[m2(a0,INV[B0])]*p1[m2(a1,INV[B1])]/(G*G); if(q<1e-15)continue; double*k=KU+(long)gu[g0*G+g1][u]*U; for(long w=0;w<U;w++)PK[w]+=q*k[w]; }
      double*k=KU+u*U,*wa=WA[B0][B1]; double t=0; for(long w=0;w<U;w++)t+=PK[w]*k[w]*wa[w]; Z+=wS*pp*t; } }
   Z/= (double)G*U*G*G*U; free(PK);} 
  /* LT = avg_g avg_A p2(A^g A^-1) Tr_U(R(g) K e^{-V_A} K e^{-V_A}) */
  double LT=0; for(int A0=0;A0<G;A0++)for(int A1=0;A1<G;A1++)for(int g0=0;g0<G;g0++)for(int g1=0;g1<G;g1++){ double q=p2[m4(g0,A0,INV[g1],INV[A0])]*p2[m4(g1,A1,INV[g0],INV[A1])]; double t=0; double*wa=WA[A0][A1];
     for(long u=0;u<U;u++){ double*k=KU+u*U,*kg=KU+(long)gu[g0*G+g1][u]*U; double r=0; for(long w=0;w<U;w++)r+=kg[w]*k[w]*wa[w]; t+=wa[u]*r;} LT+=q*t; }
  LT/=pow(G,4)*(double)U*U;
  /* ROW: columns x=0,1 with variables g(x), U_i(t,x): column weight uses twist g on bond t=1->0 (y'=y) and beta_T; A(x) rotates */
  static double Wg[8][4096]; for(int g=0;g<G;g++)for(long u=0;u<U;u++){unsigned char*q=sp[u];double w=1;for(int i=0;i<2;i++)w*=wM[m2(q[2*i+1],INV[q[2*i]])]*wM[m4(g,q[2*i],INV[g],INV[q[2*i+1]])]; for(int t=0;t<2;t++)w*=wT[m4(q[t],q[2+t],INV[q[t]],INV[q[2+t]])]; Wg[g][u]=w;}
  double ROW=0; for(int A0=0;A0<G;A0++)for(int A1=0;A1<G;A1++)for(int g0=0;g0<G;g0++)for(int g1=0;g1<G;g1++){ double q=p2[m4(g0,A0,INV[g1],INV[A0])]*p2[m4(g1,A1,INV[g0],INV[A1])]; double t=0;
     /* bond x: w(A_x U(x+1) A_x^-1 U(x)^-1) */ for(long u=0;u<U;u++){ double wu=Wg[g0][u]; double r=0; double*k1=KU+u*U; int ui=gu[INV[A1]*G+INV[A1]][u]; /* rotate U(0) for bond 1->0: K(U(1),A1 U(0)) */ (void)ui; int ur=gu[A1*G+A1][u]; double*k2=KU+(long)ur*U; int*rot=gu[A0*G+A0]; for(long w=0;w<U;w++) r+=k1[rot[w]]*k2[w]*Wg[g1][w]; t+=wu*r;} ROW+=q*t; }
  ROW/=pow(G,4)*(double)U*U;
  printf("G=%s bM=%g bT=%g bL=%g: Z=%.12e  LT=%.12e  ROW=%.12e  Z<=LT %s  LT=ROW rel %.1e\n",v[1],bM,bT,eps,Z,LT,ROW,Z<=LT*(1+1e-12)?"yes":"NO",fabs(LT/ROW-1));
  /* matter: t_{2,h} for twist h: lam_0(h), overlaps -> prediction */
  double lam[8]; double*om[8]; for(int h=0;h<G;h++){ double*w=malloc(U*8),*x=malloc(U*8); for(long u=0;u<U;u++)w[u]=1; double l=0; for(int it=0;it<300;it++){double nn=0;for(long u=0;u<U;u++)nn+=w[u]*w[u];nn=sqrt(nn/U);for(long u=0;u<U;u++)w[u]/=nn; double r=0; for(long a=0;a<U;a++){double t=0;double*k=KU+a*U;for(long b=0;b<U;b++)t+=k[b]*sqrt(Wg[h][b])*w[b]; x[a]=t/U*sqrt(Wg[h][a]); r+=x[a]*w[a];} l=r/U; memcpy(w,x,U*8);} double nn=0;for(long u=0;u<U;u++)nn+=w[u]*w[u];nn=sqrt(nn/U);for(long u=0;u<U;u++)w[u]/=nn; lam[h]=l; om[h]=w; free(x);} 
  double lmin=1e9; for(int h=0;h<G;h++)lmin=fmin(lmin,lam[h]/lam[0]);
  /* <Psi, P Psi> = E_A E_v... : both links x get p independently: overlap of h and v1 h v2' */
  double PP=0,first=0; double Ov[8][8]; for(int h=0;h<G;h++)for(int k=0;k<G;k++){ double r=0; for(long a=0;a<U;a++){double t=0;double*kk=KU+a*U;for(long b=0;b<U;b++)t+=kk[b]*sqrt(Wg[k][b])*om[k][b]; r+=t/U*sqrt(Wg[h][a])*om[h][a];} Ov[h][k]=r/U/sqrt(lam[h]*lam[k]); }
  for(int h=0;h<G;h++)for(int k=0;k<G;k++){PP+=p1[k]*Ov[h][m2(k,h)]/(G*G);} for(int h=0;h<G;h++)for(int k=0;k<G;k++)first+=p1[k]*(1-Ov[h][m2(k,h)])/(G*G);
  printf("   lam0(h)/lam0 min %.6f;  log Z - 2 log lam = %.6e ; -n N |Y| avg(1-overlap) = %.6e ; log LT-2 log lam=%.6e\n",lmin,log(Z)-2*log(lam[0]),-4*first,log(LT)-2*log(lam[0]));
  return 0;}
