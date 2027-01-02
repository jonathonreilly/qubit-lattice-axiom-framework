// (A.2) and (A.1) for spins on S^2 (system (E1)), NON-bilinear bonds w = b1 t + b2 t^2 + b3 t^3, t = s.s', both signs,
// three free sites forming a triangle + three pinned sites, three complex test functions.
// Generators a,b,c = cross products with e1,e2,e3. Derivative tensors of each bond by multi-dual numbers (exact to order 4).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
typedef struct{double v[16];}M; // coefficients of products of t_k over subsets (t_k^2=0)
static M mz(void){M r;memset(&r,0,sizeof r);return r;}
static M mc(double c){M r=mz();r.v[0]=c;return r;}
static M ma(M a,M b){for(int i=0;i<16;i++)a.v[i]+=b.v[i];return a;}
static M ms(M a,double c){for(int i=0;i<16;i++)a.v[i]*=c;return a;}
static M mm(M a,M b){M r=mz();for(int i=0;i<16;i++)if(a.v[i]!=0)for(int j=0;j<16;j++)if(!(i&j))r.v[i|j]+=a.v[i]*b.v[j];return r;}
typedef struct{double x[3];}V;static double d3(V a,V b){return a.x[0]*b.x[0]+a.x[1]*b.x[1]+a.x[2]*b.x[2];}
static V rs(void){double z=2*drand48()-1,p=2*M_PI*drand48(),s=sqrt(1-z*z);V r={{s*cos(p),s*sin(p),z}};return r;}
#define NE 8
typedef struct{int x,y;double b1,b2,b3;}E;static E ed[NE];
// gens[k] in {0,1,2}: generator for t_k. returns w(s, exp(sum t_k g_k) s') - multi-dual
static M bond(const E*e,V s,V sp,const int*g){M A[3]={mz(),mz(),mz()};for(int k=0;k<4;k++)A[g[k]].v[1<<k]+=1;
 M u[3],tot[3];for(int i=0;i<3;i++){u[i]=mc(sp.x[i]);tot[i]=u[i];}double fac=1;
 for(int n=1;n<=4;n++){M w[3];for(int i=0;i<3;i++){int j=(i+1)%3,l=(i+2)%3;w[i]=ma(mm(A[j],u[l]),ms(mm(A[l],u[j]),-1));}fac/=n;for(int i=0;i<3;i++){u[i]=w[i];tot[i]=ma(tot[i],ms(w[i],fac));}}
 M t=mz();for(int i=0;i<3;i++)t=ma(t,ms(tot[i],s.x[i]));M t2=mm(t,t),t3=mm(t2,t);return ma(ma(ms(t,e->b1),ms(t2,e->b2)),ms(t3,e->b3));}
static double gx[64],gw[64];static void gl(int n){for(int i=0;i<n;i++){double x=cos(M_PI*(i+0.75)/(n+0.5));for(int it=0;it<100;it++){double p0=1,p1=x;for(int k=2;k<=n;k++){double p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;}double dp=n*(x*p1-p0)/(x*x-1),dx=p1/dp;x-=dx;if(fabs(dx)<1e-15){gw[i]=2/((1-x*x)*dp*dp);break;}gw[i]=2/((1-x*x)*dp*dp);}gx[i]=x;}}
int main(int argc,char**argv){int nz=atoi(argv[1]),np=2*nz;double sc=atof(argv[2]);srand48(atoi(argv[3]));int nq=nz*np;gl(nz);V*q=malloc(nq*sizeof(V));double*w=malloc(nq*8);
 for(int i=0;i<nz;i++)for(int j=0;j<np;j++){double s=sqrt(1-gx[i]*gx[i]),p=2*M_PI*(j+0.5)/np;V r={{s*cos(p),s*sin(p),gx[i]}};q[i*np+j]=r;w[i*np+j]=gw[i]/2/np;}
 int xy[NE][2]={{0,1},{1,2},{0,2},{0,3},{4,1},{2,5},{3,2},{1,5}};for(int e=0;e<NE;e++){ed[e].x=xy[e][0];ed[e].y=xy[e][1];ed[e].b1=sc*(2*drand48()-1);ed[e].b2=sc*(2*drand48()-1);ed[e].b3=0.5*sc*(2*drand48()-1);}
 V pin[3];for(int i=0;i<3;i++)pin[i]=rs();
 enum{NF=3};C f[NF][6];memset(f,0,sizeof f);for(int i=0;i<NF;i++)for(int x=0;x<3;x++)f[i][x]=(2*drand48()-1)+I*(2*drand48()-1);
 C u[NF][NE];for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)u[i][e]=f[i][ed[e].y]-f[i][ed[e].x];
 C Sij[NF][NF][NE],Q[NE];for(int e=0;e<NE;e++)Q[e]=0;
 for(int i=0;i<NF;i++)for(int j=0;j<NF;j++)for(int e=0;e<NE;e++)Sij[i][j][e]=0.5*(f[i][ed[e].x]*f[j][ed[e].y]-f[j][ed[e].x]*f[i][ed[e].y]);
 for(int i=0;i<NF;i++)for(int e=0;e<NE;e++)Q[e]+=0.5*(f[i][ed[e].x]*conj(f[i][ed[e].y])-conj(f[i][ed[e].x])*f[i][ed[e].y]);
 int gab[4]={0,1,0,1},gcc[4]={2,2,2,2};
 // tables: T[e][ix][iy][16], Tc[e][..][2] : first and second derivative along c
 static double*T[NE],*Tc[NE];int dim[NE][2];double bh=0;
 for(int e=0;e<NE;e++){int a=ed[e].x<3?nq:1,b=ed[e].y<3?nq:1;dim[e][0]=a;dim[e][1]=b;T[e]=malloc((size_t)a*b*16*8);Tc[e]=malloc((size_t)a*b*2*8);
  for(int i=0;i<a;i++)for(int j=0;j<b;j++){V s=ed[e].x<3?q[i]:pin[ed[e].x-3],sp=ed[e].y<3?q[j]:pin[ed[e].y-3];M m=bond(&ed[e],s,sp,gab),n=bond(&ed[e],s,sp,gcc);for(int k=0;k<16;k++){T[e][((size_t)i*b+j)*16+k]=m.v[k];if(k&&fabs(m.v[k])>bh)bh=fabs(m.v[k]);}Tc[e][((size_t)i*b+j)*2]=n.v[1];Tc[e][((size_t)i*b+j)*2+1]=n.v[3];if(fabs(n.v[15])>bh)bh=fabs(n.v[15]);}}
 // set partitions of {0,1,2,3}
 int part[15][4],np_=0;{int a[4];for(a[0]=0;a[0]<1;a[0]++)for(a[1]=0;a[1]<=1;a[1]++)for(a[2]=0;a[2]<=(a[1]>0?a[1]:0)+1;a[2]++)for(a[3]=0;a[3]<=(a[1]>a[2]?a[1]:a[2])+1;a[3]++){int bl[4]={0,0,0,0};for(int k=0;k<4;k++)bl[a[k]]|=1<<k;memcpy(part[np_++],bl,sizeof bl);}}
 // coefficient vectors prod_{k in S} v_k(e) for every pair (i,j)
 static C co[NF][NF][16][NE];for(int i=0;i<NF;i++)for(int j=0;j<NF;j++)for(int S=1;S<16;S++)for(int e=0;e<NE;e++){C v[4]={u[i][e],conj(u[i][e]),conj(u[j][e]),u[j][e]};C p=1;for(int k=0;k<4;k++)if(S>>k&1)p*=v[k];co[i][j][S][e]=p;}
 double Z=0;C RQ=0,RS=0,D4=0;double min4=1e9;
 for(int i0=0;i0<nq;i0++)for(int i1=0;i1<nq;i1++)for(int i2=0;i2<nq;i2++){int id[3]={i0,i1,i2};double*t[NE],*tc[NE];double act=0;for(int e=0;e<NE;e++){int a=ed[e].x<3?id[ed[e].x]:0,b=ed[e].y<3?id[ed[e].y]:0;size_t k=(size_t)a*dim[e][1]+b;t[e]=T[e]+k*16;tc[e]=Tc[e]+k*2;act+=t[e][0];}
  double W=exp(act)*w[i0]*w[i1]*w[i2];Z+=W;
  C x1=0,x2=0,hq=0;for(int e=0;e<NE;e++){x1+=tc[e][0]*Q[e];x2+=tc[e][0]*conj(Q[e]);hq+=tc[e][1]*Q[e]*conj(Q[e]);}RQ-=W*(hq+x1*x2);
  C d4=0,rs_=0;for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){C y=0,y2=0,h=0;for(int e=0;e<NE;e++){C z=Sij[i][j][e];y+=tc[e][0]*z;y2+=tc[e][0]*conj(z);h+=tc[e][1]*z*conj(z);}rs_-=h+y*y2;
    C H[16];for(int S=1;S<16;S++){C z=0;for(int e=0;e<NE;e++)z+=t[e][S]*co[i][j][S][e];H[S]=z;}
    for(int p=0;p<np_;p++){C z=1;for(int k=0;k<4&&part[p][k];k++)z*=H[part[p][k]];d4+=z;}}
  RS+=W*rs_;D4+=W*d4;}
 RQ/=Z;RS/=Z;D4/=Z;
 double T2=0,mn=0;for(int e=0;e<NE;e++)for(int l=0;l<NE;l++){C s=0;for(int i=0;i<NF;i++)s+=u[i][e]*conj(u[i][l]);T2+=creal(s*conj(s));}
 for(int i=0;i<NF;i++)for(int j=0;j<NF;j++){double si=0,sj=0,ni=0,nj=0;for(int x=0;x<6;x++){si=fmax(si,cabs(f[i][x]));sj=fmax(sj,cabs(f[j][x]));}for(int e=0;e<NE;e++){ni+=creal(u[i][e]*conj(u[i][e]));nj+=creal(u[j][e]*conj(u[j][e]));}mn+=fmin(si*si*nj,sj*sj*ni);}
 double bound=(6*bh*bh+4*pow(bh,1.5)+bh)*T2+bh*mn;
 printf("nz %d nodes/site %d scale %.2f seed %s partitions %d bh %.3f | R(Q,Q*) = %.12f%+.1ei  rhs = %.12f%+.1ei  diff %.2e | sumR(Sij) %.6f sumD4W %.6f | (A.1) bound %.3f, -sumD4W <= %.3f\n",nz,nq,sc,argv[3],np_,bh,creal(RQ),cimag(RQ),creal(RS-D4),cimag(RS-D4),cabs(RQ-RS+D4),creal(RS),creal(D4),bound,(6*bh*bh+4*pow(bh,1.5)+bh)*T2);return 0;}
