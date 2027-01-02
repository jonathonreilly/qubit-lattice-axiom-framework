// Referee T. Independent test of (B.23): FF(t) s^8 T e^{pi T} between two constants;
// also the single entry (12,12) of colour i, used for the lower bound.
// p3-integral in closed form, p4 by the trapezoidal rule (periodic analytic integrand).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static const double PI=3.14159265358979323846;
static int P[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
// int dp3/2pi e^{-i p3 t} e^{i p3 n}/lap = e^{-om (t-n)}/(2 sinh om)   for t>=n
// numerator [d d*]_{mn,rs} = sum of (e^{iq_a}-1)(e^{-iq_b}-1) delta..., treat p3 factors by shifts.
// represent factor f_mu = e^{i q_mu}-1; for mu=2 (direction 3) f = shift(+1)-1 acting on n.
static void entry(double q1,double q2,double q4,double om,int t,cd out[6][6]){
  cd f[4]; f[0]=cexp(I*q1)-1; f[1]=cexp(I*q2)-1; f[3]=cexp(I*q4)-1;
  double E[3]; for(int n=-1;n<=1;n++) E[n+1]=exp(-om*(t-n))/(2*sinh(om));
  // moments: M(a,b) = int f_a conj(f_b) /lap
  cd M[4][4];
  for(int a=0;a<4;a++)for(int b=0;b<4;b++){
    if(a!=2&&b!=2) M[a][b]=f[a]*conj(f[b])*E[1];
    else if(a==2&&b!=2) M[a][b]=conj(f[b])*(E[2]-E[1]);
    else if(a!=2&&b==2) M[a][b]=f[a]*(E[0]-E[1]);   // conj(e^{ip3}-1)=e^{-ip3}-1
    else M[a][b]=2*E[1]-E[2]-E[0];
  }
  // (dY)_{mn} = f_m Y_n - f_n Y_m ; [d d*]_{mn,rs}= f_m f_r* d_ns - f_m f_s* d_nr - f_n f_r* d_ms + f_n f_s* d_mr
  for(int p=0;p<6;p++)for(int r=0;r<6;r++){int m=P[p][0],n=P[p][1],u=P[r][0],w=P[r][1];cd x=0;
    if(n==w)x+=M[m][u]; if(n==u)x-=M[m][w]; if(m==w)x-=M[n][u]; if(m==u)x+=M[n][w]; out[p][r]=x;}
}
int main(int argc,char**argv){
  int S[]={8,16,32,64}; double al[3][2]={{0,.5},{.5,0},{.5,.5}};
  for(int is=0;is<4;is++){int s=S[is];int N4=64*s;
    int Ts[]={1,2,3,4,6,8,12,16};
    for(int iT=0;iT<8;iT++){int T=Ts[iT];int t=T*s;double FF=0,e12=0,imax=0;
      for(int a=0;a<3;a++){cd ff[6][6];for(int p=0;p<6;p++)for(int r=0;r<6;r++)ff[p][r]=0;
        for(int i=0;i<2*s;i++)for(int j=0;j<2*s;j++){double q1=PI/s*(i+al[a][0]),q2=PI/s*(j+al[a][1]);
          double l=4*pow(sin(q1/2),2)+4*pow(sin(q2/2),2);
          double om0=2*asinh(sqrt(l)/2); if((om0-PI/(2*s))*t>45)continue;
          for(int m=-N4/2;m<N4/2;m++){double q4=2*PI*m/N4;double x=l+4*pow(sin(q4/2),2);double om=2*asinh(sqrt(x)/2);
            if((om-PI/(2*s))*t>45)continue; cd o[6][6];entry(q1,q2,q4,om,t,o);
            for(int p=0;p<6;p++)for(int r=0;r<6;r++)ff[p][r]+=o[p][r]/N4;}}
        for(int p=0;p<6;p++)for(int r=0;r<6;r++){ff[p][r]/=4.0*s*s;FF+=2*creal(ff[p][r])*creal(ff[p][r]);if(fabs(cimag(ff[p][r]))>imax)imax=fabs(cimag(ff[p][r]));}
        if(a==0)e12=creal(ff[0][0]);
      }
      double sc=pow(s,8)*T*exp(PI*T);
      printf("s=%d T=%d FF s^8 T e^{piT}=%.5f  2|ff^i_1212|^2 s^8 T e^{piT}=%.5f  max|Im ff|*s^4=%.1e\n",s,T,FF*sc,2*e12*e12*sc,imax*pow(s,4));
    }
    fflush(stdout);
  }
}
