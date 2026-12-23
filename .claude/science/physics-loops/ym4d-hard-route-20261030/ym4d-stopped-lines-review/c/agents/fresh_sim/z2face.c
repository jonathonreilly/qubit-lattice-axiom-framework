/* Z_2: anisotropic 4D gauge theory with couplings (bXX or infinity, bXY, bYY).
   mode F: X-links frozen to 1 (bXX=infinity): spins s_j(x,y), j=3,4. Heat bath, mixed start, checks which phase wins. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t S[2]={88172645463325252ULL,1234567ULL};
static inline uint64_t nx(void){uint64_t a=S[0],b=S[1];S[0]=b;a^=a<<23;S[1]=a^b^(a>>17)^(b>>26);return S[1]+b;}
static inline double ud(void){return (nx()>>11)*(1.0/9007199254740992.0);}
int main(int c,char**a){int L=atoi(a[1]),N=atoi(a[2]);double b=atof(a[3]),bt=atof(a[4]);int sw=atoi(a[5]);S[1]+=atoi(a[6]);
 int V=L*L*N*N;signed char*s=malloc(2*V);
 #define I(x1,x2,y1,y2) ((((x1)*L+(x2))*N+(y1))*N+(y2))
 for(int x1=0;x1<L;x1++)for(int i=0;i<L*N*N;i++)for(int j=0;j<2;j++)s[2*(x1*L*N*N+i)+j]=(x1<L/2)?1:(ud()<.5?1:-1);
 double acc=0,ap=0;int n=0;
 for(int it=0;it<sw;it++){
  for(int x1=0;x1<L;x1++)for(int x2=0;x2<L;x2++)for(int y1=0;y1<N;y1++)for(int y2=0;y2<N;y2++)for(int j=0;j<2;j++){
   if(it<sw/5&&x1<L/2)continue;
   int xp=I((x1+1)%L,x2,y1,y2),xm=I((x1+L-1)%L,x2,y1,y2),zp=I(x1,(x2+1)%L,y1,y2),zm=I(x1,(x2+L-1)%L,y1,y2);
   double h=b*(s[2*xp+j]+s[2*xm+j]+s[2*zp+j]+s[2*zm+j]);
   int here=I(x1,x2,y1,y2);int u1=I(x1,x2,(y1+1)%N,y2),d1=I(x1,x2,(y1+N-1)%N,y2),u2=I(x1,x2,y1,(y2+1)%N),d2=I(x1,x2,y1,(y2+N-1)%N);
   /* plaquette at y: s0(y) s1(y+1) s0(y+2) s1(y) */
   if(j==0){int d2u1=I(x1,x2,(y1+1)%N,(y2+N-1)%N);h+=bt*(s[2*u1+1]*s[2*u2]*s[2*here+1]+s[2*d2+1]*s[2*d2u1+1]*s[2*d2]);}
   else{int d1u2=I(x1,x2,(y1+N-1)%N,(y2+1)%N);h+=bt*(s[2*here]*s[2*u1+1]*s[2*u2]+s[2*d1]*s[2*d1u2]*s[2*d1+1]);}
   s[2*here+j]=ud()<1/(1+exp(-2*h))?1:-1;}
  if((it+1)%(sw/8)==0||it>=sw*4/5){double E=0,P=0;for(int x1=0;x1<L;x1++)for(int x2=0;x2<L;x2++)for(int y1=0;y1<N;y1++)for(int y2=0;y2<N;y2++){int h=I(x1,x2,y1,y2),xp=I((x1+1)%L,x2,y1,y2),zp=I(x1,(x2+1)%L,y1,y2),u1=I(x1,x2,(y1+1)%N,y2),u2=I(x1,x2,y1,(y2+1)%N);for(int j=0;j<2;j++)E+=s[2*h+j]*(s[2*xp+j]+s[2*zp+j]);P+=s[2*h]*s[2*u1+1]*s[2*u2]*s[2*h+1];}
   E/=4.0*V;P/=V;if((it+1)%(sw/8)==0)printf("%.3f ",E);if(it>=sw*4/5){acc+=E;ap+=P;n++;}}}
 printf("| L %d N %d b %.4f bT %.4f  <XY> %.4f <YY> %.4f\n",L,N,b,bt,acc/n,ap/n);return 0;}
