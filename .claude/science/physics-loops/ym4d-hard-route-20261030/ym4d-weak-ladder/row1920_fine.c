/* Charged fine paired vertex, averaged over the twelve ordered planes.
   Build with -ffp-model=strict -ffp-contract=off. Binary64 intervals
   store real endpoints. All elementary operations round toward +infinity.
   Negating an upper-rounded negative gives a lower-rounded positive. */
#include <float.h>
#include <fenv.h>
#include <math.h>
#include <stdint.h>

#pragma STDC FENV_ACCESS ON
#pragma STDC FP_CONTRACT OFF

typedef struct { double lo, hi; } Box;
static Box point(double x) { return (Box){x,x}; }
static Box neg(Box a) { return (Box){-a.hi,-a.lo}; }
static Box plus(Box a, Box b) { return (Box){-((-a.lo)-b.lo),a.hi+b.hi}; }
static Box sub(Box a, Box b) { return plus(a,neg(b)); }
static Box times(Box a, Box b) {
    if (a.lo >= 0.0) {
        if (b.lo >= 0.0) return (Box){-((-a.lo)*b.lo),a.hi*b.hi};
        if (b.hi <= 0.0) return (Box){-((-a.hi)*b.lo),a.lo*b.hi};
        return (Box){-((-a.hi)*b.lo),a.hi*b.hi};
    }
    if (a.hi <= 0.0) return neg(times(neg(a),b));
    if (b.lo >= 0.0) return (Box){-((-a.lo)*b.hi),a.hi*b.hi};
    if (b.hi <= 0.0) return (Box){-((-a.hi)*b.lo),a.lo*b.lo};
    double left=(-a.lo)*b.hi, right=(-a.hi)*b.lo;
    double top=a.hi*b.hi, bottom=a.lo*b.lo;
    return (Box){-fmax(left,right),fmax(top,bottom)};
}
static Box square(Box a) {
    if (a.lo >= 0.0 || a.hi <= 0.0) return times(a,a);
    return (Box){0.0,fmax(a.lo*a.lo,a.hi*a.hi)};
}
static Box reciprocal(Box a) {
    if (!(a.lo > 0.0)) return (Box){NAN,NAN};
    return (Box){-(-1.0/a.hi),1.0/a.lo};
}
static Box divide(Box a, Box b) { return times(a,reciprocal(b)); }
static Box by(Box a, int n) {
    return (Box){-((-a.lo)/(double)n),a.hi/(double)n};
}
static Box times_int(Box a, int n) { return times(a,point(n)); }

static Box order_integral(Box a, Box b, Box c) {
    /* Integral_0^1 (1-t*a/3)(1-t*b/3)(1-t*c/3) dt. */
    Box ab=times(a,b), sum=plus(a,b);
    Box result=sub(point(1),by(plus(sum,c),6));
    result=plus(result,by(plus(ab,times(sum,c)),27));
    return sub(result,by(times(ab,c),108));
}

typedef struct { Box x, y, width3, width, segment2, invx; } Digit;
static int evaluate(int n, int period, const int32_t k[4],
                    const int64_t *x_table, double out[2]) {
    if ((n != 3 && n != 9) || period <= 0 || period % n != 0) return 1;
    const int count=n*n*n*n;
    const double scale=0x1p-46;
    Digit digit[4][9];
    Box orders[4][2][729];
    for (int i=0;i<4;i++) {
        if (k[i] < 0 || k[i] >= period/n) return 1;
        for (int u=0;u<n;u++) {
            int j=k[i]+u*(period/n);
            int64_t m=x_table[j];
            if (m<0 || m>(INT64_C(4)<<46)) return 1;
            /* m +/- 1 fits exactly in binary64. */
            Box x={(double)(m-1)*scale,(double)(m+1)*scale};
            if (x.lo<=0.0) return 2;
            Box h=sub(point(3),x), h2=square(h), y=times(x,h2);
            Box w=by(h,3);
            digit[i][u]=(Digit){x,y,w,n==3?w:times(w,sub(point(1),by(y,3))),
                                h2,reciprocal(x)};
        }
    }
    for (int i=0;i<4;i++) {
        int j=(i+1)%4, k1=(i+2)%4, l=(i+3)%4;
        for (int a=0;a<n;a++) for (int b=0;b<n;b++) for (int c=0;c<n;c++) {
            int idx=(a*n+b)*n+c;
            orders[i][0][idx]=order_integral(digit[j][a].x,digit[k1][b].x,digit[l][c].x);
            if (n==9)
                orders[i][1][idx]=order_integral(digit[j][a].y,digit[k1][b].y,digit[l][c].y);
        }
    }
    Box D[4]={{0}}, P[4]={{0}}, L[4]={{0}}, M[4]={{0}};
    Box mass=point(0), h0=point(0), area=point(0), V=point(0);
    for (int a=0;a<n;a++) for (int b=0;b<n;b++)
    for (int c=0;c<n;c++) for (int d=0;d<n;d++) {
        int idx[4]={a,b,c,d};
        const Digit *f[4]={&digit[0][a],&digit[1][b],&digit[2][c],&digit[3][d]};
        Box eig=plus(plus(f[0]->x,f[1]->x),plus(f[2]->x,f[3]->x));
        Box omega=times(times(f[0]->width,f[1]->width),times(f[2]->width,f[3]->width));
        Box omega3=times(times(f[0]->width3,f[1]->width3),times(f[2]->width3,f[3]->width3));
        Box inv=reciprocal(eig), inv2=square(inv);
        Box om_inv=times(omega,inv), om2_inv=times(omega,om_inv);
        mass=plus(mass,inv);
        for (int i=0;i<4;i++) {
            int ix=(idx[(i+1)%4]*n+idx[(i+2)%4])*n+idx[(i+3)%4];
            Box t=orders[i][0][ix];
            if (n==9) t=plus(t,times(times(f[i]->segment2,omega3),orders[i][1][ix]));
            t=by(t,3);
            Box e=by(plus(sub(point(18),eig),f[i]->x),12);
            Box weighted=times(e,inv), flatten=times(om2_inv,f[i]->invx);
            D[i]=plus(D[i],flatten);
            P[i]=plus(P[i],times(om_inv,t));
            L[i]=plus(L[i],times(weighted,flatten));
            M[i]=plus(M[i],times(weighted,om_inv));
            Box xt=times(f[i]->x,t), e2=times(e,inv2);
            h0=plus(h0,times(inv,times(xt,t)));
            area=plus(area,times(e2,xt));
            V=plus(V,times(e2,f[i]->x));
        }
    }
    mass=by(mass,count); h0=by(h0,count); area=by(area,count); V=by(V,count);
    Box ID[4], G=point(0), avg=point(0);
    for (int i=0;i<4;i++) {
        ID[i]=reciprocal(by(D[i],count)); P[i]=by(P[i],count);
        L[i]=by(L[i],count); M[i]=by(M[i],count);
        G=plus(G,ID[i]); avg=plus(avg,times(ID[i],P[i]));
    }
    Box mg=reciprocal(G);
    avg=times(avg,mg);
    Box mu=plus(mg,plus(h0,times_int(avg,2)));
    Box correction=point(0), cross=area;
    for (int i=0;i<4;i++) {
        Box base=times(ID[i],mg), diff=sub(P[i],avg);
        Box h=sub(base,times(ID[i],diff));
        mu=sub(mu,times(ID[i],square(diff)));
        cross=plus(cross,times(h,M[i]));
        correction=sub(correction,times(L[i],times(ID[i],sub(point(1),base))));
    }
    correction=sub(correction,divide(times_int(cross,2),mass));
    correction=plus(correction,divide(times(mu,V),square(mass)));
    Box result=plus(sub(times_int(mass,6),point(0.25)),by(correction,count));
    if (!isfinite(result.lo) || !isfinite(result.hi) || result.lo>result.hi) return 3;
    out[0]=result.lo; out[1]=result.hi;
    return 0;
}

int fine_pair(int n, int period, const int32_t k[4], const int64_t *table, double out[2]) {
    if (FLT_RADIX != 2 || DBL_MANT_DIG != 53) return 4;
    int mode=fegetround();
    if (mode<0 || fesetround(FE_UPWARD)!=0) return 4;
    int status=evaluate(n,period,k,table,out);
    if (fesetround(mode)!=0) return 4;
    return status;
}
