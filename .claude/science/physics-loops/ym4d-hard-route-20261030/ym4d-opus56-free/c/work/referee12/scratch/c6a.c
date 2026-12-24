#include "zn3.h"
// C.6(a): F = P(0) P(t) (P = plaquette character in slices orthogonal to direction 2), t<=N_2/2; also winding loops in the slice
int main(int c,char**v){N=2;SS=atoi(v[1]);int tr=atoi(v[2]);long n1=0,bad=0;double worst=-1e9;
  for(int t0=0;t0<tr;t0++){setb(1.5*rnd(),1.5*rnd(),1.5*rnd());int a=1+(int)(3*rnd()),b=1+(int)(3*rnd());if(a*b>6)continue;SP s=spec(2,a,b,0,1);int dim=s.dim,V=a*b;double top0=top(&s);
    // T in the basis K^{1/2} e^{-V} K^{1/2}; plaquette character at time slice: use matrices B = D A^{1/2}: work with e^{-V/2} K e^{-V/2}: P is multiplication there. Similar matrices: G=K^{1/2}e^{-V/2}; T1=G G^t, T2=G^t G. P acts in T2 picture; Tr(P T2^t P T2^{m-t}).
    // build T2 in the flux basis: T2 = sum_l A2(h,l) c(l)^2 A2(l,h'), A2=conv by Fourier of e^{-V/2}
    double*A2=malloc(sizeof(double)*dim*(size_t)dim);double h0=0.5*(1+exp(-b3[0][1])),h1=-0.5*expm1(-b3[0][1]); // e^{-V/2}: weight exp(-b/2 (1-cos)) -> values 1, e^{-b}
    double T2tot[1];(void)T2tot;double num[64];(void)num;
    // accumulate traces over sectors
    double zz[40]={0};double cf[20][40];memset(cf,0,sizeof cf);
    for(int se=0;se<4;se++){int ej=se%2,ek=se/2;double*cc=malloc(sizeof(double)*dim);
      for(int x=0;x<dim;x++){double p=1;for(int y=0;y<b;y++)for(int z=0;z<a;z++){int st=z+a*y;
#define HB(st) ((st)==0?0:((x>>((st)-1))&1))
          int Ej=HB(st)^HB(z+a*((y+b-1)%b)),Ek=HB(((z+a-1)%a)+a*y)^HB(st);if(y==0)Ej^=ej;if(z==0)Ek^=ek;p*=af[0][2][Ej]*af[1][2][Ek];}cc[x]=p;}
      for(int x=0;x<dim;x++)for(int y=0;y<dim;y++){int d=x^y;double t=0;for(int s1=0;s1<2;s1++){double p=1;for(int st=0;st<V;st++){int q=(st==0?0:(d>>(st-1))&1)^s1;p*=q?h1:h0;}t+=p;}A2[x*(size_t)dim+y]=t;}
      double*T=calloc(dim*(size_t)dim,sizeof(double));for(int x=0;x<dim;x++)for(int l=0;l<dim;l++){double q=A2[x*(size_t)dim+l]*cc[l]/top0;for(int y=0;y<dim;y++)T[x*(size_t)dim+y]+=q*A2[l*(size_t)dim+y];}
      double*ev=malloc(sizeof(double)*dim);eig(T,dim,ev,1);
      // P: shift of height at site 0  -> in reduced heights (h0=0): flip all others
      int msk=dim-1;double*Pm=calloc(dim*(size_t)dim,sizeof(double));for(int i=0;i<dim;i++)for(int j=0;j<dim;j++){double q=0;for(int x=0;x<dim;x++)q+=T[(x^msk)*(size_t)dim+i]*T[x*(size_t)dim+j];Pm[i*(size_t)dim+j]=q;}
      for(int m=1;m<40;m++)for(int i=0;i<dim;i++)zz[m]+=pow(fabs(ev[i]),m);
      for(int t=0;t<=6;t++)for(int m=t+1;m<40;m++)for(int i=0;i<dim;i++)for(int j=0;j<dim;j++)cf[t][m]+=Pm[i*(size_t)dim+j]*Pm[i*(size_t)dim+j]*pow(fabs(ev[i]),t)*pow(fabs(ev[j]),m-t);
      free(cc);free(T);free(ev);free(Pm);}
    for(int Ni=2;Ni<=12;Ni+=2)for(int t=0;t<=Ni/2;t++)for(int M=Ni;M<=3*Ni&&M<40;M++){double f1=cf[t][Ni]/zz[Ni],f2=cf[t][M]/zz[M];double S=Ssum(&s,Ni/2.0);double r=fabs(f1-f2)-4*S;n1++;if(r>1e-12)bad++;if(S>1e-12&&fabs(f1-f2)/(4*S)>worst)worst=fabs(f1-f2)/(4*S);}
    free(A2);freesp(&s);}
  printf("C.6(a): %ld comparisons, violations %ld, max |<F>+ - <F>|/(4S)=%.3f\n",n1,bad,worst);}
