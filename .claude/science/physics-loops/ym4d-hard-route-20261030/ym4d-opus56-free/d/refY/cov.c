/* referee Y: K' - K in the proof of Theorem 12 (a), three real colours at once,
   commuting SU(2) holonomies acting by the adjoint representation (rotations about one axis n),
   W^ = covariant convolution, NOT diagonal in the plaquette index:
   W^ = a0 + a1 * d^ d^* (restricted, covariant, positive) + a2 * sum_mu (2 + tau_mu + tau_mu^*) (covariant smearing)
   checks: rank(K'-K) <= 12, K'-K >= 0, trace <= 12/c2, and translation invariance of K' inside q.
   usage: cov s seed trivial */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int s,v; static double ang[4], ax[3];
static double Rm[4][3][3];
static int idx(int*x){return ((x[0]*s+x[1])*s+x[2])*s+x[3];}
static void co(int i,int*x){x[3]=i%s;i/=s;x[2]=i%s;i/=s;x[1]=i%s;i/=s;x[0]=i;}
static void rot(double th,double R[3][3]){double c=cos(th),sn=sin(th);int i,j;
 double K[3][3]={{0,-ax[2],ax[1]},{ax[2],0,-ax[0]},{-ax[1],ax[0],0}};
 for(i=0;i<3;i++)for(j=0;j<3;j++)R[i][j]=(i==j?c:0)+(1-c)*ax[i]*ax[j]+sn*K[i][j];}
static int step(int i,int mu,int*cr){int x[4];co(i,x);x[mu]++;*cr=0;if(x[mu]==s){x[mu]=0;*cr=1;}return idx(x);}
static double *A(int n,int m){return calloc((size_t)n*m,sizeof(double));}
static void addblk(double*M,int nc,int r,int c,double f,double R[3][3],int useR){int i,j;for(i=0;i<3;i++)for(j=0;j<3;j++)M[(size_t)(3*r+i)*nc+3*c+j]+=f*(useR?R[i][j]:(i==j));}
static int chol(double*M,int n){int i,j,k;for(j=0;j<n;j++){double d=M[(size_t)j*n+j];for(k=0;k<j;k++)d-=M[(size_t)j*n+k]*M[(size_t)j*n+k];if(d<=1e-13)return j+1;d=sqrt(d);M[(size_t)j*n+j]=d;for(i=j+1;i<n;i++){double t=M[(size_t)i*n+j];for(k=0;k<j;k++)t-=M[(size_t)i*n+k]*M[(size_t)j*n+k];M[(size_t)i*n+j]=t/d;}}return 0;}
/* K = D H^-1 D^T, D is np x n, H n x n spd */
static double* cov(double*D,int np,int n,double*H){int i,j,k;double*L=A(n,n);memcpy(L,H,sizeof(double)*n*n);int e=chol(L,n);if(e){printf("chol fail at %d of %d\n",e,n);exit(1);}
 double*Y=A(np,n);for(i=0;i<np;i++)for(j=0;j<n;j++){double t=D[(size_t)i*n+j];for(k=0;k<j;k++)t-=L[(size_t)j*n+k]*Y[(size_t)i*n+k];Y[(size_t)i*n+j]=t/L[(size_t)j*n+j];}
 double*K=A(np,np);for(i=0;i<np;i++)for(j=0;j<=i;j++){double t=0;for(k=0;k<n;k++)t+=Y[(size_t)i*n+k]*Y[(size_t)j*n+k];K[(size_t)i*np+j]=K[(size_t)j*np+i]=t;}free(L);free(Y);return K;}
/* jacobi eigenvalues */
static void jac(double*M,int n,double*ev){int p,q,i,sw;for(sw=0;sw<60;sw++){double off=0;for(p=0;p<n;p++)for(q=p+1;q<n;q++)off+=M[(size_t)p*n+q]*M[(size_t)p*n+q];if(off<1e-20)break;
 for(p=0;p<n;p++)for(q=p+1;q<n;q++){double a=M[(size_t)p*n+q];if(fabs(a)<1e-15)continue;double th=(M[(size_t)q*n+q]-M[(size_t)p*n+p])/(2*a),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),sn=t*c;
 for(i=0;i<n;i++){double x=M[(size_t)i*n+p],y=M[(size_t)i*n+q];M[(size_t)i*n+p]=c*x-sn*y;M[(size_t)i*n+q]=sn*x+c*y;}
 for(i=0;i<n;i++){double x=M[(size_t)p*n+i],y=M[(size_t)q*n+i];M[(size_t)p*n+i]=c*x-sn*y;M[(size_t)q*n+i]=sn*x+c*y;}}}
 for(i=0;i<n;i++)ev[i]=M[(size_t)i*n+i];}
int main(int ac,char**av){s=atoi(av[1]);srand48(atoi(av[2]));int triv=ac>3?atoi(av[3]):0;v=s*s*s*s;int mu,nu,i,j,k;
 double nn=0;for(i=0;i<3;i++){ax[i]=drand48()-.5;nn+=ax[i]*ax[i];}for(i=0;i<3;i++)ax[i]/=sqrt(nn);
 for(mu=0;mu<4;mu++){ang[mu]=triv?0:2*M_PI*drand48();rot(ang[mu],Rm[mu]);}
 int nl=4*v,np=6*v,N1=3*nl,NP=3*np;double*D=A(NP,N1);int pl=0;
 for(i=0;i<v;i++)for(mu=0;mu<4;mu++)for(nu=mu+1;nu<4;nu++){int c1,c2;int a=step(i,mu,&c1),b=step(i,nu,&c2);
  addblk(D,N1,pl,4*i+mu,1,0,0);addblk(D,N1,pl,4*a+nu,1,Rm[mu],c1);addblk(D,N1,pl,4*b+mu,-1,Rm[nu],c2);addblk(D,N1,pl,4*i+nu,-1,0,0);pl++;}
 /* W^ on plaquettes */
 double*W=A(NP,NP);double a0=0.4,a1=0.05,a2=0.03;
 for(i=0;i<NP;i++){for(j=0;j<NP;j++){double t=0;for(k=0;k<N1;k++)t+=D[(size_t)i*N1+k]*D[(size_t)j*N1+k];W[(size_t)i*NP+j]+=a1*t;}W[(size_t)i*NP+i]+=a0+8*a2;}
 for(i=0;i<v;i++)for(mu=0;mu<4;mu++){int c1;int a=step(i,mu,&c1);int q,x,y;for(q=0;q<6;q++)for(x=0;x<3;x++)for(y=0;y<3;y++){double f=a2*(c1?Rm[mu][x][y]:(x==y));W[(size_t)(3*(6*i+q)+x)*NP+3*(6*a+q)+y]+=f;W[(size_t)(3*(6*a+q)+y)*NP+3*(6*i+q)+x]+=f;}}
 /* c2 >= a0 because the two other terms are >= 0 */
 double*WD=A(NP,N1);for(i=0;i<NP;i++)for(k=0;k<NP;k++){double w=W[(size_t)i*NP+k];if(w!=0)for(j=0;j<N1;j++)WD[(size_t)i*N1+j]+=w*D[(size_t)k*N1+j];}
 double*H=A(N1,N1);for(k=0;k<NP;k++)for(i=0;i<N1;i++){double d=D[(size_t)k*N1+i];if(d!=0)for(j=0;j<N1;j++)H[(size_t)i*N1+j]+=d*WD[(size_t)k*N1+j];}
 /* free links: comb tree and axis links removed */
 int*fr=malloc(sizeof(int)*nl),nf=0;for(i=0;i<v;i++){int x[4];co(i,x);for(mu=0;mu<4;mu++){int z=1;for(nu=mu+1;nu<4;nu++)if(x[nu])z=0;int tree=z&&x[mu]<s-1;int axis=(x[mu]==s-1);for(nu=0;nu<4;nu++)if(nu!=mu&&x[nu])axis=0;if(!tree&&!axis)fr[nf++]=4*i+mu;}}
 int n=3*nf;double*D0=A(NP,n),*H0=A(n,n);for(i=0;i<NP;i++)for(j=0;j<nf;j++)for(k=0;k<3;k++)D0[(size_t)i*n+3*j+k]=D[(size_t)i*N1+3*fr[j]+k];
 for(i=0;i<n;i++)for(j=0;j<n;j++)H0[(size_t)i*n+j]=H[(size_t)(3*fr[i/3]+i%3)*N1+3*fr[j/3]+j%3];
 double*K=cov(D0,NP,n,H0);
 /* K' : add D D^* and a projection on the constants that commute with the holonomies */
 double*Q=A(N1,N1);memcpy(Q,H,sizeof(double)*N1*N1);double*G=A(N1,3*v);
 for(i=0;i<v;i++)for(mu=0;mu<4;mu++){int c1;int a=step(i,mu,&c1);addblk(G,3*v,4*i+mu,a,1,Rm[mu],c1);addblk(G,3*v,4*i+mu,i,-1,0,0);}
 for(i=0;i<N1;i++)for(j=0;j<N1;j++){double t=0;for(k=0;k<3*v;k++)t+=G[(size_t)i*3*v+k]*G[(size_t)j*3*v+k];Q[(size_t)i*N1+j]+=t;}
 for(mu=0;mu<4;mu++){int c,cm=triv?3:1;for(c=0;c<cm;c++){double*z=calloc(N1,sizeof(double));for(i=0;i<v;i++)for(k=0;k<3;k++)z[3*(4*i+mu)+k]=(triv?(k==c):ax[k])/sqrt(v);for(i=0;i<N1;i++)if(z[i]!=0)for(j=0;j<N1;j++)Q[(size_t)i*N1+j]+=z[i]*z[j];free(z);}}
 double*K1=cov(D,NP,N1,Q);
 double*E=A(NP,NP);double tr=0;for(i=0;i<NP*NP;i++)E[i]=K1[i]-K[i];for(i=0;i<NP;i++)tr+=E[(size_t)i*NP+i];
 double*ev=malloc(sizeof(double)*NP);jac(E,NP,ev);int r=0;double mn=1e9,mx=0;for(i=0;i<NP;i++){if(ev[i]>1e-8)r++;if(ev[i]<mn)mn=ev[i];if(ev[i]>mx)mx=ev[i];}
 double*E2=A(NP,NP);memcpy(E2,K1,sizeof(double)*NP*NP);
 printf("s=%d trivial=%d: free links %d (3v-3=%d), rank(K'-K)=%d (<=12), min ev %.2e, max ev %.4f (1/c2<=%.3f), trace %.4f (12/c2=%.2f)\n",s,triv,nf,3*v-3,r,mn,mx,1/a0,tr,12/a0);
 /* translation invariance of K' for plaquettes of plane 01 that do not cross */
 double dmax=0;double ref[3][3];int have=0;for(i=0;i<v;i++){int x[4];co(i,x);if(x[0]<s-1&&x[1]<s-1){int a,b;for(a=0;a<3;a++)for(b=0;b<3;b++){double t=K1[(size_t)(3*(6*i)+a)*NP+3*(6*i)+b];if(!have)ref[a][b]=t;else if(fabs(t-ref[a][b])>dmax)dmax=fabs(t-ref[a][b]);}have=1;}}
 printf("   K' diagonal block invariant under translation to %.1e; block = [%.5f %.5f %.5f; %.5f %.5f; %.5f]\n",dmax,ref[0][0],ref[0][1],ref[0][2],ref[1][1],ref[1][2],ref[2][2]);
 return 0;}
