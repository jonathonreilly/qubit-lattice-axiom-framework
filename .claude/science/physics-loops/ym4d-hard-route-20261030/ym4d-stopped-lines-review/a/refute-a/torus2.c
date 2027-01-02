/* 3x3 torus graph. independent recomputation of (1970), (1977) from the TEXT (not from the Lean code) + graph counts */
#include <stdio.h>
#include <string.h>
#include <math.h>
static int ea[18],eb[18],ed[18]; /* endpoints a<b , direction 0 horizontal(within row) 1 vertical */
static int inc[9][4],ninc[9];
static double wb[9]; 
int main(){
  int m=0;
  for(int y=0;y<3;y++)for(int x=0;x<3;x++)for(int x2=x+1;x2<3;x2++){ea[m]=3*y+x;eb[m]=3*y+x2;ed[m]=0;m++;}
  for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int y2=y+1;y2<3;y2++){ea[m]=3*y+x;eb[m]=3*y2+x;ed[m]=1;m++;}
  printf("edges %d\n",m);
  /* --- part 1: 2^18 subsets with even labels only (1970) */
  double R[19]; memset(R,0,sizeof R);
  long cntNoLeaf[19]; memset(cntNoLeaf,0,sizeof cntNoLeaf);
  for(int s=0;s<(1<<18);s++){
    int in[9]={0},out[9]={0},k=0;
    for(int e=0;e<18;e++) if(s>>e&1){k++; out[ea[e]]++; in[eb[e]]++;}
    double w=1; int ok=1;
    for(int v=0;v<9;v++){int i=in[v],o=out[v]; if(i+o==1){ok=0;break;}
      if(i==0&&o==4) w*=3; 
      else if((i==1&&(o==1||o==2))||(i==2&&o==1)||(i==3&&o==1)) w/=3;}
    if(!ok) continue;
    cntNoLeaf[k]++; R[k]+=w*pow(1./3,k);
  }
  double s3=0,s6=0; for(int k=3;k<=18;k++){s3+=R[k]; if(k>=6)s6+=R[k];}
  printf("R0=%g R1=%g R2=%g sum3=%.6f (<0.141) sum6=%.6f (<0.034)\n",R[0],R[1],R[2],s3,s6);
  for(int k=0;k<=8;k++) printf("noleaf[%d]=%ld ",k,cntNoLeaf[k]); printf("\n");
  /* classify the no-leaf graphs with <=5 edges */
  long tri=0,sq=0,pent=0,oth=0;
  for(int s=1;s<(1<<18);s++){ int k=__builtin_popcount(s); if(k>5) continue;
    int d[9]={0}; for(int e=0;e<18;e++) if(s>>e&1){d[ea[e]]++;d[eb[e]]++;}
    int ok=1,all2=1; for(int v=0;v<9;v++){ if(d[v]==1)ok=0; if(d[v]>2)all2=0;} if(!ok)continue;
    if(all2&&k==3)tri++; else if(all2&&k==4)sq++; else if(all2&&k==5)pent++; else oth++; }
  printf("<=5 edges no leaf: tri %ld sq %ld pent %ld other %ld\n",tri,sq,pent,oth);
  /* --- part 2: Eulerian graphs with 6 edges, classify */
  long c6[4]={0},pairpar=0,pairperp=0,oth6=0;
  for(int s=1;s<(1<<18);s++){ if(__builtin_popcount(s)!=6) continue;
    int d[9]={0},h=0,vv=0; for(int e=0;e<18;e++) if(s>>e&1){d[ea[e]]++;d[eb[e]]++; if(ed[e]==0)h++; else vv++;}
    int ok=1,mx=0; for(int v=0;v<9;v++){ if(d[v]&1)ok=0; if(d[v]>mx)mx=d[v];} if(!ok)continue;
    /* components */
    int p[9]; for(int i=0;i<9;i++)p[i]=i; for(int it=0;it<9;it++)for(int e=0;e<18;e++)if(s>>e&1){int a=p[ea[e]],b=p[eb[e]]; int q=a<b?a:b; p[ea[e]]=p[eb[e]]=q; for(int i=0;i<9;i++) if(p[i]==a||p[i]==b)p[i]=q;}
    int nc=0; for(int i=0;i<9;i++) if(d[i]&&p[i]==i)nc++;
    int sect=(h&1)*2+(vv&1);
    if(mx==2&&nc==1) c6[sect]++; else if(mx==2&&nc==2){ if(sect==0)pairpar++; else oth6++;} else if(mx==4){ if(sect==3)pairperp++; else oth6++;} else oth6++;
  }
  printf("six-edge Eulerian: simple 6-cycles sector00 %ld, 10 %ld, 01 %ld, 11 %ld; parallel pairs %ld; perpendicular pairs %ld; other %ld\n",c6[0],c6[2],c6[1],c6[3],pairpar,pairperp,oth6);
  /* --- part 3: trit sweep. label 0,1(odd),2(even>0). recursion with final evaluation */
  double sum[2][2][40]; memset(sum,0,sizeof sum);
  double po=147./500,pe=16./500;
  /* order edges so that vertex completes early: we do plain DFS with parity check at completed vertices */
  int order[18],n=0; char used[18]={0};
  for(int v=0;v<9;v++) for(int e=0;e<18;e++) if(!used[e]&&(ea[e]==v||eb[e]==v)){order[n++]=e;used[e]=1;}
  int lastpos[9]; for(int v=0;v<9;v++){lastpos[v]=-1; for(int i=0;i<18;i++) if(ea[order[i]]==v||eb[order[i]]==v) lastpos[v]=i;}
  static int lab[18]; int pos=0; for(int i=0;i<18;i++)lab[i]=-1;
  /* iterative DFS */
  double wt[19]; wt[0]=1; int code[19],hz[19],vt[19]; code[0]=hz[0]=vt[0]=0;
  while(pos>=0){
    lab[pos]++;
    if(lab[pos]>2){lab[pos]=-1;pos--;continue;}
    int e=order[pos]; double w=wt[pos]*(lab[pos]==0?1:lab[pos]==1?po:pe);
    code[pos+1]=code[pos]+lab[pos]; hz[pos+1]=hz[pos]^(lab[pos]==1&&ed[e]==0); vt[pos+1]=vt[pos]^(lab[pos]==1&&ed[e]==1);
    int ok=1;
    for(int v=0;v<9&&ok;v++) if(lastpos[v]==pos){
      int io=0,ie=0,oo=0,oe=0;
      for(int i=0;i<=pos;i++){int f=order[i]; if(lab[i]==0)continue; if(eb[f]==v){ if(lab[i]==1)io++; else ie++;} else if(ea[f]==v){ if(lab[i]==1)oo++; else oe++;}}
      int a=io+ie,d=a+oo+oe; double c;
      if(d==1||((io+oo)&1)){ok=0;break;}
      if(d==0) c=1;
      else if(a==0&&d==4) c=(oo>0)?2:3;
      else if(a==1&&d==4) c=(ie==1&&oo>0)?2./3:1;
      else if(a==1) c= io==1?0.5:1./3;
      else if(oo+oe==1) c= oo==1?0.5:1./3;
      else c=1;
      w*=c;
    }
    if(!ok) continue;
    wt[pos+1]=w;
    if(pos==17){ sum[hz[18]][vt[18]][code[18]]+=w; continue; }
    pos++;
  }
  double tot=0; 
  for(int h=0;h<2;h++)for(int v=0;v<2;v++){ double t7=0,t=0; for(int l=0;l<40;l++){t+=sum[h][v][l]; if(l>=7)t7+=sum[h][v][l];} tot+=t; printf("sector h%d v%d: total %.6f  tail l>=7 %.6f\n",h,v,t,t7);
     for(int l=0;l<=12;l++) printf(" %.3g",sum[h][v][l]); printf("\n");}
  printf("total %.6f minus 1 = %.6f (<=0.130)\n",tot,tot-1);
  return 0;
}
