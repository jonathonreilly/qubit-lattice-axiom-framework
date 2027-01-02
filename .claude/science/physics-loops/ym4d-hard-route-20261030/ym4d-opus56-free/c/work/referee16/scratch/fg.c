// Finite gauge groups, d=3, exact transfer matrices on gauge orbits. Tests the lemmas of Sections 1 and C on real (interacting, non-abelian) theories.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
#define MAXG 27
static int g,del,NN,zel; static int mul_[MAXG][MAXG],inv_[MAXG]; static cd mat[MAXG][9]; static cd chr_[MAXG]; static int zp[8];
static char gname[32];
static unsigned long long rs=88172645463325252ULL; static double rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);} 
static void mm(const cd*a,const cd*b,cd*c,int n){ for(int i=0;i<n;i++)for(int j=0;j<n;j++){cd s=0;for(int k=0;k<n;k++)s+=a[i*n+k]*b[k*n+j];c[i*n+j]=s;} }
static int same(const cd*a,const cd*b,int n){ for(int i=0;i<n*n;i++) if(cabs(a[i]-b[i])>1e-9)return 0; return 1; }
static int find(const cd*a){ for(int i=0;i<g;i++) if(same(mat[i],a,del))return i; return -1; }
static void gen(cd gens[][9],int ng,int n){ del=n; g=1; memset(mat,0,sizeof mat); for(int i=0;i<n;i++)mat[0][i*n+i]=1; for(int i=0;i<g;i++)for(int k=0;k<ng;k++){ cd c[9]; mm(mat[i],gens[k],c,n); if(find(c)<0){ if(g>=MAXG){printf("too big\n");exit(1);} memcpy(mat[g++],c,sizeof c);} }
  for(int i=0;i<g;i++)for(int j=0;j<g;j++){cd c[9];mm(mat[i],mat[j],c,n);mul_[i][j]=find(c);} for(int i=0;i<g;i++)for(int j=0;j<g;j++)if(mul_[i][j]==0)inv_[i]=j;
  for(int i=0;i<g;i++){cd s=0;for(int k=0;k<n;k++)s+=mat[i][k*n+k];chr_[i]=s;} }
static void setz(cd zeta){ cd c[9]={0}; for(int i=0;i<del;i++)c[i*del+i]=zeta; zel=find(c); int x=0; NN=0; do{ zp[NN++]=x; x=mul_[x][zel]; }while(x!=0); }
static void group(const char*nm){ strcpy(gname,nm); cd G[3][9]; memset(G,0,sizeof G); double s3=sqrt(3)/2; cd om=-0.5+s3*I;
  if(nm[0]=='Z'){ int N=atoi(nm+1); G[0][0]=cexp(2*M_PI*I/N); gen(G,1,1); setz(N==2?-1.0:cexp(2*M_PI*I/N)); }
  else if(!strcmp(nm,"Q8")){ G[0][0]=I;G[0][3]=-I; G[1][1]=1;G[1][2]=-1; gen(G,2,2); setz(-1); }
  else if(!strcmp(nm,"D4")){ G[0][1]=-1;G[0][2]=1; G[1][0]=1;G[1][3]=-1; gen(G,2,2); setz(-1); }
  else if(!strcmp(nm,"P16")){ G[0][1]=1;G[0][2]=1; G[1][0]=1;G[1][3]=-1; G[2][0]=I;G[2][3]=I; gen(G,3,2); setz(I); }
  else if(!strcmp(nm,"H27")){ G[0][1]=1;G[0][5]=1;G[0][6]=1; G[1][0]=1;G[1][4]=om;G[1][8]=om*om; gen(G,2,3); setz(om); } }
// random positive weight exp(sum b Re chi) : b0 Re chi_pi + b1 |chi_pi|^2 + b2 Re chi_pi^2 (all have non-negative character coefficients)
static void weight(double*w,double b0,double b1,double b2){ double mx=-1e9; for(int i=0;i<g;i++){ cd x=chr_[i]/del; double e=b0*creal(x)+b1*creal(x*conj(x))+b2*creal(x*x); w[i]=e; if(e>mx)mx=e;} for(int i=0;i<g;i++)w[i]=exp(w[i]-mx); }
// ---------- symmetric eigenproblem (tred2/tql2)
static void tred2(double*a,int n,double*d,double*e){
 #define A(i,j) a[(size_t)(i)*n+(j)]
 for(int i=n-1;i>0;i--){ int l=i-1; double h=0,scale=0; if(l>0){ for(int k=0;k<=l;k++)scale+=fabs(A(i,k)); if(scale==0)e[i]=A(i,l); else{ for(int k=0;k<=l;k++){A(i,k)/=scale;h+=A(i,k)*A(i,k);} double f=A(i,l); double gg=f>=0?-sqrt(h):sqrt(h); e[i]=scale*gg;h-=f*gg;A(i,l)=f-gg;f=0;
   for(int j=0;j<=l;j++)e[j]=0;
   for(int j=0;j<=l;j++){ A(j,i)=A(i,j)/h; double uj=A(i,j), s=0; for(int k=0;k<j;k++){ s+=A(j,k)*A(i,k); e[k]+=A(j,k)*uj; } e[j]+=s+A(j,j)*uj; }
   for(int j=0;j<=l;j++){ e[j]/=h; f+=e[j]*A(i,j);} double hh=f/(h+h);
   for(int j=0;j<=l;j++){ f=A(i,j); e[j]=gg=e[j]-hh*f; for(int k=0;k<=j;k++)A(j,k)-=f*e[k]+gg*A(i,k);} } } else e[i]=A(i,l); d[i]=h; }
 d[0]=0;e[0]=0; double*tmp=malloc(sizeof(double)*n);
 for(int i=0;i<n;i++){ int l=i-1; if(d[i]!=0){ for(int j=0;j<=l;j++)tmp[j]=0; for(int k=0;k<=l;k++){double x=A(i,k); for(int j=0;j<=l;j++)tmp[j]+=x*A(k,j);} for(int k=0;k<=l;k++){double x=A(k,i); for(int j=0;j<=l;j++)A(k,j)-=tmp[j]*x;} } d[i]=A(i,i);A(i,i)=1; for(int j=0;j<=l;j++)A(j,i)=A(i,j)=0; }
 free(tmp); }
static void tql2(double*d,double*e,int n,double*z){ // z stored transposed for speed: rows = eigenvectors
 for(int i=1;i<n;i++)e[i-1]=e[i]; e[n-1]=0; double nn=0; for(int i=0;i<n;i++)if(fabs(d[i])>nn)nn=fabs(d[i]);
 for(int l=0;l<n;l++){ int it=0,m; do{ for(m=l;m<n-1;m++){ double dd=fabs(d[m])+fabs(d[m+1]); if(fabs(e[m])<=1e-17*dd+1e-18*nn)break; } if(m!=l){ if(it++>200){printf("tql2 fail\n");exit(1);} double gg=(d[l+1]-d[l])/(2*e[l]); double r=hypot(gg,1); gg=d[m]-d[l]+e[l]/(gg+(gg>=0?fabs(r):-fabs(r))); double s=1,c=1,p=0; int i; for(i=m-1;i>=l;i--){ double f=s*e[i],b=c*e[i]; e[i+1]=r=hypot(f,gg); if(r==0){d[i+1]-=p;e[m]=0;break;} s=f/r;c=gg/r;gg=d[i+1]-p;r=(d[i]-gg)*s+2*c*b;d[i+1]=gg+(p=s*r);gg=c*r-b; double*z1=z+(size_t)(i+1)*n,*z0=z+(size_t)i*n; for(int k=0;k<n;k++){ double ff=z1[k]; z1[k]=s*z0[k]+c*ff; z0[k]=c*z0[k]-s*ff; } } if(r==0&&i>=l)continue; d[l]-=p;e[l]=gg;e[m]=0; } }while(m!=l); } }
static void eig(double*a,int n,double*d){ double*e=malloc(sizeof(double)*n); tred2(a,n,d,e); for(int i=0;i<n;i++)for(int j=0;j<i;j++){double t=A(i,j);A(i,j)=A(j,i);A(j,i)=t;} tql2(d,e,n,a); free(e); }
// ---------- slice with sides (Na,Nb), weights wta,wtb (time-like) and wab (in the slice)
typedef struct { int Na,Nb,M,S,no; long ns; int*rep; int*orb; int*osz; double*lam; double*Q; double*sect; double*polya; int tw; double lognorm; } Sl;
static int lk(int Na,int mu,int a,int b){ return 2*(b*Na+a)+mu; }
static void dec(long s,int M,int*U){ for(int i=0;i<M;i++){U[i]=s%g;s/=g;} }
static long enc(int M,int*U){ long s=0; for(int i=M-1;i>=0;i--)s=s*g+U[i]; return s; }
static int plaq(int Na,int Nb,int*U,int a,int b){ int a1=(a+1)%Na,b1=(b+1)%Nb; return mul_[mul_[U[lk(Na,0,a,b)]][U[lk(Na,1,a1,b)]]][mul_[inv_[U[lk(Na,0,a,b1)]]][inv_[U[lk(Na,1,a,b)]]]]; }
static double Vfac(int Na,int Nb,int*U,double*wab,int tw){ double x=1; for(int b=0;b<Nb;b++)for(int a=0;a<Na;a++){ int p=plaq(Na,Nb,U,a,b); if(tw&&a==0&&b==0)p=mul_[p][zp[tw]]; x*=wab[p]; } return x; }
static void gact(int Na,int Nb,int*h,int*U,int*V){ for(int b=0;b<Nb;b++)for(int a=0;a<Na;a++){ int s=b*Na+a; V[2*s]=mul_[mul_[h[s]][U[2*s]]][inv_[h[b*Na+(a+1)%Na]]]; V[2*s+1]=mul_[mul_[h[s]][U[2*s+1]]][inv_[h[((b+1)%Nb)*Na+a]]]; } }
static long ipow(long a,int b){ long r=1; while(b--)r*=a; return r; }
// tw: twist of the plaquette (a=0,b=0) of the slice by z^tw. twist sector of C_a: multiplies the a-links at a=0, all b, by z.
static Sl* build(int Na,int Nb,double*wta,double*wtb,double*wab,int tw){ Sl*s=calloc(1,sizeof(Sl)); s->Na=Na;s->Nb=Nb;s->S=Na*Nb;s->M=2*s->S;s->tw=tw; int M=s->M,S=s->S; long ns=s->ns=ipow(g,M); long nh=ipow(g,S);
  s->orb=malloc(sizeof(int)*ns); for(long i=0;i<ns;i++)s->orb[i]=-1; int cap=1024; s->rep=malloc(sizeof(int)*cap); s->osz=malloc(sizeof(int)*cap); int no=0; int U[16],V[16],h[16];
  for(long i=0;i<ns;i++) if(s->orb[i]<0){ if(no==cap){cap*=2;s->rep=realloc(s->rep,sizeof(int)*cap);s->osz=realloc(s->osz,sizeof(int)*cap);} s->rep[no]=i; dec(i,M,U); int sz=0; for(long k=0;k<nh;k++){ dec(k,S,h); gact(Na,Nb,h,U,V); long j=enc(M,V); if(s->orb[j]<0){s->orb[j]=no;sz++;} } s->osz[no++]=sz; }
  s->no=no; double*T=malloc(sizeof(double)*no*no); double*vf=malloc(sizeof(double)*no); int*RU=malloc(sizeof(int)*no*M); for(int a=0;a<no;a++){ dec(s->rep[a],M,RU+a*M); vf[a]=sqrt(Vfac(Na,Nb,RU+a*M,wab,tw)); }
  // time-like weights: w[u * v^-1]
  double*Wt=malloc(sizeof(double)*2*g*g); for(int u=0;u<g;u++)for(int v=0;v<g;v++){ Wt[u*g+v]=wta[mul_[u][inv_[v]]]; Wt[g*g+u*g+v]=wtb[mul_[u][inv_[v]]]; }
  double nrm=1.0/(double)nh/(double)ns; int*HV=malloc(sizeof(int)*nh*M);
  for(int b=0;b<no;b++){ for(long k=0;k<nh;k++){ dec(k,S,h); gact(Na,Nb,h,RU+b*M,HV+k*M);} for(int a=0;a<=b;a++){ int*u=RU+a*M; double sum=0; const double*R[16]; for(int l=0;l<M;l++)R[l]=Wt+(l&1)*g*g+u[l]*g; for(long k=0;k<nh;k++){ int*v=HV+k*M; double x=1; for(int l=0;l<M;l++)x*=R[l][v[l]]; sum+=x; } T[(size_t)a*no+b]=T[(size_t)b*no+a]=sum*nrm*vf[a]*vf[b]*sqrt((double)s->osz[a]*s->osz[b]); } }
  free(HV);free(Wt); s->lam=malloc(sizeof(double)*no); eig(T,no,s->lam); s->Q=T;
  // C_a sector weights: <q|C^l|q>
  s->sect=calloc(NN*no,sizeof(double)); for(int l=0;l<NN;l++){ int*pm=malloc(sizeof(int)*no); for(int a=0;a<no;a++){ int V2[16]; memcpy(V2,RU+a*M,sizeof(int)*M); for(int b=0;b<Nb;b++)V2[lk(Na,0,0,b)]=mul_[V2[lk(Na,0,0,b)]][zp[l]]; pm[a]=s->orb[enc(M,V2)]; } for(int q=0;q<no;q++){ double*z=T+(size_t)q*no; double x=0; for(int a=0;a<no;a++)x+=z[a]*z[pm[a]]; s->sect[l*no+q]=x; } free(pm); }
  // Polyakov loop winding direction a at b=0
  s->polya=malloc(sizeof(double)*2*no); for(int a=0;a<no;a++){ int x=0; for(int i=0;i<Na;i++)x=mul_[x][RU[a*M+lk(Na,0,i,0)]]; s->polya[2*a]=creal(chr_[x])/del; s->polya[2*a+1]=cimag(chr_[x])/del; }
  free(vf);free(RU); return s; }
static void fr(Sl*s){ free(s->rep);free(s->orb);free(s->osz);free(s->lam);free(s->Q);free(s->sect);free(s->polya);free(s); }
static double lmax(Sl*s){ double m=0; for(int i=0;i<s->no;i++)if(s->lam[i]>m)m=s->lam[i]; return m; }
static double trp(Sl*s,double m,int l){ double L=lmax(s),x=0; for(int i=0;i<s->no;i++) if(s->lam[i]>0)x+=pow(s->lam[i]/L,m)*s->sect[l*s->no+i]; return x; } // Tr (T/lam0)^m C^l
static double odd(Sl*s,double m){ double x=0; double L=lmax(s); for(int i=0;i<s->no;i++) if(s->lam[i]>0){ double av=0; for(int l=0;l<NN;l++)av+=s->sect[l*s->no+i]; x+=pow(s->lam[i]/L,m)*(s->sect[i]-av/NN); } return x<0?0:x; }
static double exc(Sl*s,double m){ int im=0; for(int i=0;i<s->no;i++)if(s->lam[i]>s->lam[im])im=i; double x=0; for(int i=0;i<s->no;i++) if(i!=im&&s->lam[i]>0)x+=pow(s->lam[i]/s->lam[im],m); return x; }
static double worst[40]; static long cnt[40]; static char wst[40][160]; static const char*nm_[40];
static void rec(int c,const char*nm,double v,double b,const char*info){ nm_[c]=nm; cnt[c]++; double r = b>0? v/b : (v<=1e-15?0:1e9); if(r>worst[c]||cnt[c]==1){worst[c]=r;snprintf(wst[c],160,"%s",info);} }
int main(int argc,char**argv){ group(argv[1]); int Smax=atoi(argv[2]); int nth=atoi(argv[3]); int nloop=argc>4?atoi(argv[4]):0; if(argc>5)rs^=(unsigned long long)atoi(argv[5])*7919ULL;
  printf("group %s order %d delta %d z of order N=%d\n",gname,g,del,NN); double maxcons=0,maxtw=0;
  for(int it=0;it<nth;it++){ double w[3][MAXG]; double B=exp(log(0.05)+rnd()*log(12/0.05)); double bb[3]; for(int i=0;i<3;i++){ bb[i]=B*(rnd()<0.25?rnd():0.5+rnd()); weight(w[i],bb[i],rnd()<0.3?bb[i]*rnd():0,rnd()<0.3?bb[i]*rnd()*0.5:0);} // w[0]=w01,w[1]=w02,w[2]=w12
    char info[160];
    #define MX 7
    Sl*T0[MX][MX]={{0}},*T1[MX][MX]={{0}},*T2[MX][MX]={{0}},*T2w[MX][MX][8]={{{0}}};
    for(int a=1;a<=Smax;a++)for(int b=1;a*b<=Smax;b++){ T0[a][b]=build(a,b,w[0],w[1],w[2],0); /* slice (N1,N2) */ T1[a][b]=build(a,b,w[0],w[2],w[1],0); /* slice (N0,N2) */ T2[a][b]=build(a,b,w[1],w[2],w[0],0); /* slice (N0,N1) */ for(int l=1;l<NN;l++)T2w[a][b][l]=build(a,b,w[1],w[2],w[0],l); }
    #define LZ(sl,m) ((m)*log(lmax(sl))+log(trp(sl,m,0)))
    // consistency of Z and Z^(l) computed in the three directions
    for(int a=1;a<=Smax;a++)for(int b=1;a*b<=Smax;b++)for(int c=1;c<=Smax;c++){ // N=(a,b,c)
       double v[3];int nv=0; if(b*c<=Smax)v[nv++]=LZ(T0[b][c],a); if(a*c<=Smax)v[nv++]=LZ(T1[a][c],b); v[nv++]=LZ(T2[a][b],c); for(int i=1;i<nv;i++){double e=fabs(v[i]-v[0]);if(e>maxcons)maxcons=e;}
       for(int l=1;l<NN;l++){ double z2=trp(T2w[a][b][l],c,0)*exp(c*log(lmax(T2w[a][b][l]))); if(b*c<=Smax){double z0=trp(T0[b][c],a,l)*exp(a*log(lmax(T0[b][c]))); double Zu=exp(LZ(T0[b][c],a)); double e=fabs(z0-z2)/Zu; if(e>maxtw)maxtw=e;} if(a*c<=Smax){double z1=trp(T1[a][c],b,l)*exp(b*log(lmax(T1[a][c]))); double Zu=exp(LZ(T1[a][c],b)); double e=fabs(z1-z2)/Zu; if(e>maxtw)maxtw=e;} } }
    #define ERR 3e-13
    for(int a=1;a<=Smax;a++)for(int b=1;a*b<=Smax;b++){
      Sl*ss[3]={T0[a][b],T1[a][b],T2[a][b]};
      for(int t=0;t<3;t++)for(int m=1;m<=9;m++){ double S=exc(ss[t],m),S2=exc(ss[t],2*m),S4=exc(ss[t],4*m); double d=2*log1p(S)-log1p(S2),d2=2*log1p(S2)-log1p(S4); snprintf(info,160,"%s it%d dir%d slice(%d,%d) m=%d d=%.3g",gname,it,t,a,b,m,d);
         rec(0,"1.2a -d<=0",-d,1e-14,info); if(d<=0.1&&d>1e-13){ rec(1,"1.2b S<=.54d",S,0.54*d,info); rec(2,"1.2c d'<=.6d^2",d2,0.6*d*d+1e-15,info);} }
      // C.1 (a),(b),(c) in direction 0: slice (N1,N2)=(a,b); direction 1: slice (N0,N2)=(a,b)
      for(int t=0;t<2;t++)for(int m=1;m<=8;m++){ Sl*s=ss[t]; double Z=trp(s,m,0),O=odd(s,m),o=O/Z,o2=odd(s,2*m)/trp(s,2*m,0),S=exc(s,m); double d=2*log(Z)-log(trp(s,2*m,0)); int bad=0; double gg=0; for(int l=1;l<NN;l++){double r=trp(s,m,l)/Z; if(r<1e-8){bad=1;r=1e-8;} double x=-log(r); if(x>gg)gg=x;}
         snprintf(info,160,"%s it%d dir%d slice(%d,%d) m=%d o=%.3g",gname,it,t,a,b,m,o); if(o>1e-7){ if(!bad)rec(3,"C1a o<=g",o,gg,info); if(o<=0.08)rec(4,"C1a g<=2.2o",gg,2.2*o,info); rec(5,"C1b o<=S",o,S,info); rec(6,"C1c o(2)<=o^2e^d",o2,o*o*exp(d)+1e-15,info);} }
      // C.1 (d) direction 2: slice (N0,N1)=(a,b), n2=1..4
      for(int m=1;m<=4;m++){ double g2=0,g4=0,gl2; double d=2*log(trp(T2[a][b],m,0))-log(trp(T2[a][b],2*m,0)); double wr=-1e9,bd=0; for(int l=1;l<NN;l++){ Sl*x=T2w[a][b][l]; double L=log(lmax(T2[a][b])/lmax(x)); gl2=2*m*L+log(trp(T2[a][b],2*m,0)/trp(x,2*m,0)); double gl4=4*m*L+log(trp(T2[a][b],4*m,0)/trp(x,4*m,0)); if(gl2>g2)g2=gl2; if(gl4>g4)g4=gl4; double ra=gl4/(3*gl2+d); if(ra>wr){wr=ra;bd=gl4;} } snprintf(info,160,"%s it%d slice(%d,%d) n2=%d g4=%.3g",gname,it,a,b,m,g4); if(g4>1e-10){ rec(7,"C1d g(4)<=3g(2)+d",g4,3*g2+d,info); rec(8,"C1d each l",bd,bd/wr,info);} }
      // C.5 (a): c_R from T1, slice (N0,N2)=(a,b), polyakov loop along a
      { Sl*s=T1[a][b]; int no=s->no; double L=lmax(s); double*M2=malloc(sizeof(double)*no*no); memset(M2,0,sizeof(double)*no*no); for(int part=0;part<2;part++){ // |<q|chi|q'>|^2 : chi=x+iy, q real
            double*tmp=malloc(sizeof(double)*no); static double*acc_re=NULL,*acc_im=NULL; if(part==0){acc_re=malloc(sizeof(double)*no*no);} else acc_im=malloc(sizeof(double)*no*no); double*ac=part==0?acc_re:acc_im; for(int q=0;q<no;q++){ double*z=s->Q+(size_t)q*no; for(int i=0;i<no;i++)tmp[i]=z[i]*s->polya[2*i+part]; for(int q2=0;q2<=q;q2++){ double*y=s->Q+(size_t)q2*no; double x=0; for(int i=0;i<no;i++)x+=tmp[i]*y[i]; ac[(size_t)q*no+q2]=ac[(size_t)q2*no+q]=x; } } free(tmp); if(part==1){ for(size_t i=0;i<(size_t)no*no;i++)M2[i]=acc_re[i]*acc_re[i]+acc_im[i]*acc_im[i]; free(acc_re);free(acc_im);} }
        double*pw=malloc(sizeof(double)*no*20); for(int m=0;m<20;m++)for(int q=0;q<no;q++)pw[m*no+q]=s->lam[q]>0?pow(s->lam[q]/L,m):0;
        for(int N1=2;N1<=10;N1++)for(int R=1;2*R<=N1;R++){ double c=0; for(int q=0;q<no;q++){ double p=pw[(N1-R)*no+q]; double*r=M2+(size_t)q*no; double x=0; for(int q2=0;q2<no;q2++)x+=r[q2]*pw[R*no+q2]; c+=p*x; } c/=trp(s,N1,0); double o=odd(s,N1)/trp(s,N1,0); if(o<1e-8)continue; snprintf(info,160,"%s it%d N=(%d,%d,%d) R=%d o=%.3g",gname,it,a,N1,b,R,o); rec(9,NN==2?"C5a c<=2o^(R/n1)":"C5a c<=3o^(R/n1)",c,(NN==2?2:3)*pow(o,(double)R/N1),info); }
        free(pw);free(M2);} }
    // 1.3 identity and (Cc): i=0 in (N0,N1,N2), j=1 (time=1 slices (N0,N2)) etc: use d_i(N')<= r[d_i(N)+S_j(E_iN)]+2S_j(N) ; slices of T_j: (Ni,Nk) and (2Ni,Nk)
    Sl*(*TT[3])[MX]={T0,T1,T2};
    for(int j=0;j<3;j++)for(int a=1;2*a<=Smax;a++)for(int b=1;b<=Smax;b++)for(int pos=0;pos<2;pos++){ if(2*a*b>Smax)continue; Sl*s=pos==0?TT[j][a][b]:TT[j][b][a]; Sl*e=pos==0?TT[j][2*a][b]:TT[j][b][2*a];
        #define DI(m) (2*LZ(s,m)-LZ(e,m))
        for(int Nj=1;Nj<=4;Nj++)for(int Np=Nj;Np<=4*Nj+3;Np++){ double lhs=DI(Np),rhs=(double)Np/Nj*(DI(Nj)+exc(e,Nj))+2*exc(s,Nj); if(rhs<1e-12)continue; snprintf(info,160,"%s it%d j=%d a=%d b=%d pos%d Nj=%d Nj'=%d",gname,it,j,a,b,pos,Nj,Np); rec(10,"(Cc)",lhs,rhs,info); rec(11,"1.2a other route",-lhs,1e-12,info);} 
        // 1.3: d_i(E_j n)=2d_i(n)-2d_j(n)+d_j(E_i n)
        for(int Nj=1;Nj<=3;Nj++){ double di=DI(Nj),diE=DI(2*Nj),dj=2*LZ(s,Nj)-LZ(s,2*Nj),djE=2*LZ(e,Nj)-LZ(e,2*Nj); double er=fabs(diE-(2*di-2*dj+djE)); if(er>maxcons)maxcons=er; } }
    // C.6 (a): F=f1(slice 0) f2(slice t), t<=N/2 ; random and adversarial signs
    for(int t=0;t<3;t++)for(int a=1;a<=Smax;a++)for(int b=1;a*b<=Smax;b++){ Sl*s=TT[t][a][b]; int no=s->no; if(no>400)continue; double L=lmax(s); int im=0; for(int i=0;i<no;i++)if(s->lam[i]>s->lam[im])im=i; int i2=im==0?1:0; for(int i=0;i<no;i++)if(i!=im&&s->lam[i]>s->lam[i2])i2=i;
        for(int tr=0;tr<4;tr++){ double*f1=malloc(sizeof(double)*no),*f2=malloc(sizeof(double)*no); for(int i=0;i<no;i++){ if(tr<2){f1[i]=rnd()<0.5?-1:1;f2[i]=rnd()<0.5?-1:1;} else {f1[i]=s->Q[(size_t)i2*no+i]>0?1:-1; f2[i]=tr==2?f1[i]:1;} }
          double*X=malloc(sizeof(double)*no*no),*Y=malloc(sizeof(double)*no*no); for(int q=0;q<no;q++)for(int r=0;r<no;r++){ double x=0,y=0; double*z=s->Q+(size_t)q*no,*u=s->Q+(size_t)r*no; for(int i=0;i<no;i++){x+=z[i]*f1[i]*u[i];y+=z[i]*f2[i]*u[i];} X[q*no+r]=x;Y[r*no+q]=y; }
          for(int N=2;N<=8;N+=2)for(int tt=0;tt<=N/2;tt+=(N/2>1?N/2:1)){ double F[2]; double S=exc(s,N/2); int Ms[5]={N+1,N+2,2*N,3*N+1,60}; double w0=0; for(int c=-1;c<5;c++){ int M=c<0?N:Ms[c]; double x=0; for(int q=0;q<no;q++)for(int r=0;r<no;r++) if(s->lam[q]>0&&s->lam[r]>0)x+=X[q*no+r]*Y[r*no+q]*pow(s->lam[r]/L,tt)*pow(s->lam[q]/L,M-tt); x/=trp(s,M,0); if(c<0)F[0]=x; else { F[1]=x; double df=fabs(F[1]-F[0]); if(df>w0)w0=df; snprintf(info,160,"%s it%d dir%d slice(%d,%d) N=%d M=%d t=%d tr%d",gname,it,t,a,b,N,M,tt,tr); if(S>1e-10)rec(12,"C6a diff<=4S",df,4*S,info);} } }
          free(f1);free(f2);free(X);free(Y);} }
    // C.5 (b): Wilson loop T x R in the plane (0,1) on (N0,N1,N2), in the gauge U_0=1 for t<N0-1, slice (N1,N2)=(a,b)
    for(int lp=0;lp<nloop;lp++){ int a=2,b=1; int ch=lp%3; if(ch==1&&Smax>=4){a=4;b=1;} if(ch==2&&Smax>=4){a=2;b=2;} if(ch==1&&Smax==3){a=3;} if(a*b>Smax)continue; if(lp>0&&a==2&&b==1)continue;
        Sl*s=T0[a][b]; int M=s->M; long ns=s->ns; if((double)ns*s->no>6e9)continue; double*x=malloc(sizeof(double)*ns),*y=malloc(sizeof(double)*ns),*vh=malloc(sizeof(double)*ns); cd*cx=malloc(sizeof(cd)*ns),*cy=malloc(sizeof(cd)*ns); int*Lh=malloc(sizeof(int)*ns);
        for(long i=0;i<ns;i++){int U[16];dec(i,M,U);vh[i]=sqrt(Vfac(a,b,U,w[2],0));} double KM[2][MAXG][MAXG]; for(int u=0;u<g;u++)for(int v=0;v<g;v++){KM[0][u][v]=w[0][mul_[u][inv_[v]]]/g;KM[1][u][v]=w[1][mul_[u][inv_[v]]]/g;}
        int N0max=nloop>1?5:4; if(ns>60000)N0max=3; if(ns>400000)N0max=2;
        for(int R=1;2*R<=a;R++)for(int N0=2;N0<=N0max;N0++)for(int T=1;T<N0;T++){ if(ns>60000&&N0==2)if(N0max>2)continue; for(long i=0;i<ns;i++){int U[16];dec(i,M,U);int L=0;for(int r=0;r<R;r++)L=mul_[L][U[lk(a,0,r,0)]];Lh[i]=L;}
          cd num=0; double Zc=0; for(int o=0;o<s->no;o++){ long r=s->rep[o]; for(long i=0;i<ns;i++)cx[i]=0; cx[r]=1; for(int st=0;st<N0;st++){ if(st==T){ int Li=inv_[Lh[r]]; for(long i=0;i<ns;i++)cx[i]*=chr_[mul_[Li][Lh[i]]]; }
                for(long i=0;i<ns;i++)cx[i]*=vh[i]; long str=1; for(int l=0;l<M;l++){ double(*K)[MAXG]=KM[l&1]; for(long i=0;i<ns;i++)cy[i]=0; for(long hi=0;hi<ns;hi+=str*g)for(int u=0;u<g;u++)for(int v=0;v<g;v++){ double k=K[u][v]; cd*p=cy+hi+u*str,*q=cx+hi+v*str; for(long lo=0;lo<str;lo++)p[lo]+=k*q[lo]; } cd*t=cx;cx=cy;cy=t; str*=g; } for(long i=0;i<ns;i++)cx[i]*=vh[i]; }
              cd av=0; for(long i=0;i<ns;i++) if(s->orb[i]==o)av+=cx[i]; num+=av; } 
          // average over orbit times orbit size = sum over orbit
          double Zt=trp(s,N0,0)*pow(lmax(s),N0); double W=cabs(num)/Zt/del; double O=odd(s,N0)/trp(s,N0,0); double pre=(NN==2?2.0:3.0)*del*del; snprintf(info,160,"%s it%d N=(%d,%d,%d) T=%d R=%d W=%.3g o=%.3g im=%.1g",gname,it,N0,a,b,T,R,W,O,cimag(num)/Zt); if(O>1e-8)rec(13,"C5b loop",W,pow(pre,(double)T/N0)*pow(O,(double)T*R/(N0*a)),info);
          // also (delta^2 c_R)^{T/N0}, c_R from T1 on slice (N0,b), side a
          if(N0*b<=Smax){ Sl*s1=T1[N0][b]; int no=s1->no; double L=lmax(s1),c=0; for(int q=0;q<no;q++)for(int q2=0;q2<no;q2++){ if(s1->lam[q]<=0||s1->lam[q2]<=0)continue; double re=0,im2=0; double*z=s1->Q+(size_t)q*no,*u=s1->Q+(size_t)q2*no; for(int i=0;i<no;i++){double t=z[i]*u[i];re+=t*s1->polya[2*i];im2+=t*s1->polya[2*i+1];} c+=(re*re+im2*im2)*pow(s1->lam[q]/L,a-R)*pow(s1->lam[q2]/L,R);} c/=trp(s1,a,0); if(c>1e-6)rec(14,"W<=(d^2 c_R)^(T/n0)",W,pow(del*del*c,(double)T/N0),info); } }
        free(x);free(y);free(vh);free(cx);free(cy);free(Lh); }
    for(int a=1;a<=Smax;a++)for(int b=1;a*b<=Smax;b++){fr(T0[a][b]);fr(T1[a][b]);fr(T2[a][b]);for(int l=1;l<NN;l++)fr(T2w[a][b][l]);}
  }
  printf(" theories %d ; largest inconsistency between directions: log Z and identity 1.3: %.2e ; twisted Z^(l) relative to Z: %.2e\n",nth,maxcons,maxtw);
  for(int c=0;c<40;c++) if(cnt[c]) printf("  %-20s cases %7ld worst %.6f  at %s%s\n",nm_[c],cnt[c],worst[c],wst[c],worst[c]>1+1e-9?"  <<< EXCEEDS":"");
  return 0; }
