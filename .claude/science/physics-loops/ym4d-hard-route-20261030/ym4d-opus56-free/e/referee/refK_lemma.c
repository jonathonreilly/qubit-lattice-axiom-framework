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
int main(int argc,char**argv){
  long ntest=argc>1?atol(argv[1]):300; if(argc>2) rs^=strtoull(argv[2],0,10)*0x9E3779B97F4A7C15ULL;
  masks(); polynomial();
  /* consistency of the two evaluators */
  for(int k=0;k<5;k++){dd x=rnd(),y=rnd(),z=rnd();for(int i=0;i<27;i++){t[0][i]=x;t[1][i]=y;t[2][i]=z;}dd A=Zgen(),B=Zunif(x,y,z);printf("uniform (%.3f,%.3f,%.3f): layer matrix %.12e polynomial %.12e rel diff %.1e, defect %.2e\n",x,y,z,A,B,A/B-1,defect());}
  /* the counterexample to (1965): the six faces of the unit cube at 0 */
  for(int q=1;q<=10;q++){
    dd x=q/10.0; memset(t,0,sizeof t);
    t[0][ix(0,0,0)]=t[0][ix(0,0,1)]=x; t[1][ix(0,0,0)]=t[1][ix(0,1,0)]=x; t[2][ix(0,0,0)]=t[2][ix(1,0,0)]=x;
    dd d=defect();
    printf("cube t=%.1f: Z=%.10f (1+t^6=%.10f)  rhs(1965)=%.10f ((1+t^9)^(2/3)=%.10f) %s   rhs(Lemma)=%.10f %s\n",x,exp(lastL),1+pow(x,6),exp(lastL+last65),pow(1+pow(x,9),2.0/3),last65<0?"(1965) VIOLATED":"ok",exp(lastL+d),d<0?"LEMMA VIOLATED":"ok");
  }
  const char*nm[8]={"uniform[0,1]","bernoulli 0/1","u^4","t*bernoulli","near uniform","closed surface","layered","one-axis var"};
  for(int fam=0;fam<8;fam++){
    dd mn=1e9,mn65=1e9;long v=0,v65=0,nn=ntest;
    for(long k=0;k<nn;k++){
      dd p=rnd(),x=rnd();
      dd base[3]={rnd(),rnd(),rnd()};
      memset(t,0,sizeof t);
      if(fam==5){ /* boundary of a random set of cubes plus random planes, weight x */
        int sp[27];for(int i=0;i<27;i++)sp[i]=rnd()<p*0.5;
        int n1=rnd()<0.3,n2=rnd()<0.3,n3=rnd()<0.3;
        for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++){
          int s=sp[ix(a,b,c)];
          t[0][ix(a,b,c)]=(s^sp[ix(a,b,c-1)]^(n3&&c==0))?x:0; t[1][ix(a,b,c)]=(s^sp[ix(a,b-1,c)]^(n2&&b==0))?x:0; t[2][ix(a,b,c)]=(s^sp[ix(a-1,b,c)]^(n1&&a==0))?x:0; }
      } else {
        dd lay[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)lay[i][j]=rnd();
        dd layb[3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)layb[i][j]=rnd();
        for(int y=0;y<3;y++)for(int i=0;i<27;i++){
          dd u=rnd(),w;
          int c3=i/9;
          if(fam==0)w=u; else if(fam==1)w=u<p; else if(fam==2)w=u*u*u*u; else if(fam==3)w=(u<p)?x:0;
          else if(fam==4){w=base[y]+0.05*(u-0.5);if(w<0)w=0;if(w>1)w=1;}
          else if(fam==6){w=lay[y][c3];}
          else {w=(y==0)?lay[0][c3]:layb[y][c3]*(0.8+0.2*u);}
          t[y][i]=w;
        }
      }
      dd d=defect();
      if(d<mn)mn=d; if(d<-1e-11)v++;
      if(last65<mn65)mn65=last65; if(last65<-1e-11)v65++;
    }
    printf("family %-15s tests %ld: Lemma least defect %.4e violations %ld ; printed (1965) least defect %.4e violations %ld\n",nm[fam],nn,mn,v,mn65,v65); fflush(stdout);
  }
  return 0;
}
