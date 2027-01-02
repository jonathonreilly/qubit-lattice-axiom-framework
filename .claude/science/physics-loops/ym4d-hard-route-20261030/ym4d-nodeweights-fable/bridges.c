// Irreducible bridges on the selected-link graph G (rows 2116/2118), on the cover Z^4.
// Build: cc -O2 -o bridges bridges.c     Run: ./bridges N haxis type_lo type_hi
// Node: positive link (z, i) with colour in {0,1}. Height h = doubled midpoint coordinate
// D_haxis = 2 z_haxis + [i == haxis].
// Bridge: self-avoiding walk w_0..w_n, n >= 1, with h(w_0) < h(w_i) <= h(w_n) for 1 <= i <= n.
// Cut index j (0 < j < n): h(w_i) <= h(w_j) for i <= j and h(w_i) > h(w_j) for i > j.
// Irreducible bridge: a bridge with no cut index.
// Output per start type: counts lambda_n by end type (irreducible bridges), b_n (all bridges), and the number
// of self-avoiding walks that stay above the start height, n = 1..N. Integers only.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
static int N, HAX, R, S;
static const int Jm[4] = {0, 2, 3, 1};
static int colour(const int *z, int i) {
    int c = i;
    for (int j = 0; j < 4; j++) if (z[j] & 1) c ^= Jm[i ^ j];
    return c;
}
// neighbour table: type = parity(4 bits)*4 + axis ; 6 neighbours (dz[4], axis)
static int nbdz[64][6][4], nbax[64][6], sel[64];
static void build(void) {
    for (int a = 0; a < 16; a++) for (int i = 0; i < 4; i++) {
        int z[4]; for (int k = 0; k < 4; k++) z[k] = (a >> k) & 1;
        int t = a * 4 + i;
        sel[t] = colour(z, i) < 2;
        if (!sel[t]) continue;
        int cnt = 0;
        for (int j = 0; j < 4; j++) { if (j == i) continue;
            for (int s = 0; s < 2; s++) {
                int b[4]; memcpy(b, z, sizeof b); if (s) b[j] -= 1;
                // links of the plaquette based at b in the plane (i, j)
                int L[4][5];
                for (int q = 0; q < 4; q++) memcpy(L[q], b, 4 * sizeof(int));
                L[0][4] = i; L[1][4] = j; L[2][i] += 1; L[2][4] = j; L[3][j] += 1; L[3][4] = i;
                int found = 0, mask = 0;
                for (int q = 0; q < 4; q++) {
                    int c = colour(L[q], L[q][4]); mask |= 1 << c;
                    int same = (L[q][4] == i); for (int k = 0; k < 4; k++) same = same && L[q][k] == z[k];
                    if (c < 2 && !same) { for (int k = 0; k < 4; k++) nbdz[t][cnt][k] = L[q][k] - z[k]; nbax[t][cnt] = L[q][4]; found++; }
                }
                if (mask != 15 || found != 1) { fprintf(stderr, "colouring failure\n"); exit(1); }
                cnt++;
            } }
        if (cnt != 6) { fprintf(stderr, "degree failure\n"); exit(1); }
    }
}
static unsigned char *vis;
static unsigned long long lam[MAXN + 1][64], br[MAXN + 1], saw[MAXN + 1];
static int candh[MAXN + 2];
static inline long idx(const int *z, int i) {
    return ((((long)(z[0] + R) * S + (z[1] + R)) * S + (z[2] + R)) * S + (z[3] + R)) * 4 + i;
}
static int h0;
// z, i: current node at depth n (n >= 1); M: weak maximum of heights of w_1..w_n; nc: number of alive cut candidates
static void dfs(int *z, int i, int n, int M, int nc) {
    if (n == N) return;
    int t = ((z[0] & 1) | ((z[1] & 1) << 1) | ((z[2] & 1) << 2) | ((z[3] & 1) << 3)) * 4 + i;
    for (int q = 0; q < 6; q++) {
        int w[4]; for (int k = 0; k < 4; k++) w[k] = z[k] + nbdz[t][q][k];
        int ax = nbax[t][q];
        int h = 2 * w[HAX] + (ax == HAX);
        if (h <= h0) continue;
        long id = idx(w, ax);
        if (vis[id]) continue;
        saw[n + 1]++;
        int c = nc;
        while (c > 0 && candh[c - 1] >= h) c--;
        int M2 = M, saved = candh[c], c2 = c;
        if (h >= M) { br[n + 1]++; if (c == 0) { int t2 = ((w[0] & 1) | ((w[1] & 1) << 1) | ((w[2] & 1) << 2) | ((w[3] & 1) << 3)) * 4 + ax; lam[n + 1][t2]++; } candh[c] = h; c2 = c + 1; M2 = h; }
        vis[id] = 1;
        dfs(w, ax, n + 1, M2, c2);
        vis[id] = 0;
        candh[c] = saved;
    }
}
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: bridges N haxis type_lo type_hi\n"); return 1; }
    N = atoi(argv[1]); HAX = atoi(argv[2]); int lo = atoi(argv[3]), hi = atoi(argv[4]);
    if (N > MAXN) return 1;
    R = N + 2; S = 2 * R + 1;
    build();
    vis = calloc((size_t)S * S * S * S * 4, 1);
    if (!vis) return 1;
    for (int t = lo; t <= hi && t < 64; t++) {
        if (!sel[t]) continue;
        int z[4]; for (int k = 0; k < 4; k++) z[k] = ((t / 4) >> k) & 1;
        int i = t % 4;
        memset(lam, 0, sizeof lam); memset(br, 0, sizeof br); memset(saw, 0, sizeof saw);
        h0 = 2 * z[HAX] + (i == HAX);
        vis[idx(z, i)] = 1;
        // depth 0: the start is not a candidate; M = minus infinity
        dfs(z, i, 0, -1000000, 0);
        vis[idx(z, i)] = 0;
        printf("type %d haxis %d N %d\n", t, HAX, N);
        for (int t2 = 0; t2 < 64; t2++) { if (!sel[t2]) continue; int any = 0; for (int n = 1; n <= N; n++) any |= lam[n][t2] != 0; if (!any) continue;
            printf("lambda %d", t2); for (int n = 1; n <= N; n++) printf(" %llu", lam[n][t2]); printf("\n"); }
        printf("bridges"); for (int n = 1; n <= N; n++) printf(" %llu", br[n]); printf("\n");
        printf("above"); for (int n = 1; n <= N; n++) printf(" %llu", saw[n]); printf("\n");
        fflush(stdout);
    }
    return 0;
}
