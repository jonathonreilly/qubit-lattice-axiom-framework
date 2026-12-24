/* Z2 gauge model on the 3^3 torus, weights 1+q_p s_p, q_p>=0 : exact partition function through the dual spin sum
   Z(q) = 1/2 sum_{winding bits w} sum_{27 spins} prod_{dual edges} q_e^{[s_x+s_y+w_a]}.
   dual site = cube c ; face with normal a based at v = dual edge (v-e_a, v).
   Tests: (P) printed (1965): Z <= prod_z Zunif(z)^(1/27), faces of type normal a based at z+e_i+e_j
          (C) corrected (1965'): Z <= prod_{c,k} Zunif(faces normal a based at c+k_a e_a)^(1/216).
   Random weights and an uphill search that tries to violate (C). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t st; static double rn(void){ st^=st<<13; st^=st>>7; st^=st<<17; return (st>>11)*(1.0/9007199254740992.0); }
static int id(int x,int y,int z){return ((x%3+3)%3)+3*((y%3+3)%3)+9*((z%3+3)%3);} 
/* q[a][v] : face normal a based at v */
static double Z(double q[3][27]){ static double D[3][4][512]; 
  for(int z=0;z<3;z++)for(int w=0;w<4;w++)for(int s=0;s<512;s++){ double p=1; for(int y=0;y<3;y++)for(int x=0;x<3;x++){ int b=s>>(x+3*y)&1,bx=s>>((x+2)%3+3*y)&1,by=s>>(x+3*((y+2)%3))&1; int v=id(x,y,z); if(b^bx^((w&1)&&x==0))p*=q[0][v]; if(b^by^((w>>1&1)&&y==0))p*=q[1][v]; } D[z][w][s]=p; }
  double tot=0; static double f[512]; for(int w=0;w<4;w++){ for(int s0=0;s0<256;s0++){ /* global flip symmetry: factor 2 cancels the 1/2 */ 
      memset(f,0,sizeof f); f[s0]=D[0][w][s0]; for(int z=1;z<=3;z++){ for(int b=0;b<9;b++){ double qq=q[2][id(b%3,b/3,z)]; for(int s=0;s<512;s++)if(!(s>>b&1)){ double A=f[s],B=f[s|1<<b]; f[s]=A+qq*B; f[s|1<<b]=B+qq*A; } } if(z<3)for(int s=0;s<512;s++)f[s]*=D[z][w][s]; }
      tot+=f[s0]+f[511^s0]; } } return tot; }
static int KMAXU; static double ku[4096][3],vu[4096];
static double Zu(double a,double b,double c){ for(int i=0;i<KMAXU;i++)if(ku[i][0]==a&&ku[i][1]==b&&ku[i][2]==c)return vu[i]; double q[3][27]; for(int v=0;v<27;v++){q[0][v]=a;q[1][v]=b;q[2][v]=c;} double z=log(Z(q)); if(KMAXU<4096){ku[KMAXU][0]=a;ku[KMAXU][1]=b;ku[KMAXU][2]=c;vu[KMAXU++]=z;} return z; }
static double printed(double q[3][27]){ double s=0; for(int z=0;z<27;z++){ int x[3]={z%3,z/3%3,z/9}; s+=Zu(q[0][id(x[0],x[1]+1,x[2]+1)],q[1][id(x[0]+1,x[1],x[2]+1)],q[2][id(x[0]+1,x[1]+1,x[2])]); } return s/27; }
static double corrected(double q[3][27]){ double s=0; for(int c=0;c<27;c++){ int x[3]={c%3,c/3%3,c/9}; for(int k=0;k<8;k++) s+=Zu(q[0][id(x[0]+(k&1),x[1],x[2])],q[1][id(x[0],x[1]+(k>>1&1),x[2])],q[2][id(x[0],x[1],x[2]+(k>>2&1))]); } return s/216; }
int main(int argc,char**argv){ st=88172645463325252ull; double q[3][27];
  /* checks */ for(int a=0;a<3;a++)for(int v=0;v<27;v++)q[a][v]=1; printf("all one: Z=%.0f (2^29=%d)\n",Z(q),1<<29); for(int v=0;v<27;v++){q[0][v]=q[1][v]=q[2][v]=0.415;} printf("T_0.415(0)=%.6f\n",Z(q));
  memset(q,0,sizeof q); q[0][id(0,0,0)]=q[0][id(1,0,0)]=q[1][id(0,0,0)]=q[1][id(0,1,0)]=q[2][id(0,0,0)]=q[2][id(0,0,1)]=1; printf("one cube: Z=%.6f printed bound=%.6f corrected bound=%.6f\n",Z(q),exp(printed(q)),exp(corrected(q)));
  double lv[4]={1,0.415,0.7,0.2}; int fp=0,fc=0,n=0; double worst=1e9; int per=argc>1?atoi(argv[1]):150;
  for(int L=0;L<4;L++)for(int dn=0;dn<5;dn++)for(int i=0;i<per;i++){ double dens=0.1+0.18*dn; for(int a=0;a<3;a++)for(int v=0;v<27;v++)q[a][v]=rn()<dens?lv[L]:0; double z=log(Z(q)),c=corrected(q),p=printed(q); n++; if(z>p+1e-12)fp++; if(z>c+1e-12)fc++; double sl=c-z; if(z>1e-9&&sl/z<worst)worst=sl/z; }
  printf("random 0/q weights: %d samples, printed fails %d, corrected fails %d, smallest relative slack of corrected (log bound - log Z)/log Z = %.4f\n",n,fp,fc,worst);
  /* close to uniform weights, where (1965') is an equality */
  double val[4]={0,0.2,0.5,1}; int bad=0,tot=0; double mn=1e9,worst2=1e9; int per2=argc>2?atoi(argv[2]):60;
  for(int i=0;i<64;i++){ double u0[3]={val[i&3],val[i>>2&3],val[i>>4]}; for(int j=0;j<per2;j++){ for(int a=0;a<3;a++)for(int v=0;v<27;v++)q[a][v]=u0[a]; int m=1+(int)(8*rn()),ch=0; for(int k=0;k<m;k++){ int a=(int)(3*rn()),v=(int)(27*rn()); double x=val[(int)(4*rn())]; if(x!=q[a][v]){q[a][v]=x;ch++;} }
      if(!ch)continue; double z=log(Z(q)),c=corrected(q); tot++; if(z>c+1e-11)bad++; if(c-z<mn)mn=c-z; double base=Zu(u0[0],u0[1],u0[2]); double dz=fabs(base-z); if(dz>1e-6&&(c-z)/dz<worst2)worst2=(c-z)/dz; } }
  printf("near uniform: %d samples, corrected fails %d, smallest slack %.3e, smallest slack relative to |change of log Z| %.4f\n",tot,bad,mn,worst2); return 0; }
