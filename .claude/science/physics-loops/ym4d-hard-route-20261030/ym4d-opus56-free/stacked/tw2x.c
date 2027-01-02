// c0(t), c1(t) in  V^2 beta^2 Cov(E(t,0),B(0,0)) = c0 + c1/beta + O(1/beta^2)  for SU(2), 't Hooft twist (1,1,1) in the space planes, box N x S^3 (two loops, Landau slice).
// Same quantity as tw2loop.py, but: propagator from momentum sums (colour diagonal, translation invariant), analytic derivatives in the two couplings, loops over pairs of plaquettes in C.
// F2 = -(1/8) S4 PP + (1/8) (S3 P) P (S3 P) + (1/12) S3 PPP S3 + (1/2) tr(J2 P),  H = H0 - lam hE - mu hB,  P_l = P hE P, P_m = P hB P, P_lm = P hE P hB P + transposed.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
typedef double D;
static int N,S,V,nl; static int dims[4];
static int *co; // site coordinates
static inline int site(const int*x){return ((x[0]*dims[1]+x[1])*dims[2]+x[2])*dims[3]+x[3];}
static D *PT,*GT; // PT[a][m][n][dx0+N-1][dx1+S-1]...  raw coordinate differences
static int wd[4]; static inline size_t didx(int s,int t){const int*x=co+4*s,*y=co+4*t;return (((size_t)(x[0]-y[0]+dims[0]-1)*wd[1]+(x[1]-y[1]+dims[1]-1))*wd[2]+(x[2]-y[2]+dims[2]-1))*wd[3]+(x[3]-y[3]+dims[3]-1);}
static size_t dn;
static inline D P0(int l,int k,int a){return PT[(((size_t)a*4+(l&3))*4+(k&3))*dn+didx(l>>2,k>>2)];}
static inline D G0(int s,int t,int a){return GT[(size_t)a*dn+didx(s,t)];}
// plaquettes: 4 links and signs per colour: Y_i^a = sg[i][a] A^a(link i)
typedef struct{int l[4];D sg[4][3];int m,n,x;}Pl; static Pl*pl;static int np;
static D eps(int a,int b,int c){return (a==b||b==c||a==c)?0:(((b-a+3)%3==1)?1:-1);}
// low rank pieces: P_l = sum_r u_r u_r^T (r over the 9 components of the 3 electric plaquettes), etc.
static int side(int x,int m){return co[4*x+m]==dims[m]-1;}
static int nb(int x,int m){int y[4];memcpy(y,co+4*x,16);y[m]=(y[m]+1)%dims[m];return site(y);}
static int gam[4]={0,1,2,3}; // holonomy of direction m in the flat background: 0 = 1, j = i sigma_j
static inline int hs(int m,int a){return gam[m]==0||a==gam[m]-1?0:1;}
static D Rs(int x,int m,int a){return (side(x,m)&&hs(m,a))?-1:1;}
static D *uE,*uB; // uE[r][link*3+a]
static D Mx[9][9];
static void lowrank(int*E,D*u){ // u_r = P f_r, f_r = field strength vector of plaquette E[i], colour a
  for(int i=0;i<3;i++)for(int a=0;a<3;a++){D*z=u+(size_t)(3*i+a)*3*nl;memset(z,0,sizeof(D)*3*nl);for(int l=0;l<nl;l++){D s=0;for(int j=0;j<4;j++)s+=pl[E[i]].sg[j][a]*P0(l,pl[E[i]].l[j],a);z[3*l+a]=s;}}}
static inline D low(D*u,D*v,int l,int a,int k,int b,int one){D s=0;(void)one;for(int r=0;r<9;r++)s+=u[(size_t)r*3*nl+3*l+a]*v[(size_t)r*3*nl+3*k+b];return s;}
// the perturbed propagators are not colour mixing: f_r has one colour a, P is colour diagonal -> P_l is colour diagonal as well
static inline D Pl_(int l,int k,int a){D s=0;for(int i=0;i<3;i++){size_t r=(size_t)(3*i+a)*3*nl;s+=uE[r+3*l+a]*uE[r+3*k+a];}return s;}
static inline D Pm_(int l,int k,int a){D s=0;for(int i=0;i<3;i++){size_t r=(size_t)(3*i+a)*3*nl;s+=uB[r+3*l+a]*uB[r+3*k+a];}return s;}
static inline D Plm(int l,int k,int a){D s=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++){size_t r=(size_t)(3*i+a)*3*nl,q=(size_t)(3*j+a)*3*nl;s+=Mx[3*i+a][3*j+a]*(uE[r+3*l+a]*uB[q+3*k+a]+uB[q+3*l+a]*uE[r+3*k+a]);}return s;}
int main(int c,char**v){
  // usage: tw2g N L1 L2 L3 mode ; mode 0: time axis, all distances up to N/2 ; mode 1: time side as given, displacements (t,r,0,0) summed over t, r = 0..L1/2 ; mode 2: only the largest distance on the axis
  for(int i=0;i<4;i++)dims[i]=atoi(v[1+i]);int mode=atoi(v[5]);if(c>6)for(int i=0;i<4;i++)gam[i]=v[6][i]-'0';N=dims[0];S=dims[1];V=dims[0]*dims[1]*dims[2]*dims[3];nl=4*V;dn=1;for(int i=0;i<4;i++){wd[i]=2*dims[i]-1;dn*=wd[i];}
  co=malloc(16*V);for(int s=0;s<V;s++){int y=s;for(int i=3;i>0;i--){co[4*s+i]=y%dims[i];y/=dims[i];}co[4*s]=y;}
  PT=calloc(48*dn,sizeof(D));GT=calloc(3*dn,sizeof(D));
  for(int a=0;a<3;a++)for(int n0=0;n0<N;n0++)for(int n1=0;n1<dims[1];n1++)for(int n2=0;n2<dims[2];n2++)for(int n3=0;n3<dims[3];n3++){
    D k[4]={2*M_PI*(n0+.5*hs(0,a))/dims[0],2*M_PI*(n1+.5*hs(1,a))/dims[1],2*M_PI*(n2+.5*hs(2,a))/dims[2],2*M_PI*(n3+.5*hs(3,a))/dims[3]};double complex d[4];D kk=0;for(int m=0;m<4;m++){d[m]=cexp(I*k[m])-1;kk+=creal(d[m]*conj(d[m]));}
    double complex *e[4];double complex buf[4][256];for(int m=0;m<4;m++){int w=wd[m],o=dims[m]-1;e[m]=buf[m];for(int i=0;i<w;i++)e[m][i]=cexp(I*k[m]*(i-o));}
    double complex T[4][4];for(int m=0;m<4;m++)for(int n=0;n<4;n++)T[m][n]=((m==n)-d[m]*conj(d[n])/kk)/kk/V;
    size_t q=0;for(int i0=0;i0<wd[0];i0++)for(int i1=0;i1<wd[1];i1++)for(int i2=0;i2<wd[2];i2++){double complex z=e[0][i0]*e[1][i1]*e[2][i2];for(int i3=0;i3<wd[3];i3++,q++){double complex ph=z*e[3][i3];GT[a*dn+q]+=creal(ph)/kk/V;for(int m=0;m<4;m++)for(int n=0;n<4;n++)PT[((a*4+m)*4+n)*dn+q]+=creal(ph*T[m][n]);}}}
  np=6*V;pl=malloc(sizeof(Pl)*np);int q=0;for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){Pl*p=&pl[q++];p->m=m;p->n=n;p->x=x;p->l[0]=4*x+m;p->l[1]=4*nb(x,m)+n;p->l[2]=4*nb(x,n)+m;p->l[3]=4*x+n;for(int a=0;a<3;a++){p->sg[0][a]=1;p->sg[1][a]=Rs(x,m,a);p->sg[2][a]=-Rs(x,n,a);p->sg[3][a]=-1;}}
  uE=malloc(sizeof(D)*27*nl);uB=malloc(sizeof(D)*27*nl);
  int B[3],ib=0;for(int i=0;i<np;i++)if(pl[i].m>0&&pl[i].x==0)B[ib++]=i;lowrank(B,uB);
  int nr=mode==1?S/2+1:1,t0=mode==2?(N-1)/2:0,t1=mode==1?N:(N+1)/2;for(int r=0;r<nr;r++){D s0=0,s1=0;for(int t=t0;t<t1;t++){int xs[4]={t,r,0,0},sx=site(xs),E[3],ie=0;for(int i=0;i<np;i++)if(pl[i].m==0&&pl[i].x==sx)E[ie++]=i;lowrank(E,uE);
    // Mx[r][q] = f_r^T P f_q
    memset(Mx,0,sizeof Mx);D c0=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int a=0;a<3;a++){D s=0;for(int g=0;g<4;g++)s+=pl[E[i]].sg[g][a]*uB[(size_t)(3*j+a)*3*nl+3*pl[E[i]].l[g]+a];Mx[3*i+a][3*j+a]=s;c0+=.5*s*s;}
    // --- quartic term: s4 = -sum f T4 YYYY; <s4>=... evaluate Q(P,P') = sum over ordered i<=j<=k<=l of 1/sym * T4_{abcd} * (full contraction)
    // contraction of Y_i^a Y_j^b Y_k^c Y_l^d with propagators W = <YY>: W_ij^ab W_kl^cd + W_ik^ac W_jl^bd + W_il^ad W_jk^bc, colour diagonal
    D f4=0; 
    for(int p=0;p<np;p++){D wl=0,wm=0;for(int i=0;i<3;i++){if(p==E[i])wl=1;if(p==B[i])wm=1;}
      D W[4][4][4][3];// kind 0:P 1:Pl 2:Pm 3:Plm
      for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int a=0;a<3;a++){D s=pl[p].sg[i][a]*pl[p].sg[j][a];int l=pl[p].l[i],k=pl[p].l[j];W[0][i][j][a]=s*P0(l,k,a);W[1][i][j][a]=s*Pl_(l,k,a);W[2][i][j][a]=s*Pm_(l,k,a);W[3][i][j][a]=s*Plm(l,k,a);}
      // bilinear Q(X,Y)= -sum f sum_{abcd} T4 [X_ij Y_kl + X_ik Y_jl + X_il Y_jk]; <s4> = Q(P,P); second mixed derivative
      D Q[4][4];memset(Q,0,sizeof Q);
      for(int i=0;i<4;i++)for(int j=i;j<4;j++)for(int k=j;k<4;k++)for(int l=k;l<4;l++){int cn[4]={0,0,0,0};cn[i]++;cn[j]++;cn[k]++;cn[l]++;D f=1;for(int g=0;g<4;g++)for(int h=2;h<=cn[g];h++)f/=h;
        for(int A=0;A<4;A++)for(int C=0;C<4;C++){D s=0;for(int a=0;a<3;a++)for(int b=0;b<3;b++){D t1=1-(a==b)+(a==b),t2=(a==b)-1+(a==b),t3=(a==b)-(a==b)+1; // T4 contracted with d_ab d_cd: a=b,c=d ; with a=c,b=d ; with a=d,b=c
              s+=t1*W[A][i][j][a]*W[C][k][l][b]+t2*W[A][i][k][a]*W[C][j][l][b]+t3*W[A][i][l][a]*W[C][j][k][b];}
          Q[A][C]-=f*s;}}
      // d_l d_m [ w <s4> ], w = 1-l*wl-m*wm
      f4+=(Q[3][0]+Q[0][3]+Q[1][2]+Q[2][1])-wl*(Q[2][0]+Q[0][2])-wm*(Q[1][0]+Q[0][1]);}
    f4=-f4; // F2 contains -<S4>
    // X = d(c1)/d(kap): contribution of +kap*(beta/384)|theta|^4 (|theta|^2 = sum_a (sum_i Y_i^a)^2 *norm) in log weight
    D fX=0; for(int p=0;p<np;p++){D wl=0,wm=0;for(int i=0;i<3;i++){if(p==E[i])wl=1;if(p==B[i])wm=1;}
      D q0[3]={0,0,0},q1[3]={0,0,0},q2[3]={0,0,0},q3[3]={0,0,0};
      for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int a=0;a<3;a++){D z=pl[p].sg[i][a]*pl[p].sg[j][a];int l=pl[p].l[i],k=pl[p].l[j];q0[a]+=z*P0(l,k,a);q1[a]+=z*Pl_(l,k,a);q2[a]+=z*Pm_(l,k,a);q3[a]+=z*Plm(l,k,a);}
      // <|F|^4> = (sum q)^2 + 2 sum q^2 ; mixed derivative with weight w=1-l wl-m wm
      D A0=0,A1=0,A2=0,A3=0,d0=0,d1=0,d2=0,d12=0,d03=0,d01=0,d02=0;for(int a=0;a<3;a++){A0+=q0[a];A1+=q1[a];A2+=q2[a];A3+=q3[a];d12+=q1[a]*q2[a];d03+=q0[a]*q3[a];d01+=q0[a]*q1[a];d02+=q0[a]*q2[a];}(void)d0;(void)d1;(void)d2;
      D m3=2*(A0*A3+A1*A2)+4*(d03+d12),m1=2*A0*A1+4*d01,m2=2*A0*A2+4*d02;fX+=m3-wl*m2-wm*m1;}
    fX/=24.; // see note below: 1-cos|F| = |F|^2/2 - |F|^4/24
    // --- cubic terms: s3 = -sum_{i<j<k} eps_abc Y_i^a Y_j^b Y_k^c. Colour diagonal propagators and eps: tadpole vanishes.  <S3 S3>/2 : F2 term (1/2)<S3^2> 
    // S3 p, S3 q: sum_{i<j<k} sum_{i'<j'<k'} sum over the 6 pairings of prod W; 
    D f3=0; static const int tr[4][3]={{0,1,2},{0,1,3},{0,2,3},{1,2,3}};
    #pragma omp parallel for reduction(+:f3) schedule(dynamic)
    for(int p=0;p<np;p++){D wlp=0,wmp=0;for(int i=0;i<3;i++){if(p==E[i])wlp=1;if(p==B[i])wmp=1;}
      for(int r=0;r<np;r++){D wlr=0,wmr=0;for(int i=0;i<3;i++){if(r==E[i])wlr=1;if(r==B[i])wmr=1;}
        D W[4][4][4][3];for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int a=0;a<3;a++){D s=pl[p].sg[i][a]*pl[r].sg[j][a];int l=pl[p].l[i],k=pl[r].l[j];W[0][i][j][a]=s*P0(l,k,a);W[1][i][j][a]=s*Pl_(l,k,a);W[2][i][j][a]=s*Pm_(l,k,a);W[3][i][j][a]=s*Plm(l,k,a);}
        // truncated polynomial product in (l,m): (W0 + l W1 + m W2 + lm W3)
        D S0=0,S1=0,S2=0,S3=0;
        for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int g=0;g<6;g++){static const int pm[6][3]={{0,1,2},{1,2,0},{2,0,1},{0,2,1},{2,1,0},{1,0,2}};static const D sn[6]={1,1,1,-1,-1,-1};
            // sum over colours a,b,c distinct: eps_abc eps_{perm}: pairing i_k <-> j_{pm[k]} gives sign sn[g]*eps^2
            const int*I_=tr[x],*J_=tr[y];int j0=J_[pm[g][0]],j1=J_[pm[g][1]],j2=J_[pm[g][2]];
            for(int h=0;h<6;h++){int a=pm[h][0],b=pm[h][1],cc=pm[h][2];
              D a0=W[0][I_[0]][j0][a],a1=W[1][I_[0]][j0][a],a2=W[2][I_[0]][j0][a],a3=W[3][I_[0]][j0][a];
              D b0=W[0][I_[1]][j1][b],b1=W[1][I_[1]][j1][b],b2=W[2][I_[1]][j1][b],b3=W[3][I_[1]][j1][b];
              D d0=W[0][I_[2]][j2][cc],d1=W[1][I_[2]][j2][cc],d2=W[2][I_[2]][j2][cc],d3=W[3][I_[2]][j2][cc];
              D e0=a0*b0,e1=a0*b1+a1*b0,e2=a0*b2+a2*b0,e3=a0*b3+a3*b0+a1*b2+a2*b1;
              S0+=sn[g]*e0*d0;S1+=sn[g]*(e0*d1+e1*d0);S2+=sn[g]*(e0*d2+e2*d0);S3+=sn[g]*(e0*d3+e3*d0+e1*d2+e2*d1);}}
        D wl=wlp+wlr,wm=wmp+wmr,wlm=wlp*wmr+wmp*wlr;f3+=S3-wl*S2-wm*S1+wlm*S0;}}
    f3*=.5;
    // --- measure: log J = -(1/3) sum |A|^2 - tr(G D^T L2) - (1/2) tr(G D^T L1 G D^T L1);  F2 term <log J>, mixed derivative -> P replaced by Plm
    D fJ=0;for(int l=0;l<nl;l++)for(int a=0;a<3;a++)fJ-=Plm(l,l,a)/3;
    // GD[(w,a),(l,a)] = (G D^T)(w; link l=(x,m)) = R G(w,x+m) - G(w,x)
    #define GD(w,l,a) (Rs((l)>>2,(l)&3,a)*G0(w,nb((l)>>2,(l)&3),a)-G0(w,(l)>>2,a))
    for(int l=0;l<nl;l++){int x=l>>2,m=l&3,y=nb(x,m);D quad=0;D g[3];for(int a=0;a<3;a++)g[a]=-(1./3)*GD(x,l,a)+(1./3)*GD(y,l,a)*Rs(x,m,a);
      for(int a=0;a<3;a++)for(int b=0;b<3;b++)if(a!=b)quad+=g[a]*Plm(l,l,b); // sum_a g_a (|A|^2 - A_a^2)
      fJ-=quad;}
    // K_{l,q}[(w,c'),(z,b)] = GD(w,l,c) L1: (L1(A) w)_c = -eps_{cbq} w_b(x) A_q - eps_{cbq} R w_b(x+m) A_q ; tr(K_{l q} K_{k q'}) 
    #pragma omp parallel for reduction(+:fJ) schedule(dynamic)
    for(int l=0;l<nl;l++){int x=l>>2,m=l&3,y=nb(x,m);for(int k=0;k<nl;k++){int z=k>>2,n=k&3,u=nb(z,n);
        for(int qa=0;qa<3;qa++){D W=Plm(l,k,qa);if(W==0)continue;D s=0;
          for(int cc=0;cc<3;cc++){int b=3-qa-cc;if(cc==qa||b<0||b>2||b==qa||b==cc)continue; // first L1: out c=cc, in b ; second: out b, in cc
            // tr = sum eps_{c b q} eps_{b c q} [ sum over ends of link l as input of first (sites x,y with R) contracted with GD(site,k,b) ] [ ends of k contracted with GD(site,l,c) ]
            D A1=GD(x,k,b)+Rs(x,m,b)*GD(y,k,b),A2=GD(z,l,cc)+Rs(z,n,cc)*GD(u,l,cc);s-=A1*A2;}
          fJ-=.5*s*W;}}}
    if(mode!=1)printf("%dx%dx%dx%d  t=%.1f:  c0 = %+.8f  c1 = %+.8f  X = %+.8f  c1/X = %+.4f\n",dims[0],dims[1],dims[2],dims[3],t+.5,c0*V*V,(f4+f3+fJ)*V*V,fX*V*V,(f4+f3+fJ)/fX);s0+=c0*V*V;s1+=(f4+f3+fJ)*V*V;fflush(stdout);}
    if(mode==1){printf("%dx%dx%dx%d  r=(%d,0,0) summed over t:  c0 = %+.8f  c1 = %+.8f   c1/V^2 = %+.3e\n",dims[0],dims[1],dims[2],dims[3],r,s0,s1,s1/V/V);fflush(stdout);}}
  return 0;}
