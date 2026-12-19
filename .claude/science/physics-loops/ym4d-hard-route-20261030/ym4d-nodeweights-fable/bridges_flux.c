// GUIDE program. Self-avoiding walks and bridges on G with the sector-1 phase of the constant-flux exterior
// of row 2130 (table from gen_flux_table.py). Build: cc -O2 -o bridges_flux bridges_flux.c
// Run: ./bridges_flux N type       Height: doubled midpoint coordinate of axis 0, as in bridges.c.
// Output: for each length n, the number of walks by net phase k (units of t), for (a) all self-avoiding walks
// from the start, (b) bridges, (c) irreducible bridges by end type.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "flux_table.h"
#define MAXN 24
#define KO 24
static int N, R, S;
static unsigned char *vis;
static unsigned long long sawk[MAXN + 1][2 * KO + 1], brk[MAXN + 1][2 * KO + 1], lamk[MAXN + 1][64][2 * KO + 1];
static int candh[MAXN + 2];
static int h0;
static inline long idx(const int *z, int i) {
    return ((((long)(z[0] + R) * S + (z[1] + R)) * S + (z[2] + R)) * S + (z[3] + R)) * 4 + i;
}
static inline int typ(const int *z, int i) { return ((z[0] & 1) | ((z[1] & 1) << 1) | ((z[2] & 1) << 2) | ((z[3] & 1) << 3)) * 4 + i; }
// above: 1 while every node after the start is above the start height
static void dfs(int *z, int i, int n, int M, int nc, int k, int above) {
    if (n == N) return;
    int t = typ(z, i);
    for (int q = 0; q < 6; q++) {
        int w[4]; for (int c = 0; c < 4; c++) w[c] = z[c] + NB[t][q][c];
        int ax = NB[t][q][4], k2 = k + NB[t][q][5];
        long id = idx(w, ax);
        if (vis[id]) continue;
        int h = 2 * w[0] + (ax == 0);
        sawk[n + 1][k2 + KO]++;
        int ab = above && h > h0;
        int c = nc, saved = 0, c2 = nc, M2 = M;
        if (ab) {
            while (c > 0 && candh[c - 1] >= h) c--;
            saved = candh[c]; c2 = c;
            if (h >= M) { brk[n + 1][k2 + KO]++; if (c == 0) lamk[n + 1][typ(w, ax)][k2 + KO]++; candh[c] = h; c2 = c + 1; M2 = h; }
        }
        vis[id] = 1;
        dfs(w, ax, n + 1, M2, c2, k2, ab);
        vis[id] = 0;
        if (ab) candh[c] = saved;
    }
}
int main(int argc, char **argv) {
    if (argc < 3) return 1;
    N = atoi(argv[1]); int t = atoi(argv[2]);
    if (N > MAXN || !SEL[t]) return 1;
    R = N + 2; S = 2 * R + 1;
    vis = calloc((size_t)S * S * S * S * 4, 1);
    int z[4]; for (int c = 0; c < 4; c++) z[c] = ((t / 4) >> c) & 1;
    int i = t % 4;
    h0 = 2 * z[0] + (i == 0);
    vis[idx(z, i)] = 1;
    dfs(z, i, 0, -1000000, 0, 0, 1);
    for (int n = 1; n <= N; n++) for (int k = -KO; k <= KO; k++) {
        if (sawk[n][k + KO]) printf("saw %d %d %d %llu\n", t, n, k, sawk[n][k + KO]);
        if (brk[n][k + KO]) printf("bridge %d %d %d %llu\n", t, n, k, brk[n][k + KO]);
        for (int e = 0; e < 64; e++) if (lamk[n][e][k + KO]) printf("lambda %d %d %d %d %llu\n", t, e, n, k, lamk[n][e][k + KO]);
    }
    return 0;
}
