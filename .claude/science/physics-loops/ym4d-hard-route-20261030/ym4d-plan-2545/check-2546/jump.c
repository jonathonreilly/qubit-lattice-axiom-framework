/* Own side argument N1 (UNCHECKED, guide only).  One S^3 link x per row, weight exp(beta x.y) between rows and
   exp(u beta (x.e)^2) on a row.  Zonal functions of th = angle(x,e).  Compare the transfer decay 1-z^2 of the odd
   state with the occupied spatial weight r/S at c = 1-z (mass times mesh, rho = mass).  One link: no different-link term. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
static double*mat(size_t a,size_t b){return calloc(a*b,sizeof(double));}
static double bes(int m,double x){ double t=1; for(int i=1;i<=m;i++) t*=x/2/i; double s=t; for(int k=1;k<400;k++){ t*=(x/2)*(x/2)/(k*(double)(k+m)); s+=t; if(t<1e-18*s)break;} return s; }
int main(int ac,char**av){ int M=atoi(av[1]); double u=atof(av[2]); 
 printf("u=%g grid=%d\n beta   1-z^2(odd state)   lowest odd eigenvalue of A   r/S at c=1-z   min D\n",u,M);
 for(int q=3;q<ac;q++){ double b=atof(av[q]); double*th=mat(M,1),*w=mat(M,1); for(int i=0;i<M;i++){th[i]=M_PI*(i+0.5)/M;w[i]=2.0/M*sin(th[i])*sin(th[i]);}
  int F=2*M; double*D1=mat(M,M); for(int i=0;i<M;i++)for(int j=0;j<F;j++){int k=i-j;if(!k)continue;double d=0.5*((k&1)?-1:1)*cos(M_PI*k/F)/sin(M_PI*k/F);int jj=j<M?j:F-1-j;D1[i*M+jj]+=d;}
  /* symmetric matrix sqrt(w) T sqrt(w); kernel zonal: closed form  avg over S^2 of exp(b x.y) = exp(b c c') sinh(b s s')/(b s s') */
  double*T=mat(M,M),*ev=mat(M,1); for(int i=0;i<M;i++)for(int j=0;j<M;j++){ double c1=cos(th[i]),c2=cos(th[j]),s=b*sin(th[i])*sin(th[j]); double lk=b*c1*c2+s+log((1-exp(-2*s))/(2*s))-b; double pot=0.5*u*b*(c1*c1+c2*c2-2); T[i*M+j]=sqrt(w[i]*w[j])*exp(lk+pot);} 
  double*T0=mat(M,M); memcpy(T0,T,sizeof(double)*M*M);
  __CLPK_integer N=M,lw=-1,liw=-1,inf,iq; double wq; char jz='V',ul='U'; dsyevd_(&jz,&ul,&N,T,&N,ev,&wq,&lw,&iq,&liw,&inf); lw=wq;liw=iq; double*wk=mat(lw,1);__CLPK_integer*iw=malloc(liw*sizeof*iw); dsyevd_(&jz,&ul,&N,T,&N,ev,wk,&lw,iw,&liw,&inf);
  double*psi0=T+(size_t)(M-1)*M,*psi1=T+(size_t)(M-2)*M; double z=ev[M-2]/ev[M-1];
  /* 1-z^2 accurately from the Dirichlet form: 1-z = sum T psi0 psi0 (f_i-f_j)^2/(2 lam0) */
  double*f=mat(M,1); for(int i=0;i<M;i++)f[i]=psi1[i]/psi0[i]; double dd=0; for(int i=0;i<M;i++)for(int j=0;j<M;j++){double t=f[i]-f[j];dd+=0.5*T0[i*M+j]*psi0[i]*psi0[j]*t*t;} dd/=ev[M-1]; double gap=dd; /* =1-z */
  /* static law p = psi0^2/w relative to Haar; log p and D by the eigenvalue equation (score covariance form): use log psi0 = log int */
  double*lp=mat(M,1),*l1=mat(M,1),*l2=mat(M,1),*D=mat(M,1); /* psi0(x)/sqrt w = (1/lam) sum_j T~(x,y) ... derivative analytically */
  for(int i=0;i<M;i++){ double s0=0,s1=0,s2=0; double ci=cos(th[i]),si=sin(th[i]); for(int j=0;j<M;j++){ double cj=cos(th[j]),sj=sin(th[j]); double a=b*si*sj; double lk=b*ci*cj+a+log((1-exp(-2*a))/(2*a))-b+0.5*u*b*(ci*ci+cj*cj-2); double co=(a<1e-4? a/3: 1/tanh(a)-1/a); double dco=(a<1e-2? 1.0/3-a*a/15: 1/(a*a)-1/(sinh(a)*sinh(a))); double g=-b*si*cj+co*b*ci*sj-u*b*ci*si; double h=-b*ci*cj+dco*b*b*ci*ci*sj*sj-co*b*si*sj-u*b*(ci*ci-si*si); double W=sqrt(w[j])*psi0[j]*exp(lk); s0+=W;s1+=W*g;s2+=W*(h+g*g);} lp[i]=2*log(fabs(s0)); l1[i]=2*s1/s0; l2[i]=2*(s2/s0-(s1/s0)*(s1/s0)); D[i]=1+(2+2*u)*b+l2[i]; }
  double nrm=0; for(int i=0;i<M;i++)nrm+=w[i]*exp(lp[i]-lp[0]); double*P=mat(M,1); double mD=1e9; for(int i=0;i<M;i++){P[i]=w[i]*exp(lp[i]-lp[0])/nrm; mD=fmin(mD,D[i]);}
  /* one dimensional problem: solve odd sector exactly by quadrature-stable form.  A u = -(1/P)(P u'/D)'  ; use finite volume on the fine grid */
  int m=M; double hstep=M_PI/M; double*dg=mat(m,1),*of=mat(m,1); for(int i=0;i+1<m;i++){ double pd=0.5*(P[i]/w[i]/D[i]+P[i+1]/w[i+1]/D[i+1])*(2.0/M)*pow(sin(0.5*(th[i]+th[i+1])),2)/(hstep*hstep); dg[i]+=pd;dg[i+1]+=pd;of[i]=-pd; }
  /* solve (A+c)u=f, c=gap, tridiagonal */ double c=gap; double*aa=mat(m,1),*rr=mat(m,1),*uu=mat(m,1); for(int i=0;i<m;i++){aa[i]=dg[i]+c*P[i];rr[i]=P[i]*f[i];} for(int i=1;i<m;i++){double t=of[i-1]/aa[i-1];aa[i]-=t*of[i-1];rr[i]-=t*rr[i-1];} uu[m-1]=rr[m-1]/aa[m-1]; for(int i=m-2;i>=0;i--)uu[i]=(rr[i]-of[i]*uu[i+1])/aa[i];
  double S=0,r=0; for(int i=0;i<m;i++){S+=P[i]*f[i]*f[i]; r+=P[i]*f[i]*(f[i]-c*uu[i]);}
  /* lowest odd eigenvalue by inverse iteration */ double lam=0; double*vv=mat(m,1); for(int i=0;i<m;i++)vv[i]=(th[i]<M_PI/2?1:-1); for(int it=0;it<60;it++){ double cs=1e-9*gap; for(int i=0;i<m;i++){aa[i]=dg[i]+cs*P[i];rr[i]=P[i]*vv[i];} for(int i=1;i<m;i++){double t=of[i-1]/aa[i-1];aa[i]-=t*of[i-1];rr[i]-=t*rr[i-1];} uu[m-1]=rr[m-1]/aa[m-1]; for(int i=m-2;i>=0;i--)uu[i]=(rr[i]-of[i]*uu[i+1])/aa[i]; double av0=0; for(int i=0;i<m;i++)uu[i]=uu[i]; for(int i=0;i<m/2;i++){double t=0.5*(uu[i]-uu[m-1-i]);uu[i]=t;uu[m-1-i]=-t;} double n1=0,n2=0; for(int i=0;i<m;i++){n1+=P[i]*uu[i]*vv[i];n2+=P[i]*uu[i]*uu[i];} lam=n1/n2; double sc=1/sqrt(n2); for(int i=0;i<m;i++)vv[i]=uu[i]*sc; (void)av0; }
  printf("%5.2f   %.6e        %.6e              %.6e    %.3f    ratio lambda/(1-z^2)=%.4e  exp(-u beta)=%.3e\n",b,1-(1-gap)*(1-gap),lam,r/S,mD,lam/(1-(1-gap)*(1-gap)),exp(-u*b)); }
 return 0; }
