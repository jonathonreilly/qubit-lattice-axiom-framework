/* Test of the linear algebra in Step 2 (f) of the one-cube proof of Theorem 7.
   Twisted box l1 x l2 x l3 x l4 (twist in the plane (1,2)), one colour at a time.
   Colour signs on crossing links: colour i: (+,-), j: (-,+), k: (-,-) in directions 1,2.
   N_T = 1-forms vanishing on the comb tree T.  H = d* W d compressed to N_T.
   t = vector with entries 1 - sign on the links outside T.
   Checks: (1) H t = 0;  (2) det_perp(H) det(L0)^2 = |t|^2 det(Q),  Q = d* W d + D D*;
           (3) smallest eigenvalue of H on the complement of t, largest eigenvalue.
   W = 1 + alpha * (twisted Laplacian on 2-forms, componentwise): scalar convolution, W(0)=1. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int l[4], v;
static int col;               /* 0,1,2 */
static double sgn1[3]={1,-1,-1}, sgn2[3]={-1,1,-1};
static int site(const int *x){return x[0]+l[0]*(x[1]+l[1]*(x[2]+l[2]*x[3]));}
static void coords(int s,int *x){for(int m=0;m<4;m++){x[m]=s%l[m];s/=l[m];}}
/* neighbour x+e_m with sign of the transport */
static int nb(int s,int m,double *sg){int x[4];coords(s,x);*sg=1;x[m]++;if(x[m]==l[m]){x[m]=0;if(m==0)*sg=sgn1[col];if(m==1)*sg=sgn2[col];}return site(x);}
static int intree(int s,int m){int x[4];coords(s,x);
  if(x[m]==l[m]-1) return 0;               /* crossing */
  if(m==3) return 1;
  if(m==2) return x[3]==0;
  if(m==1) return x[2]==0&&x[3]==0;
  return x[1]==0&&x[2]==0&&x[3]==0;}
/* log|det| and sign by LU, destroys a */
static double logdet(double *a,int n,int *sign){double r=0;*sign=1;
  for(int k=0;k<n;k++){int p=k;for(int i=k+1;i<n;i++)if(fabs(a[i*(size_t)n+k])>fabs(a[p*(size_t)n+k]))p=i;
    if(p!=k){for(int j=0;j<n;j++){double t=a[k*(size_t)n+j];a[k*(size_t)n+j]=a[p*(size_t)n+j];a[p*(size_t)n+j]=t;}*sign=-*sign;}
    double d=a[k*(size_t)n+k];if(d<0)*sign=-*sign;r+=log(fabs(d));
    for(int i=k+1;i<n;i++){double f=a[i*(size_t)n+k]/d;if(f==0)continue;double *ri=a+i*(size_t)n,*rk=a+k*(size_t)n;for(int j=k+1;j<n;j++)ri[j]-=f*rk[j];}}
  return r;}
int main(int argc,char **argv){
  if(argc<6){printf("usage: l1 l2 l3 l4 alpha\n");return 1;}
  for(int m=0;m<4;m++)l[m]=atoi(argv[1+m]);double alpha=atof(argv[5]);
  v=l[0]*l[1]*l[2]*l[3];int E=4*v,P=6*v;
  int pr[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
  for(col=0;col<3;col++){
    double *d=calloc((size_t)P*E,sizeof(double)),*D=calloc((size_t)E*v,sizeof(double)),*W=calloc((size_t)v*v,sizeof(double));
    for(int s=0;s<v;s++){double sg;
      for(int m=0;m<4;m++){int n=nb(s,m,&sg);D[(size_t)(4*s+m)*v+n]+=sg;D[(size_t)(4*s+m)*v+s]-=1;}
      for(int q=0;q<6;q++){int m=pr[q][0],n=pr[q][1];size_t row=(size_t)(6*s+q)*E;double a,b;
        int sm=nb(s,m,&a),sn=nb(s,n,&b);
        d[row+4*sm+n]+=a;d[row+4*s+n]-=1;d[row+4*sn+m]-=b;d[row+4*s+m]+=1;}}
    /* L0 = D*D (v x v), W = 1 + alpha L0 on every face component */
    double *L0=calloc((size_t)v*v,sizeof(double));
    for(int e=0;e<E;e++)for(int i=0;i<v;i++){double x=D[(size_t)e*v+i];if(x==0)continue;for(int j=0;j<v;j++)L0[(size_t)i*v+j]+=x*D[(size_t)e*v+j];}
    for(int i=0;i<v;i++)for(int j=0;j<v;j++)W[(size_t)i*v+j]=(i==j)+alpha*L0[(size_t)i*v+j];
    /* Wd */
    double *Wd=calloc((size_t)P*E,sizeof(double));
    for(int q=0;q<6;q++)for(int i=0;i<v;i++)for(int j=0;j<v;j++){double w=W[(size_t)i*v+j];if(w==0)continue;double *a=Wd+(size_t)(6*i+q)*E,*b=d+(size_t)(6*j+q)*E;for(int e=0;e<E;e++)a[e]+=w*b[e];}
    double *K=calloc((size_t)E*E,sizeof(double));
    for(int p=0;p<P;p++)for(int e=0;e<E;e++){double x=d[(size_t)p*E+e];if(x==0)continue;double *b=Wd+(size_t)p*E,*k=K+(size_t)e*E;for(int f=0;f<E;f++)k[f]+=x*b[f];}
    double *Q=malloc((size_t)E*E*sizeof(double));memcpy(Q,K,(size_t)E*E*sizeof(double));
    for(int e=0;e<E;e++)for(int f=0;f<E;f++){double x=0;for(int i=0;i<v;i++)x+=D[(size_t)e*v+i]*D[(size_t)f*v+i];Q[(size_t)e*E+f]+=x;}
    int *idx=malloc(E*sizeof(int)),n=0;for(int e=0;e<E;e++)if(!intree(e/4,e%4))idx[n++]=e;
    double *H=malloc((size_t)n*n*sizeof(double)),*t=calloc(n,sizeof(double));double tt=0;
    for(int a=0;a<n;a++){int s=idx[a]/4,m=idx[a]%4;double sg;nb(s,m,&sg);t[a]=1-sg;tt+=t[a]*t[a];for(int b=0;b<n;b++)H[(size_t)a*n+b]=K[(size_t)idx[a]*E+idx[b]];}
    double res=0;for(int a=0;a<n;a++){double x=0;for(int b=0;b<n;b++)x+=H[(size_t)a*n+b]*t[b];if(fabs(x)>res)res=fabs(x);}
    /* det on the complement of t: det(H + t t^T/|t|^2) */
    double *Hp=malloc((size_t)n*n*sizeof(double));
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)Hp[(size_t)a*n+b]=H[(size_t)a*n+b]+t[a]*t[b]/tt;
    double *copy=malloc((size_t)n*n*sizeof(double));memcpy(copy,Hp,(size_t)n*n*sizeof(double));
    int s1,s2,s3;double ld=logdet(copy,n,&s1);
    double *L0c=malloc((size_t)v*v*sizeof(double));memcpy(L0c,L0,(size_t)v*v*sizeof(double));double l0=logdet(L0c,v,&s2);
    double lq=logdet(Q,E,&s3);
    /* extreme eigenvalues of Hp by power iteration; smallest via inverse iteration with the LU-free CG */
    double *x=malloc(n*sizeof(double)),*y=malloc(n*sizeof(double));for(int a=0;a<n;a++)x[a]=sin(1.0+a*a);
    double lam=0;for(int it=0;it<300;it++){double nn=0;for(int a=0;a<n;a++){y[a]=0;for(int b=0;b<n;b++)y[a]+=Hp[(size_t)a*n+b]*x[b];nn+=y[a]*y[a];}nn=sqrt(nn);lam=nn;for(int a=0;a<n;a++)x[a]=y[a]/nn;}
    /* inverse iteration on the complement of t (project out t) */
    for(int a=0;a<n;a++)x[a]=cos(3.0+a);double mu=0;
    double *r=malloc(n*sizeof(double)),*p=malloc(n*sizeof(double)),*z=malloc(n*sizeof(double));
    for(int it=0;it<40;it++){double c=0;for(int a=0;a<n;a++)c+=x[a]*t[a];for(int a=0;a<n;a++)x[a]-=c*t[a]/tt;double nn=0;for(int a=0;a<n;a++)nn+=x[a]*x[a];nn=sqrt(nn);for(int a=0;a<n;a++)x[a]/=nn;
      for(int a=0;a<n;a++){z[a]=0;r[a]=x[a];p[a]=r[a];}double rr=1;
      for(int k=0;k<4*n&&rr>1e-24;k++){double pp=0;for(int a=0;a<n;a++){y[a]=0;for(int b=0;b<n;b++)y[a]+=Hp[(size_t)a*n+b]*p[b];pp+=p[a]*y[a];}double al=rr/pp,rn=0;for(int a=0;a<n;a++){z[a]+=al*p[a];r[a]-=al*y[a];rn+=r[a]*r[a];}double be=rn/rr;rr=rn;for(int a=0;a<n;a++)p[a]=r[a]+be*p[a];}
      double q=0;for(int a=0;a<n;a++)q+=x[a]*z[a];mu=1/q;memcpy(x,z,n*sizeof(double));}
    printf("box %dx%dx%dx%d colour %d alpha %.2f: |Ht|=%.1e  log det_perp H + 2 log det L0 - log|t|^2 - log det Q = %.3e  (signs %d %d %d)  min eig on t^perp %.5f  max %.3f\n",
      l[0],l[1],l[2],l[3],col,alpha,res,ld+2*l0-log(tt)-lq,s1,s2,s3,mu,lam);
    free(d);free(D);free(W);free(L0);free(Wd);free(K);free(Q);free(idx);free(H);free(t);free(Hp);free(copy);free(L0c);free(x);free(y);free(r);free(p);free(z);
  }
  return 0;}
