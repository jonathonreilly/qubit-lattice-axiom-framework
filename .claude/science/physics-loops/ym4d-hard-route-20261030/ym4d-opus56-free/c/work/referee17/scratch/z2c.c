// Z2 lattice gauge theory in d=3 on tori n=(n0,n1,n2), plane couplings b01,b02,b12.
// Exact: Z = const * (1/2) sum_{eta in {+-}^3} sum_s prod over dual links t_rho^{[eta s s' = -1]}, t_rho = tanh(beta of the plane orthogonal to rho).
// Gauge invariant transfer operator T_i  <->  spin-flip-even sector of the Ising transfer matrices with the 4 b.c. of the slice.
// Twist in the plane orthogonal to rho  <->  sign eta_rho.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
static double t[3]; static int SMAX=9;
typedef struct {int used,i,a,b,ha,hb,ne; double*e,*o;} Sp;
#define NC 4000
static Sp cache[NC]; static int ncache=0;
static void clearc(){ for(int i=0;i<ncache;i++){free(cache[i].e);free(cache[i].o);} ncache=0; }
static void oth(int i,int*j,int*k){ *j= i==0?1:0; *k= i==2?1:2; }
static void Dvec(int i,int a,int b,int ha,int hb,double*D){ int j,k;oth(i,&j,&k); int w=a*b,n=1<<w; for(int s=0;s<n;s++){ double d=1; for(int y=0;y<b;y++)for(int x=0;x<a;x++){ int c=(s>>(x+a*y))&1; int r=(s>>((x+1)%a+a*y))&1; int u=(s>>(x+a*((y+1)%b)))&1; int neg=(c!=r); if(ha<0&&x==a-1)neg=!neg; if(neg)d*=t[j]; neg=(c!=u); if(hb<0&&y==b-1)neg=!neg; if(neg)d*=t[k]; } D[s]=d; } }
static Sp* spec(int i,int a,int b,int ha,int hb){
  for(int q=0;q<ncache;q++){Sp*c=&cache[q]; if(c->i==i&&c->a==a&&c->b==b&&c->ha==ha&&c->hb==hb)return c;}
  if(ncache>=NC){fprintf(stderr,"cache full\n");exit(1);}
  Sp*c=&cache[ncache++]; c->i=i;c->a=a;c->b=b;c->ha=ha;c->hb=hb; int w=a*b,n=1<<w,m=n/2; double*D=malloc(n*sizeof(double)); Dvec(i,a,b,ha,hb,D);
  double pk[64]; pk[0]=1; for(int q=1;q<=w;q++)pk[q]=pk[q-1]*t[i];
  c->ne=m; c->e=malloc(m*sizeof(double)); c->o=malloc(m*sizeof(double));
  double*M=malloc((size_t)m*m*sizeof(double)); for(int s=0;s<n;s++)D[s]=sqrt(D[s]);
  for(int par=0;par<2;par++){ for(int s=0;s<m;s++)for(int r=0;r<m;r++){ int h=__builtin_popcount(s^r); M[(size_t)s*m+r]=D[s]*D[r]*(pk[h]+(par?-1:1)*pk[w-h]); }
    __CLPK_integer N=m,lda=m,info,lw=-1,liw=-1,iwq; double wq; dsyevd_("N","U",&N,M,&lda,par?c->o:c->e,&wq,&lw,&iwq,&liw,&info); lw=(int)wq;liw=iwq; double*W=malloc(lw*sizeof(double)); __CLPK_integer*IW=malloc(liw*sizeof(__CLPK_integer)); dsyevd_("N","U",&N,M,&lda,par?c->o:c->e,W,&lw,IW,&liw,&info); if(info){fprintf(stderr,"info %d\n",(int)info);exit(1);} free(W);free(IW); }
  // eigenvalues are >=0 in exact arithmetic
  for(int q=0;q<m;q++){ if(c->e[q]<0)c->e[q]=0; if(c->o[q]<0)c->o[q]=0; }
  free(M);free(D); return c; }
static int slice(int i,const int*n){int j,k;oth(i,&j,&k);return n[j]*n[k];}
static int feas(int i,const int*n){return slice(i,n)<=SMAX;}
static int best(const int*n){int b=-1;for(int i=0;i<3;i++)if(feas(i,n)&&(b<0||slice(i,n)<slice(b,n)))b=i;return b;}
static double lam0(int i,const int*n){int j,k;oth(i,&j,&k);Sp*c=spec(i,n[j],n[k],1,1);return c->e[c->ne-1];}
static double psum(const double*e,int ne,double l0,int m){double s=0;for(int q=0;q<ne;q++)s+=pow(e[q]/l0,m);return s;}
static double Si(int i,const int*n){ int j,k;oth(i,&j,&k); double l0=lam0(i,n),s=0; for(int x=0;x<4;x++){Sp*c=spec(i,n[j],n[k],x&1?-1:1,x&2?-1:1); s+=psum(c->e,c->ne-(x==0),l0,n[i]);} return s; }
static double logZ(const int*n){int i=best(n); if(i<0)return NAN; return n[i]*log(lam0(i,n))+log1p(Si(i,n));}
static double di(int i,const int*n){ int m[3]={n[0],n[1],n[2]}; m[i]*=2; if(feas(i,n))return 2*log1p(Si(i,n))-log1p(Si(i,m)); return 2*logZ(n)-logZ(m);}
// odd part for the plane orthogonal to rho
static double oo(int rho,const int*n){ int i=-1; for(int q=0;q<3;q++)if(q!=rho&&feas(q,n)&&(i<0||slice(q,n)<slice(i,n)))i=q;
  if(i>=0){ int j,k;oth(i,&j,&k); double l0=lam0(i,n),s=0; for(int x=0;x<4;x++){int ha=x&1?-1:1,hb=x&2?-1:1; if((rho==j?ha:hb)<0){Sp*c=spec(i,n[j],n[k],ha,hb); s+=psum(c->e,c->ne,l0,n[i]);}} return s/(1+Si(i,n)); }
  if(!feas(rho,n))return NAN; int j,k;oth(rho,&j,&k); double l0=lam0(rho,n),s=0; for(int x=0;x<4;x++){Sp*c=spec(rho,n[j],n[k],x&1?-1:1,x&2?-1:1); s+=psum(c->e,c->ne,l0,n[rho])-psum(c->o,c->ne,l0,n[rho]);} return s/2/(1+Si(rho,n)); }
static double gg(int rho,const int*n){return -log1p(-2*oo(rho,n));}
static double eps(const int*n,int mask){ double m=0; for(int i=0;i<3;i++)if(mask>>i&1){ int b[3];for(int q=0;q<3;q++)b[q]=(mask>>q&1)&&q!=i?2*n[q]:n[q]; double x=di(i,b); if(isnan(x))return NAN; if(x>m)m=x;} return m; }
// largest eigenvalue ratio of T_mu on functions odd under C_nu  (sector eta_rho=-1, rho the third direction)
static double flux(int mu,int nu,const int*n){ int rho=3-mu-nu,j,k;oth(mu,&j,&k); double l=0; for(int x=0;x<4;x++){int ha=x&1?-1:1,hb=x&2?-1:1; if((rho==j?ha:hb)<0){Sp*c=spec(mu,n[j],n[k],ha,hb); if(c->e[c->ne-1]>l)l=c->e[c->ne-1];}} return l/lam0(mu,n); }
// Wilson loop: T links in direction mu, R links in direction nu (T=n_mu : pair of closed lines). dense.
static double wil(int mu,int nu,const int*n,int T,int R){ int rho=3-mu-nu,j,k;oth(mu,&j,&k); int a=n[j],b=n[k],w=a*b,N=1<<w; double pk[64];pk[0]=1;for(int q=1;q<=w;q++)pk[q]=pk[q-1]*t[mu];
  double num=0,den=0; size_t sz=(size_t)N*N*sizeof(double); double*A=malloc(sz),*B=malloc(sz),*C=malloc(sz),*P=malloc(sz),*Dv=malloc(N*sizeof(double)),*Dm=malloc(N*sizeof(double));
  for(int x=0;x<4;x++){ int ha=x&1?-1:1,hb=x&2?-1:1; Dvec(mu,a,b,ha,hb,Dv);
    // modified: links in direction rho leaving the last layer (rho-coordinate n_rho-1 -> 0), nu-coordinate 0..R-1 , get the opposite sign
    for(int s=0;s<N;s++){ double d=Dv[s]; for(int r=0;r<R;r++){ int c0,c1; if(rho==k){ c0=(s>>(r+a*(b-1)))&1; c1=(s>>(r+0))&1; } else { c0=(s>>((a-1)+a*r))&1; c1=(s>>(0+a*r))&1; } int neg=(c0!=c1); int h= rho==k?hb:ha; if(h<0)neg=!neg; if(neg)d/=t[rho]; else d*=t[rho]; } Dm[s]=d; }
    for(int which=0;which<2;which++){ // which=0: denominator, 1: numerator
      for(int s=0;s<N;s++)for(int r=0;r<N;r++)P[(size_t)s*N+r]=(s==r);
      for(int m=0;m<n[mu];m++){ double*DD=(which&&m<T)?Dm:Dv; for(int s=0;s<N;s++)for(int r=0;r<N;r++)B[(size_t)s*N+r]=DD[s]*pk[__builtin_popcount(s^r)]; cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,N,N,N,1,P,N,B,N,0,C,N); double*q=P;P=C;C=q; }
      double tr=0; for(int s=0;s<N;s++)tr+=P[(size_t)s*N+s]+P[(size_t)s*N+(N-1-s)]; if(which)num+=tr;else den+=tr; } }
  free(A);free(B);free(C);free(P);free(Dv);free(Dm); return num/den; }
static double rnd(){return rand()/(RAND_MAX+1.0);}
#define NW 40
static char nm[NW][48]; static double wr[NW]; static long cn[NW]; static char inf_[NW][160]; static int nw=0; static char ctx[120];
static void rec(const char*name,double l,double r,const char*extra){ if(isnan(l)||isnan(r)||r<1e-280)return; int q; for(q=0;q<nw;q++)if(!strcmp(nm[q],name))break; if(q==nw){strcpy(nm[nw++],name);} cn[q]++; double x=l/r; if(x>wr[q]){wr[q]=x;snprintf(inf_[q],160,"%s %s",ctx,extra);} if(x>1+1e-9)printf("VIOLATION %s ratio %.6g lhs %.4g rhs %.4g  %s %s\n",name,x,l,r,ctx,extra); }
int main_unused(int c,char**v){ int seed=1,nit=0,loops=0;
  // self test: Z from the three directions must agree
  t[0]=.13;t[1]=.31;t[2]=.22; {int n[3]={2,3,3}; double z[3]; for(int i=0;i<3;i++)z[i]=n[i]*log(lam0(i,n))+log1p(Si(i,n)); double o1=oo(2,n); int sv=SMAX; SMAX=6; double o2=oo(2,(int[]){2,3,3}); SMAX=sv; printf("self test logZ: %.14f %.14f %.14f ; ",z[0],z[1],z[2]); int m[3]={3,2,3}; double a=oo(2,m); printf("o via dir0/1: %.12e %.12e, swapped axes (other couplings) %.6e\n",o1,o2,a);} clearc();
  for(int it=0;it<nit;it++){ clearc(); int n[3]={1,1,1}; int kind=rand()%4; int p=rand()%3; if(kind==1)n[p]=2; if(kind==2)n[p]=3; if(kind==3){n[p]=2;n[(p+1)%3]=1+rand()%2;} if(4*n[0]*n[1]*n[2]/((n[0]>n[1]?(n[0]>n[2]?n[0]:n[2]):(n[1]>n[2]?n[1]:n[2])))>SMAX)continue;
    double b[3]; for(int q=0;q<3;q++){b[q]=0.05+rnd(); double r=rnd(); if(r<0.12)b[q]*=0.01; else if(r<0.3)b[q]*=0.15;} double tgt=0.01*(rnd()<0.7?0.999:rnd()); double lo=0,hi=3; for(int k=0;k<34;k++){double mid=(lo+hi)/2; for(int q=0;q<3;q++)t[q]=tanh(mid*b[q]); clearc(); double e=eps(n,7); if(e>tgt)hi=mid;else lo=mid;} for(int q=0;q<3;q++)t[q]=tanh(lo*b[q]); clearc(); double e=eps(n,7); if(!(e<=0.01&&e>0))continue; double q=50*e; if(rnd()<0.2)q=fmin(0.5,q*(1+2*rnd()));
    snprintf(ctx,120,"n=(%d,%d,%d) t=(%.4f,%.4f,%.4f) q=%.4f",n[0],n[1],n[2],t[0],t[1],t[2],q); char x[60];
    #define Q(p) pow(q,pow(2,p))
    for(int mu=0;mu<3;mu++)for(int nu=0;nu<3;nu++)if(mu!=nu){ int rho=3-mu-nu; int N[3];
      #define BX(k_,m_,p_) (N[mu]=n[mu]<<(k_),N[nu]=n[nu]<<(m_),N[rho]=n[rho]<<(p_),N)
      for(int k=1;k<=2;k++){ BX(k,k,k); if(best(N)<0)continue; snprintf(x,60,"plane(%d%d) k=%d",mu,nu,k); rec("Thm6b twist g<=.03q^",gg(rho,N),0.03*pow(q,(double)N[mu]*N[nu]/(2*n[mu]*n[nu])),x); if(feas(mu,N))rec("Thm6b flux energy",flux(mu,nu,N),pow(q,(double)N[nu]/(2*n[mu]*n[nu])),x); }
      for(int k=1;k<=3;k++)for(int m=1;m<=3;m++)for(int p=(k>m?k:m);p<=k+m+1;p++){ BX(k,m,p); if(best(N)<0)continue; snprintf(x,60,"plane(%d%d) k,m,p=%d,%d,%d",mu,nu,k,m,p); rec("C.4",oo(rho,N),0.01*pow(q,pow(2,k+m-1)),x); }
      for(int k=1;k<=2;k++){BX(k,k,2*k+2); if(best(N)<0)continue; snprintf(x,60,"plane(%d%d) k=%d",mu,nu,k); rec("Ce",oo(rho,N),0.036*pow(q,pow(2,2*k-1)),x);}
      for(int k=1;k<=3;k++)for(int m=(k>1?k-1:1);m<=3;m++)for(int p=m+1;p<=m+4;p++){ BX(k,m,p); int M[3]={N[0],N[1],N[2]};M[nu]*=2; if(best(N)<0||best(M)<0)continue; snprintf(x,60,"plane(%d%d) k,m,p=%d,%d,%d",mu,nu,k,m,p); double dv=di(nu,N); double rr=(m>=k?0.0041:0.0201)*pow(4,p-m-1)*Q(m); if(rr>1e-10)rec("C.3c",dv,rr,x); }
      // positive temperature: direction mu has side L
      for(int L=2*n[mu];L<=6*n[mu]&&L<=SMAX;L++){ int k=0; while((n[mu]<<(k+1))<=L)k++; 
        for(int m=k;m<=k+2;m++){ N[mu]=L;N[nu]=n[nu]<<m;N[rho]=n[rho]<<(k+m+2); if(best(N)<0)continue; double X=pow(q,pow(2,m-1)*L/n[mu]); snprintf(x,60,"plane(%d%d) L=%d m=%d",mu,nu,L,m); rec("Step2 Cf",oo(rho,N),0.037*X,x);
          N[rho]=n[rho]<<(m+1); int M[3]={N[0],N[1],N[2]};M[nu]*=2; if(best(M)>=0&&0.035*Q(m)>1e-10)rec("Step1 x^L",di(nu,N),0.035*Q(m),x); }
        // C.6 (b) consequence for the reduced theory is tested elsewhere
        // spatial loops remark: reduced theory (directions nu,rho), odd part for the plane orthogonal to mu
        { int m2=(1<<nu)|(1<<rho); int B[3]; B[mu]=L;B[nu]=n[nu]<<k;B[rho]=n[rho]<<k; int C2[3]={B[0],B[1],B[2]}; C2[nu]*=2;C2[rho]*=2; if(best(C2)>=0){ double e2=eps(B,m2); double q2=50*e2; snprintf(x,60,"plane(%d%d) L=%d k=%d",nu,rho,L,k); rec("reduced eps<=.035q_k",e2,0.035*Q(k),x); if(q2>0&&q2<=0.5)rec("spatial: g<=.03q2^2",gg(mu,C2),0.03*pow(q2,2),x); } }
      }
      // remark on long transverse sides
      for(int r=0;r<3;r++){ N[mu]=1+rand()%3;N[nu]=1+rand()%3; int M=1+rand()%4,Mp=2*M+rand()%(12*M); int A[3],Bb[3],Cc[3]; for(int s=0;s<3;s++)A[s]=Bb[s]=Cc[s]=N[s]; A[rho]=Mp;Bb[rho]=2*M;Cc[rho]=M; if(feas(rho,A)){ snprintf(x,60,"plane(%d%d) sec=(%d,%d) M=%d Mp=%d",mu,nu,N[mu],N[nu],M,Mp); double rh=((double)Mp/M-1)*(gg(rho,Bb)+Si(rho,Cc)); if(rh>1e-9)rec("remark long side",gg(rho,A),rh,x);} }
      // C.5 and finite volume loops on N=2n
      if(loops){ BX(1,1,1); if(slice(mu,N)<=8){ double o=oo(rho,N); for(int R=1;R<=N[nu]/2;R++)for(int T=1;T<=N[mu];T++){ double W=wil(mu,nu,N,T,R); snprintf(x,60,"plane(%d%d) N=2n T=%d R=%d",mu,nu,T,R); if(T<N[mu]){rec("C.5b",fabs(W),pow(8,(double)T/N[mu])*pow(o,(double)T*R/(N[mu]*N[nu])),x); if(2*T<=N[mu])rec("Thm6b loop 3e^",fabs(W),3*pow(q,T*R/(2.*n[mu]*n[nu])),x);} else {rec("C.5a",W,2*pow(o,(double)R/N[nu]),x); if(W<-1e-12)printf("NEG c_R\n");} } }
        // positive temperature line pairs / rectangles in the boxes of (Cf) with m=k (transfer in direction mu, slice N_nu*N_rho too large -> use smaller transverse side, C.5 only)
        for(int L=2*n[mu];L<=5*n[mu];L++){ N[mu]=L;N[nu]=n[nu]*2;N[rho]=n[rho]*2; if(slice(mu,N)>8)break; double o=oo(rho,N); for(int R=1;R<=N[nu]/2;R++)for(int T=1;T<=L;T++){ double W=wil(mu,nu,N,T,R); snprintf(x,60,"plane(%d%d) L=%d T=%d R=%d",mu,nu,L,T,R); if(T<L)rec("C.5b",fabs(W),pow(8,(double)T/L)*pow(o,(double)T*R/(L*N[nu])),x); else rec("C.5a",W,2*pow(o,(double)R/N[nu]),x);} } }
    }
  }
  for(int q=0;q<nw;q++)printf("%-24s cases %6ld  worst ratio %.6f   %s\n",nm[q],cn[q],wr[q],inf_[q]);
}
int main(int c,char**v){ SMAX=10; int seed=c>1?atoi(v[1]):1,nit=c>2?atoi(v[2]):10; srand(seed); snprintf(ctx,120,"-");
 // (A) positive temperature, direction 0 has side L; transfer along direction 1 with N1=24 steps, N2 up to 5
 for(int it=0;it<nit;it++){ clearc(); int n[3]={1+rand()%2,1+rand()%2,1}; double b[3]; for(int q=0;q<3;q++){b[q]=0.05+rnd(); if(rnd()<0.2)b[q]*=0.05;} double tgt=0.01*(rnd()<0.7?0.999:rnd()); double lo=0,hi=3; for(int k=0;k<34;k++){double mid=(lo+hi)/2; for(int q=0;q<3;q++)t[q]=tanh(mid*b[q]); clearc(); double e=eps(n,7); if(e>tgt)hi=mid;else lo=mid;} for(int q=0;q<3;q++)t[q]=tanh(lo*b[q]); clearc(); double e=eps(n,7); if(!(e<=0.01&&e>0))continue; double q=50*e; char x[60];
  snprintf(ctx,120,"n=(%d,%d,%d) t=(%.4f,%.4f,%.4f) q=%.4f",n[0],n[1],n[2],t[0],t[1],t[2],q);
  for(int L=2*n[0];L<=5*n[0]&&L<=5;L++)for(int N2=2;N2<=4&&L*N2<=9;N2++){ int N[3]={L,24,N2}; for(int R=1;R<=4;R++){ double cR=wil(1,0,N,R,L); snprintf(x,60,"L=%d N2=%d R=%d",L,N2,R); rec("Thm6c line pair",cR,2*pow(q,(double)L*R/(2*n[0]*n[1])),x); if(cR<-1e-13)printf("negative c_R %g\n",cR); for(int T=1;T<L;T++){double W=wil(1,0,N,R,T); snprintf(x,60,"L=%d N2=%d T=%d R=%d",L,N2,T,R); rec("Thm6c rectangle",fabs(W),pow(8,(double)T/L)*pow(q,(double)T*R/(2*n[0]*n[1])),x);} } }
 }
 // (B) C.6(b), D={1,2} (f=2), direction 0 fixed = L, F = chi(x)chi(x+e1) or plaquettes; N0=(L,1,1)
 for(int it=0;it<nit;it++){ int L=2+rand()%3; double b[3]; for(int q=0;q<3;q++){b[q]=0.05+rnd(); if(rnd()<0.2)b[q]*=0.05;} int n0[3]={L,1,1}; double lo=0,hi=3; for(int k=0;k<34;k++){double mid=(lo+hi)/2; for(int q=0;q<3;q++)t[q]=tanh(mid*b[q]); clearc(); double e=eps(n0,6); if(e>0.0025*0.99)hi=mid;else lo=mid;} for(int q=0;q<3;q++)t[q]=tanh(lo*b[q]); clearc(); double u=eps(n0,6); if(!(u<=0.0025&&u>1e-9))continue; snprintf(ctx,120,"L=%d t=(%.4f,%.4f,%.4f) u=%.2e",L,t[0],t[1],t[2],u); char x[60];
  int N1[3]={L,2,2}; double c0=wil(1,0,N1,1,L), w0=wil(1,0,N1,1,1), z0=wil(1,2,N1,1,1);
  for(int a=2;a<=9;a++)for(int d=2;d<=4&&d*L<=9;d++){ int N[3]={L,a,d}; snprintf(x,60,"N=(%d,%d,%d)",L,a,d); rec("C.6b winding F",fabs(wil(1,0,N,1,L)-c0),375*u,x); rec("C.6b plaquette 01",fabs(wil(1,0,N,1,1)-w0),375*u,x); rec("C.6b plaquette 12",fabs(wil(1,2,N,1,1)-z0),375*u,x);} 
  for(int s=2;s<4;s++){ int M1[3]={L,s,1},M2[3]={L,1,s}; rec("C.6 u(N00)<=4u",eps(M1,4),4*u,"j=1"); rec("C.6 u(N00)<=4u",eps(M2,2),4*u,"j=2"); } }
 for(int q=0;q<nw;q++)printf("%-20s cases %6ld  worst ratio %.6f   %s\n",nm[q],cn[q],wr[q],inf_[q]);
 // (C) last sentence of the final remark: plane section (2,4), n=(1,1,1), transverse direction 2, M=2
 printf("--- final remark, n=(1,1,1), plane section 2x4 (A=8), M=2:\n"); for(int s=0;s<4;s++){ double tt=pow(10,-1.5-0.5*s); t[0]=t[1]=t[2]=tt; clearc(); int n[3]={1,1,1}; double e=eps(n,7),q=50*e; int A2[3]={2,4,2},A4[3]={2,4,4},A8[3]={2,4,8},A16[3]={2,4,16}; double g16=oo(2,A16)*2; printf(" t=%.2e eps=%.3e q=%.3e  e^{-sigma A}=q^4=%.3e | g(4)=%.3e S_2(2)=%.3e -> rhs per unit length %.3e, true g(16)/16=%.3e ; with M=8: (g(16)+S_2(8))/8=%.3e\n",tt,e,q,pow(q,4),2*oo(2,A4),Si(2,A2),(2*oo(2,A4)+Si(2,A2))/2,g16/16,(g16+Si(2,A8))/8); }
}
