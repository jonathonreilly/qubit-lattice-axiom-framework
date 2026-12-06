/* High-alias moments of the rooted covariant Laplacian at one real node.
   Trigonometric inputs have component error <= one unit. Error bounds for
   each output slot are added by the Python driver before any trace. */
#include <stdint.h>
#include <limits.h>

typedef __int128 wide;
static const int64_t unit = INT64_C(1) << 46;
static const int ix[6] = {0,0,0,1,1,2}, iy[6] = {1,2,3,2,3,3};

static int64_t times(int64_t a, int64_t b) {
    wide t=(wide)a*b;
    return (int64_t)((t-(t & (unit-1)))/unit);
}

int ghost_moments(int n, int period, const int32_t point[4],
                  const int64_t *angles, int64_t output[35]) {
    if ((n!=3 && n!=9) || period%n || period<2*n) return 1;
    const int stride=period/n;
    wide sums[35]={0};
    int64_t x[4][9], sine[4][9];
    for (int i=0;i<4;++i) {
        if (point[i]<=0 || 2*point[i]>=stride) return 1;
        for (int a=0;a<n;++a) {
            int q=(point[i]+a*stride)%period;
            x[i][a]=angles[2*q];
            sine[i][a]=angles[2*q+1];
        }
    }
    for (int a=0;a<n;++a) for (int b=0;b<n;++b) {
        int64_t xab=x[0][a]+x[1][b];
        for (int c=0;c<n;++c) for (int e=0;e<n;++e) {
            if (!(a|b|c|e)) continue;
            int digit[4]={a,b,c,e};
            int64_t mass=xab+x[2][c]+x[3][e];
            if (mass<=unit/10) return 2;
            int64_t d=(int64_t)(((wide)unit*unit)/mass);
            int64_t w[4], square[4], dw[4];
            sums[0]+=d;
            for(int i=0;i<4;++i) {
                w[i]=times(d,sine[i][digit[i]]);
                square[i]=times(w[i],w[i]);
                dw[i]=times(d,w[i]);
                sums[1+i]+=dw[i];
            }
            for(int t=0;t<6;++t) {
                int i=ix[t], j=iy[t], off=5+5*t;
                int64_t both=times(square[i],square[j]);
                sums[off]+=both;
                sums[off+1]+=times(d,times(w[i],w[j]));
                sums[off+2]+=times(d,times(square[i],w[j]));
                sums[off+3]+=times(d,times(square[j],w[i]));
                sums[off+4]+=times(d,both);
            }
        }
    }
    for(int i=0;i<35;++i) {
        if(sums[i]>INT64_MAX || sums[i]<INT64_MIN) return 3;
        output[i]=(int64_t)sums[i];
    }
    return 0;
}
