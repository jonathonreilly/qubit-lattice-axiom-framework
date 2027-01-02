/* SU(2), one spatial plaquette with Nl links, 2L time steps, time bonds integrated by characters.
   All fields are class functions of the plaquette holonomy (class angle th).  Guide only. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <Accelerate/Accelerate.h>
static double*mat(size_t a,size_t b){double*p=calloc(a*b,sizeof(double));return p;}
static double bes(int m,double x){ double t=1; for(int i=1;i<=m;i++) t*=x/2/i; double s=t; for(int k=1;k<300;k++){ t*=(x/2)*(x/2)/(k*(double)(k+m)); s+=t; if(t<1e-18*s)break;} return s; }
int main(int ac,char**av){ if(ac<9){puts("usage: M Nl beta_t beta_s L n tau c");return 1;}
 int M=atoi(av[1]),Nl=atoi(av[2]),L=atoi(av[5]),n=atoi(av[6]),tau=atoi(av[7]); double b=atof(av[3]),bs=atof(av[4]),c=atof(av[8]); double A0=1+2*b+bs;
 double*th=mat(M,1),*w=mat(M,1); for(int i=0;i<M;i++){th[i]=M_PI*(i+0.5)/M; w[i]=2.0/M*sin(th[i])*sin(th[i]);}
 /* derivative of even periodic functions on the half shifted grid */
 int F=2*M; double*D1=mat(M,M); for(int i=0;i<M;i++)for(int j=0;j<F;j++){ int q=i-j; if(q==0)continue; double d=0.5*((q&1)?-1:1)*cos(M_PI*q/F)/sin(M_PI*q/F); int jj=j<M?j:F-1-j; D1[i*M+jj]+=d; }
 int K=60; double*T=mat(M,M),*Tc=mat(M,M),*Td=mat(M,M); double a0=2/b*bes(1,b);
 for(int m=0;m<K;m++){ double a=2/b*bes(m+1,b)/a0, da=(-2/(b*b)*bes(m+1,b)+(bes(m,b)+bes(m+2,b))/b)/a0; double p=pow(a,Nl),pc=pow(a,Nl-1)*da; if(p<1e-300)break;
  for(int i=0;i<M;i++){ double s=sin(th[i]),ch=sin((m+1)*th[i])/s, dch=((m+1)*cos((m+1)*th[i])*s-sin((m+1)*th[i])*cos(th[i]))/(s*s); for(int j=0;j<M;j++){ double c2=sin((m+1)*th[j])/sin(th[j]); T[i*M+j]+=p*ch*c2; Tc[i*M+j]+=pc*ch*c2; Td[i*M+j]+=p*dch*c2; } } }
 double*ecos=mat(M,M),*dlk=mat(M,M); for(int i=0;i<M*M;i++){ecos[i]=Tc[i]/T[i];dlk[i]=Td[i]/T[i];}
 for(int i=0;i<M;i++)for(int j=0;j<M;j++) T[i*M+j]*=exp(0.5*bs*(cos(th[i])+cos(th[j])-2));
 /* normalise, then powers with weight w between factors */
 double*z=mat(M,1),*z2=mat(M,1),nr=1; for(int i=0;i<M;i++)z[i]=1; for(int it=0;it<300;it++){ for(int i=0;i<M;i++){double s=0;for(int j=0;j<M;j++)s+=T[i*M+j]*w[j]*z[j];z2[i]=s;} nr=cblas_dnrm2(M,z2,1)/cblas_dnrm2(M,z,1); for(int i=0;i<M;i++)z[i]=z2[i]/nr;} for(int i=0;i<M*M;i++)T[i]/=nr;
 double*TW=mat(M,M); for(int i=0;i<M;i++)for(int j=0;j<M;j++) TW[i*M+j]=T[i*M+j]*w[j];
 double**Pw=malloc((2*L+1)*sizeof*Pw); Pw[1]=T; for(int e=2;e<=2*L;e++){Pw[e]=mat(M,M); cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,M,M,M,1,TW,M,Pw[e-1],M,0,Pw[e],M);} double Z=0; for(int i=0;i<M;i++)Z+=w[i]*Pw[2*L][i*M+i];
 double*g=mat(M,1); for(int i=0;i<M;i++) g[i]=cos(th[i])+0.35*cos(2*th[i])+0.2*cos(3*th[i]);
 double*X=mat(M,M); for(int i=0;i<M;i++)for(int j=0;j<M;j++) X[i*M+j]=g[i]*Pw[L-tau][i*M+j]; for(int e=0;e<tau;e++){double*Y=mat(M,M); cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,M,M,M,1,TW,M,X,M,0,Y,M); X=Y;}
 double mean=0; for(int i=0;i<M;i++)for(int j=0;j<M;j++) mean+=w[i]*w[j]*X[i*M+j]*Pw[L][j*M+i]/Z; for(int i=0;i<M*M;i++)X[i]-=mean*Pw[L][i];
 double**f=malloc((n+2)*sizeof*f),**P=malloc((n+2)*sizeof*P),*S=calloc(n+2,sizeof(double)); for(int j=0;j<=n;j++){ f[j]=mat(M,M);P[j]=mat(M,M); for(int i=0;i<M;i++)for(int r=0;r<M;r++){ int q=i*M+r; f[j][q]=X[q]/Pw[L+j][q]; P[j][q]=w[i]*w[r]*Pw[L+j][q]*Pw[L-j][q]/Z; S[j]+=P[j][q]*f[j][q]*f[j][q]; } double*Y=mat(M,M); cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,M,M,M,1,TW,M,X,M,0,Y,M); X=Y; }
 printf("SU(2) one plaquette, %d links, grid %d, beta_t %g beta_s %g, 2L %d n %d mark %d c %g allowance %g\n",Nl,M,b,bs,2*L,n,tau,c,A0);
 double sr=0,sk=0,sW=0,sc=0,s1=0,minD=1e9,minM=1e9,w13=0,w17=0,worst=1e9,wo17=1e9,minsl=1e9;
 for(int j=0;j<n;j++){ double loss=0,r=0,hh=0,vDv=0,kd=0,ko=0,pair=0,ci=0;
  for(int R=0;R<M;R++){ double pr=0; for(int x=0;x<M;x++)pr+=P[j][x*M+R]; double*ld=mat(M,1),*l2=mat(M,1),*pi=mat(M,M),*po=mat(M,M),*mi=mat(M,1),*mo=mat(M,1),*vi=mat(M,1),*D=mat(M,1),*Md=mat(M,1),*Mf=mat(M,1);
   for(int x=0;x<M;x++){ double a=0,o=0; for(int y=0;y<M;y++){ pi[x*M+y]=TW[x*M+y]*Pw[L+j-1][y*M+R]; po[x*M+y]=TW[x*M+y]*Pw[L-j-1][y*M+R]; a+=pi[x*M+y];o+=po[x*M+y]; } for(int y=0;y<M;y++){pi[x*M+y]/=a;po[x*M+y]/=o;} for(int y=0;y<M;y++){mi[x]+=pi[x*M+y]*dlk[x*M+y];mo[x]+=po[x*M+y]*dlk[x*M+y];} for(int y=0;y<M;y++){double t=dlk[x*M+y]-mi[x];vi[x]+=pi[x*M+y]*t*t;} ld[x]=-bs*sin(th[x])+mi[x]+mo[x]; }
   /* d/dth of an odd periodic function: extend with sign */
   for(int i=0;i<M;i++)for(int jx=0;jx<F;jx++){int q=i-jx; if(q==0)continue; double d=0.5*((q&1)?-1:1)*cos(M_PI*q/F)/sin(M_PI*q/F); double val=jx<M?ld[jx]:-ld[F-1-jx]; l2[i]+=d*val;}
   for(int x=0;x<M;x++){ double ec=0; for(int y=0;y<M;y++) ec+=(pi[x*M+y]+po[x*M+y])*ecos[x*M+y]; D[x]=A0+l2[x]; Md[x]=l2[x]+bs*cos(th[x])+b*ec; Mf[x]=l2[x]+bs*cos(th[x]); double wt=P[j][x*M+R]/pr; if(wt>1e-10){minD=fmin(minD,D[x]);minM=fmin(minM,Md[x]);minsl=fmin(minsl,D[x]-1-Md[x]);} }
   double*Km=mat(M,M),*tmp=mat(M,M),*rhs=mat(M,1),*scal=mat(M,1); for(int x=0;x<M;x++)for(int y=0;y<M;y++)tmp[x*M+y]=D1[x*M+y]*Nl*P[j][x*M+R]/D[x]; cblas_dgemm(CblasRowMajor,CblasTrans,CblasNoTrans,M,M,M,1,D1,M,tmp,M,0,Km,M); for(int x=0;x<M;x++){Km[x*M+x]+=c*P[j][x*M+R];rhs[x]=P[j][x*M+R]*f[j][x*M+R];scal[x]=1/sqrt(Km[x*M+x]);} for(int x=0;x<M;x++){rhs[x]*=scal[x];for(int y=0;y<M;y++)Km[x*M+y]*=scal[x]*scal[y];}
   __CLPK_integer nn=M,one=1,info; char up='U'; dposv_(&up,&nn,&one,Km,&nn,rhs,&nn,&info); if(info){printf("chol %d j %d R %d\n",(int)info,j,R);return 1;} for(int x=0;x<M;x++)rhs[x]*=scal[x];
   double*gu=mat(M,1),*gf=mat(M,1),*ff=mat(M,1); for(int x=0;x<M;x++)ff[x]=f[j][x*M+R]; cblas_dgemv(CblasRowMajor,CblasNoTrans,M,M,1,D1,M,rhs,1,0,gu,1); cblas_dgemv(CblasRowMajor,CblasNoTrans,M,M,1,D1,M,ff,1,0,gf,1);
   double rR=0,lin=0,ciR=0,l17=0,g17=0; for(int x=0;x<M;x++){ double pw=P[j][x*M+R],h=ff[x]-c*rhs[x],v=gu[x]/D[x]; r+=pw*ff[x]*h;rR+=pw*ff[x]*h;hh+=pw*h*h;vDv+=pw*Nl*v*v*D[x];kd+=pw*Nl*v*v*Md[x];ko+=pw*Nl*(Nl-1.0)*v*v*Mf[x]; double cc=pw*(double)Nl*Nl*v*v*vi[x]; ci+=cc;ciR+=cc; for(int y=0;y<M;y++){ if(j+1<=n){double t=ff[x]-f[j+1][y*M+R]; loss+=pw*po[x*M+y]*t*t; pair+=pw*po[x*M+y]*t*(h-Nl*v*(dlk[x*M+y]-mo[x]));} } if(j>=1){double e=0; for(int y=0;y<M;y++){double t=f[j-1][y*M+R]-ff[x]; e+=pi[x*M+y]*t*(dlk[x*M+y]-mi[x]); lin+=pw*pi[x*M+y]*t*t;} if(pw/pr>1e-10){ l17=fmax(l17,fabs(e-gf[x])); g17=fmax(g17,fabs(gf[x])); } } }
   if(j>=1 && pr>1e-10){ wo17=fmin(wo17,(lin*ciR-rR*rR)/(rR*rR)); w17=fmax(w17,l17/g17); }
   free(ld);free(l2);free(pi);free(po);free(mi);free(mo);free(vi);free(D);free(Md);free(Mf);free(Km);free(tmp);free(rhs);free(scal);free(gu);free(gf);free(ff); }
  double W=hh+kd+ko; w13=fmax(w13,fabs(pair-r)/r); worst=fmin(worst,(loss*W-r*r)/(r*r)); double e9=fabs(loss-S[j]+S[j+1])/S[j];
  printf(" j=%d S=%.4e loss %.3e (9) %.1e r/S=%.4f diagM %.4e k %.4e vDv %.4e inner %.4e | loss*|W|^2/r^2 %.4f | without k %.4f\n",j,S[j],loss,e9,r/S[j],kd,ko,vDv,ci,loss*W/(r*r),loss*(hh+vDv)/(r*r)); sr+=r;sk+=ko;sW+=W;if(j){sc+=ci;s1+=r;} }
 double B=sr/(n*S[0]); printf(" RELATIVE residuals, each to its own row and far value\n min D %.4f, min M_rad %.4e, min(D-1-M_rad) %.4f | (13) %.1e | (17) identity %.1e worst slack %.2e | one-row worst slack %.2e\n",minD,minM,minsl,w13,w17,wo17,worst);
 printf(" (5) lhs %.6e rhs %.6e | (16) %.5e <= %.5e | (17 summed) %.5e <= %.5e | (21) %.5f <= %.5f\n",n*c*B*B,(1-S[n]/S[0])*((c+1)*B+c*fmax(sk,0)/(n*S[0])),sr*sr,(S[0]-S[n])*((1+1/c)*sr+sk),s1*s1,(S[0]-S[n-1])*sc,c*sc/(n*S[0]),B+c*fmax(sk,0)/(n*S[0]));
 return 0; }
