/* Independent check of the test family of Proposition A.3, Step 2, items (a)-(d), on the full annulus D_N.
   |T|_HS^2 = sum_{p,p'} |<u_p,u_p'>|^2 is computed exactly in mode space. No sampling. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
static double st(double t){ if(t<=0)return 1; if(t>=1)return 0; double a=exp(-1/(1-t)),b=exp(-1/t); return a/(a+b);} /* C-infinity step */
static double prof(double s){return st((fabs(s)-1.1)/0.8);}                  /* 1 on [-1.1,1.1], 0 beyond 1.9 */
static double Theta(double x,double y){return prof(x)*prof(y);}
static double dprof(double s){double h=1e-5;return (prof(s+h)-prof(s-h))/(2*h);}
static double gm(int m,double x,double y){return m==0?dprof(x)*prof(y):prof(x)*dprof(y);}
static double chi(double x,double y){double r=fmax(fabs(x),fabs(y));return (1-st((r-1.01)/0.08))*st((r-1.91)/0.08);}
static double phi(int g,double x,double y){int m=g>>1;double s=(g&1)?-1:1;return 0.5*(chi(x,y)+s*gm(m,x,y));}
int main(int argc,char**argv){
  for(int ai=1;ai<argc;ai++){
    int N=atoi(argv[ai]); int R=2*N, S=2*R+1; int sz=S+2; /* sites -2N..2N, plus a margin for x+e_j */
    #define IN(x,y) (abs(x)<=R&&abs(y)<=R&&(abs(x)>=N||abs(y)>=N))
    #define ID(x,y) (((x)+R)*(S)+((y)+R))
    double *ph[4]; for(int g=0;g<4;g++){ph[g]=malloc(sizeof(double)*S*S);for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++)ph[g][ID(x,y)]=IN(x,y)?phi(g,(double)x/N,(double)y/N):0;}
    double W=2*M_PI/(16.0*N);
    double lam=0; for(int p1=1;p1<=N;p1++)for(int p2=-N;p2<=N;p2++){double r=fmax(p1,abs(p2));lam+=pow(r,-3)*sin(W*p1);} lam*=N;
    /* (a),(b) */
    double h2=0,l1=0,maxh=0,ident=0; long ne=0;
    for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++)if(IN(x,y))for(int j=0;j<2;j++){int x2=x+(j==0),y2=y+(j==1);if(!IN(x2,y2))continue;ne++;
      double h=Theta((double)x2/N,(double)y2/N)-Theta((double)x/N,(double)y/N);
      double hh=(ph[2*j][ID(x,y)]*ph[2*j][ID(x2,y2)]-ph[2*j+1][ID(x,y)]*ph[2*j+1][ID(x2,y2)])/N;
      h2+=h*h;l1+=fabs(h-hh);maxh=fmax(maxh,fabs(h+hh));
      if(N<=16||(x*31+y*17+j)%97==0){ /* identity sum S(f,f*) = -i lam hh */
        cd tot=0; for(int g=0;g<4;g++){int m=g>>1,sg=(g&1)?-1:1;double pp=ph[g][ID(x,y)]*ph[g][ID(x2,y2)];if(pp==0)continue;double s=0;
          for(int p1=-N;p1<=N;p1++)for(int p2=-N;p2<=N;p2++){int pm=m==0?p1:p2;if(sg*pm<=0)continue;double r=fmax(abs(p1),abs(p2));s+=pow(r,-3)*sin(W*(j==0?p1:p2));}
          tot+=-I*pp*s;}
        ident=fmax(ident,cabs(tot+I*lam*hh)); }
    }
    /* norms and min-sum */
    int M=0; int*G=malloc(sizeof(int)*8*(S+4)*(S+4)),*A=malloc(sizeof(int)*8*(S+4)*(S+4)),*B=malloc(sizeof(int)*8*(S+4)*(S+4));
    for(int g=0;g<4;g++){int m=g>>1,sg=(g&1)?-1:1;for(int p1=-N;p1<=N;p1++)for(int p2=-N;p2<=N;p2++){int pm=m==0?p1:p2;if((p1||p2)&&sg*pm>0){G[M]=g;A[M]=p1;B[M]=p2;M++;}}}
    /* transforms: for groups g,g', direction j, products of phi at the two ends of the edge */
    int D=2*N, DS=2*D+1;
    cd *tr=calloc((size_t)4*4*2*4*DS*DS,sizeof(cd));
    #define TR(g,gp,j,k,d1,d2) tr[((((((size_t)(g)*4+(gp))*2+(j))*4+(k))*DS+(d1)+D))*DS+(d2)+D]
    cd*tmp=malloc(sizeof(cd)*DS*S);
    for(int g=0;g<4;g++)for(int gp=0;gp<4;gp++)for(int j=0;j<2;j++)for(int k=0;k<4;k++){
      for(int xi=0;xi<S;xi++)for(int d2=-D;d2<=D;d2++){cd s=0;int x=xi-R;for(int y=-R;y<=R;y++){int x2=x+(j==0),y2=y+(j==1);if(!IN(x,y)||!IN(x2,y2))continue;
          double a=(k&1)?ph[g][ID(x2,y2)]:ph[g][ID(x,y)], b=(k&2)?ph[gp][ID(x2,y2)]:ph[gp][ID(x,y)]; if(a==0||b==0)continue; s+=a*b*cexp(I*W*d2*y);}
        tmp[xi*DS+d2+D]=s;}
      for(int d1=-D;d1<=D;d1++)for(int d2=-D;d2<=D;d2++){cd s=0;for(int xi=0;xi<S;xi++)s+=tmp[xi*DS+d2+D]*cexp(I*W*d1*(xi-R));TR(g,gp,j,k,d1,d2)=s;}
    }
    double*r=malloc(sizeof(double)*M),*u2=malloc(sizeof(double)*M),*f2=malloc(sizeof(double)*M); double sup[4]; for(int g=0;g<4;g++){sup[g]=0;for(int i=0;i<S*S;i++)sup[g]=fmax(sup[g],fabs(ph[g][i]));}
    for(int i=0;i<M;i++){r[i]=fmax(abs(A[i]),abs(B[i]));f2[i]=pow(r[i],-3)*sup[G[i]]*sup[G[i]];}
    double T2=0; double maxoff=0;
    cd ex[2][2*N+1]; for(int q=-N;q<=N;q++){ex[0][q+N]=cexp(I*W*q);}
    for(int i=0;i<M;i++)for(int k=i;k<M;k++){ /* <u_i, u_k*> = sum_e u_i(e) conj(u_k(e)) */
      int d1=A[i]-A[k],d2=B[i]-B[k]; cd s=0; for(int j=0;j<2;j++){cd ei=ex[0][(j==0?A[i]:B[i])+N],ek=conj(ex[0][(j==0?A[k]:B[k])+N]);
        s+=TR(G[i],G[k],j,3,d1,d2)*ei*ek-TR(G[i],G[k],j,1,d1,d2)*ei-TR(G[i],G[k],j,2,d1,d2)*ek+TR(G[i],G[k],j,0,d1,d2);}
      s*=pow(r[i]*r[k],-1.5); double a=creal(s)*creal(s)+cimag(s)*cimag(s); T2+=(i==k)?a:2*a; if(i==k)u2[i]=creal(s); }
    double ms=0; for(int i=0;i<M;i++)for(int k=0;k<M;k++)ms+=fmin(f2[i]*u2[k],f2[k]*u2[i]);
    double L=1+log(N), ub=0,fb=0; for(int i=0;i<M;i++){ub=fmax(ub,u2[i]*r[i]);fb=fmax(fb,f2[i]*pow(r[i],3));}
    printf("N=%4d edges=%ld lam/logN=%.4f |h|^2=%.3f N*max|h+hh|=%.3f N*sum|h-hh|=%.3f ident.err=%.1e  |T|^2=%.1f |T|^2/(1+logN)=%.2f  minsum=%.1f minsum/(1+logN)=%.2f  max r|u|^2=%.2f |T|^2/lam^2=%.2f minsum/lam^2=%.2f\n",
      N,ne,lam/log(N),h2,N*maxh,N*l1,ident,T2,T2/L,ms,ms/L,ub,T2/lam/lam,ms/lam/lam); fflush(stdout);
    for(int g=0;g<4;g++)free(ph[g]);free(G);free(A);free(B);free(tr);free(tmp);free(r);free(u2);free(f2);
  }
  return 0;
}
