// Proposition B.3, (ii)-(iv): explicit Whitney family for D=(0,s)^2; measures the remainder k_e, sum k^2, sum |k| d, sum_q ||T_q||^2, and the sum of minima.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
typedef double complex cd;
static double bmp(double t){return t>0?exp(-1/t):0;} static double stp(double t){double a=bmp(t),b=bmp(1-t);return a/(a+b);}
static double eta(double t){ if(t>.5)return 1-eta(1-t); return t>.2?.5*stp((t-.2)/.2):0; }
static double deta(double t){double h=1e-5;return (eta(t+h)-eta(t-h))/(2*h);}
static int prof=0; static double Rm[20],Rs[20],Mm[20],Ms[20];static int Rn[20];
static double f(double a,double b){ return prof==0?eta(a)*eta(b):4*M_PI*fmin(eta(a),1-eta(a))*(1-eta(b)); }
static double df(int m,double a,double b){double h=1e-5; return m==0?(f(a+h,b)-f(a-h,b))/(2*h):(f(a,b+h)-f(a,b-h))/(2*h);} 
typedef struct{double x,y,j;} Sq; static Sq*sq; static int nsq=0;
static double s;
static void rec(double x,double y,double j){ double d=fmin(fmin(x,y),fmin(s-x-j,s-y-j)); if(sqrt(2)*j<=d){sq[nsq].x=x;sq[nsq].y=y;sq[nsq].j=j;nsq++;return;} if(j<=0.25)return; j/=2; rec(x,y,j);rec(x+j,y,j);rec(x,y+j,j);rec(x+j,y+j,j);} 
static double cut(double u,double a,double b){ // 1 for u<=a, 0 for u>=b
  if(u<=a)return 1; if(u>=b)return 0; return 1-stp((u-a)/(b-a)); }
static double out(double t,double x,double j){ return t<x?x-t:(t>x+j?t-x-j:0);} 
static double ph(const Sq*q,double a,double b){double j=q->j;return cut(out(a,q->x,j),0,j/16)*cut(out(b,q->y,j),0,j/16);} 
static double chi(const Sq*q,double a,double b){double j=q->j;return cut(out(a,q->x,j),j/16,j/8)*cut(out(b,q->y,j),j/16,j/8);} 
int main(int c,char**v){ s=atof(v[1]); prof=atoi(v[2]); int doT=atoi(v[3]); int S=(int)s; sq=malloc(4000000*sizeof(Sq)); rec(0,0,s);
  double lam=log(s); // sum phi on lattice points
  double*sum=calloc((S+1)*(S+1),sizeof(double));
  for(int i=0;i<nsq;i++){Sq*q=&sq[i];int x0=(int)ceil(q->x-q->j/16),x1=(int)floor(q->x+q->j*17/16),y0=(int)ceil(q->y-q->j/16),y1=(int)floor(q->y+q->j*17/16);
    for(int a=x0;a<=x1;a++)for(int b=y0;b<=y1;b++)if(a>=0&&b>=0&&a<=S&&b<=S)sum[a*(S+1)+b]+=ph(q,a,b);}
  double*acc[2]; acc[0]=calloc((S+1)*(S+1),sizeof(double));acc[1]=calloc((S+1)*(S+1),sizeof(double));
  double T2=0,Mi=0; int used=0;
  static double lq[20]; for(int k=3;k<12;k++){int j=1<<k;double l=0;for(int p1=1;p1<=j;p1++)for(int p2=-j;p2<=j;p2++){int r=abs(p2)>p1?abs(p2):p1;l+=pow(r,-3)*sin(2*M_PI*p1/(16.0*j));}lq[k]=l*j;}
  for(int i=0;i<nsq;i++){Sq*q=&sq[i]; if(q->j<8)continue; used++; int j=(int)q->j,kk=(int)lrint(log2(j)); double aq=lam*j/(lq[kk]*s);
    int x0=(int)floor(q->x-j/8.0)-1,y0=(int)floor(q->y-j/8.0)-1,L=(int)(j*1.25)+4; double*F[4]; for(int t=0;t<4;t++)F[t]=calloc(L*L,sizeof(double));
    double sup=0; double grad2[4]={0,0,0,0},l2[4]={0,0,0,0},sp[4]={0,0,0,0};
    for(int a=0;a<L;a++)for(int b=0;b<L;b++){double X=x0+a,Y=y0+b; double ch=chi(q,X,Y); if(ch==0)continue; double th=ph(q,X,Y); if(th>0)th/=sum[(int)X*(S+1)+(int)Y];
      for(int m=0;m<2;m++){double g=th*df(m,X/s,Y/s);F[2*m][a*L+b]=.5*(ch+g);F[2*m+1][a*L+b]=.5*(ch-g);} }
    for(int m=0;m<2;m++)for(int a=0;a<L-1;a++)for(int b=0;b<L-1;b++){int o=a*L+b,o2=m==0?o+L:o+1; int X=x0+a,Y=y0+b; if(X>=0&&Y>=0&&X<=S&&Y<=S) acc[m][X*(S+1)+Y]+=F[2*m][o]*F[2*m][o2]-F[2*m+1][o]*F[2*m+1][o2];}
    (void)sup;
    if(doT){ // T_q(e,l) = aq sum_groups [phi(y)phi(y')G(y-y') - ...],  G_{m,+-}(z)=sum_{+-p_m>0}|p|^-3 e^{i kappa.z}; G_{m,-}=conj G_{m,+}
      int D=2*L; cd*G[2]; for(int m=0;m<2;m++)G[m]=calloc(D*D,sizeof(cd)); 
      cd*e1=malloc(D*(2*j+1)*sizeof(cd)); for(int z=0;z<D;z++)for(int p=-j;p<=j;p++)e1[z*(2*j+1)+p+j]=cexp(_Complex_I*2*M_PI*p*(z-L)/(16.0*j));
      cd*tmp=malloc(D*(2*j+1)*sizeof(cd));
      for(int m=0;m<2;m++){ // separable-ish: sum over p2 first
        for(int z2=0;z2<D;z2++)for(int p1=-j;p1<=j;p1++){cd t=0;for(int p2=-j;p2<=j;p2++){int r=abs(p1)>abs(p2)?abs(p1):abs(p2);if(r==0)continue;int pm=m==0?p1:p2;if(pm<=0)continue;t+=e1[z2*(2*j+1)+p2+j]/((double)r*r*r);}tmp[z2*(2*j+1)+p1+j]=t;}
        for(int z1=0;z1<D;z1++)for(int z2=0;z2<D;z2++){cd t=0;for(int p1=-j;p1<=j;p1++)t+=tmp[z2*(2*j+1)+p1+j]*e1[z1*(2*j+1)+p1+j];G[m][z1*D+z2]=t;} }
      double tq=0; for(int me=0;me<2;me++)for(int a=0;a<L-1;a++)for(int b=0;b<L-1;b++){int o=a*L+b,oy=me==0?o+L:o+1; if(F[0][o]+F[0][oy]+F[1][o]+F[1][oy]==0)continue;
        for(int ml=0;ml<2;ml++)for(int a2=0;a2<L-1;a2++)for(int b2=0;b2<L-1;b2++){int u=a2*L+b2,uy=ml==0?u+L:u+1; if(F[0][u]+F[0][uy]+F[1][u]+F[1][uy]==0)continue;
          int z=(a-a2+L)*D+(b-b2+L); int dye=me==0?D:1,dyl=ml==0?D:1; cd t=0;
          for(int m=0;m<2;m++){cd g00=G[m][z],g10=G[m][z+dye],g01=G[m][z-dyl],g11=G[m][z+dye-dyl]; for(int sg=0;sg<2;sg++){double*p=F[2*m+sg]; cd r=p[oy]*p[uy]*g11-p[oy]*p[u]*g10-p[o]*p[uy]*g01+p[o]*p[u]*g00; t+=sg?conj(r):r;}}
          tq+=creal(t)*creal(t)+cimag(t)*cimag(t);} }
      T2+=aq*aq*tq; {double r=tq/(1+log(j));if(r>Rm[kk])Rm[kk]=r;Rs[kk]+=r;Rn[kk]++;} for(int m=0;m<2;m++)free(G[m]); free(e1);free(tmp);
      // sum of minima inside q, using shells |p|=r (sup and gradient norms per shell from the exact formula ||df||^2)
      int nf=0; double*A=malloc(4*4*(j+1)*(j+1)*sizeof(double)),*B=malloc(4*4*(j+1)*(j+1)*sizeof(double));
      for(int g=0;g<4;g++){double*p=F[g];double su=0;for(int o=0;o<L*L;o++)su=fmax(su,p[o]*p[o]);
        // ||d(phi e^{ikx})||^2 = sum_e phi(x)^2+phi(y)^2-2 phi(x)phi(y)cos(kappa_dir)
        double n2=0,cr[2]={0,0};for(int a=0;a<L-1;a++)for(int b=0;b<L-1;b++){int o=a*L+b;n2+=p[o]*p[o];cr[0]+=p[o]*p[o+L];cr[1]+=p[o]*p[o+1];}
        for(int p1=-j;p1<=j;p1++)for(int p2=-j;p2<=j;p2++){int r=abs(p1)>abs(p2)?abs(p1):abs(p2);if(!r)continue;int pm=g<2?p1:p2;if((g%2==0&&pm<=0)||(g%2==1&&pm>=0))continue;
          double w=pow(r,-3); A[nf]=w*su;B[nf]=w*(4*n2-2*cr[0]*cos(2*M_PI*p1/(16.0*j))-2*cr[1]*cos(2*M_PI*p2/(16.0*j)));nf++;}}
      double mm=0;for(int x=0;x<nf;x++)for(int y=0;y<nf;y++){double u=A[x]*B[y],w=A[y]*B[x];mm+=u<w?u:w;} Mi+=aq*aq*mm; {double r=mm/(1+log(j));if(r>Mm[kk])Mm[kk]=r;Ms[kk]+=r;} free(A);free(B);}
    for(int t=0;t<4;t++)free(F[t]); }
  // remainder
  double k2=0,kd=0,kmax=0,kbdry=0,h2=0; for(int m=0;m<2;m++)for(int a=0;a<=S;a++)for(int b=0;b<=S;b++){int a2=a+(m==0),b2=b+(m==1); if(a2>S||b2>S)continue; int i1=(a>0&&a<S&&b>0&&b<S),i2=(a2>0&&a2<S&&b2>0&&b2<S); if(!i1&&!i2)continue;
     double h=f(a2/s,b2/s)-f(a/s,b/s),k=h-acc[m][a*(S+1)+b]/s; h2+=h*h; double za=a+.5*(m==0),zb=b+.5*(m==1),d=fmin(fmin(za,zb),fmin(s-za,s-zb)); if(!(i1&&i2))kbdry=fmax(kbdry,fabs(k)*s);
     k2+=k*k;kd+=fabs(k)*d;kmax=fmax(kmax,fabs(k)*s*fmax(1,d*d)); }
  printf("prof %d s=%4d squares used %3d | ||h||^2=%.3f  s*max|k|*max(1,d^2)=%.1f  s*sum k^2=%.3f  sum|k|d/log s=%.3f  s|k| on edges touching dQ=%.1e",prof,S,used,h2,kmax,k2*s,kd/lam,kbdry);
  if(doT)printf(" | sum_q||T_q||^2/lam=%.4f  minima(same q)/lam=%.4f",T2/lam,Mi/lam); printf("\n"); if(doT)for(int k=3;k<12;k++)if(Rn[k])printf("     j=%4d: n=%3d  lambda_j=%.3f (>= .5 log j=%.3f)  ||T_q||^2/(a^2(1+log j)): max %.1f mean %.1f ; minima/(a^2(1+log j)): max %.1f mean %.1f ; weight n a^2(1+log j)/lam=%.4f\n",1<<k,Rn[k],lq[k],.5*log(1<<k),Rm[k],Rs[k]/Rn[k],Mm[k],Ms[k]/Rn[k],Rn[k]*pow(lam*(1<<k)/(lq[k]*s),2)*(1+log(1<<k))/lam); }
