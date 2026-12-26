/* GUIDE ONLY (Monte Carlo, no proof): twist response R(h,h) = -Z''/Z at t=0 of Proposition A.3 / Theorem 6(a) on the annulus D_N,
   for the face model on a transverse torus T x T (r=2), all pins = identity, rotation at the transverse site x_0.
   group 1: SU(2).  group 0: the U(1) subgroup, same action, same observable. h = harmonic profile (R does not depend on the profile). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t S[2]={88172645463325252ULL,1234567891234567ULL};
static double U(void){uint64_t a=S[0],b=S[1];S[0]=b;a^=a<<23;S[1]=a^b^(a>>17)^(b>>26);return ((S[1]+b)>>11)*(1.0/9007199254740992.0);}
typedef struct{double a[4];}q4;
static inline q4 mul(q4 x,q4 y){q4 r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static inline q4 dag(q4 x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static inline double ip(q4 x,q4 y){return x.a[0]*y.a[0]+x.a[1]*y.a[1]+x.a[2]*y.a[2]+x.a[3]*y.a[3];}
int main(int argc,char**argv){
  if(argc<8){printf("group N T beta lambda therm meas\n");return 1;}
  int grp=atoi(argv[1]),N=atoi(argv[2]),T=atoi(argv[3]);double beta=atof(argv[4]),lam=atof(argv[5]);int therm=atoi(argv[6]),meas=atoi(argv[7]);
  int R=2*N,L=2*R+3;int NS=L*L;int*in=calloc(NS,sizeof(int));double*h=calloc(NS,sizeof(double));
  #define SI(x,y) (((x)+R+1)*L+(y)+R+1)
  int ns=0;int*lst=malloc(sizeof(int)*NS);
  for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){int m=abs(x)>abs(y)?abs(x):abs(y);int s=SI(x,y);if(m>=N&&m<=2*N){in[s]=(m==N||m==2*N)?1:2;h[s]=m==N?1:(m==2*N?0:2-(double)m/N);if(in[s]==2)lst[ns++]=s;}}
  int nb[4]={L,-L,1,-1};
  for(int it=0;it<20000;it++){double ch=0;for(int i=0;i<ns;i++){int s=lst[i];double a=0;for(int k=0;k<4;k++)a+=h[s+nb[k]];a/=4;ch=fmax(ch,fabs(a-h[s]));h[s]+=1.9*(a-h[s]);}if(ch<1e-13)break;}
  double G=0;for(int s=0;s<NS;s++)if(in[s])for(int k=0;k<4;k+=2){int s2=s+nb[k];if(in[s2])G+=(h[s2]-h[s])*(h[s2]-h[s]);}
  int V=T*T;q4*q=malloc(sizeof(q4)*NS*V*2);for(long i=0;i<(long)NS*V*2;i++){q[i].a[0]=1;q[i].a[1]=q[i].a[2]=q[i].a[3]=0;}
  #define Q(s,x3,x4,al) q[(((long)(s)*T+(x3))*T+(x4))*2+(al)]
  double eps=0.8;long acc=0,tot=0;double sR=0,sR2=0,sE=0;int nm=0;int block=meas/20>0?meas/20:1;double bE=0,bX=0;int bc=0,nb2=0;double totE=0,totX=0;
  for(int sw=0;sw<therm+meas;sw++){
    for(int i=0;i<ns;i++){int s=lst[i];for(int x3=0;x3<T;x3++)for(int x4=0;x4<T;x4++)for(int al=0;al<2;al++){
      q4 st;memset(&st,0,sizeof st);for(int k=0;k<4;k++){q4 z=Q(s+nb[k],x3,x4,al);for(int j=0;j<4;j++)st.a[j]+=beta*z.a[j];}
      if(lam!=0){int p3=(x3+1)%T,p4=(x4+1)%T,m3=(x3+T-1)%T,m4=(x4+T-1)%T;
        q4 a,b;
        if(al==0){ /* q3(x): plaquette at x : q3(x) q4(x+3) q3(x+4)* q4(x)* -> staple = [q4(x+3) q3(x+4)* q4(x)*]^* ; plaquette at x-4: q3(x-4)q4(x-4+3)q3(x)*q4(x-4)* */
          a=mul(mul(Q(s,x3,x4,1),Q(s,x3,p4,0)),dag(Q(s,p3,x4,1)));
          b=mul(mul(dag(Q(s,x3,m4,1)),Q(s,x3,m4,0)),Q(s,p3,m4,1));
        } else { /* q4(x): plaquette at x: tr[q3(x)q4(x+3)q3(x+4)* q4(x)*] -> staple q3(x)q4(x+3)q3(x+4)* ; plaquette at x-3: q3(x-3)q4(x)q3(x-3+4)*q4(x-3)* */
          a=mul(mul(Q(s,x3,x4,0),Q(s,p3,x4,1)),dag(Q(s,x3,p4,0)));
          b=mul(mul(dag(Q(s,m3,x4,0)),Q(s,m3,x4,1)),Q(s,m3,p4,0));
        }
        for(int j=0;j<4;j++)st.a[j]+=lam*(a.a[j]+b.a[j]);}
      q4*o=&Q(s,x3,x4,al);
      for(int hit=0;hit<2;hit++){q4 p;if(grp){double v[3],n2;do{for(int j=0;j<3;j++)v[j]=2*U()-1;n2=v[0]*v[0]+v[1]*v[1]+v[2]*v[2];}while(n2>1||n2<1e-6);double e=eps*U()/sqrt(n2)*1.0;double ang=e*sqrt(n2);double sn=sin(ang)/sqrt(n2);p.a[0]=cos(ang);for(int j=0;j<3;j++)p.a[j+1]=sn*v[j];}
        else{double ang=eps*(2*U()-1);p.a[0]=cos(ang);p.a[1]=p.a[2]=0;p.a[3]=sin(ang);}
        q4 n=mul(p,*o);double d=ip(n,st)-ip(*o,st);tot++;if(d>=0||U()<exp(d)){*o=n;acc++;}}
      }}
    if(sw<therm){if(sw%20==19){double r=(double)acc/tot;if(r>0.6)eps=fmin(3.0,eps*1.1);if(r<0.4)eps*=0.9;acc=tot=0;for(int i=0;i<ns*0;i++);}
      if(sw%50==49)for(long i=0;i<(long)NS*V*2;i++){double n=sqrt(ip(q[i],q[i]));for(int j=0;j<4;j++)q[i].a[j]/=n;}continue;}
    if(sw%200==199)for(long i=0;i<(long)NS*V*2;i++){double n=sqrt(ip(q[i],q[i]));for(int j=0;j<4;j++)q[i].a[j]/=n;}
    /* measure averaged over transverse sites x_0 (equivalent by translation) */
    double E=0,X2=0;for(int x3=0;x3<T;x3++)for(int x4=0;x4<T;x4++){double X[3]={0,0,0},e=0;
      for(int s=0;s<NS;s++)if(in[s])for(int k=0;k<4;k+=2){int s2=s+nb[k];if(!in[s2])continue;double hh=h[s2]-h[s];if(hh==0)continue;
        q4 A[4],B[4];int m3=(x3+T-1)%T,m4=(x4+T-1)%T;A[0]=Q(s,x3,x4,0);B[0]=Q(s2,x3,x4,0);A[1]=Q(s,x3,x4,1);B[1]=Q(s2,x3,x4,1);A[2]=dag(Q(s,m3,x4,0));B[2]=dag(Q(s2,m3,x4,0));A[3]=dag(Q(s,x3,m4,1));B[3]=dag(Q(s2,x3,m4,1));
        for(int l=0;l<4;l++){q4 w=mul(A[l],dag(B[l])); /* <s, g s'> = Re(s s'* g*) ; for g=i/2: = (1/2)(w vec)_1 */
          e+=hh*hh*w.a[0];for(int j=0;j<3;j++)X[j]+=0.5*hh*w.a[j+1];}}
      E+=0.25*beta*e; if(grp)X2+=beta*beta*(X[0]*X[0]+X[1]*X[1]+X[2]*X[2])/3; else X2+=beta*beta*X[2]*X[2];}
    E/=V;X2/=V;bE+=E;bX+=X2;bc++;totE+=E;totX+=X2;nm++;
    if(bc==block){double r=(bE-bX)/bc;sR+=r;sR2+=r*r;nb2++;bE=bX=0;bc=0;}
  }
  double m=sR/nb2,er=sqrt(fmax(0,(sR2/nb2-m*m)/(nb2-1)));
  printf("%s N=%2d T=%d beta=%.2f lambda=%.2f : classical value beta*G=%.4f  R=%.4f +- %.4f  R/(beta G)=%.4f  R*log N=%.3f\n",grp?"SU(2)":"U(1) ",N,T,beta,lam,beta*G,m,er,m/(beta*G),m*log(N));
  return 0;}
