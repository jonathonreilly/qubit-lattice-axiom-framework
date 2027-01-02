/* Z_2 analogue, d=3, Y=Z/2 (2 sites, 2 sheets).
   Z/wb^{4nN} = (1/2) sum_w sum_{m,m'} t^{|dm+w|+|dm'+w|} [ r^{2|m+m'|} + r^{nN} ]  (m,m' on plaquettes)
   compare log Z with n log lam_Y(N) - n N |Y| (1-r)/2 (1-ov^2), ov = overlap of sheet vacua with and without a flipped bond */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int N,n; static double t,r;
static int pc(unsigned x){return __builtin_popcount(x);}
static void fl(double*v,int k,double q){ long S=1L<<(2*N),b=1L<<k; for(long s=0;s<S;s++) if(!(s&b)){double a=v[s],c=v[s|b]; v[s]=a+q*c; v[s|b]=q*a+c;} }
static double logZ(void){ long S=1L<<(2*N); unsigned mask=(1u<<N)-1; double*D=malloc(S*8),*v=malloc(S*8); double tot=0;
  for(int part=0;part<2;part++){ double rr=part?1:r; if(0)continue; double sub=0;
   for(int w1=0;w1<2;w1++){ for(long s=0;s<S;s++){ unsigned a=s&mask,b=(s>>N)&mask; unsigned ra=((a>>1)|(a<<(N-1)))&mask, rb=((b>>1)|(b<<(N-1)))&mask; unsigned tw=w1?(1u<<(N-1)):0; int c=pc((a^ra)^tw)+pc((b^rb)^tw); D[s]=pow(t,c)*pow(rr,2*pc(a^b)); }
     /* orbit reps under translation (w1=0 only simple) : use flips (both layers) and layer exchange; translation with twist = translation+flip of one site in both layers */
     for(long s=0;s<S;s++){ /* rep test */ long mn=s; int size=0; long cur=s; long seen[256]; int ns=0; 
        for(int f=0;f<2;f++)for(int e=0;e<2;e++)for(int T=0;T<(w1?2*N:N);T++){ unsigned a=s&mask,b=(s>>N)&mask; if(f){a^=mask;b^=mask;} if(e){unsigned q=a;a=b;b=q;} for(int k=0;k<T;k++){ unsigned la=(a>>(N-1))&1,lb=(b>>(N-1))&1; if(w1){la^=1;lb^=1;} a=((a<<1)&mask)|la; b=((b<<1)&mask)|lb; } long q=a|((long)b<<N); if(q<mn){mn=q;} int k; for(k=0;k<ns;k++)if(seen[k]==q)break; if(k==ns)seen[ns++]=q; }
        (void)cur; size=ns; if(mn!=s)continue; if(D[s]==0)continue;
        memset(v,0,S*8); v[s]=1; for(int it=0;it<n;it++){ for(int k=0;k<2*N;k++)fl(v,k,t); for(long q=0;q<S;q++)v[q]*=D[q]; }
        double d=v[s]+v[(~s)&(S-1)]; /* w0=0 and w0=1 (global flip in time) */ sub+=size*d; } }
   tot+=0.5*sub*(part?pow(r,n*N):1); }
  free(D);free(v); double b=atanh(t); double wb=(1+exp(-2*b))/2; return log(tot)+4.0*n*N*log(wb); }
/* single sheet: U spins on Z_N, t_{N,h}: lam and overlap */
static void sheet(double*lam,double*ov,double*lamA){ long S=1L<<N; double b=atanh(t); double*w[2]; double L[2]; double e2=exp(-2*b); 
  double*E[2]; for(int h=0;h<2;h++){ E[h]=malloc(S*8); for(long s=0;s<S;s++){ unsigned rs=((s>>1)|(s<<(N-1)))&(S-1); int c=pc((s^rs)^(h?(1u<<(N-1)):0)); E[h][s]=exp(-b*c);} /* e^{-V/2}: V=2b per unsat bond */
    w[h]=malloc(S*8); double*x=malloc(S*8); for(long s=0;s<S;s++)w[h][s]=1; double l=0; for(int it=0;it<600;it++){ double nn=0; for(long s=0;s<S;s++)nn+=w[h][s]*w[h][s]; nn=sqrt(nn); for(long s=0;s<S;s++){w[h][s]/=nn; x[s]=E[h][s]*w[h][s];} for(int k=0;k<N;k++)for(long s=0;s<S;s++)if(!((s>>k)&1)){double a=x[s],c=x[s|(1L<<k)];x[s]=(a+e2*c)/2;x[s|(1L<<k)]=(e2*a+c)/2;} l=0; for(long s=0;s<S;s++){x[s]*=E[h][s]; l+=x[s]*w[h][s];} memcpy(w[h],x,S*8);} double nn=0; for(long s=0;s<S;s++)nn+=w[h][s]*w[h][s]; nn=sqrt(nn); for(long s=0;s<S;s++)w[h][s]/=nn; L[h]=l; free(x);} 
  double*x=malloc(S*8); for(long s=0;s<S;s++)x[s]=E[1][s]*w[1][s]; for(int k=0;k<N;k++)for(long s=0;s<S;s++)if(!((s>>k)&1)){double a=x[s],c=x[s|(1L<<k)];x[s]=(a+e2*c)/2;x[s|(1L<<k)]=(e2*a+c)/2;} double o=0; for(long s=0;s<S;s++)o+=E[0][s]*w[0][s]*x[s]; *ov=o/sqrt(L[0]*L[1]); *lam=L[0]; *lamA=L[1]; }
int main(int c,char**v){ double b=atof(v[1]),Mm=atof(v[2]); t=tanh(b); int Ns[4]={4,6,8,0}; for(int i=0;Ns[i];i++){ N=n=Ns[i]; r=1-Mm/(n*N); double lam,ov,la; sheet(&lam,&ov,&la); double lz=logZ(); double main1=2*n*log(lam); double shift=n*N*2*(1-r)/2*(1-ov*ov); double q=N*2*(1-r)/2*(1-ov*ov);
   printf("b=%.2f N=n=%d r=%.4f lamA/lam=%.6f ov=%.6f | log Z - n log lam=%.6f  -shift=%.6f  n log(1-shift/n)=%.6f diff=%.6f diff*nN=%.3f  r^{nN}=%.1e\n",b,N,r,la/lam,ov,lz-main1,-shift,n*log(1-q),lz-main1+shift,(lz-main1+shift)*n*N,pow(r,n*N)); }
  return 0;}
