/* Referee L: independent recount of the finite sums in CCLXXXVII-CCLXXXVIII of run 2456 (the hand proof behind section 4.5).
   3x3 torus: vertex (r,c), number 3r+c.  Edges: right (r,c)-(r,c+1), down (r,c)-(r+1,c).  Row order of vertices.
   (1970): R_k with edge price 1/3 (only even labels), vertex prices of CCLXXXVII.5.
   (1977): patterns absent/odd/even with edge prices 1, .294, .032 and the vertex table of CCLXXXVIII.2, code sum l, winding sector of the odd edges.
   cycles: simple cycles by length and winding class; pairs of triangles.
   T_z(0): area polynomial of all 2^29 closed surfaces on the 3^3 torus. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static int ea[18],eb[18],dir[18],cutv[18],cuth[18]; static int inc[9][4],ninc[9]; /* incident edges */
static double wv[9][256];
static double priceE(int i,int o){ /* even only */ if(i+o==0) return 1; if(i+o==1) return 0; if(i==0&&o==4) return 3; if((i==1&&(o==1||o==2))||(i==2&&o==1)||(i==3&&o==1)) return 1.0/3; return 1; }
static double priceM(int i,int j,int k,int l){ /* i odd in, j even in, k odd out, l even out */ int a=i+j,d=a+k+l; if(d==0) return 1; if(d==1) return 0; if((i+k)&1) return 0;
  if(a==0&&d==4) return k>0?2:3; if(a==1&&d==4) return (j==1&&k>0)?2.0/3:1; if(a==1) return i==1?0.5:1.0/3; if(k+l==1) return k==1?0.5:1.0/3; return 1; }
int main(){
  int n=0; for(int r=0;r<3;r++)for(int c=0;c<3;c++){ int v=3*r+c; ea[n]=v;eb[n]=3*r+(c+1)%3;dir[n]=0;cuth[n]=(c==2);cutv[n]=0;n++; ea[n]=v;eb[n]=3*((r+1)%3)+c;dir[n]=1;cutv[n]=(r==2);cuth[n]=0;n++; }
  for(int e=0;e<18;e++){ inc[ea[e]][ninc[ea[e]]++]=e; inc[eb[e]][ninc[eb[e]]++]=e; }
  /* (1970) */
  double R[19]={0}; for(int s=0;s<(1<<18);s++){ double p=1; for(int v=0;v<9&&p>0;v++){ int i=0,o=0; for(int t=0;t<4;t++){ int e=inc[v][t]; if(s>>e&1){ int u=ea[e]==v?eb[e]:ea[e]; if(u<v)i++; else o++; } } p*=priceE(i,o); } if(p>0){ int k=__builtin_popcount(s); R[k]+=p*pow(1.0/3,k); } }
  double s3=0,s6=0; for(int k=3;k<19;k++){s3+=R[k]; if(k>=6)s6+=R[k];} printf("(1970): R0=%.0f R1=%g R2=%g sum_{k>=3}=%.6f (<0.141) sum_{k>=6}=%.6f (<0.034)\n",R[0],R[1],R[2],s3,s6);
  /* (1977) by recursion over edges sorted by last vertex: brute force 3^18 with incremental vertex check */
  /* order edges by the larger endpoint so that vertices complete early */
  int ord[18]; int m=0; for(int v=0;v<9;v++) for(int e=0;e<18;e++){ int hi=ea[e]>eb[e]?ea[e]:eb[e]; if(hi==v) ord[m++]=e; }
  int lastdone[18][9],nd[18]; for(int q=0;q<18;q++){ nd[q]=0; for(int v=0;v<9;v++){ int last=-1; for(int t=0;t<18;t++) if(ea[ord[t]]==v||eb[ord[t]]==v) last=t; if(last==q) lastdone[q][nd[q]++]=v; } }
  static double S[4][64]; int code[18]; double pr[19]; pr[0]=1; int q=0; memset(code,-1,sizeof code); double ep[3]={1,0.294,0.032}; long cnt=0;
  while(q>=0){ int e=ord[q]; code[e]++; if(code[e]==3){ code[e]=-1; q--; continue; } double p=pr[q]*ep[code[e]]; for(int t=0;t<nd[q]&&p>0;t++){ int v=lastdone[q][t]; int i=0,j=0,k=0,l=0; for(int x=0;x<4;x++){ int f=inc[v][x]; int u=ea[f]==v?eb[f]:ea[f]; int c=code[f]; if(c==1){ if(u<v)i++; else k++; } else if(c==2){ if(u<v)j++; else l++; } } p*=priceM(i,j,k,l); }
    if(p==0) continue; if(q==17){ cnt++; int L=0,a=0,b=0; for(int f=0;f<18;f++){ L+=code[f]; if(code[f]==1){a^=cutv[f];b^=cuth[f];} } S[a+2*b][L]+=p; } else { pr[q+1]=p; q++; } }
  double tot=0; const char*nm[4]={"00","10","01","11"}; for(int c=0;c<4;c++){ double f=0,t=0; for(int L=0;L<64;L++){ f+=S[c][L]; if(L>=7) t+=S[c][L]; } tot+=f; printf("sector %s: full %.6f  part l>=7 %.6f ; l=0..6:",nm[c],f,t); for(int L=0;L<=6;L++) printf(" %.6f",S[c][L]); printf("\n"); } printf("total without the empty pattern %.6f (<0.130); admissible patterns %ld\n",tot-1,cnt);
  /* cycles */
  long cyc[10][4]={{0}}; for(int s=1;s<(1<<18);s++){ int k=__builtin_popcount(s); if(k>9) continue; int ok=1,verts=0; for(int v=0;v<9&&ok;v++){ int d=0; for(int t=0;t<4;t++) if(s>>inc[v][t]&1) d++; if(d!=0&&d!=2) ok=0; if(d) verts++; } if(!ok) continue; /* connected? */ int f=__builtin_ctz(s),seen=1<<f,ch=1; while(ch){ ch=0; for(int e=0;e<18;e++) if((s>>e&1)&&!(seen>>e&1)) for(int g=0;g<18;g++) if((seen>>g&1)&&(ea[e]==ea[g]||ea[e]==eb[g]||eb[e]==ea[g]||eb[e]==eb[g])){ seen|=1<<e; ch=1; break; } } if(seen!=s) continue; int a=0,b=0; for(int e=0;e<18;e++) if(s>>e&1){a^=cutv[e];b^=cuth[e];} cyc[k][a+2*b]++; }
  printf("simple cycles on the 3x3 torus by length: "); for(int k=3;k<=9;k++) printf(" %d:[%ld,%ld,%ld,%ld]",k,cyc[k][0],cyc[k][1],cyc[k][2],cyc[k][3]); printf("  (sectors 00,10,01,11)\n");
  return 0; }
