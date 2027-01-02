/* Non-abelian subgroups of SU(2): 2T (24), 2O (48) on slice (1,1); Q8 on slice (2,1),(1,2). d=3.
   Inequalities 1.2(a)(b)(c), (Cb), C.1(a)-(d) at random couplings (weak to strong). Dense T, exact traces. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double Q[48][4];static int NG,mul[48][48],inv_[48],neg_[48];
static int find(double*q){for(int i=0;i<NG;i++){double e=0;for(int k=0;k<4;k++)e+=fabs(Q[i][k]-q[k]);if(e<1e-9)return i;}return -1;}
static void gen(int which){NG=0;
  for(int k=0;k<4;k++)for(int s=-1;s<=1;s+=2){for(int j=0;j<4;j++)Q[NG][j]=0;Q[NG++][k]=s;}
  if(which>=24)for(int m=0;m<16;m++){for(int j=0;j<4;j++)Q[NG][j]=(m>>j&1)?.5:-.5;NG++;}
  if(which>=48)for(int a=0;a<4;a++)for(int b=a+1;b<4;b++)for(int m=0;m<4;m++){for(int j=0;j<4;j++)Q[NG][j]=0;Q[NG][a]=(m&1)?M_SQRT1_2:-M_SQRT1_2;Q[NG][b]=(m&2)?M_SQRT1_2:-M_SQRT1_2;NG++;}
  for(int a=0;a<NG;a++)for(int b=0;b<NG;b++){double*p=Q[a],*q=Q[b],r[4]={p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3],p[0]*q[1]+p[1]*q[0]+p[2]*q[3]-p[3]*q[2],p[0]*q[2]-p[1]*q[3]+p[2]*q[0]+p[3]*q[1],p[0]*q[3]+p[1]*q[2]-p[2]*q[1]+p[3]*q[0]};int c=find(r);if(c<0){printf("not closed\n");exit(1);}mul[a][b]=c;}
  for(int a=0;a<NG;a++){double r[4]={Q[a][0],-Q[a][1],-Q[a][2],-Q[a][3]},s[4]={-Q[a][0],-Q[a][1],-Q[a][2],-Q[a][3]};inv_[a]=find(r);neg_[a]=find(s);}}
/* slice with directions (al,be), sides (sa,sb); links: al(x),be(x), x=xa+sa*xb */
static int N,Vs,sa,sb;
static int st(int x,int m){int xa=x%sa,xb=x/sa;if(m==0)xa=(xa+1)%sa;else xb=(xb+1)%sb;return xa+sa*xb;}
static void dec(int s,int*u){for(int l=0;l<2*Vs;l++){u[l]=s%NG;s/=NG;}}
static int enc(int*u){int s=0;for(int l=2*Vs-1;l>=0;l--)s=s*NG+u[l];return s;}
static double*build(double bk0,double bk1,double bV,int twist){ /* returns T/N */
  double*T=malloc(sizeof(double)*(long)N*N);double*e=malloc(sizeof(double)*N);double w[2][48];int u[4],v[4],g[2],x;
  for(int a=0;a<NG;a++){w[0][a]=exp(-bk0*(1-Q[a][0]));w[1][a]=exp(-bk1*(1-Q[a][0]));}
  for(int s=0;s<N;s++){dec(s,u);double V=0;for(x=0;x<Vs;x++){int p=mul[mul[u[x]][u[Vs+st(x,0)]]][inv_[mul[u[Vs+x]][u[st(x,1)]]]];double c=Q[p][0];if(twist&&x==0)c=-c;V+=bV*(1-c);}e[s]=exp(-V/2);}
  int NGa=1;for(x=0;x<Vs;x++)NGa*=NG;
  double*wt=malloc(sizeof(double)*N);int*lst=malloc(sizeof(int)*N);
  for(int s2=0;s2<N;s2++){dec(s2,u);memset(wt,0,sizeof(double)*N);int nl=0;
    for(int h=0;h<NGa;h++){g[0]=h%NG;g[1]=h/NG;for(x=0;x<Vs;x++)for(int m=0;m<2;m++)v[m*Vs+x]=mul[mul[g[x]][u[m*Vs+x]]][inv_[g[st(x,m)]]];int c=enc(v);if(wt[c]==0)lst[nl++]=c;wt[c]+=1.0/NGa;}
    for(int s1=0;s1<N;s1++){double S=0;int a[4];dec(s1,a);for(int k=0;k<nl;k++){dec(lst[k],v);double z=wt[lst[k]];for(int l=0;l<2*Vs;l++)z*=w[l/Vs][mul[a[l]][inv_[v[l]]]];S+=z;}T[(long)s1*N+s2]=S*e[s1]*e[s2]/N;}}
  free(e);free(wt);free(lst);return T;}
static void mm(double*A,double*B,double*C){memset(C,0,sizeof(double)*(long)N*N);for(int i=0;i<N;i++)for(int k=0;k<N;k++){double a=A[(long)i*N+k];double*c=C+(long)i*N,*q=B+(long)k*N;for(int j=0;j<N;j++)c[j]+=a*q[j];}}
static double tr(double*A,int*p){double s=0;for(int i=0;i<N;i++)s+=A[(long)i*N+(p?p[i]:i)];return s;}
static long nc=0,nb=0;
static void chk(const char*nm,double l,double r){nc++;if(l>r*(1+1e-9)+3e-13){nb++;printf("VIOLATION %s %.12g > %.12g\n",nm,l,r);}}
int main(void){srand48(4);
  struct{int g,sa,sb,reps;}cs[]={{24,1,1,40},{48,1,1,3},{8,2,1,2},{8,1,2,2}};
  for(int c=0;c<4;c++){gen(cs[c].g);sa=cs[c].sa;sb=cs[c].sb;Vs=sa*sb;N=1;for(int l=0;l<2*Vs;l++)N*=NG;
    for(int r=0;r<cs[c].reps;r++){double s=pow(10,-1.3+2.1*drand48());double b01=s*drand48(),b02=s*drand48(),b12=s*drand48();
      const int J=5;double Z[5],Zt[5],O[5];double*P,*R=malloc(sizeof(double)*(long)N*N);
      /* time direction 2, slice (n0,n1)=(sa,sb): boxes (sa,sb,2^j) */
      P=build(b02,b12,b01,0);for(int j=0;j<J;j++){Z[j]=tr(P,NULL);if(j<J-1){mm(P,P,R);double*t=P;P=R;R=t;}}free(P);
      P=build(b02,b12,b01,1);for(int j=0;j<J;j++){Zt[j]=tr(P,NULL);if(j<J-1){mm(P,P,R);double*t=P;P=R;R=t;}}free(P);
      double Z1a=Z[0],Zt1a=Zt[0];
      for(int j=0;j<J;j++){double o=(1-Zt[j]/Z[j])/2,g=log(Z[j]/Zt[j]);chk("o>=0",-o,0);chk("o<=g/2",o,g/2);if(o<=.08)chk("g<=2.2o",g,2.2*o);}
      for(int j=0;j+2<J;j++){double d=2*log(Z[j])-log(Z[j+1]),d1=2*log(Z[j+1])-log(Z[j+2]),dt=2*log(Zt[j])-log(Zt[j+1]),dt1=2*log(Zt[j+1])-log(Zt[j+2]);
        chk("d>=0",-d,0);chk("Cb",d1,d);chk("Cb tw",dt1,dt);if(d<=.1)chk("1.2c",d1,.6*d*d);chk("C1d",log(Z[j+2]/Zt[j+2]),3*log(Z[j+1]/Zt[j+1])+d);}
      /* time direction 0, slice directions (1,2) with sides (sa,sb): boxes (2^j,sa,sb); C_1: U_1(x_1=0,y)->- */
      int*perm=malloc(sizeof(int)*N);int u[4];for(int i=0;i<N;i++){dec(i,u);for(int x=0;x<Vs;x++)if(x%sa==0)u[x]=neg_[u[x]];perm[i]=enc(u);}
      P=build(b01,b02,b12,0);double lam=0;for(int j=0;j<J;j++){Z[j]=tr(P,NULL);O[j]=(Z[j]-tr(P,perm))/2;if(j<J-1){mm(P,P,R);double*t=P;P=R;R=t;}}
      /* lambda_0 by power iteration on the last power (2^{J-1}) */
      double*v=malloc(sizeof(double)*N),*w=malloc(sizeof(double)*N);for(int i=0;i<N;i++)v[i]=1;for(int it=0;it<200;it++){double nn=0;for(int i=0;i<N;i++){double q=0;for(int k=0;k<N;k++)q+=P[(long)i*N+k]*v[k];w[i]=q;if(q>nn)nn=q;}lam=nn;for(int i=0;i<N;i++)v[i]=w[i]/nn;}
      double l0=pow(lam,1.0/(1<<(J-1)));free(v);free(w);free(P);free(perm);free(R);
      for(int j=0;j+1<J;j++){double S=Z[j]/pow(l0,1<<j)-1,d=2*log(Z[j])-log(Z[j+1]);chk("C1b o<=S0",O[j]/Z[j],S);if(d<=.1)chk("1.2b",S,.54*d);chk("C1c",O[j+1]/Z[j+1],pow(O[j]/Z[j],2)*exp(d));}
      if(Vs==1){chk("Z(1,1,1) two directions",fabs(Z[0]-Z1a)/Z1a,1e-11);chk("Ztw(1,1,1) two directions",fabs(Z[0]-2*O[0]-Zt1a)/Zt1a,1e-10);}
    }
    printf("group of order %d, slice (%d,%d), N=%d: checks so far %ld, violations %ld\n",NG,sa,sb,N,nc,nb);fflush(stdout);}
}
