/* sum over plaquette pairs of  D3^P_{ijk} g_il g_jm g_kn D3^{P'}_{lmn}
   P runs over the plaquette types at spatial site 0, P' over all types and all sites.
   usage: sunset in.bin   (native endian doubles / ints written by twoloop.py) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); int h[4];
  if(!f||fread(h,sizeof(int),4,f)!=4) return 1;
  int n=h[0], nv=h[1], nt=h[2];             /* spatial side, variables per site (slots*3), plaquette types */
  int V=n*n*n;
  int *m=malloc(nt*sizeof(int)), *sl=malloc(nt*4*sizeof(int)), *of=malloc(nt*4*3*sizeof(int));
  double *D=malloc((size_t)nt*1728*sizeof(double)), *G=malloc((size_t)V*nv*nv*sizeof(double));
  if(fread(m,sizeof(int),nt,f)!=nt) return 1;
  if(fread(sl,sizeof(int),nt*4,f)!=nt*4) return 1;
  if(fread(of,sizeof(int),nt*12,f)!=nt*12) return 1;
  if(fread(D,sizeof(double),(size_t)nt*1728,f)!=(size_t)nt*1728) return 1;
  if(fread(G,sizeof(double),(size_t)V*nv*nv,f)!=(size_t)V*nv*nv) return 1;
  fclose(f);
  double total=0;
  for(int P=0;P<nt;P++) for(int Q=0;Q<nt;Q++){
    int a=3*m[P], b=3*m[Q]; double sub=0;
    const double *DP=D+(size_t)P*1728, *DQ=D+(size_t)Q*1728;   /* index [i*144+j*12+k] */
    for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){
      double g[12][12], X[12][12][12], Y[12][12][12];
      for(int k=0;k<m[P];k++)for(int l=0;l<m[Q];l++){
        int dx=(x+of[Q*12+l*3]-of[P*12+k*3]+4*n)%n, dy=(y+of[Q*12+l*3+1]-of[P*12+k*3+1]+4*n)%n, dz=(z+of[Q*12+l*3+2]-of[P*12+k*3+2]+4*n)%n;
        const double *g0=G+(size_t)((dx*n+dy)*n+dz)*nv*nv;
        for(int c=0;c<3;c++)for(int d=0;d<3;d++) g[3*k+c][3*l+d]=g0[(sl[P*4+k]*3+c)*nv+sl[Q*4+l]*3+d];
      }
      memset(X,0,sizeof X); memset(Y,0,sizeof Y);
      for(int l=0;l<b;l++)for(int i=0;i<a;i++){ double w=g[i][l]; if(w==0) continue;
        for(int j=0;j<a;j++){ const double*s=DP+i*144+j*12; double*t=X[l][j]; for(int k=0;k<12;k++) t[k]+=w*s[k]; } }
      for(int l=0;l<b;l++)for(int mm=0;mm<b;mm++)for(int j=0;j<a;j++){ double w=g[j][mm]; const double*s=X[l][j]; double*t=Y[l][mm];
        for(int k=0;k<12;k++) t[k]+=w*s[k]; }
      for(int l=0;l<b;l++)for(int mm=0;mm<b;mm++){ const double*s=Y[l][mm]; const double*q=DQ+l*144+mm*12;
        for(int k=0;k<a;k++){ double r=0; for(int nn=0;nn<b;nn++) r+=g[k][nn]*q[nn]; sub+=s[k]*r; } }
    }
    total+=sub;
  }
  printf("%.17g\n",total);
  return 0;
}
