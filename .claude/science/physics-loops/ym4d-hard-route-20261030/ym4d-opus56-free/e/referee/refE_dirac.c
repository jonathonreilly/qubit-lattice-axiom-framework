/* Referee E. Same identities as refE_scalar.c / refE_ring.c on ONE free massive Dirac field (mu=1), light-front helicity basis.
   T_ab amplitude = (1/4) ubar(p1)(gamma_a q_b+gamma_b q_a) v(p2), q=p1-p2.  Components alpha: d-up, d-down, sigma+, sigma-.
   Columns computed by hand (kappa=k/sqrt u, u=x(1-x), s=kappa^2+mu^2/u):
     z+l/3=(2x-1)sqrt u , l=mu[ i sqrt u(kappa_- s+ + kappa_+ s-) + mu(2x-1)]/(sqrt u s)
     c_+ : -x sqrt u kap_+^2/s, (1-x) sqrt u kap_+^2/s, i mu kap_+/s, 0 ;  c_- : (1-x)..kap_-^2, -x.., 0, i mu kap_-/s
     I_+ : kap_+[-4u+2x(2x-1)], kap_+[-4u-2(1-x)(2x-1)], -2 i mu(2x-1)/sqrt u, 0  all /(4 sqrt2 m) ; I_- mirrored.          */
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <complex.h>
#define PI 3.14159265358979323846
typedef double complex cd;
static int NG=24; static double GLx[64],GLw[64];
static void gauleg(int n,double*x,double*w){int i,j;for(i=0;i<n;i++){double z=cos(PI*(i+0.75)/(n+0.5)),z1,pp;do{double p1=1,p2=0;for(j=0;j<n;j++){double p3=p2;p2=p1;p1=((2.0*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);z1=z;z=z1-p1/pp;}while(fabs(z-z1)>1e-15);x[i]=-z;w[i]=2/((1-z*z)*pp*pp);}}
static double KK(int n,double x){double h=0.05,s=0.5*exp(-x);int i;for(i=1;i<400;i++){double t=exp(-x*cosh(i*h))*cosh(n*i*h);s+=t;if(t<1e-18*s)break;}return s*h;}
#define NT 400
static double tt[NT],tw[NT];
static void initt(){int i;double h=0.027;for(i=0;i<NT;i++){double v=-7.0+i*h;double t=exp(v-exp(-v));tt[i]=t;tw[i]=h*t*(1+exp(-v));}}
static double fact(int n){double f=1;int i;for(i=2;i<=n;i++)f*=i;return f;}
static double JI(int p,int q,double a,double s){double S=0;int i;for(i=0;i<NT;i++){double t=tt[i];if(t>90||t<1e-80)continue;S+=tw[i]*exp(-t)*pow(t,p)*pow(a*t+s/4,-q);}return S;}
#define ND 24
typedef double Pol[ND];
static double ev(Pol p,double a,double r){double s=0;int i;for(i=ND-1;i>=0;i--)s=s*r+p[i];return s*exp(-a*r*r);}
static void step(Pol p,double a,int ang,Pol q){int i;memset(q,0,sizeof(Pol));for(i=0;i<ND;i++)if(p[i]!=0){if(i>0)q[i-1]+=(i+ang)*p[i];if(i+1<ND)q[i+1]+=-2*a*p[i];}}
enum{Z,IP,IM,CP,CM,NC};
static const int nn[NC][4]={{0,0,-1,1},{1,1,0,99},{-1,-1,99,0},{2,2,1,99},{-2,-2,99,-1}};
/* radial function of column c, component al, at kappa=kp; and derivative in kappa by complex-free finite formula (analytic) */
static cd col(int c,int al,double x,double kp){double u=x*(1-x),r=sqrt(u),s=kp*kp+1/u,m=sqrt(s),t=2*x-1;
  switch(c){
  case Z: if(al<2)return t*r-t/(3*r*s); return -I*kp/(3*s);
  case IP: if(al==0)return kp*(-4*u+2*x*t)/(4*sqrt(2)*m); if(al==1)return kp*(-4*u-2*(1-x)*t)/(4*sqrt(2)*m); if(al==2)return -2*I*t/r/(4*sqrt(2)*m); return 0;
  case IM: if(al==1)return kp*(-4*u+2*x*t)/(4*sqrt(2)*m); if(al==0)return kp*(-4*u-2*(1-x)*t)/(4*sqrt(2)*m); if(al==3)return -2*I*t/r/(4*sqrt(2)*m); return 0;
  case CP: if(al==0)return -x*r*kp*kp/s; if(al==1)return (1-x)*r*kp*kp/s; if(al==2)return I*kp/s; return 0;
  case CM: if(al==1)return -x*r*kp*kp/s; if(al==0)return (1-x)*r*kp*kp/s; if(al==3)return I*kp/s; return 0;}
  return 0;}
static int NK,NL; static double *ka,*wk,*la,*wl,*BB[5];
typedef struct{int n;double a;}G;
static double g0(G g,double r){return pow(r,2*g.n)*exp(-g.a*r*r);}
static double g1(G g,double r){return (2*g.n/r-2*g.a*r)*g0(g,r);}
static double g2(G g,double r){double L=2*g.n/r-2*g.a*r;return (L*L-2*g.n/(r*r)-2*g.a)*g0(g,r);}
static double hgf(G g,double s){return 6*fact(g.n)/4*s*s*JI(g.n,g.n+1,g.a,s);}
/* F: scalar mass functions tabulated */
static double phi(double s){return s*s*exp(-s/3);}
static G gg={3,1.0},ff={4,0.7};
static double massf(int id,double s){double m=sqrt(s),p=phi(s);switch(id){case 0:return p;case 1:return s*p;case 2:return hgf(gg,s);case 3:return s*hgf(gg,s);case 4:return m*p;case 5:return m*hgf(gg,s);case 6:return hgf(ff,s);case 7:return s*s*p;case 8:return m*m*m*p;}return 0;}
static void hat(int c,int al,double x,double*mf,cd*out){ /* int kappa J_|n|(kappa lam) col*mf ; full hat=2pi(-i)^|n| e^{i n phi} out */ int j,k,n=abs(nn[c][al]);cd*v=malloc(16*NK);for(k=0;k<NK;k++)v[k]=wk[k]*ka[k]*mf[k]*col(c,al,x,ka[k]);for(j=0;j<NL;j++){cd s=0;double*b=BB[n]+(long)j*NK;for(k=0;k<NK;k++)s+=v[k]*b[k];out[j]=s;}free(v);}
static cd pw(int n){n=abs(n)&3;return n==0?1:n==1?-I:n==2?-1:I;}
int main(){ int NX=48,i,j,k,al,c; double X[64],WX[64]; gauleg(NX,X,WX);initt();gauleg(NG,GLx,GLw); int PK=40,PL=26;NK=PK*NG;NL=PL*NG; ka=malloc(8*NK);wk=malloc(8*NK);la=malloc(8*NL);wl=malloc(8*NL); double kmax=60,lmax=14;
  for(i=0;i<PK;i++){double a=kmax*pow((double)i/PK,2.2),b=kmax*pow((double)(i+1)/PK,2.2);for(j=0;j<NG;j++){ka[i*NG+j]=0.5*(a+b)+0.5*(b-a)*GLx[j];wk[i*NG+j]=0.5*(b-a)*GLw[j];}}
  for(i=0;i<PL;i++){double a=lmax*pow((double)i/PL,2.0),b=lmax*pow((double)(i+1)/PL,2.0);for(j=0;j<NG;j++){la[i*NG+j]=0.5*(a+b)+0.5*(b-a)*GLx[j];wl[i*NG+j]=0.5*(b-a)*GLw[j];}}
  int n; for(n=0;n<3;n++){BB[n]=malloc(8L*NK*NL);for(j=0;j<NL;j++)for(k=0;k<NK;k++)BB[n][(long)j*NK+k]=jn(n,la[j]*ka[k]);}
  double A1=0,A2=0,A3=0,A4=0,A5=0,R1=0,R2=0,R3=0,R4=0,tau=0,rt=0,Qa=0,Qb=0,LL=0,T[5]={0},nrm[NC]={0};
  int nr=2,kk=3;double a=0.9,Ar=0.6;Pol b[5];memset(b,0,sizeof b);b[0][4+2*nr]=1;for(j=0;j<4;j++)step(b[j],a,4-j,b[j+1]);
  double *mf[12];for(i=0;i<12;i++)mf[i]=malloc(8*NK); double *Kh=malloc(8*NK),*Gg=malloc(8*NK);
  for(i=0;i<NX;i++){double x=0.5+0.5*X[i],wx=0.5*WX[i],u=x*(1-x),r=sqrt(u),mx=1/r,t=2*x-1;int id;
    for(k=0;k<NK;k++){double s=ka[k]*ka[k]+mx*mx;for(id=0;id<9;id++)mf[id][k]=massf(id,s);Kh[k]=s*fact(kk)/4*JI(kk,kk+1,Ar,s);Gg[k]=pow(s,5)*fact(4+nr)/32*JI(nr,nr+5,a,s);}
    /* kappa-space forms, derivative by high-order finite differences of the analytic functions */
    for(k=0;k<NK;k++){double kp=ka[k],me=wx*2*PI*kp*wk[k]; double e=1e-3*(1+kp)*fmin(1,kp); int q; double mp[5][6],mn[5][6];
      static const double cf[4]={0.8,-0.2,4.0/105,-1.0/280};
      if(kp<=14)for(q=1;q<=4;q++){double sp=(kp+q*e)*(kp+q*e)+mx*mx,sm=(kp-q*e)*(kp-q*e)+mx*mx;double hp=hgf(gg,sp),hm=hgf(gg,sm);
        mp[q][0]=phi(sp);mp[q][1]=sp*phi(sp);mp[q][2]=hp;mp[q][3]=sp*hp;mp[q][4]=sqrt(sp)*phi(sp);mp[q][5]=sqrt(sp)*hp;
        mn[q][0]=phi(sm);mn[q][1]=sm*phi(sm);mn[q][2]=hm;mn[q][3]=sm*hm;mn[q][4]=sqrt(sm)*phi(sm);mn[q][5]=sqrt(sm)*hm;}
      for(c=0;c<NC;c++)for(al=0;al<4;al++){if(nn[c][al]==99)continue;double nq=nn[c][al];cd C0=col(c,al,x,kp);double s0=kp*kp+mx*mx; nrm[c]+=me*creal(conj(C0)*C0)*exp(-s0);
        #define DER(id) ({cd d=0;for(q=1;q<=4;q++){d+=cf[q-1]*(mp[q][id]*col(c,al,x,kp+q*e)-mn[q][id]*col(c,al,x,kp-q*e));}d/e;})
        #define FORM(p,q2) creal(conj(DER(p))*DER(q2)+nq*nq/(kp*kp)*conj(mf[p][k]*C0)*(mf[q2][k]*C0))
        if(kp>14)continue; /* phi is gone */
        if(c==Z){A1+=me*mf[0][k]*mf[2][k]*creal(conj(C0)*C0);A2+=me*FORM(1,2);A3+=me*FORM(0,3);}
        if(c==IP||c==IM)A4+=me*FORM(4,5);
        if(c==CP||c==CM)A5+=0.5*me*FORM(0,3);
      }}
    cd *h1=malloc(16*NL),*h2=malloc(16*NL),*h3=malloc(16*NL),*h4=malloc(16*NL);
    for(al=0;al<4;al++){
      cd *dz=malloc(16*NL);int nz=nn[Z][al];for(j=0;j<NL;j++)dz[j]=al<2?-t/(3*r)*KK(0,mx*la[j]):-(1.0/3)*mx*KK(1,mx*la[j]); /* over 2 pi */
      hat(Z,al,x,mf[1],h1);hat(Z,al,x,mf[0],h2);hat(Z,al,x,mf[6],h3);hat(Z,al,x,mf[2],h4);cd pz=conj(pw(nz));
      for(j=0;j<NL;j++){double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L,me=wx*2*PI*L*wl[j];double og=x*g0(gg,r1)+(1-x)*g0(gg,r2),of=x*g0(ff,r1)+(1-x)*g0(ff,r2);double ol=x*(g2(gg,r1)+g1(gg,r1)/r1)+(1-x)*(g2(gg,r2)+g1(gg,r2)/r2);
        R1+=me*creal(pz*conj(h1[j])*dz[j])*og;R2+=me*creal(pz*conj(h2[j])*dz[j])*ol;tau+=me*creal(conj(dz[j])*dz[j])*of;rt+=me*L*L*creal(pz*conj(h3[j])*dz[j]);Qa+=me*creal(pz*conj(h3[j])*dz[j])*og;Qb+=me*creal(pz*conj(h4[j])*dz[j])*of;}
      int sg;for(sg=1;sg>=-1;sg-=2){int ci=sg>0?IP:IM,cc=sg>0?CP:CM;
        if(nn[ci][al]!=99){hat(ci,al,x,mf[4],h1);cd p1=conj(pw(nn[ci][al]));if(nn[ci][al]!=nz+sg)printf("ang mismatch\n");
          for(j=0;j<NL;j++){double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L,me=wx*2*PI*L*wl[j];R3+=me*creal(I*p1*conj(h1[j])*dz[j])*(x*g1(gg,r1)-(1-x)*g1(gg,r2))/sqrt(2);}}
        if(nn[cc][al]!=99){hat(cc,al,x,mf[0],h1);cd p1=conj(pw(nn[cc][al]));
          for(j=0;j<NL;j++){double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L,me=wx*2*PI*L*wl[j];double o2=x*(g2(gg,r1)-g1(gg,r1)/r1)+(1-x)*(g2(gg,r2)-g1(gg,r2)/r2);R4+=0.5*me*creal(p1*conj(h1[j])*dz[j])*o2;}}
      }
      /* ring identity (1883) */
      if(nn[CP][al]!=99){hat(CP,al,x,Kh,h1);hat(CP,al,x,Gg,h2);hat(CP,al,x,mf[0],h3);cd pk=pw(nn[CP][al]);
        for(j=0;j<NL;j++){double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L,me=wx*2*PI*L*wl[j];LL+=me*creal(conj(h3[j])*h2[j])*(x*pow(r1,2*kk)*exp(-Ar*r1*r1)+(1-x)*pow(r2,2*kk)*exp(-Ar*r2*r2));}
        static const int row[5]={CM,IM,Z,IP,CP};static const double cr[5]={1,2.8284271247461903,3,-2.8284271247461903,1};static const int mid[5]={7,8,1,4,0};cd mi=1;int jj;
        for(jj=0;jj<5;jj++){int cc=row[jj];if(nn[cc][al]!=99){if(nn[cc][al]!=nn[CP][al]-(4-jj))printf("ang mismatch ring %d %d\n",jj,al);hat(cc,al,x,mf[mid[jj]],h4);cd p4=conj(pw(nn[cc][al]));
            for(j=0;j<NL;j++){double L=la[j],r1=sqrt((1-x)/x)*L,r2=sqrt(x/(1-x))*L,me=wx*2*PI*L*wl[j];double B=x*ev(b[jj],a,r1)+(1-x)*(((4-jj)&1)?-1:1)*ev(b[jj],a,r2);T[jj]+=2*me*cr[jj]*creal(mi*p4*pk*conj(h4[j])*h1[j])*B;}}
          mi*=-I;}}
      free(dz);}
    free(h1);free(h2);free(h3);free(h4);}
  printf("Free massive Dirac field, mu=1\n");
  printf("norms with weight exp(-s): z %.8g  I+ %.8g I- %.8g  c+ %.8g c- %.8g ; ratios z/c %.8g (2/3), I/c %.8g (1/2)\n",nrm[Z],nrm[IP],nrm[IM],nrm[CP],nrm[CM],nrm[Z]/nrm[CP],nrm[IP]/nrm[CP]);
  printf("(2158): lhs %.10g   rhs(+) %.10g  rhs(-) %.10g   terms %.6g %.6g %.6g %.6g | %.6g %.6g %.6g\n",4*A1+A2+A3-4.0/3*A4,24*(R1+R2+2*R3),24*(R1+R2-2*R3),4*A1,A2,A3,-4.0/3*A4,24*R1,24*R2,48*R3);
  printf("(2154): lhs %.10g   rhs(+) %.10g  rhs(-) %.10g\n",A2-4.0/3*A4+2.0/3*A5,24*(R1+2*R3-2*R4),24*(R1-2*R3-2*R4));
  printf("(1646): 24 tau(f) %.10g   <d,lam^2 Phi f> %.10g\n",24*tau,rt);
  printf("(2185): Q(f,g) %.10g  Q(g,f) %.10g\n",Qa,Qb);
  printf("(1883): lhs %.10g  rhs %.10g   (%.6g %.6g %.6g %.6g %.6g)\n",LL,T[0]+T[1]+T[2]+T[3]+T[4],T[0],T[1],T[2],T[3],T[4]);
  return 0;}
