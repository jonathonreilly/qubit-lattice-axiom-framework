// Exact finite enumeration on the cover, using physical links as marks.
// The output contains histograms of squared multiplicities, never path lists.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <utility>
#include <vector>

using Site = std::array<int, 4>;
using Link = std::pair<Site, int>; // positive link, anchor and axis
using Count = std::uint64_t;
using Mark = std::array<std::uint16_t, 20>; // sorted odd links, zero-padded
constexpr int degree = 6;

void require(bool predicate, const char* message) {
    if (!predicate) throw std::runtime_error(message);
}

void checkMemory() {
    rusage usage{};
    require(getrusage(RUSAGE_SELF, &usage) == 0, "getrusage");
#ifdef __APPLE__
    Count bytes = usage.ru_maxrss;
#else
    Count bytes = Count(usage.ru_maxrss) * 1024;
#endif
    require(bytes < 2ULL * 1024 * 1024 * 1024, "2 GiB memory limit");
}

int colour(const Link& link) {
    constexpr int J[] = {0, 2, 3, 1};
    auto [anchor, axis] = link;
    int result = axis;
    for (int j = 0; j < 4; ++j)
        if (anchor[j] % 2 != 0) result ^= J[axis ^ j];
    return result;
}

Site shifted(Site z, int axis, int offset) {
    z[axis] += offset;
    return z;
}

struct Step {
    int next;
    std::array<std::uint16_t, 2> mark;
};

class Graph {
    std::map<Link, int> nodes;
    std::map<Link, std::uint16_t> complementary;
    std::vector<Link> links;
    std::vector<int> depth;

    int node(const Link& link, int distance) {
        auto [it, inserted] = nodes.emplace(link, static_cast<int>(links.size()));
        if (inserted) {
            links.push_back(link);
            depth.push_back(distance);
        }
        return it->second;
    }

    std::uint16_t markId(const Link& link) {
        require(complementary.size() < std::numeric_limits<std::uint16_t>::max(),
                "complementary link ID limit");
        return complementary.emplace(link, complementary.size() + 1).first->second;
    }

public:
    std::vector<std::array<Step, degree>> adjacent;

    explicit Graph(int radius) {
        node({Site{}, 0}, 0); // positive axis-0 link at the origin
        for (size_t v = 0; v < links.size() && depth[v] <= radius; ++v) {
            const Link current = links[v];
            const auto [anchor, i] = current;
            std::array<Step, degree> steps{};
            int port = 0;
            for (int j = 0; j < 4; ++j) {
                if (j == i) continue;
                for (int offset : {-1, 0}) {
                    Site z = shifted(anchor, j, offset);
                    std::array<Link, 4> square{{{z, i}, {shifted(z, j, 1), i},
                                                {z, j}, {shifted(z, i, 1), j}}};
                    Step step{-1, {}};
                    int marks = 0, mask = 0;
                    for (const Link& side : square) {
                        int c = colour(side);
                        mask |= 1 << c;
                        if (side == current) continue;
                        if (c < 2) step.next = node(side, depth[v] + 1);
                        else step.mark.at(marks++) = markId(side);
                    }
                    require(mask == 15 && marks == 2 && step.next >= 0, "square");
                    steps.at(port++) = step;
                }
            }
            adjacent.push_back(steps);
        }
    }

    int incoming(bool parallel) const {
        for (int port = 0; port < degree; ++port)
            if ((links[adjacent[0][port].next].second == 0) == parallel)
                return port;
        throw std::runtime_error("arc type");
    }
};

// Walks in a group have identical odd physical-link sets and final nodes.
struct Path {
    Mark odd{};
    int node = 0;
    std::uint8_t first = degree, back = degree;
};

void toggle(Mark& odd, std::uint16_t link) {
    auto end = std::find(odd.begin(), odd.end(), 0);
    auto pos = std::lower_bound(odd.begin(), end, link);
    if (pos != end && *pos == link) {
        std::move(pos + 1, end, pos);
        *(end - 1) = 0;
    } else {
        require(end != odd.end(), "mark length");
        std::move_backward(pos, end, end + 1);
        *pos = link;
    }
}

void enumerate(const Graph& graph, int steps, Path path, std::vector<Path>& paths) {
    if (steps == 0) {
        paths.push_back(path);
        if ((paths.size() & ((1U << 19) - 1)) == 0) checkMemory();
        return;
    }
    for (int port = 0; port < degree; ++port) {
        if (port == path.back) continue;
        const Step& edge = graph.adjacent.at(path.node)[port];
        Path next = path;
        next.node = edge.next;
        if (next.first == degree) next.first = port;
        const auto& out = graph.adjacent.at(next.node);
        auto reverse = std::find_if(out.begin(), out.end(),
                                    [&](const Step& s) { return s.next == path.node; });
        require(reverse != out.end(), "reverse arc");
        next.back = static_cast<std::uint8_t>(reverse - out.begin());
        for (auto id : edge.mark) toggle(next.odd, id);
        enumerate(graph, steps - 1, next, paths);
    }
}

void count(const Graph& graph, int depth, const std::string& kind) {
    const bool closed = kind == "closed";
    Path start;
    if (!closed) start.back = graph.incoming(kind == "parallel");
    size_t expected = depth == 0 ? 1 : (closed ? degree : degree - 1);
    for (int j = 1; j < depth; ++j) expected *= degree - 1;
    std::vector<Path> paths;
    paths.reserve(expected);
    enumerate(graph, depth, start, paths);
    require(paths.size() == expected, "path normalization");
    std::sort(paths.begin(), paths.end(), [](const Path& a, const Path& b) {
        if (a.node != b.node) return a.node < b.node;
        return a.odd < b.odd;
    });
    checkMemory();
    Count words = 0, totalPaths = 0;
    std::map<std::pair<int,int>, Count> z;
    for (size_t a = 0; a < paths.size();) {
        size_t b = a;
        std::array<Count, degree> back{}, first{};
        std::array<std::array<Count, degree>, degree> both{};
        while (b < paths.size() && paths[b].node == paths[a].node
               && paths[b].odd == paths[a].odd) {
            const Path& p = paths[b++];
            ++back[p.back];
            if (closed) {
                ++first[p.first];
                ++both[p.first][p.back];
            }
        }
        Count size = b - a;
        for (int i = 0; i < degree; ++i) {
            if (closed) {
                for (int j = 0; j < degree; ++j)
                    words += both[i][j] * (size + both[i][j] - first[i] - back[j]);
            } else {
                Count available = size - back[i];
                if (available) z[{paths[a].node, i}] += available * available;
                totalPaths += available;
            }
        }
        a = b;
    }
    if (closed) {
        std::cout << "words " << 2 * depth << " " << words << "\n";
    } else {
        require(totalPaths == 5 * expected, "row mass");
        std::map<Count, Count> hist;
        Count pairs = 0;
        for (const auto& entry : z) {
            pairs += entry.second;
            ++hist[entry.second];
        }
        std::cout << "row " << depth + 1 << " " << kind << " " << z.size()
                  << " " << totalPaths << " " << pairs << "\n";
        for (const auto& [value, multiplicity] : hist)
            std::cout << "hist " << depth + 1 << " " << kind << " "
                      << value << " " << multiplicity << "\n";
    }
}

int main(int argc, char** argv) {
    require(argc == 3, "use: walks closed|adjacent|parallel half-length|k");
    std::string kind = argv[1];
    require(kind == "closed" || kind == "adjacent" || kind == "parallel", "kind");
    int depth = std::stoi(argv[2]) - (kind == "closed" ? 0 : 1);
    require(0 <= depth && depth <= 10 && (kind != "closed" || depth > 0), "depth");
    Graph graph(depth);
    count(graph, depth, kind);
    checkMemory();
}
