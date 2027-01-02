/* Exact inner products used by the row 1883 checker. */
#include <stdint.h>
#include <stddef.h>
#include <limits.h>

typedef __int128 wide;
typedef unsigned __int128 uwide;
#define DOT_CAP (INT64_C(1) << 54)
#define MAT_CAP (INT64_C(1) << 48)
#define VEC_CAP (INT64_C(1) << 59)
#define SCALE ((wide)1 << 36)

int exact_dot(int nr, int nc, const int64_t *x, const int64_t *y,
              int transpose_y, uint64_t halves[2]) {
    if (nr <= 0 || nc <= 0 || nr > 256 || nc > 256) return 1;
    wide sum = 0;
    for (int i = 0; i < nr; ++i) {
        for (int j = 0; j < nc; ++j) {
            int64_t a = x[(size_t)i*nc+j];
            int64_t b = transpose_y ? y[(size_t)j*nr+i] : y[(size_t)i*nc+j];
            if (a <= -DOT_CAP || a >= DOT_CAP || b <= -DOT_CAP || b >= DOT_CAP)
                return 2;
            sum += (wide)a*b;
        }
    }
    halves[0] = (uint64_t)(uwide)sum;
    halves[1] = (uint64_t)((uwide)sum >> 64);
    return 0;
}

/* Both parts of the sparse matrix use the same list of row entries. */
int exact_product(int n, int nz, const int32_t *rows, const int32_t *cols,
                  const int64_t *re, const int64_t *im, const int64_t *xr,
                  const int64_t *xi, int64_t *yr, int64_t *yi) {
    if (n <= 0 || n > 256 || nz < 0 || nz > n*n) return 1;
    if (rows[0] != 0 || rows[n] != nz) return 1;
    for (int t = 0; t < n*n; ++t) {
        if (xr[t] <= -VEC_CAP || xr[t] >= VEC_CAP ||
            xi[t] <= -VEC_CAP || xi[t] >= VEC_CAP) return 2;
    }
    for (int i = 0; i < n; ++i) {
        int first = rows[i], last = rows[i+1];
        if (first < 0 || last < first || last > nz || last-first > n) return 1;
        wide sr[256] = {0}, si[256] = {0};
        for (int t = first; t < last; ++t) {
            int col = cols[t];
            int64_t a = re[t], b = im[t];
            if (col < 0 || col >= n || a <= -MAT_CAP || a >= MAT_CAP ||
                b <= -MAT_CAP || b >= MAT_CAP) return 2;
            const int64_t *u = xr + n*col, *v = xi + n*col;
            if (b == 0) {
                if (a == 0) continue;
                for (int j = 0; j < n; ++j) {
                    sr[j] += (wide)a*u[j];
                    si[j] += (wide)a*v[j];
                }
            } else if (a == 0) {
                for (int j = 0; j < n; ++j) {
                    sr[j] -= (wide)b*v[j];
                    si[j] += (wide)b*u[j];
                }
            } else {
                for (int j = 0; j < n; ++j) {
                    sr[j] += (wide)a*u[j] - (wide)b*v[j];
                    si[j] += (wide)b*u[j] + (wide)a*v[j];
                }
            }
        }
        for (int j = 0; j < n; ++j) {
            /* C division truncates toward zero. Convert to floor explicitly. */
            wide a = sr[j]/SCALE - (sr[j]%SCALE < 0);
            wide b = si[j]/SCALE - (si[j]%SCALE < 0);
            if (a <= -VEC_CAP || a >= VEC_CAP || b <= -VEC_CAP || b >= VEC_CAP)
                return 3;
            yr[n*i+j] = (int64_t)a;
            yi[n*i+j] = (int64_t)b;
        }
    }
    return 0;
}
