/* Integer-only high-alias contraction. Coordinates are dyadics of
   denominator 2^44. int128 holds exact endpoint products. Every narrowing
   is checked, including the accumulation of long sums. */
#include <limits.h>
#include <stdint.h>
#include <string.h>

typedef __int128 Big;
typedef struct { int64_t lo,hi; } I;
enum { BITS=44, SLOTS=6, CAP=32, DIM=5 };
#define ONE (INT64_C(1)<<BITS)
static const I Zero={0,0};
static _Thread_local int fault;
static int64_t checked(Big t) {
    if (t<=INT64_MIN || t>=INT64_MAX) {fault=1;return 0;}
    return (int64_t)t;
}
static I exact(int t) {return (I){(int64_t)t*ONE,(int64_t)t*ONE};}
static I add(I a,I b) {
    return (I){checked((Big)a.lo+b.lo),checked((Big)a.hi+b.hi)};
}
static I neg_i(I a) {return (I){-a.hi,-a.lo};}
static int iszero(I a) {return !a.lo && !a.hi;}
static int64_t lower(Big a) {
    return checked(a>=0?a>>BITS:-(((-a)+(ONE-1))>>BITS));
}
static int64_t upper(Big a) {
    return checked(a>=0?(a+(ONE-1))>>BITS:-((-a)>>BITS));
}
static I mul(I a,I b) {
    if (iszero(a)||iszero(b)) return Zero;
    Big l,h;
    if (a.lo>=0) {
        l=(Big)(b.lo>=0?a.lo:a.hi)*b.lo;
        h=(Big)(b.hi>=0?a.hi:a.lo)*b.hi;
    } else if (a.hi<=0) {
        l=(Big)a.lo*(b.hi>=0?b.hi:0);
        h=(Big)a.lo*(b.lo<0?b.lo:0);
        if (b.hi<0) l=(Big)a.hi*b.hi;
        if (b.lo>=0) h=(Big)a.hi*b.lo;
    } else if (b.lo>=0) {
        l=(Big)a.lo*b.hi; h=(Big)a.hi*b.hi;
    } else if (b.hi<=0) {
        l=(Big)a.hi*b.lo; h=(Big)a.lo*b.lo;
    } else {
        Big p=(Big)a.lo*b.hi,q=(Big)a.hi*b.lo;
        l=p<q?p:q;p=(Big)a.hi*b.hi;q=(Big)a.lo*b.lo;h=p>q?p:q;
    }
    return (I){lower(l),upper(h)};
}
static I scale_i(I a,int n) {
    if (n<0) return neg_i(scale_i(a,-n));
    return (I){checked((Big)a.lo*n),checked((Big)a.hi*n)};
}
static I invpos(I a) {
    if (a.lo<=0) {fault=2;return Zero;}
    Big one=(Big)ONE*ONE;
    return (I){checked(one/a.hi),checked((one+a.lo-1)/a.lo)};
}
static I read_i(const int64_t *a) {
    if (a[0]>a[1] || a[0]==INT64_MIN || a[1]==INT64_MAX) fault=3;
    return (I){a[0],a[1]};
}
static void put_i(int64_t *a,I v) {a[0]=v.lo;a[1]=v.hi;}
typedef I Rect[4][DIM];
typedef I Block[DIM][DIM];
typedef struct {I mass,x,y,spin,off,d;} Fine;
static Fine fine(const int64_t *trig,int n,int64_t h) {
    const int64_t *t=trig+24*h;
    I a=Zero,si[4],co[2];
    for (int i=0;i<4;i++) {
        si[i]=read_i(t+2*i);
        a=add(a,scale_i(mul(si[i],si[i]),4));
        if (i<2) co[i]=read_i(t+2*(4+i));
    }
    Fine z={a,scale_i(read_i(t+16),2),scale_i(read_i(t+18),2),
            scale_i(mul(co[0],co[1]),-4),scale_i(mul(si[0],si[1]),2),Zero};
    if (h) z.d=invpos(a);
    (void)n;
    return z;
}
static I elem(Fine f,int s,int i,int j,int dirs) {
    if (s<3) return i==j?(s==0?f.mass:(s==1?f.x:f.y)):Zero;
    if (dirs==1 || s==3) return Zero;
    if (s==4) {
        if (i==0 && j==1) return f.spin;
        if (i==1 && j==0) return neg_i(f.spin);
        return Zero;
    }
    if (i<2 && j<2) return i==j?exact(-2):f.off;
    return Zero;
}
static void act(Fine f,int s,Rect a,Rect out,int dirs,int w) {
    for (int i=0;i<dirs;i++) for (int c=0;c<w;c++) {
        if (s==1 || s==2) out[i][c]=mul(s==1?f.x:f.y,a[i][c]);
        else if (dirs==1 || s==3 || i>=2) out[i][c]=Zero;
        else if (s==4) out[i][c]=mul(i==0?f.spin:neg_i(f.spin),a[1-i][c]);
        else out[i][c]=add(scale_i(a[i][c],-2),mul(f.off,a[1-i][c]));
    }
}
static void gram_add(Block out,Rect a,Rect b,int dirs,int w,int sgn) {
    for (int i=0;i<dirs;i++) for (int j=0;j<w;j++) {
        I aa=a[i][j];
        if (iszero(aa)) continue;
        if (sgn<0) aa=neg_i(aa);
        for (int k=0;k<w;k++) {
            if (!iszero(b[i][k])) out[j][k]=add(out[j][k],mul(aa,b[i][k]));
        }
    }
}
static void scaled(Fine f,Rect a,Rect out,int dirs,int w) {
    for (int i=0;i<dirs;i++) for (int j=0;j<w;j++) out[i][j]=mul(f.d,a[i][j]);
}
static void write_block(int64_t *output,int slot,int order,int i,int j,I val) {
    put_i(output+2*((slot*order+i)*order+j),val);
}

/* slot zero returns K, the others return unmultiplied cyclic segments.
   Mixed input shape is [alias, vertex, fine index, border index, endpoint].
   A word descriptor is length followed by its (up to four) vertex slots. */
int dyadic_words(int n,int dirs,int w,int count,const int32_t *words,
                 const int64_t *trig,const int64_t *mixed,int64_t *out,int64_t *uncut) {
    if ((n!=3 && n!=9)||!((dirs==4&&w==5)||(dirs==1&&w==1))||
        count<1 || count>CAP) return 4;
    fault=0;
    int vol=n*n*n*n,order=dirs+w;
    Block corr[CAP+1]={0};
    I pure[5]={0};
    memset(out,0,(size_t)(count+1)*order*order*2*sizeof(int64_t));
    for (int h=0;h<vol;h++) {
        Fine f=fine(trig,n,h);
        Rect u[SLOTS]={0},j,p[SLOTS]={0},tmp,tmp2;
        for (int s=0;s<SLOTS;s++) for (int i=0;i<dirs;i++) for (int b=0;b<w;b++) {
            u[s][i][b]=read_i(mixed+2*(((h*SLOTS+s)*dirs+i)*w+b));
            if (!s) j[i][b]=neg_i(mul(f.d,u[0][i][b]));
        }
        if (!h) {
            for (int t=0;t<=count;t++) {
                const int32_t *ww=t?words+5*(t-1):0;
                if (t && ww[0]!=1) continue;
                int s=t?ww[1]:0;
                for (int i=0;i<dirs;i++) {
                    for (int k=0;k<dirs;k++) write_block(out,t,order,i,k,elem(f,s,i,k,dirs));
                    for (int k=0;k<w;k++) {
                        write_block(out,t,order,i,dirs+k,u[s][i][k]);
                        write_block(out,t,order,dirs+k,i,s==4?neg_i(u[s][i][k]):u[s][i][k]);
                    }
                }
            }
            if (dirs==4) corr[0][w-1][w-1]=exact(1);
            continue;
        }
        gram_add(corr[0],u[0],j,dirs,w,1);
        for (int s=1;s<SLOTS;s++) {
            act(f,s,j,p[s],dirs,w);
            for (int i=0;i<dirs;i++) for (int k=0;k<w;k++) p[s][i][k]=add(p[s][i][k],u[s][i][k]);
        }
        if (dirs==4) {
            pure[0]=add(pure[0],scale_i(f.d,-4));
            I a=mul(f.d,f.spin);
            pure[1]=add(pure[1],scale_i(mul(a,a),-2));
        }
        I b=mul(mul(f.d,f.x),mul(f.d,f.y));
        pure[3]=add(pure[3],scale_i(mul(b,b),dirs));
        for (int t=1;t<=count;t++) {
            const int32_t *ww=words+5*(t-1);
            int len=ww[0],s=ww[1];
            if (len<1||len>4||s<1||s>=SLOTS) return 4;
            int sign=s==4?-1:1;
            if (len==1) {
                gram_add(corr[t],j,p[s],dirs,w,1);
                gram_add(corr[t],u[s],j,dirs,w,sign);
            } else {
                int end=ww[len];
                if (end<1 || end>=SLOTS) return 4;
                scaled(f,p[end],tmp,dirs,w);
                for (int pos=len-1;pos>=2;pos--) {
                    int slot=ww[pos];
                    if (slot<1||slot>=SLOTS) return 4;
                    act(f,slot,tmp,tmp2,dirs,w);
                    scaled(f,tmp2,tmp,dirs,w);
                }
                gram_add(corr[t],p[s],tmp,dirs,w,sign);
            }
        }
        if (fault) return fault;
    }
    for (int t=0;t<=count;t++) for (int i=0;i<w;i++) for (int j=0;j<w;j++)
        write_block(out,t,order,dirs+i,dirs+j,corr[t][i][j]);
    for (int t=0;t<5;t++) put_i(uncut+2*t,pure[t]);
    return fault;
}
