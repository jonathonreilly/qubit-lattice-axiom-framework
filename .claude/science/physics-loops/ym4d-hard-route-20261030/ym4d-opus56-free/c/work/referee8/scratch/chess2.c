// Lemma B.2 for the joint law, s=1, N_0=N_1=2 (2x2 torus, 4 cells). Variables: a_x (4 sites, spins), V_e (8 links, background).
// weight prod w_M(a_{x+mu} V_e^-1 a_x^-1) * prod w_L(plaquettes of V).  F_k arbitrary >=0 functions of the 4 spins and 4 links of the closed cell k,
// evaluated at (sigma,V) o r_k : in a cell that is reflected in direction mu the links in direction mu are inverted ("right" rule).
// "wrong" rule: no inversion. The inequality LHS<=RHS is a theorem for the right rule.
#include "group.h"
#define M(a,b) mul_[a][b]
#define I(a) inv_[a]
static double wM[MAXG],wL[MAXG]; static double*F[4];
static int P4,P8;
int main(int c,char**v){ int g=atoi(v[1]); double bM=atof(v[2]),bL=atof(v[3]); int sets=atoi(v[4]); double heavy=atof(v[5]);
  if(g==6)mkS3(); else mkZ(g); rs^=(unsigned long long)(1000*bM+77*bL)+g*12345;
  for(int a=0;a<nG;a++){wM[a]=exp(-bM*(1-ch_[a]));wL[a]=exp(-bL*(1-ch_[a]));}
  P4=nG*nG*nG*nG; P8=P4*P4; for(int k=0;k<4;k++)F[k]=malloc(P8*sizeof(double));
  double worst[2]={0,0}; int viol[2]={0,0};
  for(int set=0;set<sets;set++){
    // base function f, heavy tailed; F_k = f composed with k-dependent link inversions (adversarial for the wrong rule) or independent
    int mode=3; double epsn=0.02+0.3*(set%4);
    for(int i=0;i<P8;i++){ F[0][i]=exp(heavy*(rnd()+rnd()+rnd()-1.5)); }
    for(int k=1;k<4;k++)for(int i=0;i<P8;i++){
      if(mode==3) F[k][i]=F[0][i]*exp(epsn*2*(rnd()-.5)); else if(mode==0) F[k][i]=1;
      else { int q=i,sp=q%P4; q/=P4; int e[4]; for(int j=0;j<4;j++){e[j]=q%nG;q/=nG;} // e0=E0(z1=0),e1=E0(z1=1),e2=E1(z0=0),e3=E1(z0=1)
        int k0=k&1,k1=k>>1; if(k0){e[0]=I(e[0]);e[1]=I(e[1]);} if(k1){e[2]=I(e[2]);e[3]=I(e[3]);}
        double pert=mode==2?exp(0.3*(rnd()-.5)):1; F[k][i]=pert*F[0][sp+P4*(e[0]+nG*(e[1]+nG*(e[2]+nG*e[3])))]; } }
    for(int rule=0;rule<2;rule++){
      double Z=0,L=0,R[4]={0,0,0,0};
      for(int vi=0;vi<P8;vi++){ int V[2][4],q=vi; for(int m=0;m<2;m++)for(int x=0;x<4;x++){V[m][x]=q%nG;q/=nG;} // x = x0+2*x1
        double W=1; for(int x=0;x<4;x++){int x0=x&1,x1=x>>1; int y0=(1-x0)+2*x1,y1=x0+2*(1-x1);
          W*=wL[M(M(V[0][x],V[1][y0]),M(I(V[0][y1]),I(V[1][x])))];}
        // link index of each cell
        int li[4]; for(int k=0;k<4;k++){int k0=k&1,k1=k>>1; int e0=V[0][k0+2*0],e1=V[0][k0+2*1],e2=V[1][0+2*k1],e3=V[1][1+2*k1];
          if(rule==0){ if(k0){e0=I(e0);e1=I(e1);} if(k1){e2=I(e2);e3=I(e3);} }
          li[k]=P4*(e0+nG*(e1+nG*(e2+nG*e3))); }
        for(int s=0;s<P4;s++){ int a[4],t=s; for(int j=0;j<4;j++){a[j]=t%nG;t/=nG;}
          double p=W; for(int x=0;x<4;x++){int x0=x&1,x1=x>>1; int y0=(1-x0)+2*x1,y1=x0+2*(1-x1);
            p*=wM[M(a[y0],M(I(V[0][x]),I(a[x])))]*wM[M(a[y1],M(I(V[1][x]),I(a[x])))]; }
          Z+=p; double pr=1; for(int k=0;k<4;k++)pr*=F[k][s+li[k]]; L+=p*pr;
          for(int k=0;k<4;k++){double r=p; for(int kk=0;kk<4;kk++)r*=F[k][s+li[kk]]; R[k]+=r;} } }
      double rhs=1; for(int k=0;k<4;k++)rhs*=pow(R[k]/Z,0.25); double ratio=(L/Z)/rhs;
      if(ratio>worst[rule])worst[rule]=ratio; if(ratio>1+1e-10)viol[rule]++; } }
  printf("|G|=%d bM=%g bL=%g heavy=%g sets=%d | right rule: violations %d, max LHS/RHS %.6f | wrong rule (links not reversed): violations %d, max %.4f\n",nG,bM,bL,heavy,sets,viol[0],worst[0],viol[1],worst[1]); }
