/* Integer-only dyadic inverse candidate. The caller checks its residual. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 wide;
static const int64_t scale = INT64_C(1) << 30;
static const int64_t cap = INT64_C(1) << 46;

static int outside(wide value) { return value <= -cap || value >= cap; }

int inverse_candidate(int n, const int64_t *ar, const int64_t *ai,
                      int64_t *pr, int64_t *pi) {
    if (n < 1 || n > 248) return 1;
    int stride = 2*n;
    int64_t *r = calloc((size_t)n*stride, sizeof(*r));
    int64_t *s = calloc((size_t)n*stride, sizeof(*s));
    int status = 0;
    if (!r || !s) { status = 2; goto done; }
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (outside(ar[i*n+j]) || outside(ai[i*n+j])) { status = 3; goto done; }
            r[i*stride+j] = ar[i*n+j];
            s[i*stride+j] = ai[i*n+j];
        }
        r[i*stride+n+i] = scale;
    }
    for (int k = 0; k < n; ++k) {
        int pivot = k;
        wide best = 0;
        for (int i = k; i < n; ++i) {
            int64_t a = r[i*stride+k], b = s[i*stride+k];
            wide size = (wide)a*a + (wide)b*b;
            if (size > best) { best = size; pivot = i; }
        }
        if (!best) { status = 4; goto done; }
        for (int j = k; j < stride; ++j) {
            int left = k*stride+j, right = pivot*stride+j;
            int64_t tmp = r[left]; r[left] = r[right]; r[right] = tmp;
            tmp = s[left]; s[left] = s[right]; s[right] = tmp;
        }
        int64_t a = r[k*stride+k], b = s[k*stride+k];
        for (int j = k+1; j < stride; ++j) {
            int pos = k*stride+j;
            int64_t x = r[pos], y = s[pos];
            wide u = ((wide)x*a+(wide)y*b)*scale/best;
            wide v = ((wide)y*a-(wide)x*b)*scale/best;
            if (outside(u) || outside(v)) { status = 5; goto done; }
            r[pos] = (int64_t)u; s[pos] = (int64_t)v;
        }
        r[k*stride+k] = scale; s[k*stride+k] = 0;
        for (int i = 0; i < n; ++i) {
            if (i == k) continue;
            int64_t x = r[i*stride+k], y = s[i*stride+k];
            if (!x && !y) continue;
            for (int j = k+1; j < stride; ++j) {
                int src = k*stride+j, dest = i*stride+j;
                wide u = r[dest]-((wide)x*r[src]-(wide)y*s[src])/scale;
                wide v = s[dest]-((wide)y*r[src]+(wide)x*s[src])/scale;
                if (outside(u) || outside(v)) { status = 6; goto done; }
                r[dest] = (int64_t)u; s[dest] = (int64_t)v;
            }
            r[i*stride+k] = 0; s[i*stride+k] = 0;
        }
    }
    for (int i = 0; i < n; ++i) {
        memcpy(pr+i*n, r+i*stride+n, (size_t)n*sizeof(*pr));
        memcpy(pi+i*n, s+i*stride+n, (size_t)n*sizeof(*pi));
    }
done:
    free(r); free(s); return status;
}

/* Exact nonnegative integer dot products. The caller enforces
   k <= 248 and every digit below 2^26. The sum is below 2^60. */
int dot26(int m, int k, int n, const int32_t *a, const int32_t *bt,
          int64_t *out) {
    if (m < 1 || k < 1 || n < 1 || m > 248 || k > 248 || n > 248)
        return 1;
    for (int i = 0; i < m; ++i) {
        const int32_t *row = a + i*k;
        for (int j = 0; j < n; ++j) {
            const int32_t *col = bt + j*k;
            int64_t sum = 0;
            for (int h = 0; h < k; ++h)
                sum += (int64_t)row[h]*col[h];
            out[i*n+j] = sum;
        }
    }
    return 0;
}

/* Max row/column sum bound of the complex residual I-(A/Q)(B/Q),
   returned in upward units of 1/Q, with Q=2^30. */
int residual_bound(int n, const int64_t *ar, const int64_t *ai,
                   const int64_t *br, const int64_t *bi, int64_t *out) {
    if (n < 1 || n > 248) return 1;
    for (int h = 0; h < n*n; ++h)
        if (outside(ar[h]) || outside(ai[h]) ||
            outside(br[h]) || outside(bi[h])) return 2;
    wide col[248] = {0}, best = 0;
    for (int i = 0; i < n; ++i) {
        wide r[248] = {0}, s[248] = {0}, row = 0;
        r[i] = -(wide)scale*scale;
        for (int k = 0; k < n; ++k) {
            int64_t a = ar[i*n+k], b = ai[i*n+k];
            if (!a && !b) continue;
            for (int j = 0; j < n; ++j) {
                int64_t c = br[k*n+j], d = bi[k*n+j];
                r[j] += (wide)a*c-(wide)b*d;
                s[j] += (wide)a*d+(wide)b*c;
            }
        }
        for (int j = 0; j < n; ++j) {
            wide v = (r[j] < 0 ? -r[j] : r[j]) + (s[j] < 0 ? -s[j] : s[j]);
            row += v;
            col[j] += v;
        }
        if (row > best) best = row;
    }
    for (int j = 0; j < n; ++j)
        if (col[j] > best) best = col[j];
    wide bound = (best+scale-1)/scale;
    if (bound >= ((wide)1 << 62)) return 3;
    *out = (int64_t)bound;
    return 0;
}

/* Thin right-hand-side proposals. Acceptance uses the exact Laurent
   residual and the analytic inverse bound. All entries are capped. */
static int complex_ratio(int64_t x, int64_t y, int64_t a, int64_t b,
                         int64_t *real, int64_t *imag) {
    wide den = (wide)a*a+(wide)b*b;
    if (!den) return 1;
    wide u = ((wide)x*a+(wide)y*b)*scale/den;
    wide v = ((wide)y*a-(wide)x*b)*scale/den;
    if (outside(u) || outside(v)) return 1;
    *real = (int64_t)u;
    *imag = (int64_t)v;
    return 0;
}

int lu_candidate(int n, int64_t *r, int64_t *s, int32_t *piv) {
    if (n < 1 || n > 248) return 1;
    for (int p = 0; p < n*n; ++p)
        if (outside(r[p]) || outside(s[p])) return 2;
    for (int k = 0; k < n; ++k) {
        int pivot = k;
        wide best = 0;
        for (int i = k; i < n; ++i) {
            int p = i*n+k;
            wide val = (wide)r[p]*r[p]+(wide)s[p]*s[p];
            if (val > best) { best = val; pivot = i; }
        }
        if (!best) return 3;
        piv[k] = pivot;
        if (pivot != k) {
            for (int j = 0; j < n; ++j) {
                int left = k*n+j, right = pivot*n+j;
                int64_t a = r[left], b = s[left];
                r[left] = r[right]; r[right] = a;
                s[left] = s[right]; s[right] = b;
            }
        }
        for (int i = k+1; i < n; ++i) {
            int p = i*n+k;
            if (!r[p] && !s[p]) continue;
            int64_t a, b;
            if (complex_ratio(r[p], s[p], r[k*n+k], s[k*n+k], &a, &b))
                return 4;
            r[p] = a; s[p] = b;
            for (int j = k+1; j < n; ++j) {
                int q = i*n+j, h = k*n+j;
                wide u = r[q]-((wide)a*r[h]-(wide)b*s[h])/scale;
                wide v = s[q]-((wide)b*r[h]+(wide)a*s[h])/scale;
                if (outside(u) || outside(v)) return 5;
                r[q] = (int64_t)u; s[q] = (int64_t)v;
            }
        }
    }
    return 0;
}

int thin_solve(int n, int m, const int64_t *lr, const int64_t *li,
               const int32_t *piv, int64_t *r, int64_t *s) {
    if (n < 1 || n > 248 || m < 1 || m > 4) return 1;
    for (int p = 0; p < n*m; ++p)
        if (outside(r[p]) || outside(s[p])) return 2;
    for (int k = 0; k < n; ++k) {
        if (piv[k] < k || piv[k] >= n) return 3;
        if (piv[k] == k) continue;
        for (int j = 0; j < m; ++j) {
            int p = k*m+j, q = piv[k]*m+j;
            int64_t a = r[p], b = s[p];
            r[p] = r[q]; r[q] = a;
            s[p] = s[q]; s[q] = b;
        }
    }
    for (int phase = 0; phase < 2; ++phase) {
        for (int idx = 0; idx < n; ++idx) {
            int i = phase ? n-1-idx : idx;
            int first = phase ? i+1 : 0, last = phase ? n : i;
            for (int j = 0; j < m; ++j) {
                wide re = 0, im = 0;
                for (int k = first; k < last; ++k) {
                    int64_t a = lr[i*n+k], b = li[i*n+k];
                    int64_t u = r[k*m+j], v = s[k*m+j];
                    re += (wide)a*u-(wide)b*v;
                    im += (wide)a*v+(wide)b*u;
                }
                int p = i*m+j;
                wide u = r[p]-re/scale, v = s[p]-im/scale;
                if (outside(u) || outside(v)) return 4;
                r[p] = (int64_t)u; s[p] = (int64_t)v;
                if (phase && complex_ratio(r[p], s[p], lr[i*n+i], li[i*n+i],
                                           r+p, s+p)) return 5;
            }
        }
    }
    return 0;
}

/* Exact 138-bit-scaled sparse complex products on at most four columns.
   Operands have three signed base-2^52 limbs. The two lower limbs use
   nonnegative digits. With at most 248 entries in a row, a convolution
   coefficient fits in signed 117 bits including the complex addition. */
static const int64_t radix52 = INT64_C(1) << 52;

static int save138(wide coeff[5], int64_t out[3]) {
    const wide mask = (wide)radix52-1;
    for (int h = 0; h < 4; ++h) {
        wide low = coeff[h] & mask;
        coeff[h+1] += (coeff[h]-low)/radix52;
        coeff[h] = low;
    }
    const wide low34 = ((wide)1 << 34)-1;
    wide top = (coeff[4]-(coeff[4] & low34))/((wide)1 << 34);
    if (top <= -radix52 || top >= radix52) return 1;
    out[0] = (int64_t)((coeff[2] >> 34) | ((coeff[3] & low34) << 18));
    out[1] = (int64_t)((coeff[3] >> 34) | ((coeff[4] & low34) << 18));
    out[2] = (int64_t)top;
    return 0;
}

int sparse138(int n, int m, int nz, const int32_t *rows, const int32_t *cols,
              const int64_t *a, const int64_t *b, int64_t *out) {
    if (n < 1 || n > 248 || m < 1 || m > 4 || nz < 0 || nz > n*n ||
        rows[0] || rows[n] != nz) return 1;
    for (int i = 0; i < n; ++i) {
        if (rows[i] < 0 || rows[i+1] < rows[i] || rows[i+1] > nz ||
            rows[i+1]-rows[i] > n) return 2;
        wide r[4][5] = {{0}}, im[4][5] = {{0}};
        for (int e = rows[i]; e < rows[i+1]; ++e) {
            int col = cols[e];
            if (col < 0 || col >= n) return 3;
            const int64_t *aa = a+6*e;
            const int64_t *bb = b+6*m*col;
            for (int h = 0; h < 3; ++h) {
                int64_t u = aa[h], v = aa[h+3];
                if (!u && !v) continue;
                for (int j = 0; j < m; ++j) {
                    const int64_t *right = bb+6*j;
                    for (int l = 0; l < 3; ++l) {
                        int64_t x = right[l], y = right[l+3];
                        r[j][h+l] += (wide)u*x-(wide)v*y;
                        im[j][h+l] += (wide)u*y+(wide)v*x;
                    }
                }
            }
        }
        for (int j = 0; j < m; ++j) {
            int64_t *z = out+6*(i*m+j);
            if (save138(r[j], z) || save138(im[j], z+3)) return 4;
        }
    }
    return 0;
}
