// exact Z and Ztw of the d=3 Z_2 gauge theory (w=exp(-b(1-s))) on boxes (N0,N1,N2), N0,N1 in {1,2,4}, N2=1,2,4,..,Nmax,
// through closed surfaces = domain walls of spins on the cubes (all 8 homology classes).
// Z = sum_{h0,h1} Tr_even T_h^{N2}, Ztw = sum_{h0,h1} Tr_odd T_h^{N2}  (times trivial factor)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int N0,N1,S,dim;static double *D,*v,t01,t02,t12;
static int bit(int c,int x,int y){return (c>>(y*N0+x))&1;}
static void apply(double*u){for(int c=0;c<dim;c++)u[c]*=D[c];for(int l=0;l<S;l++){int st=1<<l;for(int c=0;c<dim;c+=2*st)for(int k=c;k<c+st;k++){double a=u[k],b=u[k+st];u[k]=a+t01*b;u[k+st]=t01*a+b;}}for(int c=0;c<dim;c++)u[c]*=D[c];}
static int*par;static int fnd(int a){while(par[a]!=a){par[a]=par[par[a]];a=par[a];}return a;}static void uni(int a,int b){a=fnd(a);b=fnd(b);if(a<b)par[b]=a;else par[a]=b;}
// lz[p], ltw[p] : logs, p=0..pm ; scaled by s^{N2} with common factor returned in the logs
static void run(int n0,int n1,const double*b,int pm,double*lz,double*ltw){N0=n0;N1=n1;S=n0*n1;dim=1<<S;t01=tanh(b[0]);t02=tanh(b[1]);t12=tanh(b[2]);
 D=malloc(dim*sizeof(double));v=malloc(dim*sizeof(double));par=malloc(dim*sizeof(int));int*sz=malloc(dim*sizeof(int));
 long double ev[16]={0},od[16]={0};int full=dim-1;
 for(int h0=0;h0<2;h0++)for(int h1=0;h1<2;h1++){
  for(int c=0;c<dim;c++){double w=1;for(int y=0;y<N1;y++)for(int x=0;x<N0;x++){int a=bit(c,x,y)^bit(c,(x+1)%N0,y)^(x==N0-1?h0:0);int e=bit(c,x,y)^bit(c,x,(y+1)%N1)^(y==N1-1?h1:0);if(a)w*=t12;if(e)w*=t02;}D[c]=sqrt(w);par[c]=c;sz[c]=0;}
  for(int c=0;c<dim;c++){int a=0,e=0;for(int y=0;y<N1;y++)for(int x=0;x<N0;x++){int s=(x<N0-1)?bit(c,x+1,y):(bit(c,0,y)^h0);a|=s<<(y*N0+x);int r=(y<N1-1)?bit(c,x,y+1):(bit(c,x,0)^h1);e|=r<<(y*N0+x);}uni(c,a);uni(c,e);uni(c,c^full);}
  for(int c=0;c<dim;c++)sz[fnd(c)]++;
  for(int c=0;c<dim;c++)if(fnd(c)==c){memset(v,0,dim*sizeof(double));v[c]=1;apply(v);double w=sz[c];
    ev[0]+=.5L*w*(v[c]+v[c^full]);od[0]+=.5L*w*(v[c]-v[c^full]);int m=1;
    for(int p=1;p<=pm;p++){while(m<(1<<(p-1))){apply(v);m++;}double a=0,e=0;for(int k=0;k<dim;k++){a+=v[k]*v[k];e+=v[k]*v[k^full];}ev[p]+=.5L*w*(a+e);od[p]+=.5L*w*(a-e);}}}
 for(int p=0;p<=pm;p++){lz[p]=logl(ev[p]);ltw[p]=logl(od[p]);}
 free(D);free(v);free(par);free(sz);}
static double LZ[3][3][16],LT[3][3][16];
int main(int argc,char**argv){double b[3]={atof(argv[1]),atof(argv[2]),atof(argv[3])};int pm=atoi(argv[4]);int amax=argc>5?atoi(argv[5]):2;
 // per-volume factor e^{-b}cosh b is linear in the volume and drops out of all d_i, g, o
 for(int a=0;a<=amax;a++)for(int c=0;c<=amax;c++){run(1<<a,1<<c,b,pm,LZ[a][c],LT[a][c]);for(int p=0;p<=pm;p++)printf("Z %d %d %d %.17g %.17g\n",a,c,p,LZ[a][c][p],LT[a][c][p]);fflush(stdout);}
 return 0;}
