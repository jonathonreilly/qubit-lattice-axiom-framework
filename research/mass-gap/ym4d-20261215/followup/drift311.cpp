// Rational interval certificate for the Wilson drift.
// g++ -std=c++17 -O3 -ftrapv -UNDEBUG drift311.cpp && ./a.out
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
using I = long long;
using W = __int128;
constexpr I Q=1000000000;
I floorQ(W a){return (a-(a<0?Q-1:0))/Q;}
struct D {
    I l,h;
    D(I v=0):l(v*Q),h(v*Q){}
    D(I a,I b):l(a),h(b){assert(l<=h);}
    D operator-()const{return {-h,-l};}
};
D c(I x){return {x,x};}
D operator+(D a,D b){return {a.l+b.l,a.h+b.h};}
D operator-(D a,D b){return a+-b;}
D operator*(D a,D b){
    W x=W(a.l)*b.l,y=W(a.h)*b.l,z=W(a.l)*b.h,w=W(a.h)*b.h;
    return {floorQ(min(min(x,y),min(z,w))),-floorQ(-max(max(x,y),max(z,w)))};
}
D operator/(D a,I b){assert(b>0);return {(a.l-(a.l<0?b-1:0))/b,(a.h+(a.h>0?b-1:0))/b};}
D pos(D t){return {max(0LL,t.l),max(0LL,t.h)};}
D rec(D a){assert(a.l>0);return {Q*Q/a.h,(Q*Q+a.l-1)/a.l};}
// log(1+x), 0<=x<=.30. Monotone, alternating remainder.
D lp(D a){
    assert(a.l>=0 && a.h<=300000000);
    auto pol=[](D x){return x*(1-x*(c(Q/2)-x*(D(1)/3-x*(c(Q/4)-x/5))));};
    auto x=c(a.l);
    return {(pol(x)-x*x*x*x*x*x/6).l,pol(c(a.h)).h};
}
// (1+x)log(1+x) <= x+x²/2−x³/6+x⁴/[12(1−.30)]
D phi(D a){
    assert(a.l>=-300000000 && a.h<=300000000);
    D x=c(a.h);
    return x+x*x/2-x*x*x/6+x*x*x*x*5/42;
}
const int d[4]={1,6,12,8};
// x log(d/x) at the lower endpoint. For z=(y−1)/(y+1)
// use the first eight positive terms of 2 atanh(z).
I entropy(I x,int j){
    if(x==0)return 0;
    I a=Q*d[j],b=x,n=0;
    while(2*b<=a){b*=2;n++;}
    auto logs=[](I p,I q){
        D z=c(W(p-q)*Q/(p+q)),w=z*z,f;
        for(int i=15;i>=1;i-=2)f=D(1)/i+w*f;
        return 2*z*f;
    };
    static D L2=logs(2,1);
    return (c(x)*(logs(a,b)+n*L2)).l;
}
I leaves=0,nodes=0,deepest=0,drift=0;
using Box=array<D,5>;
void verify(Box a,int depth=0){
    nodes++;
    auto [e,f,g,j,r]=a;
    D u=e+f+g+j;
    if(u.l>250000000 || u.h<20000000)return;
    u.h=min<I>(u.h,250000000);
    D vmax;
    for(int i=0;i<4;i++)vmax=vmax+a[i]*a[i]/d[i];
    D v=vmax*r;
    D R=1-v/2; R.h+=(3*v*v/8).h; // 1/sqrt(1+v)
    D z2=e+(f-g)/3-j,z3=e-(f+g)/3+j,z4=e-f+g-j;
    D t2=6*((1+z2)*R-1),t3=4*((1+z3)*R-1),t4=(1+z4)*R-1;
    D y=pos(c(780000000)*t2+t3+c(940000000)*t4-c(145000000));
    D b=c(360000000)*y;
    D X=lp(u)-lp(v)/2;
    D L=X+(c(23000000)*t2+c(1000)*t3-c(70000000)*t4+c(180000000)*y*y)/4;
    if(L.l>171000000)return;
    if(u.h<=205000000 && b.h<450000000 && (e+f+g+j).h<=205000000){
        D c2=c(23000000)+c(780000000)*b,c3=c(1000)+b,c4=c(940000000)*b-c(70000000);
        D H=(4+R*(6*c2*(1+z2)+4*c3*(1+z3)+c4*(1+z4)))*rec(1+v);
        D A[]={3*c2+3*c3+c4,c2-c3-c4,-c2-c3+c4,-3*c2+3*c3-c4};
        D Dmax=3*lp(u)+R*(3*c2*phi(z2)+c3*phi(z3));
        bool ok=H.l>0;
        for(int i=0;i<4 && ok;i++){
            D coeff=rec(1+u)+R*A[i]-H*a[i]/d[i];
            if(coeff.l<=350000000){ok=false;break;}
            D E=c(entropy(a[i].l,i));
            Dmax=Dmax-coeff*E;
        }
        if(ok && Dmax.h< -1000000){
            leaves++;deepest=max<I>(deepest,depth);drift=max(drift,Dmax.h+Q);return;
        }
    }
    if(depth>105){
        for(D t:a)cerr<<t.l<<".."<<t.h<<" ";
        cerr<<"L "<<L.l<<", b "<<b.h<<endl;
        abort();
    }
    int k=0;
    for(int i=1;i<4;i++)if(a[i].h-a[i].l>a[k].h-a[k].l)k=i;
    if((c(a[4].h-a[4].l)*vmax).h>2*(a[k].h-a[k].l))k=4;
    I m=(a[k].l+a[k].h)/2,hi=a[k].h;
    assert(a[k].l<m && m<hi);
    a[k].h=m;verify(a,depth+1);
    a[k]={m,hi};verify(a,depth+1);
}
int main(){
    D t(0,Q/4);verify({t,t,t,t,D(0,Q)});
    cout<<nodes<<" boxes, "<<leaves<<" drift certificates, depth "<<deepest
        <<", upper (billionths) "<<drift-Q<<"\n";
}
