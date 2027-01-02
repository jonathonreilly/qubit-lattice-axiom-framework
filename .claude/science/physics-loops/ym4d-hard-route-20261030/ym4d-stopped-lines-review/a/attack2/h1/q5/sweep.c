/* Own enumeration behind (1977) and (1970) of MT: all patterns empty/odd/even on the 18 links of the 3x3 torus, with the vertex prices of CCLXXXVIII.2.
   Vertices 0..8 in row order; incoming = link to an earlier vertex. Sectors by the winding parities of the odd links. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int E[18][2],hor[18];static int inc[9][4],ni[9],lastv[18];static double pe[3]={1,147./500,16./500};
static double S[4][40],R[19];static long cnt[4][19];static int st[18];
static double vp(int i,int j,int k,int l){int a=i+j,d=a+k+l;if(d==0)return 1;if(d==1||((i+k)&1))return 0;if(a==0&&d==4)return (k>0)?2:3;if(a==1&&d==4)return (j==1&&k>0)?2./3:1;
 if(a==1)return i?0.5:1./3;if(k+l==1)return k?0.5:1./3;return 1;}
static double vp2(int a,int o){int d=a+o;if(d==0)return 1;if(d==1)return 0;if(a==0&&o==4)return 3;if((a==1&&(o==1||o==2))||(a==2&&o==1)||(a==3&&o==1))return 1./3;return 1;}
static void counts(int v,int*c){c[0]=c[1]=c[2]=c[3]=0;for(int q=0;q<4;q++){int e=inc[v][q];if(!st[e])continue;int other=E[e][0]==v?E[e][1]:E[e][0];int in=other<v;c[(in?0:2)+(st[e]==2)]++;}}
static void rec(int e,double w,int l){
 if(e==18){int ph=0,pv=0,n=0,odd=1;/* cut parities: horizontal links joining columns 2 and 0; vertical links joining rows 2 and 0 */
   for(int q=0;q<18;q++){if(st[q])n++;if(st[q]==2)odd=0;if(st[q]==1){int a=E[q][0],b=E[q][1];if(hor[q]){if(abs(a%3-b%3)==2)ph^=1;}else if(abs(a/3-b/3)==2)pv^=1;}}
   S[ph*2+pv][l]+=w;if(odd)cnt[ph*2+pv][n]++;return;}
 for(int s=0;s<3;s++){st[e]=s;double x=w*pe[s];for(int v=0;v<9&&x>0;v++)if(lastv[v]==e){int c[4];counts(v,c);x*=vp(c[0],c[1],c[2],c[3]);}if(x>0)rec(e+1,x,l+s);}st[e]=0;}
static void rec2(int e,double w,int n){if(e==18){R[n]+=w;return;}for(int s=0;s<2;s++){st[e]=s?2:0;double x=w*(s?1./3:1);for(int v=0;v<9&&x>0;v++)if(lastv[v]==e){int c[4];counts(v,c);x*=vp2(c[1],c[3]);}if(x>0)rec2(e+1,x,n+s);}st[e]=0;}
int main(void){int m=0;for(int r=0;r<3;r++)for(int c=0;c<3;c++){int a=3*r+c,b=3*r+(c+1)%3,d=3*((r+1)%3)+c;E[m][0]=a;E[m][1]=b;hor[m++]=1;E[m][0]=a;E[m][1]=d;hor[m++]=0;}
 for(int e=0;e<18;e++)for(int q=0;q<2;q++)inc[E[e][q]][ni[E[e][q]]++]=e;for(int v=0;v<9;v++){lastv[v]=0;for(int q=0;q<4;q++)if(inc[v][q]>lastv[v])lastv[v]=inc[v][q];}
 rec(0,1,0);double tot=0;const char*nm[4]={"00","01","10","11"};for(int s=0;s<4;s++){double t=0,a=0;for(int l=0;l<40;l++){a+=S[s][l];if(l>=7)t+=S[s][l];}tot+=a;printf("sector %s: all %.6f, l>=7 %.6f ; odd supports with 3,4,5,6 links: %ld %ld %ld %ld\n",nm[s],a,t,cnt[s][3],cnt[s][4],cnt[s][5],cnt[s][6]);}
 printf("full price without the empty pattern %.6f (printed at most 0.130); printed tails 0.0011 0.0019 0.0019 0.0009\n",tot-1);
 rec2(0,1,0);double a=0,b=0;for(int k=3;k<19;k++){a+=R[k];if(k>=6)b+=R[k];}printf("(1970): R_0 %.0f R_1+R_2 %.0f, sum k>=3 %.6f (< 0.141), k>=6 %.6f (< 0.034)\n",R[0],R[1]+R[2],a,b);
 /* assembly of Y_3 with my numbers */
 double u=.38158,w=.10218,jj=.021,k4=.0035,mm=1/40.;double t[4];for(int s=0;s<4;s++){double q=0;for(int l=7;l<40;l++)q+=S[s][l];t[s]=sqrt(112*q);}
 double J4=pow(jj,4)/(1-pow(mm,4)),J6=pow(jj,6),o3=pow(u,3)+pow(jj,3)/(1-pow(mm,3)),o5=pow(u,5)+pow(jj,5),o6=pow(u,6)+J6,e3=pow(w,3)+pow(k4,3)/(1-pow(mm,3));
 double d4=9*(1.31*pow(u,4)+5.1*J4),m4=9*(.765*.765*pow(u,4)+5.1*1.001*J4),j0=sqrt(1.001*1.001+2*m4+d4*d4);
 double n0=j0+18*(1.04*pow(u,6)+5.1*J6)+6*1.27*o3*o3+6*1.001*e3+t[0],n1=1.001*(3*o3+18*o5)+t[1],n2=1.001*(3*o3+18*o5)+t[2],n3=1.001*(42*o6+9*o3*(2*pow(u,3)+4*pow(jj,3)/(1-1.5*mm*mm*mm)))+t[3];
 printf("norms %.4f %.4f %.4f %.4f (1.59 0.78 0.78 0.51), sum of cubes = %.4f (Y_3 < 5.2)\n",n0,n1,n2,n3,n0*n0*n0+n1*n1*n1+n2*n2*n2+n3*n3*n3);return 0;}
