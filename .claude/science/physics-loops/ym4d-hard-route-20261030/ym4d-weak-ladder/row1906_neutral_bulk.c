/* Scalar, outward integer intervals for row 1902 (3)-(4).
   The incoming table encloses 2-2*cos at the quadrature roots. */
#include <stdint.h>

typedef __int128 wide;
typedef struct { int64_t lo, hi; } interval;
static const int64_t unit = INT64_C(1) << 42;
static const int64_t cap = INT64_C(1) << 61;
static int failed;

static interval pair(wide lo, wide hi) {
    if (lo < -cap || hi > cap || lo > hi) {
        failed = 1;
        return (interval){0, 0};
    }
    return (interval){(int64_t)lo, (int64_t)hi};
}
static interval integer(int n) { return pair((wide)n*unit, (wide)n*unit); }
static interval add(interval a, interval b) { return pair((wide)a.lo+b.lo, (wide)a.hi+b.hi); }
static interval sub(interval a, interval b) { return pair((wide)a.lo-b.hi, (wide)a.hi-b.lo); }
static wide small(wide a, wide b) { return a < b ? a : b; }
static wide large(wide a, wide b) { return a > b ? a : b; }
static wide floor_div(wide a, wide b) { return a >= 0 ? a/b : -((-a+b-1)/b); }
static wide binary_floor(wide a) { return (a-(a & (unit-1)))/unit; }

static interval mul(interval a, interval b) {
    wide ll = (wide)a.lo*b.lo, hh = (wide)a.hi*b.hi;
    wide lo = ll, hi = hh;
    if (a.lo < 0 || b.lo < 0) {
        wide lh = (wide)a.lo*b.hi, hl = (wide)a.hi*b.lo;
        lo = small(small(ll, hh), small(hl, lh));
        hi = large(large(ll, hh), large(hl, lh));
    }
    return pair(binary_floor(lo), -binary_floor(-hi));
}
static interval scale(interval a, int n) {
    if (n >= 0) return pair((wide)a.lo*n, (wide)a.hi*n);
    return pair((wide)a.hi*n, (wide)a.lo*n);
}
static interval over(interval a, int n) {
    return pair(floor_div(a.lo, n), -floor_div(-a.hi, n));
}
static interval divide(interval a, interval b) {
    if (b.hi < 0) {
        a = scale(a, -1);
        b = scale(b, -1);
    }
    if (b.lo <= 0) { failed = 2; return integer(0); }
    wide lo = floor_div((wide)a.lo*unit, a.lo < 0 ? b.lo : b.hi);
    wide hi = -floor_div(-(wide)a.hi*unit, a.hi < 0 ? b.hi : b.lo);
    return pair(lo, hi);
}

typedef struct { interval x, H, window; } fine_digit;
typedef struct { interval y, Hn, rel, internal, straight; } stage_digit;
typedef struct { interval mass, flat; } alias_weight;
static const int left_pair[6] = {0,0,0,1,1,2};
static const int right_pair[6] = {1,2,3,2,3,3};
/* Complement of pair p is pair 5-p in this order. */

int neutral_value(int n, int period, const int32_t point[4],
                  const int64_t *table, int64_t *result) {
    if ((n != 3 && n != 9) || period < n || period % n) return 3;
    for (int i = 0; i < 4; ++i)
        if (point[i] < 0 || point[i] >= period) return 3;
    failed = 0;
    const int count = n*n*n*n, stride = period/n;
    const interval one = integer(1);
    fine_digit f[4][9];
    interval A[4], D[4] = {{0}}, v[4], G = integer(0);
    alias_weight weights[6561];
    for (int i = 0; i < 4; ++i) {
        int coarse = (n*point[i]) % period;
        A[i] = pair(table[2*coarse], table[2*coarse+1]);
        for (int u = 0; u < n; ++u) {
            int q = (point[i]+stride*u) % period;
            f[i][u].x = pair(table[2*q], table[2*q+1]);
            f[i][u].H = divide(A[i], f[i][u].x);
            f[i][u].window = over(f[i][u].H, n*n);
        }
    }
    for (int a = 0; a < n; ++a) for (int b = 0; b < n; ++b) {
        interval x01 = add(f[0][a].x, f[1][b].x);
        interval w01 = mul(f[0][a].window, f[1][b].window);
        for (int c = 0; c < n; ++c) for (int d = 0; d < n; ++d) {
            int idx = ((a*n+b)*n+c)*n+d, digit[4]={a,b,c,d};
            interval x = add(x01, add(f[2][c].x, f[3][d].x));
            interval w = mul(w01, mul(f[2][c].window, f[3][d].window));
            weights[idx].mass = divide(one, scale(x, count));
            weights[idx].flat = mul(weights[idx].mass, w);
            for (int i = 0; i < 4; ++i)
                D[i] = add(D[i], mul(weights[idx].flat, f[i][digit[i]].H));
        }
    }
    for (int i = 0; i < 4; ++i) {
        v[i] = divide(A[i], D[i]);
        G = add(G, v[i]);
    }
    for (int i = 0; i < 4; ++i) v[i] = divide(v[i], G);
    interval total = over(sub(one, over(one, count)), 4);
    for (int mesh = 1; mesh < n; mesh *= 3) {
        stage_digit s[4][9];
        int h=n/(3*mesh);
        for (int i=0; i<4; ++i) {
            interval vi = divide(sub(one, v[i]), D[i]);
            for (int u=0; u<n; ++u) {
                int q=(point[i]+stride*u) % period;
                int j=(mesh*q) % period, k=(3*mesh*q) % period;
                interval y = pair(table[2*j], table[2*j+1]);
                interval z = pair(table[2*k], table[2*k+1]);
                interval w = sub(one, over(y, 3));
                s[i][u].y = y;
                s[i][u].Hn = divide(y, f[i][u].x);
                s[i][u].rel = divide(sub(w, one), scale(w, 3));
                s[i][u].internal = mul(w, mul(over(s[i][u].Hn, mesh*mesh),
                                        over(divide(A[i],z),h*h)));
                s[i][u].straight = mul(vi, f[i][u].H);
            }
        }
        interval end_factor[6][9][9], poly[6][9][9];
        for (int t=0; t<6; ++t) {
            int i=left_pair[t], j=right_pair[t];
            interval vv = mul(v[i],v[j]);
            for (int a=0; a<n; ++a) for (int b=0; b<n; ++b) {
                interval x=s[i][a].y, y=s[j][b].y;
                end_factor[t][a][b]=mul(vv, add(s[i][a].Hn,s[j][b].Hn));
                poly[t][a][b]=add(sub(one,over(add(x,y),6)),over(mul(x,y),27));
            }
        }
        interval straight=integer(0), internal=integer(0);
        for (int a=0; a<n; ++a) for (int b=0; b<n; ++b) {
            interval r01=add(s[0][a].rel,s[1][b].rel);
            interval e01=mul(s[0][a].internal,s[1][b].internal);
            for (int c=0; c<n; ++c) for (int d=0; d<n; ++d) {
                int idx=((a*n+b)*n+c)*n+d, digit[4]={a,b,c,d};
                interval rsum=add(r01,add(s[2][c].rel,s[3][d].rel));
                interval es=mul(e01,mul(s[2][c].internal,s[3][d].internal));
                interval rs=integer(0), re=integer(0);
                for (int i=0;i<4;++i) {
                    stage_digit *t=s[i]+digit[i];
                    interval weighted=mul(weights[idx].flat,t->straight);
                    rs=add(rs,mul(weighted,sub(rsum,t->rel)));
                }
                for (int t=0;t<6;++t) {
                    int u=5-t, i=left_pair[t], j=right_pair[t];
                    int k=left_pair[u], l=right_pair[u];
                    re=add(re,mul(end_factor[t][digit[i]][digit[j]],
                                  poly[u][digit[k]][digit[l]]));
                }
                straight=add(straight,rs);
                internal=add(internal,mul(weights[idx].mass,mul(es,re)));
            }
        }
        interval term=sub(straight,over(mul(G,internal),9));
        total=add(total,over(scale(term,18*mesh*mesh*mesh*mesh),12*count));
    }
    if (failed) return failed;
    result[0]=total.lo;
    result[1]=total.hi;
    return 0;
}
