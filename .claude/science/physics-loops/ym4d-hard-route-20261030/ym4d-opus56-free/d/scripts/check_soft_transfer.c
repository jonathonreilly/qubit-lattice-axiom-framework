// Exact test, on finite chains with a flip, of every inequality in the proof of Lemma B.10 (soft transfer, Section B.12).
// Unit: one step = h = s/4. Cube loop: 4 steps (x,c,x',c'). Target loop: 4k steps closed with sigma.
// Rule: o_cut(q,x,p) symmetric in (q,p) at the times 0,2,.. ; o_mid(x,c,x') symmetric in (x,x') at the odd times.
// usage: check_soft_transfer nseeds
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 6
static double T[N][N],K2[N][N],K4[N][N],K8[N][N],g[N]; static double oc[N][N][N],om[N][N][N];
static int n,sg[N];
static double rnd(void){return rand()/(RAND_MAX+1.0);}
static void mul(double A[N][N],double B[N][N],double C[N][N]){double R[N][N];for(int i=0;i<n;i++)for(int j=0;j<n;j++){R[i][j]=0;for(int k=0;k<n;k++)R[i][j]+=A[i][k]*B[k][j];}memcpy(C,R,sizeof R);}
#define MIX(x,a,b,c,d) (oc[a][x][c]-oc[a][x][d]-oc[b][x][c]+oc[b][x][d])
int main(int argc,char**v){int ns=atoi(v[1]);long cases=0,bad=0;double tight[6]={0,0,0,0,0,0};double bestfinal=9;
 for(int seed=1;seed<=ns;seed++){srand(seed);rnd(); int m=2+(int)(rnd()*2); n=2*m; // states (a,+),(a,-)
  double A0[3][3],A1[3][3]; double mixp=pow(10,-4*rnd());
  for(int a=0;a<m;a++)for(int b=a;b<m;b++){double q=(a==b?1:pow(10,-5*rnd()))*(0.3+rnd());A0[a][b]=A0[b][a]=q; double r=q*mixp*rnd();A1[a][b]=A1[b][a]=r;}
  for(int a=0;a<m;a++)A0[a][a]*=pow(10,-1.5*rnd()*(a>0));
  double R0[N][N];for(int a=0;a<m;a++)for(int b=0;b<m;b++){R0[a][b]=R0[a+m][b+m]=A0[a][b];R0[a][b+m]=R0[a+m][b]=A1[a][b];}
  for(int i=0;i<n;i++)sg[i]=(i+m)%n;
  mul(R0,R0,T); // T = R0^2 is >= 0, positive entries, commutes with the flip
  double x[N],lam=1;for(int i=0;i<n;i++)x[i]=1;for(int it=0;it<20000;it++){double y[N],s=0;for(int i=0;i<n;i++){y[i]=0;for(int j=0;j<n;j++)y[i]+=T[i][j]*x[j];s+=y[i]*y[i];}s=sqrt(s);for(int i=0;i<n;i++)x[i]=y[i]/s;lam=s;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]/=lam;
  // general reference measure: conjugate by nothing (counting measure); kernels need not be <= 1 after scaling the measure
  double w[N];for(int a=0;a<m;a++)w[a]=w[a+m]=pow(10,2*rnd()-1); // measure weights: kernel k=T/(sqrt w sqrt w), dx = w
  mul(T,T,K2);mul(K2,K2,K4);mul(K4,K4,K8);
  #define k1(a,b) (T[a][b]/sqrt(w[a]*w[b]))
  #define k2(a,b) (K2[a][b]/sqrt(w[a]*w[b]))
  #define k4(a,b) (K4[a][b]/sqrt(w[a]*w[b]))
  double M=0;for(int i=0;i<n;i++){g[i]=sqrt(k4(i,i));M+=K4[i][i];}
  // rule = coboundary + rare term
  double av[N][N];for(int a=0;a<m;a++)for(int b=0;b<n;b++)av[a][b]=2*rnd()-1;
  for(int a=0;a<m;a++)for(int b=0;b<n;b++)av[a+m][sg[b]]=av[a][b];
  double amp=(seed%3==0)?0:1; double rare=pow(10,-2*rnd());
  for(int q=0;q<n;q++)for(int y=0;y<n;y++)for(int p=0;p<n;p++){oc[q][y][p]=-amp*(av[y][q]+av[y][p]);om[q][y][p]=amp*(av[q][y]+av[p][y]);}
  for(int q=0;q<n;q++)for(int y=0;y<m;y++)for(int p=q;p<n;p++){double e=0,f=0; if(T[y][p]*T[y][q]<rare*T[y][y]*T[y][y]){e=(rnd()<0.5)?3*(2*rnd()-1):0;f=(rnd()<0.5)?3*(2*rnd()-1):0;}
    e+=0.02*(2*rnd()-1);
    int Q=sg[q],P=sg[p],Y=sg[y]; oc[q][y][p]+=e; if(p!=q)oc[p][y][q]+=e; oc[Q][Y][P]+=e; if(p!=q)oc[P][Y][Q]+=e; om[q][y][p]+=f; if(p!=q)om[p][y][q]+=f; om[Q][Y][P]+=f; if(p!=q)om[P][Y][Q]+=f;}
  double del=0.15;
  // eps on the cube
  double eps=0;for(int a=0;a<n;a++)for(int c=0;c<n;c++)for(int b=0;b<n;b++)for(int d=0;d<n;d++){double p=T[a][c]*T[c][b]*T[b][d]*T[d][a]/M;double S=oc[d][a][c]+om[a][c][b]+oc[c][b][d]+om[b][d][a];if(fabs(S)>del)eps+=p;}
  for(int kk=2;kk<=3;kk++){ double K[N][N];memcpy(K,K4,sizeof K);for(int i=1;i<kk-1;i++)mul(K,K4,K); /* K = T^{4(k-1)} */
   double Kf[N][N];mul(K,K4,Kf);double Ms=0;for(int i=0;i<n;i++)Ms+=Kf[i][sg[i]];
   // exact law of a junction: z - x - y, two extra arcs on each side
   for(int iR=0;iR<4;iR++)for(int il=0;il<4;il++){ double R=0.5*pow(3,iR),la=0.3*pow(0.2,il);
    double eta=0;for(int a=0;a<n;a++)for(int c=0;c<n;c++)if(k1(a,c)>R*g[a]*g[c]){double K3=0;for(int e=0;e<n;e++)K3+=K2[a][e]*T[e][c];eta+=T[a][c]*K3/M;}
    double psi2p=0,psi2m=0,nub=0;
    for(int c1=0;c1<n;c1++)for(int c2=0;c2<n;c2++)for(int c3=0;c3<n;c3++)for(int c4=0;c4<n;c4++){double Pp=0,Pm=0,W[N],mx[N];
      for(int a=0;a<n;a++){double q=w[a]/(g[a]*g[a]);int cc[4]={c1,c2,c3,c4};for(int j=0;j<4;j++)q*=(k1(a,cc[j])<=R*g[a]*g[cc[j]])?k1(a,cc[j]):0; W[a]=q;mx[a]=MIX(a,c1,c2,c3,c4); if(mx[a]>2*del)Pp+=q; if(-mx[a]>2*del)Pm+=q;}
      double wc=w[c1]*w[c2]*w[c3]*w[c4]; psi2p+=wc*Pp*Pp;psi2m+=wc*Pm*Pm; for(int a=0;a<n;a++)for(int b=0;b<n;b++)if(fabs(mx[a]+mx[b])>4*del)nub+=wc*W[a]*W[b];}
    double b1=4*pow(R,4)*M*M*M*eps; cases++; if(nub>b1*(1+1e-9)+1e-13)bad++; if(b1>0&&nub/b1>tight[0])tight[0]=nub/b1;
    cases++; if(psi2p+psi2m>nub*(1+1e-9)+1e-13)bad++; if(nub>1e-12&&(psi2p+psi2m)/nub>tight[1])tight[1]=(psi2p+psi2m)/nub;
    double pj=0; for(int z=0;z<n;z++)for(int a=0;a<n;a++)for(int y=0;y<n;y++){double p0=K2[z][a]*K2[a][y]*K[y][sg[z]]/Ms;
       for(int c1=0;c1<n;c1++)for(int c4=0;c4<n;c4++){double pp=T[a][c1]*T[c1][y]*T[a][c4]*T[c4][y]/(K2[a][y]*K2[a][y]);
         for(int c2=0;c2<n;c2++)for(int c3=0;c3<n;c3++){double qq=T[a][c2]*T[c2][z]*T[a][c3]*T[c3][z]/(K2[a][z]*K2[a][z]); if(fabs(MIX(a,c1,c2,c3,c4))>2*del)pj+=p0*pp*qq;}}}
    double b3=2*la*M*M/Ms+4*(M/Ms)*sqrt(eta)+M/(Ms*la*la)*(sqrt(psi2p)+sqrt(psi2m)); cases++; if(pj>b3*(1+1e-9)+1e-13)bad++; if(b3>0&&pj/b3>tight[2])tight[2]=pj/b3;
    double b4=2*la*M*M/Ms+4*(M/Ms)*sqrt(eta)+4*R*R*pow(M,2.5)*sqrt(eps)/(Ms*la*la);
    double fin=2*kk*(3*(M/Ms)*sqrt(eps)+3*b4);
    if(iR==0&&il==0){ // exact law of the long loop (k=2 only)
      if(kk==2){double pl=0;int s[9];for(s[0]=0;s[0]<n;s[0]++)for(s[1]=0;s[1]<n;s[1]++)for(s[2]=0;s[2]<n;s[2]++)for(s[3]=0;s[3]<n;s[3]++){double p1=T[s[0]][s[1]]*T[s[1]][s[2]]*T[s[2]][s[3]];double S1=om[s[0]][s[1]][s[2]]+oc[s[1]][s[2]][s[3]];
         for(s[4]=0;s[4]<n;s[4]++)for(s[5]=0;s[5]<n;s[5]++){double p2=p1*T[s[3]][s[4]]*T[s[4]][s[5]];if(p2<1e-16)continue;double S2=S1+om[s[2]][s[3]][s[4]]+oc[s[3]][s[4]][s[5]];
          for(s[6]=0;s[6]<n;s[6]++)for(s[7]=0;s[7]<n;s[7]++){s[8]=sg[s[0]];double p3=p2*T[s[5]][s[6]]*T[s[6]][s[7]]*T[s[7]][s[8]];double S3=S2+om[s[4]][s[5]][s[6]]+oc[s[5]][s[6]][s[7]]+om[s[6]][s[7]][s[8]]+oc[sg[s[7]]][s[0]][s[1]];if(fabs(S3)>18*del)pl+=p3;}}}
        pl/=Ms;tight[4]=pl; double fm=1e300;for(int i=0;i<60;i++)for(int j=0;j<60;j++){double RR=0.1*pow(1.25,i),l=0.5*pow(0.8,j);double et=0;for(int a=0;a<n;a++)for(int c=0;c<n;c++)if(k1(a,c)>RR*g[a]*g[c]){double K3=0;for(int e=0;e<n;e++)K3+=K2[a][e]*T[e][c];et+=T[a][c]*K3/M;}
          double f=4*(3*(M/Ms)*sqrt(eps)+3*(2*l*M*M/Ms+4*(M/Ms)*sqrt(et)+4*RR*RR*pow(M,2.5)*sqrt(eps)/(Ms*l*l)));if(f<fm)fm=f;}
        cases++;if(pl>fm*(1+1e-9)+1e-13)bad++; if(fm<bestfinal)bestfinal=fm; if(fm>0&&pl/fm>tight[3])tight[3]=pl/fm;
        // window inequality for one arc: f = P(|S(A,B)|>del | x,y)
        double Es=0,En=0;for(int a=0;a<n;a++)for(int b=0;b<n;b++){double f=0;for(int c=0;c<n;c++)for(int d=0;d<n;d++)if(fabs(oc[d][a][c]+om[a][c][b]+oc[c][b][d]+om[b][d][a])>del)f+=T[a][c]*T[c][b]*T[a][d]*T[d][b]/(K2[a][b]*K2[a][b]);
          double K6=0;for(int e=0;e<n;e++)K6+=K4[b][e]*K2[e][sg[a]];Es+=f*K2[a][b]*K2[a][b]/M;En+=f*K2[a][b]*K6/Ms;}
        cases++;if(En>(M/Ms)*sqrt(Es)*(1+1e-9)+1e-13)bad++; if(fabs(Es-eps)>1e-10)bad++; } }
    (void)fin; } } }
 printf("inequalities tested %ld, violated %ld\n",cases,bad);
 printf("largest quotient left/right: four bridges %.3g, given-c product %.3g, junction %.3g, final %.3g; smallest final bound %.3g\n",tight[0],tight[1],tight[2],tight[3],bestfinal);
 return 0;}
