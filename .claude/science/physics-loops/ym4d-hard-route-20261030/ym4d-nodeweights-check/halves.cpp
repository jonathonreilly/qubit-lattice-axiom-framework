// Count all bridges by joining two simple half-walks at a fixed midpoint.
// Build with c++ -std=c++17 -O3. Arguments: maximum length (2 to 18),
// then an optional packet output path. Use --swap instead of the path to
// place the longer half on the left at odd lengths for a cross-check.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <sys/resource.h>
#include <vector>
long peak_bytes() {
  struct rusage u{};
  if (getrusage(RUSAGE_SELF, &u) != 0)
    std::abort();
#ifdef __APPLE__
  return u.ru_maxrss;
#else
  return 1024L * u.ru_maxrss;
#endif
}
void check_memory() {
  if (peak_bytes() > 1950000000L) {
    std::fputs("RSS ceiling reached\n", stderr);
    std::exit(3);
  }
}
using Word = std::uint64_t;
using Counts = std::array<std::array<Word, 64>, 64>;
constexpr int width = 22, origin = 10,
              sites = 4 * width * width * width * width;
using Site = std::array<int, 4>;
int vertex(Site z, int axis) {
  int k = 0;
  for (int q = 3; q >= 0; --q) {
    assert(0 <= z[q] && z[q] < width);
    k = k * width + z[q];
  }
  return 4 * k + axis;
}
int type(Site z, int axis) {
  int mask = 0;
  for (int q = 0; q < 4; ++q)
    mask |= (z[q] & 1) << q;
  return 4 * mask + axis;
}
bool selected(int t) {
  const int J[4] = {0, 2, 3, 1};
  int i = t % 4, c = i;
  for (int q = 0; q < 4; ++q)
    if (t & (4 << q))
      c ^= J[i ^ q];
  return c < 2;
}
struct Node {
  int type, height;
  std::array<int, 6> next;
};
std::vector<Node> graph(sites);
void build_graph() {
  for (int key = 0; key < sites; ++key) {
    int i = key % 4, k = key / 4, parity = 0;
    Site z;
    bool boundary = false;
    for (int q = 0; q < 4; ++q) {
      z[q] = k % width;
      k /= width;
      parity ^= z[q] & 1;
      boundary |= (z[q] == 0 || z[q] == width - 1);
    }
    auto &v = graph[key];
    v.type = type(z, i);
    v.height = 2 * z[0] + (i == 0);
    if (boundary || !selected(v.type))
      continue;
    int slot = 0;
    for (int side = 0; side < 2; ++side) {
      Site e = z;
      e[i] += side;
      int j = i ^ ((parity ^ side) ? 2 : 1);
      v.next[slot++] = vertex(e, j);
      --e[j];
      v.next[slot++] = vertex(e, j);
    }
    for (int sign : {-1, 1}) {
      Site w = z;
      w[i ^ 3] += sign;
      v.next[slot++] = vertex(w, i);
    }
  }
}
struct Half {
  int end, lo, hi;
  std::array<int, 9> path;
};
std::array<std::vector<Half>, 10> lefts;
std::vector<Half> rights;
std::vector<bool> seen(sites);
void list_halves(int v, int depth, int limit, int right_length, int low,
                 int high, std::array<int, 9> &path) {
  static unsigned ticks = 0;
  if ((++ticks & 65535) == 0)
    check_memory();
  const auto &node = graph[v];
  if (depth && node.height < low)
    lefts[depth].push_back({node.type, node.height, high, path});
  low = std::min(low, node.height);
  high = std::max(high, node.height);
  if (depth == right_length && node.height == high)
    rights.push_back({node.type, low, high, path});
  if (depth == limit)
    return;
  for (int w : node.next)
    if (!seen[w]) {
      seen[w] = true;
      path[depth] = w;
      list_halves(w, depth + 1, limit, right_length, low, high, path);
      seen[w] = false;
    }
}
struct Bucket {
  int end, lo, hi, first, limit;
};
int orbit(int type) {
  const int category[4] = {0, 1, 1, 2};
  return category[type % 4];
}
using Nine = std::array<Word, 9>;
void emit(FILE *out, int n, int rep, int first, int second,
          const Nine &entries) {
  if (!out)
    return;
  std::fprintf(out, "%d %d %d %d", n, rep, first, second);
  for (Word x : entries)
    std::fprintf(out, " %llu", (unsigned long long)x);
  std::fputc('\n', out);
}
void match_packet(int mid, int length, int lmin, int lmax,
                  std::vector<Half> &right, int first, int second, FILE *out,
                  std::array<Counts, 19> &table) {
  if (right.empty())
    return;
  std::array<Nine, 2> packet{};
  std::sort(right.begin(), right.end(), [](const Half &a, const Half &b) {
    return std::array<int, 3>{a.end, a.lo, a.hi} <
           std::array<int, 3>{b.end, b.lo, b.hi};
  });
  // Each bucket is padded to whole words. A bit represents one actual path.
  std::vector<Bucket> buckets;
  std::vector<int> bits;
  int nextbit = 0;
  for (const auto &r : right) {
    if (buckets.empty() || r.end != buckets.back().end ||
        r.lo != buckets.back().lo || r.hi != buckets.back().hi) {
      nextbit = (nextbit + 63) / 64 * 64;
      buckets.push_back({r.end, r.lo, r.hi, nextbit / 64, 0});
    }
    bits.push_back(nextbit++);
    buckets.back().limit = (nextbit + 63) / 64;
  }
  int words = (nextbit + 63) / 64;
  std::vector<int> row(sites, -1);
  int numrows = 0;
  for (const auto &r : right)
    for (int j = 0; j < length; ++j)
      if (row[r.path[j]] < 0)
        row[r.path[j]] = numrows++;
  const std::size_t cells = std::size_t(numrows + 1) * words;
  if (peak_bytes() + cells * sizeof(Word) > 1950000000UL)
    std::exit(3);
  std::vector<Word> forbidden(cells), occupied(words);
  for (std::size_t i = 0; i < right.size(); ++i) {
    int b = bits[i];
    Word mask = Word(1) << (b % 64);
    occupied[b / 64] |= mask;
    for (int j = 0; j < length; ++j)
      forbidden[row[right[i].path[j]] * words + b / 64] |= mask;
  }
  // length k+k or (k-1)+k. The empty left half at n=1 has a strict
  // start condition on the right, so count one-step bridges directly.
  for (int l = lmin; l <= lmax; ++l)
    for (const auto &a : lefts[l]) {
      std::array<const Word *, 9> mask{};
      for (int j = 0; j < 9; ++j) {
        int r = j < l ? row[a.path[j]] : -1;
        mask[j] = forbidden.data() + (r < 0 ? numrows : r) * words;
      }
      auto &counts = table[l + length][a.end];
      for (const auto &b : buckets)
        if (a.lo < b.lo && a.hi <= b.hi) {
          Word sum = 0;
          for (int j = b.first; j < b.limit; ++j) {
            Word used = mask[0][j] | mask[1][j] | mask[2][j] | mask[3][j] |
                        mask[4][j] | mask[5][j] | mask[6][j] | mask[7][j] |
                        mask[8][j];
            sum += __builtin_popcountll(occupied[j] & ~used);
          }
          counts[b.end] += sum;
          packet[l - lmin][3 * orbit(a.end) + orbit(b.end)] += sum;
        }
    }
  for (int l = lmin; l <= lmax; ++l)
    emit(out, l + length, graph[mid].type, first, second, packet[l - lmin]);
}
void match(int mid, int length, int maxn, bool swap, FILE *out,
           std::array<Counts, 19> &table) {
  int lmin = std::max(1, swap ? length : length - 1);
  int lmax = std::min(maxn - length, swap ? length + 1 : length);
  if (lmin > lmax)
    return;
  std::array<int, 9> path{};
  for (auto &group : lefts)
    group.clear();
  rights.clear();
  int h = graph[mid].height;
  seen[mid] = true;
  list_halves(mid, 0, std::max(length, lmax), length, h, h, path);
  seen[mid] = false;
  // Packets are a partition by the first one or two right moves.
  int depth = length <= 4 ? 0 : (length <= 6 ? 1 : 2);
  if (!depth) {
    match_packet(mid, length, lmin, lmax, rights, -1, -1, out, table);
    return;
  }
  std::array<std::vector<Half>, 36> packets;
  auto index = [](int v, int w) {
    const auto &s = graph[v].next;
    auto i = std::find(s.begin(), s.end(), w);
    assert(i != s.end());
    return int(i - s.begin());
  };
  for (const auto &r : rights) {
    int f = index(mid, r.path[0]),
        g = depth == 2 ? index(r.path[0], r.path[1]) : 0;
    packets[6 * f + g].push_back(r);
  }
  for (int f = 0; f < 6; ++f)
    for (int g = 0; g < (depth == 2 ? 6 : 1); ++g)
      match_packet(mid, length, lmin, lmax, packets[6 * f + g], f,
                   depth == 2 ? g : -1, out, table);
}
int main(int argc, char **argv) {
  if (argc != 2 && argc != 3)
    return 2;
  bool swap = argc == 3 && std::strcmp(argv[2], "--swap") == 0;
  FILE *out = (argc == 3 && !swap) ? std::fopen(argv[2], "w") : nullptr;
  if (argc == 3 && !swap && !out)
    return 2;
  int maxn = std::atoi(argv[1]);
  if (maxn < 2 || maxn > 18)
    return 2;
  build_graph();
  std::array<Counts, 19> total{};
  for (int axis = 0; axis < 4; ++axis)
    for (int parity = 0; parity < 2; ++parity) {
      std::vector<int> mids;
      for (int t = axis; t < 64; t += 4)
        if (selected(t) && __builtin_parity(unsigned(t / 4)) == parity)
          mids.push_back(t);
      if (mids.empty())
        continue;
      int rep = mids.front();
      Site z;
      for (int q = 0; q < 4; ++q)
        z[q] = origin + ((rep >> (2 + q)) & 1);
      int mid = vertex(z, axis);
      std::array<Counts, 19> table{};
      Nine single{};
      for (int w : graph[mid].next)
        if (graph[w].height > graph[mid].height) {
          ++table[1][rep][graph[w].type];
          ++single[3 * orbit(rep) + orbit(graph[w].type)];
        }
      emit(out, 1, rep, -1, -1, single);
      for (int length = 1; 2 * length - 1 <= maxn; ++length)
        match(mid, length, maxn, swap, out, table);
      for (int t : mids)
        for (int n = 1; n <= maxn; ++n)
          for (int a = 0; a < 64; ++a)
            for (int b = 0; b < 64; ++b)
              total[n][a ^ t ^ rep][b ^ t ^ rep] += table[n][a][b];
      check_memory();
    }
  if (out && std::fclose(out) != 0)
    return 2;
  std::fprintf(stderr, "peak RSS %ld bytes\n", peak_bytes());
  for (int a = 0; a < 64; ++a)
    if (selected(a))
      for (int b = 0; b < 64; ++b)
        if (selected(b)) {
          std::printf("%d %d", a, b);
          for (int n = 1; n <= maxn; ++n)
            std::printf(" %llu", (unsigned long long)total[n][a][b]);
          std::puts("");
        }
}
