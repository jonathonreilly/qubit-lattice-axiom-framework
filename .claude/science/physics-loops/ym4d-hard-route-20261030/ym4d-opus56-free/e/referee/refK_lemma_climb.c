/* Referee K: brute-force test of the Lemma of Section 4.5 for the group Z_2 on the 3x3x3 torus.
   Plaquette weights 1 + t_p s_p, 0<=t_p<=1.  Z(t) = sum over closed mod-2 surfaces X of prod_{p in X} t_p.
   Dual form: spins on the 27 cubes and 8 twists, each closed surface is met twice, so Z = (1/2) sum_{twists} sum_{spins} prod t_p^{[bond p broken]}.
   Base point of a plaquette = its lowest corner x.  Cube x fills [x,x+1]^3.
     type 0 = 12 at x : dual bond in direction 3 between cubes x-e3 and x
     type 1 = 13 at x : dual bond in direction 2 between cubes x-e2 and x
     type 2 = 23 at x : dual bond in direction 1 between cubes x-e1 and x
   Z_unif(t0,t1,t2) (all plaquettes of one type equal) from the exact polynomial, found by enumerating all 2^27*8 dual states. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef double dd;
static int mod3(int a){return ((a%3)+3)%3;}
static int ix(int a,int b,int c){return mod3(a)+3*mod3(b)+9*mod3(c);}
static dd t[3][27];
static uint64_t N[28][28][28];
static int sidx(int a,int b){return mod3(a)+3*mod3(b);}
/* in-layer broken bond masks */
static int brk1[4][512], brk2[4][512]; /* [n1+2 n2][state] : 9-bit masks, bit = sidx(x1,x2) of the base point: direction 1 bonds (type 23), direction 2 bonds (type 13) */
static void masks(void){
  for(int n=0;n<4;n++)for(int s=0;s<512;s++){
    int m1=0,m2=0;
    for(int a=0;a<3;a++)for(int b=0;b<3;b++){
      int c=(s>>sidx(a,b))&1, l=(s>>sidx(a-1,b))&1, d=(s>>sidx(a,b-1))&1;
      int q1=c^l^((a==0)&&(n&1)), q2=c^d^((b==0)&&((n>>1)&1));
      if(q1)m1|=1<<sidx(a,b); if(q2)m2|=1<<sidx(a,b);
    }
    brk1[n][s]=m1;brk2[n][s]=m2;
  }
}
static void polynomial(void){
  memset(N,0,sizeof N);
  static uint64_t NN[4][28][28][28]; memset(NN,0,sizeof NN);
  for(int n=0;n<4;n++){
    int A[512],B[512];
    for(int s=0;s<512;s++){A[s]=__builtin_popcount(brk1[n][s]);B[s]=__builtin_popcount(brk2[n][s]);}
    for(int s0=0;s0<512;s0++)for(int s1=0;s1<512;s1++){
      int a=A[s0]+A[s1],b=B[s0]+B[s1],c=__builtin_popcount(s0^s1);
      for(int s2=0;s2<512;s2++){
        int c2=c+__builtin_popcount(s1^s2), e=__builtin_popcount(s2^s0);
        N[c2+e][b+B[s2]][a+A[s2]]++;        /* index order: type 12, type 13, type 23 */
        N[c2+9-e][b+B[s2]][a+A[s2]]++;
      }
    }
  }
  uint64_t tot=0; for(int i=0;i<28;i++)for(int j=0;j<28;j++)for(int k=0;k<28;k++){ if(N[i][j][k]&1) {printf("odd count!\n");exit(1);} N[i][j][k]/=2; tot+=N[i][j][k]; }
  printf("closed surfaces in all: %llu (2^29=%llu); N(0,0,0)=%llu, N(2,2,2)=%llu (27 unit cubes expected)\n",(unsigned long long)tot,1ULL<<29,(unsigned long long)N[0][0][0],(unsigned long long)N[2][2][2]);
}
static dd Zunif(dd x,dd y,dd z){
  dd px[28],py[28],pz[28]; px[0]=py[0]=pz[0]=1; for(int i=1;i<28;i++){px[i]=px[i-1]*x;py[i]=py[i-1]*y;pz[i]=pz[i-1]*z;}
  dd s=0; for(int i=0;i<28;i++){dd s1=0; for(int j=0;j<28;j++){dd s2=0; for(int k=0;k<28;k++) s2+=(dd)N[i][j][k]*pz[k]; s1+=s2*py[j];} s+=s1*px[i];}
  return s;
}
static dd Zgen(void){
  static dd H[3][512], v[512], w[512], B0[512], B2a[512];
  dd tot=0;
  /* between-layer single-site matrices [[1,t],[t,1]]; weight of difference mask m between layer z-1 and z */
  static dd W[3][512];
  for(int z=0;z<3;z++)for(int m=0;m<512;m++){dd p=1;for(int i=0;i<9;i++)if((m>>i)&1)p*=t[0][i+9*z];W[z][m]=p;}
  for(int n=0;n<4;n++){
    for(int z=0;z<3;z++)for(int s=0;s<512;s++){
      dd p=1;int m1=brk1[n][s],m2=brk2[n][s];
      for(int i=0;i<9;i++){ if((m1>>i)&1)p*=t[2][i+9*z]; if((m2>>i)&1)p*=t[1][i+9*z]; }
      H[z][s]=p;
    }
    for(int s0=0;s0<512;s0++){
      if(H[0][s0]==0) continue;
      for(int s=0;s<512;s++) v[s]=W[1][s0^s]*H[1][s];          /* bond 0->1 has base point layer z=1 */
      for(int i=0;i<9;i++){                                     /* bond 1->2, base layer z=2 */
        dd q=t[0][i+18];int bit=1<<i;
        for(int s=0;s<512;s+=2*bit)for(int r=s;r<s+bit;r++){dd x=v[r],y=v[r+bit];v[r]=x+q*y;v[r+bit]=q*x+y;}
      }
      dd u=0; for(int s=0;s<512;s++) u+=v[s]*H[2][s]*(W[0][s^s0]+W[0][511^s^s0]); /* bond 2->0, base layer z=0, twist n3 */
      tot+=u*H[0][s0];
    }
  }
  return tot/2;
}
static uint64_t rs=88172645463325252ULL;
static dd rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
/* D = (1/216) sum log Z(x,sigma) - log Z */
static dd lastL,last65;
static dd defect(void){
  dd s=0;
  for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)for(int g=0;g<8;g++){
    int s1=(g&1)?0:-1,s2=(g&2)?0:-1,s3=(g&4)?0:-1;            /* + : base coordinate x_i ; - : x_i-1 */
    s+=log(Zunif(t[0][ix(a+s1,b+s2,c)],t[1][ix(a+s1,b,c+s3)],t[2][ix(a,b+s2,c+s3)]));
  }
  lastL=log(Zgen());
  /* printed (1965): plaquette based at v in directions ij belongs to site z = v-e_i-e_j */
  dd q=0; for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)
    q+=log(Zunif(t[0][ix(a+1,b+1,c)],t[1][ix(a+1,b,c+1)],t[2][ix(a,b+1,c+1)]));
  last65=q/27-lastL;
  return s/216-lastL;
}
/* hill climb: minimise J = defect / sum (t_p - mean over its type)^2 ; a negative value would refute the Lemma */
static dd spread(void){dd s=0;for(int y=0;y<3;y++){dd m=0;for(int i=0;i<27;i++)m+=t[y][i];m/=27;for(int i=0;i<27;i++)s+=(t[y][i]-m)*(t[y][i]-m);}return s;}
int main(int argc,char**argv){
  int starts=argc>1?atoi(argv[1]):20; long steps=argc>2?atol(argv[2]):4000;
  masks(); polynomial();
  dd best=1e9,best65=1e9;
  for(int st=0;st<starts;st++){
    dd base[3]={rnd(),rnd(),rnd()}; dd wd=pow(10,-2*rnd());
    for(int y=0;y<3;y++)for(int i=0;i<27;i++){dd w=base[y]+wd*(rnd()-0.5); if(st%3==1) w=rnd()<0.3?base[y]:0; if(w<0)w=0;if(w>1)w=1;t[y][i]=w;}
    if(st%5==4){memset(t,0,sizeof t);dd x=rnd();t[0][ix(0,0,0)]=t[0][ix(0,0,1)]=x; t[1][ix(0,0,0)]=t[1][ix(0,1,0)]=x; t[2][ix(0,0,0)]=t[2][ix(1,0,0)]=x;}
    dd d0=defect(),sp0=spread(); dd J=d0/(sp0+1e-300); dd J65=last65/(sp0+1e-300);
    dd h=0.2;
    for(long k=0;k<steps;k++){
      int y=(int)(3*rnd()),i=(int)(27*rnd()); dd old=t[y][i];
      dd w=old+h*(rnd()-0.5)*2; if(rnd()<0.05)w=(rnd()<0.5)?0:base[y]; if(w<0)w=0;if(w>1)w=1; t[y][i]=w;
      dd sp=spread(); if(sp<1e-6){t[y][i]=old;continue;}
      dd d=defect(); dd Jn=d/sp;
      if(last65/sp<best65)best65=last65/sp;
      if(Jn<J){J=Jn;d0=d;} else t[y][i]=old;
      if(k%1000==999)h*=0.7;
    }
    if(J<best)best=J;
    printf("start %d: least J=%.6e (defect %.3e, spread %.3e)\n",st,J,d0,spread()); fflush(stdout);
  }
  printf("least J over all starts %.6e ; %s ; least (1965) ratio met on the way %.3e\n",best,best<-1e-9?"LEMMA VIOLATED":"no violation",best65);
  return 0;
}
