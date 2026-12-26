/* independent brute force of the two layer sums (1970) and (1977) on the 3x3 torus K3 x K3 (9 vertices, 18 links).
   vertices v = x + 3 y ordered by rows (y first), links: horizontal within rows, vertical within columns.
   An edge is outgoing at its smaller-index endpoint and incoming at the larger one. */
#include <stdio.h>
#include <math.h>
#include <string.h>
int E[18][2], isv[18], wrapcut[18];
int main(void){
  int ne=0;
  for(int y=0;y<3;y++)for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){E[ne][0]=a+3*y;E[ne][1]=b+3*y;isv[ne]=0;ne++;}
  for(int x=0;x<3;x++)for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){E[ne][0]=x+3*a;E[ne][1]=x+3*b;isv[ne]=1;ne++;}
  /* ---- (1970) ---- */
  double R[19]={0};
  for(int m=0;m<(1<<18);m++){
    int in[9]={0},out[9]={0},k=0;
    for(int e=0;e<18;e++)if(m>>e&1){k++;out[E[e][0]]++;in[E[e][1]]++;}
    double p=1; 
    for(int v=0;v<9&&p>0;v++){int i=in[v],o=out[v],d=i+o; double w=1;
      if(d==1)w=0; else if(i==0&&o==4)w=3; else if((i==1&&(o==1||o==2))||(i==2&&o==1)||(i==3&&o==1))w=1./3;
      p*=w;}
    R[k]+=p*pow(1./3,k);
  }
  double s3=0,s6=0; for(int k=3;k<19;k++){s3+=R[k]; if(k>=6)s6+=R[k];}
  printf("(1970): R0..R8:"); for(int k=0;k<9;k++)printf(" %.6f",R[k]); printf("\n  sum_{k>=3}=%.6f (claimed <0.141)  sum_{k>=6}=%.6f (claimed <0.034)\n",s3,s6);
  /* ---- (1977) ---- three-valued patterns: 0 absent,1 odd,2 even */
  double po=147./500, pe=16./500;
  static double S[4][40]; memset(S,0,sizeof S);
  long N=1; for(int i=0;i<18;i++)N*=3;
  static int dig[18];
  int inO[9]={0},inE[9]={0},outO[9]={0},outE[9]={0};
  long nadm=0;
  for(long c=0;c<N;c++){
    /* parity test first */
    int ok=1; for(int v=0;v<9;v++){ if((inO[v]+outO[v])&1){ok=0;break;} int d=inO[v]+inE[v]+outO[v]+outE[v]; if(d==1){ok=0;break;} }
    if(ok){ nadm++;
      double p=1; int l=0, wh=0,wv=0;
      for(int e=0;e<18;e++){ if(dig[e]==1){p*=po;l+=1;if(isv[e])wv^=1;else wh^=1;} else if(dig[e]==2){p*=pe;l+=2;} }
      for(int v=0;v<9;v++){int i=inO[v],j=inE[v],k=outO[v],q=outE[v]; int a=i+j,o=k+q,d=a+o; double w=1;
        if(d==0) w=1;
        else if(a==0&&d==4) w = (k>0)?2:3;
        else if(a==1&&d==4) w = (j==1&&k>0)?2./3:1;
        else if(a==1) w = i? 0.5:1./3;
        else if(o==1) w = k? 0.5:1./3;
        p*=w; }
      S[wh+2*wv][l]+=p;
    }
    int e=0; while(e<18){ /* increment base 3 */
      int a=E[e][0],b=E[e][1];
      if(dig[e]==0){dig[e]=1;outO[a]++;inO[b]++;break;}
      if(dig[e]==1){dig[e]=2;outO[a]--;inO[b]--;outE[a]++;inE[b]++;break;}
      dig[e]=0;outE[a]--;inE[b]--;e++; }
  }
  printf("(1977): admissible patterns %ld\n",nadm);
  double full=0;
  for(int s=0;s<4;s++){double t=0,all=0;for(int l=0;l<40;l++){all+=S[s][l];if(l>=7)t+=S[s][l];} full+=all;
    printf("  sector (h=%d,v=%d): l>=7 sum %.6f   total %.6f   by l:",s&1,s>>1,t,all); for(int l=0;l<13;l++)printf(" %.5f",S[s][l]); printf("\n");}
  printf("  full price minus empty = %.6f (claimed <=0.130)\n",full-1);
  return 0;}
