// Lemma B.1 for the joint law, d=3, Y={0,1}, Y_0={0}: links over y=0 set to the twist u_e, background V_mu(x)=U_mu(x,1) integrated,
// a_x=U_2(x,0) gauge fixed to 1 with the gauge rotations at (x,1); b_x=U_2(x,1).
// torus n0 x 2. Z(u) = sum over b,V of prod w_M(u_e V_e^-1) w_M(V_e b_{x+mu} u_e^-1 b_x^-1) prod w_L(V plaquettes)
#include "group.h"
static double wM[MAXG],wL[MAXG];
static int M(int a,int b){return mul_[a][b];}
static int I(int a){return inv_[a];}
typedef struct{int b[2],v[2];} St;
static void dec(int s,St*t){t->b[0]=s%nG;s/=nG;t->b[1]=s%nG;s/=nG;t->v[0]=s%nG;s/=nG;t->v[1]=s;}
static double D(const St*t,const int*u1){ double r=1; for(int x=0;x<2;x++){ r*=wM[M(u1[x],I(t->v[x]))];
   r*=wM[M(M(t->v[x],t->b[(x+1)%2]),M(I(u1[x]),I(t->b[x])))]; } return r; }
static double K(const St*t,const St*t2,const int*u0){ // sum over V_0(0),V_0(1)
  double A[2][MAXG];
  for(int x=0;x<2;x++)for(int g=0;g<nG;g++) A[x][g]=wM[M(u0[x],I(g))]*wM[M(M(g,t2->b[x]),M(I(u0[x]),I(t->b[x])))];
  double r=0; for(int g=0;g<nG;g++)for(int h=0;h<nG;h++)
    r+=A[0][g]*A[1][h]*wL[M(M(g,t2->v[0]),M(I(h),I(t->v[0])))]*wL[M(M(h,t2->v[1]),M(I(g),I(t->v[1])))];
  return r/(nG*nG); }
static int NS; static St*S;
static double Z2(const int u0[][2],const int u1[][2]){ // n0=2
  double tot=0; double*d0=malloc(NS*sizeof(double)),*d1=malloc(NS*sizeof(double));
  for(int s=0;s<NS;s++){d0[s]=D(&S[s],u1[0]);d1[s]=D(&S[s],u1[1]);}
  for(int s=0;s<NS;s++)for(int r=0;r<NS;r++) tot+=d0[s]*K(&S[s],&S[r],u0[0])*d1[r]*K(&S[r],&S[s],u0[1]);
  free(d0);free(d1); return tot/((double)NS*NS); }
int main(int c,char**v){
  int g=atoi(v[1]); double bM=atof(v[2]),bL=atof(v[3]); int trials=atoi(v[4]);
  if(g==3)mkZ(3); else if(g==4)mkZ(4); else if(g==5)mkZ(5); else if(g==6)mkS3(); else mkQ8();
  for(int a=0;a<nG;a++){wM[a]=exp(-bM*(1-ch_[a]));wL[a]=exp(-bL*(1-ch_[a]));}
  NS=nG*nG*nG*nG; S=malloc(NS*sizeof(St)); for(int s=0;s<NS;s++)dec(s,&S[s]);
  int u0[2][2]={{0,0},{0,0}},u1[2][2]={{0,0},{0,0}};
  double Z1=Z2(u0,u1); double mx=0; int viol=0;
  // pure gauge twist: must give equality
  { int gg[2][2]; for(int i=0;i<2;i++)for(int j=0;j<2;j++)gg[i][j]=(int)(rnd()*nG);
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){u0[i][j]=M(gg[i][j],I(gg[(i+1)%2][j]));u1[i][j]=M(gg[i][j],I(gg[i][(j+1)%2]));}
    printf("group %d bM=%g bL=%g  Z(pure gauge)/Z(1)=%.14f\n",g,bM,bL,Z2(u0,u1)/Z1); }
  for(int t=0;t<trials;t++){
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){ u0[i][j]=rnd()<0.5?0:(int)(rnd()*nG); u1[i][j]=rnd()<0.5?0:(int)(rnd()*nG);}  
    double r=Z2(u0,u1)/Z1; if(r>1+1e-12)viol++; if(r>mx&&r<1-1e-12)mx=r; }
  printf("  %d random twists: violations %d, largest ratio below 1: %.6f\n",trials,viol,mx);
  // fixed background: V_e = v for all e : Z(u;eta)/Z(1;eta) with u=v
  { int vv=1; double z1=1,zu=1; // b integrated
    double a1=0,a2=0; int n4=nG*nG*nG*nG; for(int s=0;s<n4;s++){int b[4],q=s;for(int i=0;i<4;i++){b[i]=q%nG;q/=nG;}
      double p1=1,p2=1; for(int i=0;i<2;i++)for(int j=0;j<2;j++){int x=2*i+j,y0=2*((i+1)%2)+j,y1=2*i+(j+1)%2;
        p1*=wM[I(vv)]*wM[M(M(vv,b[y0]),I(b[x]))]*wM[I(vv)]*wM[M(M(vv,b[y1]),I(b[x]))];
        p2*=wM[0]*wM[M(M(vv,b[y0]),M(I(vv),I(b[x])))]*wM[0]*wM[M(M(vv,b[y1]),M(I(vv),I(b[x])))]; }
      a1+=p1;a2+=p2;} (void)z1;(void)zu; printf("  fixed background V_e=v: Z(u=v;eta)/Z(1;eta)=%.4f (>1: the lemma is false for a frozen background)\n",a2/a1); }
}
