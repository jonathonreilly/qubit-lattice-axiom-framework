// Exact sum over minimal zero-mark blocks of closed walks of length <= LW through a given link, total length <= LT,
// on the real graph (Z^4), weights 4/j x^len, joint visit weight g, 1/mult!.  Each block is counted once (canonical order).
// usage: blocks LW LT  ; output: coefficients by total length for g=1 and with g (t0 at 0.8245), per root type
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <map>
#include <cmath>
using namespace std;
typedef uint64_t u64; typedef vector<u64> V;
static const int J[4]={0,2,3,1};
// packing: 4 coordinates 12 bits each (offset 2048), low 4 bits: link: dir (0..3); plaquette: 4+index
static const u64 OFF=2048;
static u64 pk(const int*x,int t){u64 r=0;for(int k=0;k<4;k++)r=(r<<12)|(u64)(x[k]+OFF);return (r<<4)|t;}
static void up(u64 a,int*x,int&t){t=a&15;a>>=4;for(int k=3;k>=0;k--){x[k]=(int)(a&4095)-(int)OFF;a>>=12;}}
static int colour(const int*x,int i){int c=i;for(int j=0;j<4;j++)if(x[j]&1)c^=J[i^j];return c;}
struct Arc{u64 p,to,c1,c2;};
static vector<Arc> arcs(u64 l){
  int x[4],i;up(l,x,i);vector<Arc>R;
  for(int k=0;k<4;k++)if(k!=i)for(int s=0;s<2;s++){
    int c[4]={x[0],x[1],x[2],x[3]};if(s)c[k]-=1;
    int a=min(i,k),b=max(i,k);int id=0;{int n=0;for(int p=0;p<4;p++)for(int q=p+1;q<4;q++){if(p==a&&q==b)id=n;n++;}}
    int xa[4],xb[4];for(int z=0;z<4;z++)xa[z]=xb[z]=c[z];xa[a]++;xb[b]++;
    u64 L[4]={pk(c,a),pk(xa,b),pk(xb,a),pk(c,b)};
    int S[2],ns=0,C[2],nc=0;
    int col[4]={colour(c,a),colour(xa,b),colour(xb,a),colour(c,b)};
    for(int z=0;z<4;z++){if(col[z]<2)S[ns++]=z;else C[nc++]=z;}
    if(ns!=2||nc!=2)exit(1);
    Arc A;A.p=pk(c,4+id);A.to=L[S[0]]==l?L[S[1]]:L[S[0]];A.c1=L[C[0]];A.c2=L[C[1]];
    R.push_back(A);}
  return R;}
struct Walk{int len,pw;V plaq,vis,mark,comp;}; // plaq canonical; vis sorted; comp: all complementary links touched
static V xorv(const V&a,const V&b){V r;size_t i=0,j=0;while(i<a.size()||j<b.size()){if(j==b.size()||(i<a.size()&&a[i]<b[j]))r.push_back(a[i++]);else if(i==a.size()||b[j]<a[i])r.push_back(b[j++]);else{i++;j++;}}return r;}
static V canon(const V&w){V best;int n=w.size();for(int o=0;o<2;o++){V z=w;if(o)reverse(z.begin(),z.end());for(int s=0;s<n;s++){V q(n);for(int k=0;k<n;k++)q[k]=z[(k+s)%n];if(best.empty()||q<best)best=q;}}return best;}
int LW,LT;
map<u64,vector<Arc>> mem;
static const vector<Arc>&AR(u64 l){auto it=mem.find(l);if(it==mem.end())it=mem.emplace(l,arcs(l)).first;return it->second;}
static int dist(u64 a,u64 b){int x[4],y[4],i,j;up(a,x,i);up(b,y,j);int d=0;for(int k=0;k<4;k++){int p=2*x[k]+(k==i),q=2*y[k]+(k==j);d+=abs(p-q);}return d/2;} // midpoint l1 distance
struct St{u64 z;Arc a;};
static vector<St> st;
static map<V,Walk> found;
static void rec(u64 z0,u64 z){
  int n=st.size();
  if(n>=4&&z==z0&&st[0].a.p!=st[n-1].a.p){
    V p;for(auto&s:st)p.push_back(s.a.p);V c=canon(p);
    if(!found.count(c)){Walk w;w.len=n;w.plaq=c;int per=1;for(;per<=n;per++)if(n%per==0){bool ok=true;for(int k=0;k<n&&ok;k++)ok=c[k]==c[(k+per)%n];if(ok)break;}
      w.pw=n/per;for(auto&s:st){w.vis.push_back(s.z);V two={s.a.c1,s.a.c2};sort(two.begin(),two.end());w.mark=xorv(w.mark,two);w.comp.push_back(s.a.c1);w.comp.push_back(s.a.c2);}
      sort(w.vis.begin(),w.vis.end());sort(w.comp.begin(),w.comp.end());w.comp.erase(unique(w.comp.begin(),w.comp.end()),w.comp.end());
      found[c]=w;}
  }
  if(n==LW)return;
  for(const Arc&a:AR(z)){if(n&&st[n-1].a.p==a.p)continue;if(dist(a.to,z0)>LW-n-1)continue;st.push_back({z,a});rec(z0,a.to);st.pop_back();}
}
static u64 typerep(u64 l,u64&shift){int x[4],i;up(l,x,i);int y[4];for(int k=0;k<4;k++)y[k]=((x[k]%2)+2)%2;u64 r=pk(y,i);shift=l-r;return r;}
static map<u64,vector<Walk>> thr; // rep link (selected or complementary) -> walks through it
static Walk trans(const Walk&w,u64 s){Walk r=w;for(auto&a:r.plaq)a+=s;for(auto&a:r.vis)a+=s;for(auto&a:r.mark)a+=s;for(auto&a:r.comp)a+=s;return r;}
static double T0=1+0.8245*0.8245/24;
static double g(int j){double r=1;if(!j)return 1;for(int k=1;k<=j;k++)r*=2;r*=pow(T0,j-1);for(int k=2;k<=j+1;k++)r/=k;return r;}
static double C1[64],C2[64];static long long nb[64];static double byk[16][64];
static vector<Walk> seq;static V piv;
static bool contains(const V&v,u64 e){return binary_search(v.begin(),v.end(),e);}
static void complete(int tot,bool rootsel){
  int k=seq.size();
  // canonical: seq[i] is the least (by plaq) among seq[i..] containing piv[i]
  for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){bool c=(i==0&&rootsel)?contains(seq[j].vis,piv[i]):contains(i==0?seq[j].comp:seq[j].mark,piv[i]);
     if(c&&seq[j].plaq<seq[i].plaq)return;}
  // minimality
  for(int m=1;m<(1<<k)-1;m++){if(m==(1<<k)-1)continue;V s;for(int i=0;i<k;i++)if(m>>i&1)s=xorv(s,seq[i].mark);if(s.empty())return;}
  double w=1;map<V,int>mult;map<u64,int>vis;
  for(auto&q:seq){w*=4.0/q.pw;mult[q.plaq]++;for(u64 z:q.vis)vis[z]++;}
  for(auto&q:mult)for(int i=2;i<=q.second;i++)w/=i;
  C1[tot]+=w;double gg=1;for(auto&q:vis)gg*=g(q.second);C2[tot]+=w*gg;byk[k][tot]+=w*gg;nb[tot]++;
}
static void dfs(const V&mark,int tot,bool rootsel){
  if(mark.empty()){complete(tot,rootsel);return;}
  int rem=LT-tot;if(rem<4||(int)mark.size()>2*rem)return;
  u64 e=mark[0],s,r=typerep(e,s);
  piv.push_back(e);
  for(const Walk&w0:thr[r]){if(w0.len>rem)continue;
    // needs odd incidence? the next object is one whose MARK contains the pivot
    if(!contains(w0.mark,r))continue;
    Walk w=trans(w0,s);V m=xorv(mark,w.mark);if((int)m.size()>2*(rem-w.len))continue;
    seq.push_back(w);dfs(m,tot+w.len,rootsel);seq.pop_back();}
  piv.pop_back();
}
int main(int ac,char**av){LW=atoi(av[1]);LT=atoi(av[2]);int nroots=ac>3?atoi(av[3]):2;
  // all closed walks up to translation: start at each selected type
  vector<u64> sel,com;for(int j=0;j<64;j++){int x[4]={(j>>2)&1,(j>>3)&1,(j>>4)&1,(j>>5)&1};int i=j&3;(colour(x,i)<2?sel:com).push_back(pk(x,i));}
  map<V,Walk> all;
  for(u64 z:sel){found.clear();st.clear();rec(z,z);for(auto&q:found)all[q.first]=q.second;}
  // reduce modulo even translation, then distribute to the links they pass
  map<V,Walk> cls;for(auto&q:all){u64 s;typerep(q.second.vis[0],s);Walk w=trans(q.second,(u64)0-s);cls[w.plaq]=w;}
  map<u64,map<V,Walk>> tmp;
  for(auto&q:cls){const Walk&w=q.second;V t=w.vis;t.erase(unique(t.begin(),t.end()),t.end());for(u64 z:t){u64 s,r=typerep(z,s);Walk y=trans(w,(u64)0-s);tmp[r][y.plaq]=y;}
     for(u64 z:w.comp){u64 s,r=typerep(z,s);Walk y=trans(w,(u64)0-s);tmp[r][y.plaq]=y;}}
  for(auto&q:tmp)for(auto&y:q.second)thr[q.first].push_back(y.second);
  // incidence statistics: six-slot counts from the unoriented walks
  {map<int,double>c;u64 r=com[0];for(auto&w:thr[r]){ // oriented rooted words through 12 arcs = 2*incidence/pw ; need incidence count
     }}
  printf("walk classes mod 2Z^4: %zu ; through complementary rep %zu ; through selected rep %zu\n",cls.size(),thr[com[0]].size(),thr[sel[0]].size());
  for(int rt=0;rt<nroots;rt++)for(int side=0;side<2;side++){
    u64 e=side?sel[(rt*7)%32]:com[(rt*7)%32];
    fill(C1,C1+64,0);fill(C2,C2+64,0);fill(nb,nb+64,0);for(auto&z:byk)fill(z,z+64,0);
    seq.clear();piv.clear();piv.push_back(e);
    for(const Walk&w:thr[e]){if(w.len>LT)continue;seq.push_back(w);dfs(w.mark,w.len,side);seq.pop_back();}
    printf("root %s type %d\n",side?"selected":"complementary",(rt*7)%32);
    for(int t=4;t<=LT;t+=2)if(nb[t]){printf(" total %2d blocks %lld  sum(g=1) %.6f  sum(g) %.9f  by number of walks:",t,nb[t],C1[t],C2[t]);for(int k=1;k<16;k++)if(byk[k][t]>0)printf(" %d:%.6f",k,byk[k][t]);printf("\n");}
    fflush(stdout);
  }
}
