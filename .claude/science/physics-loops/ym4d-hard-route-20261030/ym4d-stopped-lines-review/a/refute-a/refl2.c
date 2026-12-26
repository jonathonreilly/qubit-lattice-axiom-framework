/* (1965) and its replacement (1965') for the Z2 gauge model on the 3^3 torus with plaquette weights 1+q_p s_p, 0<=q_p<=1.
   Own implementation. Z(q)= sum over closed mod-2 surfaces X of prod_{p in X} q_p. Closed surfaces = boundary of a set of cubes + winding planes.
   X_p for the plaquette with normal a at base v: sigma(v)+sigma(v-e_a)+t_a [v_a=0].
   Uniform Z(a,b,c) from the exact table N[n0][n1][n2] of closed surfaces by the three normal areas (enumerated here).
   Then a hill climb over q in [0,1]^81 maximises log Z - log bound. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static unsigned long long S0=88172645463325252ULL; static double rn(){S0^=S0<<13;S0^=S0>>7;S0^=S0<<17;return ((S0>>11)+0.5)*(1.0/9007199254740992.0);}
static double Nt[28][28][28]; static int I(int x,int y,int z){return (x+30)%3+3*((y+30)%3)+9*((z+30)%3);}
static void table(){ /* layer method: count arrays are exact integers (<2^53) in doubles. Generating polynomial by enumeration of layer states with symmetric reduction */
  /* sum over sigma in 2^27, t in 2^3; use transfer over layers with polynomial entries only through histogram of (layer areas) */
  static int hx[2][512],hy[2][512]; for(int t=0;t<2;t++)for(int s=0;s<512;s++){int a=0,b=0; for(int y=0;y<3;y++)for(int x=0;x<3;x++){int c=s>>(x+3*y)&1; a+=c^(s>>((x+2)%3+3*y)&1)^(x==0?t:0); b+=c^(s>>(x+3*((y+2)%3))&1)^(y==0?t:0);} hx[t][s]=a; hy[t][s]=b;}
  for(int tx=0;tx<2;tx++)for(int ty=0;ty<2;ty++)for(int s1=0;s1<512;s1++)for(int s2=0;s2<512;s2++){ int a=hx[tx][s1]+hx[tx][s2],b=hy[ty][s1]+hy[ty][s2],c12=__builtin_popcount(s1^s2); for(int s3=0;s3<512;s3++){ int c=__builtin_popcount(s2^s3),dd=__builtin_popcount(s3^s1); Nt[a+hx[tx][s3]][b+hy[ty][s3]][c12+c+dd]+=.5; Nt[a+hx[tx][s3]][b+hy[ty][s3]][c12+c+9-dd]+=.5; } } }
static double zu(double a,double b,double c){ double pa[28],pb[28],pc[28]; pa[0]=pb[0]=pc[0]=1; for(int i=1;i<28;i++){pa[i]=pa[i-1]*a;pb[i]=pb[i-1]*b;pc[i]=pc[i-1]*c;} double s=0; for(int i=0;i<28;i++)for(int j=0;j<28;j++){double t=0; for(int l=0;l<28;l++)t+=Nt[i][j][l]*pc[l]; s+=t*pa[i]*pb[j];} return s; }
static double Z(double w[3][27]){ static float dummy; double tot=0; for(int t=0;t<8;t++){ static double D[3][512]; for(int z=0;z<3;z++)for(int s=0;s<512;s++){double p=1; for(int y=0;y<3;y++)for(int x=0;x<3;x++){int c=s>>(x+3*y)&1; if(c^(s>>((x+2)%3+3*y)&1)^(x==0?t&1:0))p*=w[0][I(x,y,z)]; if(c^(s>>(x+3*((y+2)%3))&1)^(y==0?t>>1&1:0))p*=w[1][I(x,y,z)];} D[z][s]=p;}
    static double M[512][512]; /* rows start state in layer 0; vectorised over columns */ for(int a=0;a<512;a++)for(int b=0;b<512;b++)M[a][b]=(a==b)?D[0][a]:0;
    /* only even subspace is needed but keep full */ for(int st=1;st<=3;st++){int z=st%3; for(int k=0;k<9;k++){double qv=w[2][I(k%3,k/3,z)],e=1,d=qv; if(z==0&&(t>>2&1)){e=qv;d=1;} int bit=1<<k; for(int s=0;s<512;s++)if(!(s&bit)){double*x=M[s],*y=M[s|bit]; for(int c=0;c<512;c++){double u=x[c],v=y[c]; x[c]=e*u+d*v; y[c]=d*u+e*v;}}} if(st<3)for(int s=0;s<512;s++){double g=D[z][s]; for(int c=0;c<512;c++)M[s][c]*=g;}}
    for(int a=0;a<512;a++)tot+=M[a][a]; } return tot/2; }
static double bS(double w[3][27]){double s=0; for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)s+=log(zu(w[0][I(x,y+1,z+1)],w[1][I(x+1,y,z+1)],w[2][I(x+1,y+1,z)]))/27; return s;}
static double bC(double w[3][27]){double s=0; for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)for(int k=0;k<8;k++)s+=log(zu(w[0][I(x+(k&1),y,z)],w[1][I(x,y+(k>>1&1),z)],w[2][I(x,y,z+(k>>2&1))]))/216; return s;}
int main(int ac,char**av){ table(); double tt=0; for(int i=0;i<28;i++)for(int j=0;j<28;j++)for(int l=0;l<28;l++)tt+=Nt[i][j][l]; printf("total closed surfaces log2=%.6f, N by area 6: ",log2(tt)); double a6=0; for(int i=0;i<=6;i++)for(int j=0;i+j<=6;j++)a6+=Nt[i][j][6-i-j]; printf("%.0f\n",a6);
  static double w[3][27],b[3][27]; memset(w,0,sizeof w); for(int s=0;s<2;s++){w[0][I(s,0,0)]=1;w[1][I(0,s,0)]=1;w[2][I(0,0,s)]=1;}
  for(int f=0;f<3;f++){double q=f==0?1:f==1?.5:.25; for(int a=0;a<3;a++)for(int v=0;v<27;v++)b[a][v]=w[a][v]*q; printf("cube, q=%.2f: log Z=%.6f printed bound %.6f replacement %.6f\n",q,log(Z(b)),bS(b),bC(b));}
  int NS=ac>1?atoi(av[1]):6,NI=ac>2?atoi(av[2]):150; double glob=-1e9; int fp=0,ft=0; long ev=0;
  for(int st=0;st<NS;st++){ double p=rn(),amp=(st%3==0)?1:rn(); for(int a=0;a<3;a++)for(int v=0;v<27;v++)w[a][v]=rn()<p?(st%2?amp:rn()):0; if(st%4==3){memset(w,0,sizeof w); int nc=1+st%5; for(int c=0;c<nc;c++){int x=rn()*3,y=rn()*3,z=rn()*3; for(int s=0;s<2;s++){w[0][I(x+s,y,z)]=amp;w[1][I(x,y+s,z)]=amp;w[2][I(x,y,z+s)]=amp;}}}
    double cur=log(Z(w)); double sc=cur/(bC(w)+1e-300); if(sc!=sc)sc=0; ft++; if(cur>bS(w)+1e-12)fp++; double init=sc; for(int it=0;it<NI;it++){ memcpy(b,w,sizeof w); int m=1+(int)(rn()*4); for(int j=0;j<m;j++){int a=rn()*3,v=rn()*27; double r=rn(); b[a][v]=r<.2?0:r<.3?1:r<.6?fmin(1,b[a][v]*(0.7+0.6*rn())):rn();} double lz=log(Z(b)),lb=bC(b); double s2=lb>1e-7?lz/lb:0; ev++; if(s2>sc){sc=s2;memcpy(w,b,sizeof w);} } double nz=0; for(int a=0;a<3;a++)for(int v=0;v<27;v++)nz+=w[a][v]>0; ft++; if(log(Z(w))>bS(w)+1e-12)fp++;
    if(sc>glob)glob=sc; printf("start %d: ratio log Z/log bound initial %.5f, after climb %.6f (active %d, log Z=%.4f)\n",st,init,sc,(int)nz,log(Z(w))); fflush(stdout);} printf("max over all of log Z / log(replacement bound) = %.9f (must be <=1), evaluations %ld; printed bound violated at %d of %d start/end points\n",glob,ev,fp,ft); }
