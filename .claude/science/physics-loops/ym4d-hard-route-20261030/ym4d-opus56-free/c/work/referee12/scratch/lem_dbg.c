#include "zn3.h"
static int amax=8; static double worst[32];static const char*nm[32];static long cnt[32],viol[32];
static void chk(int id,const char*s,double lhs,double rhs,double tol){nm[id]=s;cnt[id]++;double r=lhs-rhs;double sc=fabs(rhs)>1e-300?r/ (fabs(rhs)+1e-13):r; if(cnt[id]==1||sc>worst[id])worst[id]=sc; if(r>tol)viol[id]++;}
int main(int c,char**v){N=atoi(v[1]);amax=atoi(v[2]);int trials=atoi(v[3]);SS=atoi(v[4]);
  double cons=0;
  for(int t=0;t<trials;t++){double B[3];for(int i=0;i<3;i++){double u=rnd();B[i]=u<0.1?0:(u<0.5?0.4*rnd():(u<0.9?1.6*rnd():4*rnd()));}setb(B[0],B[1],B[2]);
    int n[3];do{for(int i=0;i<3;i++)n[i]=1+(int)(4*rnd());}while(n[0]*n[1]>amax||n[1]*n[2]>amax||n[0]*n[2]>amax);
    SP s[3];s[0]=spec(0,n[1],n[2],0,0);s[1]=spec(1,n[0],n[2],0,0);s[2]=spec(2,n[0],n[1],0,0);SP stw=spec(2,n[0],n[1],1,0);
    double lz=logZ(&s[0],n[0]);for(int i=1;i<3;i++){double e=fabs(logZ(&s[i],n[i])-lz);if(e>cons)cons=e;}
    double di[3],Si[3];for(int i=0;i<3;i++){double L1=logZ(&s[i],n[i]),S1=Ssum(&s[i],n[i]),S2=Ssum(&s[i],2*n[i]),S4=Ssum(&s[i],4*n[i]);double d1=2*log1p(S1)-log1p(S2),d2=2*log1p(S2)-log1p(S4);di[i]=d1;Si[i]=S1;(void)L1;
      chk(0,"1.2a -d<=0",-d1,0,1e-12);if(d1<=0.1){chk(1,"1.2b S<=.54d",S1,0.54*d1,1e-13);chk(2,"1.2c d(E)<=.6d^2",d2,0.6*d1*d1,1e-13);}
      chk(3,"Cb d(2k)<=d(k)",d2,d1,1e-12);}
    // 1.3 identity for pairs (i,j) with doubled boxes when area allows: use slices orth to j of n and E_i n
    // odd part
    double Z0=1+Ssum(&s[0],n[0]),O0=Osum(&s[0],n[0],0)/Z0; // direction 0: slice dirs (1,2): winding of dir 1
    double Z1=1+Ssum(&s[1],n[1]),O1=Osum(&s[1],n[1],0)/Z1; // slice dirs (0,2): winding in dir 0
    double ztw; {double t0=top(&s[2]);ztw=0;for(int a=0;a<stw.ns*stw.dim;a++)ztw+=pow(stw.ev[a]/t0,n[2]);}
    double e=fabs(O0-O1);if(e>cons)cons=e;
    if(N==2){double o2=0.5*(1-ztw/(1+Ssum(&s[2],n[2])));e=fabs(O0-o2);if(e>cons)cons=e;}
    double o=O0,g; if(N==2)g=-log1p(-2*o); else {g=0; double tz=ztw/(1+Ssum(&s[2],n[2]));g=-log(tz); if(N==4){SP q=spec(2,n[0],n[1],2,0);double t0=top(&s[2]),z=0;for(int a=0;a<q.ns*q.dim;a++)z+=pow(q.ev[a]/t0,n[2]);freesp(&q);double g2=-log(z/(1+Ssum(&s[2],n[2])));if(g2>g)g=g2;}}
    chk(4,"C1a o<=g",o,g,1e-12);if(o<=0.08){chk(5,"C1a g<=2.2o",g,2.2*o,1e-12);if(g>2.2*o+1e-12)printf("   case b=(%.4f,%.4f,%.4f) n=(%d,%d,%d) o=%.3e g=%.3e  g-2.2o=%.2e\n",B[0],B[1],B[2],n[0],n[1],n[2],o,g,g-2.2*o);}
    chk(6,"C1b o<=S0",o,Si[0],1e-12);chk(7,"C1b o<=S1",o,Si[1],1e-12);
    double oE0=Osum(&s[0],2*n[0],0)/(1+Ssum(&s[0],2*n[0])),oE1=Osum(&s[1],2*n[1],0)/(1+Ssum(&s[1],2*n[1]));
    chk(8,"C1c dir0",oE0,o*o*exp(di[0]),1e-13);chk(9,"C1c dir1",oE1,o*o*exp(di[1]),1e-13);
    // C1d (direction 2), for each l
    for(int l=1;l<N;l++){SP q=(l==1)?stw:spec(2,n[0],n[1],l,0);double t0=top(&s[2]);double z[3];for(int r=0;r<3;r++){double m=n[2]*(1<<r);double y=0;for(int a=0;a<q.ns*q.dim;a++)y+=pow(q.ev[a]/t0,m);z[r]=log1p(Ssum(&s[2],m))-log(y);}
      chk(10,"C1d g(4)<=3g(2)+d",z[2],3*z[1]+di[2],1e-11);chk(11,"g>=0",-z[0],0,1e-12);if(l>1)freesp(&q);}
    // (Cc) i!=j: N'_j in [N_j,4N_j]; slices orth to j of N and E_iN
    for(int j=0;j<3;j++)for(int i=0;i<3;i++)if(i!=j){int m[3]={n[0],n[1],n[2]};m[i]*=2;int p=(j==0)?1:0,k=(j==2)?1:2;if(m[p]*m[k]>amax)continue;SP w=spec(j,m[p],m[k],0,0);
        double Sj=Ssum(&s[j],n[j]),SjE=Ssum(&w,n[j]);double L0=log(top(&s[j])),L1=log(top(&w));
        double diN=2*(n[j]*L0+log1p(Sj))-(n[j]*L1+log1p(SjE));
        // 1.3: d_j(E_i n) + 2 d_i(n) -2 d_j(n) = d_i(E_j n)
        double SjE2=Ssum(&w,2*n[j]);double dEin=2*log1p(SjE)-log1p(SjE2);double diEj=2*(2*n[j]*L0+log1p(Ssum(&s[j],2*n[j])))-(2*n[j]*L1+log1p(SjE2));
        double id=fabs(diEj-(2*diN-2*di[j]+dEin));if(id>cons)cons=id;
        chk(12,"1.3 ineq",diEj,2*diN+dEin,1e-11);
        for(int M=n[j];M<=4*n[j];M++){double d=2*(M*L0+log1p(Ssum(&s[j],M)))-(M*L1+log1p(Ssum(&w,M)));chk(13,"(Cc)",d,(double)M/n[j]*(diN+SjE)+2*Sj,1e-11);}
        freesp(&w);}
    for(int i=0;i<3;i++)freesp(&s[i]);freesp(&stw);}
  printf("Z%d trials %d  max inconsistency between directions / identity 1.3: %.2e\n",N,trials,cons);
  for(int i=0;i<14;i++)if(cnt[i])printf("  %-18s checks %7ld violations %ld  worst (lhs-rhs)/rhs %.3f\n",nm[i],cnt[i],viol[i],worst[i]);
}
