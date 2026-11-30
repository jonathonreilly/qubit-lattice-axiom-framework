/* Independent enumeration for row 1917. Each far corner carries a graph
   on the four directions. The first plaquette on an incoming link is
   the edge to its highest-ranked neighbour. See the proof in the note.
   Build with cc -std=c11 -O2 -Wall -Wextra -pedantic. */
#include <errno.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>

enum { DIM = 4, EDGES = 6, GRAPHS = 64, ORDERS = 24, CORNERS = 16,
       CLASSES = 24, PATTERNS = 1 << CLASSES };

static int edge_number[DIM][DIM];
static int corners[CLASSES][4];
static int choices[GRAPHS][ORDERS];
static uint8_t best[PATTERNS];

static int build_incidence(void)
{
    int edge = 0;
    for (int i = 0; i < DIM; ++i) {
        for (int j = i + 1; j < DIM; ++j, ++edge) {
            edge_number[i][j] = edge_number[j][i] = edge;
            int count[4] = {0};
            for (int z = 0; z < CORNERS; ++z) {
                int transverse = 0;
                for (int d = 0; d < DIM; ++d) {
                    if (d != i && d != j)
                        transverse = 2 * transverse + ((z >> d) & 1);
                }
                int slot = count[transverse]++;
                if (slot >= 4) return 0;
                corners[4 * edge + transverse][slot] = z;
            }
            for (int p = 0; p < 4; ++p)
                if (count[p] != 4) return 0;
        }
    }
    return edge == EDGES;
}

static int graph_score(int graph, const int order[DIM])
{
    unsigned selected = 0;
    for (int vertex = 0; vertex < DIM; ++vertex) {
        for (int r = 0; r < DIM; ++r) {
            int other = order[r];
            if (other == vertex) continue;
            unsigned edge = 1u << edge_number[vertex][other];
            if (graph & edge) {
                selected |= edge;
                break;
            }
        }
    }
    return __builtin_popcount(selected);
}

static int build_orders(int depth, int used, int order[DIM], int index)
{
    if (depth == DIM) {
        for (int g = 0; g < GRAPHS; ++g)
            choices[g][index] = graph_score(g, order);
        return index + 1;
    }
    for (int d = 0; d < DIM; ++d) {
        if (used & (1 << d)) continue;
        order[depth] = d;
        index = build_orders(depth + 1, used | (1 << d), order, index);
    }
    return index;
}

static uint64_t check_memory(void)
{
    struct rusage usage;
    if (getrusage(RUSAGE_SELF, &usage) != 0) {
        perror("getrusage"); exit(EXIT_FAILURE);
    }
#ifdef __APPLE__
    const uint64_t rss_bytes = (uint64_t)usage.ru_maxrss;
#else
    const uint64_t rss_bytes = (uint64_t)usage.ru_maxrss * 1024;
#endif
    if (rss_bytes >= UINT64_C(2000000000)) {
        fputs("resident memory limit exceeded\n", stderr);
        exit(EXIT_FAILURE);
    }
    return rss_bytes;
}

static void enumerate_patterns(void)
{
    int graph[CORNERS] = {0}, totals[ORDERS] = {0};
    for (unsigned step = 1; step < PATTERNS; ++step) {
        if ((step & 0xfffffu) == 0) check_memory();
        unsigned pattern = step ^ (step >> 1);
        int changed = __builtin_ctz(step); /* Adjacent Gray words differ here. */
        int edge = 1 << (changed / 4);
        for (int i = 0; i < 4; ++i) {
            int z = corners[changed][i];
            int old = graph[z];
            graph[z] ^= edge;
            for (int r = 0; r < ORDERS; ++r)
                totals[r] += choices[graph[z]][r] - choices[old][r];
        }
        int maximum = totals[0];
        for (int r = 1; r < ORDERS; ++r)
            if (totals[r] > maximum) maximum = totals[r];
        best[pattern] = (uint8_t)maximum;
    }
}

int main(void)
{
    /* The enumeration has no heap allocation. Enforce a positive nice
       value and check peak RSS at entry, during the scan and at exit. */
    errno = 0;
    int priority = getpriority(PRIO_PROCESS, 0);
    if (errno != 0) {
        perror("getpriority");
        return EXIT_FAILURE;
    }
    if (priority <= 0) {
        fputs("run at a positive nice value\n", stderr);
        return EXIT_FAILURE;
    }
    printf("effective nice=%d\n", priority);
    check_memory();

    int order[DIM];
    if (!build_incidence() || build_orders(0, 0, order, 0) != ORDERS)
        return EXIT_FAILURE;
    enumerate_patterns();

    int counts[CLASSES + 1] = {0}, minima[CLASSES + 1];
    unsigned witness[CLASSES + 1] = {0};
    int small[CLASSES + 1][4] = {{0}};
    for (int k = 0; k <= CLASSES; ++k) minima[k] = 100;
    /* Use the author's published offset to compare in ordinary mask order. */
    uint64_t hash = UINT64_C(1469598103934665603);
    int failures = 0;
    for (unsigned p = 0; p < PATTERNS; ++p) {
        int k = __builtin_popcount(p);
        int margin = best[p] - 2 * k;
        ++counts[k];
        if (margin < minima[k]) { minima[k] = margin; witness[k] = p; }
        if (margin >= 0 && margin < 4) ++small[k][margin];
        if (k > 0 && k < CLASSES && margin < 2) ++failures;
        hash = (hash ^ best[p]) * UINT64_C(1099511628211);
    }
    puts("k  patterns  min(best-2k)  first_mask  #margin=0,1,2,3");
    for (int k = 0; k <= CLASSES; ++k)
        printf("%2d %9d %3d  0x%06x  %d %d %d %d\n", k, counts[k],
               minima[k], witness[k], small[k][0], small[k][1],
               small[k][2], small[k][3]);
    printf("masks=%u mixed=%u failures=%d empty_best=%u full_best=%u\n",
           (unsigned)PATTERNS, (unsigned)PATTERNS - 2, failures,
           (unsigned)best[0], (unsigned)best[PATTERNS - 1]);
    printf("table checksum=%016" PRIx64 "\n", hash);

    uint64_t rss_bytes = check_memory();
    printf("peak resident bytes=%" PRIu64 "\n", rss_bytes);
    return (failures == 0 && best[0] == 0 && best[PATTERNS - 1] == 48
            && rss_bytes < UINT64_C(2000000000)) ? EXIT_SUCCESS : EXIT_FAILURE;
}
