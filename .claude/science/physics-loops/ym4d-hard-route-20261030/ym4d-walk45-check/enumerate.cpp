// Exact mid-edge joins on a ball in Z^4. No mark is hashed.
// Build with c++ -std=c++17 -O2; run as: enumerate SCRATCH arcs|marks.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <queue>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>

namespace fs = std::filesystem;
using Count = std::uint64_t;
using Label = std::uint16_t;
using Half = std::array<Label,24>;
using Whole = std::array<Label,28>;
using Profile = std::array<std::uint32_t,7>; // lengths 2,4,...,14

unsigned long long peak_bytes() {
    rusage used{};
    if (getrusage(RUSAGE_SELF, &used)) throw std::runtime_error("getrusage");
#ifdef __APPLE__
    const unsigned long long bytes = used.ru_maxrss;
#else
    const unsigned long long bytes = 1024ULL * used.ru_maxrss;
#endif
    return bytes;
}
void check_memory() {
    if (peak_bytes() > 1900000000ULL) throw std::runtime_error("memory ceiling");
}

// A mark is the strictly decreasing sequence of nonzero IDs, padded with zeros.
template<std::size_t N>
void toggle(std::array<Label,N>& key, Label id) {
    assert(id);
    auto i = std::lower_bound(key.begin(), key.end(), id, std::greater<Label>());
    if (i != key.end() && *i == id) {
        std::move(i+1, key.end(), i);
        key.back() = 0;
    } else {
        assert(i != key.end() && key.back() == 0);
        std::move_backward(i, key.end()-1, key.end());
        *i = id;
    }
}

struct Edge { int reverse; Label first, second; };
Half cross(Half key, const Edge& edge) {
    toggle(key, edge.first);
    toggle(key, edge.second);
    return key;
}

Whole symmetric_difference(const Half& a, const Half& b) {
    Whole result{};
    std::size_t i=0, j=0, k=0;
    while ((i<a.size() && a[i]) || (j<b.size() && b[j])) {
        Label x = i<a.size() ? a[i] : 0, y = j<b.size() ? b[j] : 0;
        if (x == y) { ++i; ++j; continue; }
        assert(k < result.size());
        result[k++] = x>y ? a[i++] : b[j++];
    }
    return result;
}

struct Graph {
    std::vector<Edge> edges;
    std::vector<int> roots;
    std::vector<std::array<int,12>> through;
    explicit Graph(const fs::path& dir) {
        std::ifstream in(dir / "graph");
        int nodes, count;
        if (!(in >> nodes) || nodes<=0) throw std::runtime_error("graph size");
        edges.resize(6*nodes);
        for (auto& e: edges) in >> e.reverse >> e.first >> e.second;
        for (int i=0; i<6*nodes; ++i) {
            const auto& e = edges[i];
            if (e.reverse<0) continue;
            const auto& back = edges.at(e.reverse);
            assert(back.reverse==i && back.first==e.first && back.second==e.second);
        }
        in >> count;
        roots.resize(count);
        for (int& a: roots) in >> a;
        in >> count;
        through.resize(count);
        for (auto& group: through) for (int& a: group) in >> a;
        if (!in) throw std::runtime_error("truncated graph");
    }
    int size() const { return static_cast<int>(edges.size()/6); }
};

// State is the forbidden exit (the reverse of the last arc). Six terminal
// slots at a vertex let us sum the five choices of the final transition.
using Slots = std::array<Count,6>;
struct Layer {
    std::vector<Slots> slot;
    std::vector<Count> total;
    explicit Layer(int n): slot(n), total(n) {}
    void add(int forbidden, Count amount) {
        slot[forbidden/6][forbidden%6] += amount;
        total[forbidden/6] += amount;
    }
    Count allowed(int exit) const { return total[exit/6]-slot[exit/6][exit%6]; }
    Layer step(const Graph& graph) const {
        Layer next(graph.size());
        for (int v=0; v<graph.size(); ++v) if (total[v]) {
            for (int i=6*v; i<6*v+6; ++i) if (Count ways=allowed(i)) {
                assert(graph.edges[i].reverse>=0);
                next.add(graph.edges[i].reverse, ways);
            }
        }
        return next;
    }
};

struct Prefix {
    Half mark;
    std::uint32_t ways;
    int forbidden;
};
using Bin = std::vector<Prefix>;
using Bins = std::vector<Bin>;

void extend(const Graph& graph, int forbidden, int left, const Half& mark, Bins& bins) {
    int node = forbidden/6;
    if (!left) {
        bins[node].push_back({mark,1,forbidden});
        return;
    }
    for (int b=6*node; b<6*node+6; ++b) if (b!=forbidden) {
        const Edge& e=graph.edges[b];
        assert(e.reverse>=0);
        extend(graph, e.reverse, left-1, cross(mark,e), bins);
    }
}

Bins prefixes(const Graph& graph, const Layer& sizes, int forbidden, int left, Half mark) {
    Bins bins(graph.size());
    for (int v=0; v<graph.size(); ++v) bins[v].reserve(sizes.total[v]);
    extend(graph, forbidden, left, mark, bins);
    for (int v=0; v<graph.size(); ++v) {
        auto& bin = bins[v];
        assert(bin.size()==sizes.total[v]);
        std::sort(bin.begin(), bin.end(), [](const Prefix& a, const Prefix& b){
            return a.mark!=b.mark ? a.mark<b.mark : a.forbidden<b.forbidden;
        });
        std::size_t used=0;
        for (const auto& entry: bin) {
            if (used && bin[used-1].mark==entry.mark && bin[used-1].forbidden==entry.forbidden)
                bin[used-1].ways += entry.ways;
            else bin[used++]=entry;
        }
        bin.resize(used);
    }
    check_memory();
    return bins;
}

struct Totals { Count closed=0, collision=0; };
Totals ordinary(const Graph& graph, const Layer& f, const Layer& b) {
    Totals answer;
    for (int v=0; v<graph.size(); ++v) if (f.total[v]) {
        answer.collision += 4*f.total[v]*f.total[v];
        for (int j=0; j<6; ++j) {
            answer.collision += f.slot[v][j]*f.slot[v][j];
            int edge = 6*v+j;
            if (Count left=f.allowed(edge)) {
                int rev = graph.edges[edge].reverse;
                assert(rev>=0);
                answer.closed += left*b.allowed(rev);
            }
        }
    }
    return answer;
}

Totals zero_mark(const Graph& graph, const Bins& forward, const Bins& backward) {
    Totals answer;
    for (int v=0; v<graph.size(); ++v) {
        const Bin& bin = forward[v];
        for (std::size_t start=0; start<bin.size();) {
            const Half& mark=bin[start].mark;
            Count total=0;
            Slots blocked{};
            do {
                const auto& f=bin[start++];
                total += f.ways;
                blocked[f.forbidden%6]=f.ways;
                answer.collision += Count(f.ways)*f.ways;
            } while (start<bin.size() && bin[start].mark==mark);
            answer.collision += 4*total*total;
            for (int j=0; j<6; ++j) if (Count left=total-blocked[j]) {
                const Edge& edge = graph.edges[6*v+j];
                assert(edge.reverse>=0);
                const Bin& back = backward[edge.reverse/6];
                if (back.empty()) continue;
                Half wanted = cross(mark,edge);
                auto pos = std::lower_bound(back.begin(), back.end(), wanted,
                    [](const Prefix& b, const Half& m){return b.mark<m;});
                for (; pos!=back.end() && pos->mark==wanted; ++pos)
                    if (pos->forbidden!=edge.reverse) answer.closed += left*pos->ways;
            }
        }
        if (v%512==0) check_memory();
    }
    return answer;
}

// Spill bounded sorted runs, then merge by the full ordered parity set.
struct Word { Whole mark; std::uint32_t length; Count ways; };
bool before(const Word& a, const Word& b) {
    return a.mark!=b.mark ? a.mark<b.mark : a.length<b.length;
}
template<class T>
void write_object(std::ostream& out, const T& object) {
    out.write(reinterpret_cast<const char*>(&object),sizeof object);
    if (!out) throw std::runtime_error("writing scratch");
}
struct Runs {
    fs::path dir;
    std::vector<Word> buffer;
    std::vector<fs::path> files;
    explicit Runs(fs::path d): dir(std::move(d)) { buffer.reserve(262144); }
    void flush() {
        if (buffer.empty()) return;
        std::sort(buffer.begin(),buffer.end(),before);
        files.push_back(dir / ("word-run-"+std::to_string(files.size())));
        std::ofstream out(files.back(),std::ios::binary);
        for (std::size_t i=0;i<buffer.size();) {
            Word w=buffer[i++];
            while (i<buffer.size() && w.length==buffer[i].length && w.mark==buffer[i].mark)
                w.ways+=buffer[i++].ways;
            write_object(out,w);
        }
        out.close();
        if (!out) throw std::runtime_error("closing run");
        buffer.clear();
        check_memory();
    }
    void add(Whole mark, int length, Count ways) {
        buffer.push_back({mark,static_cast<std::uint32_t>(length),ways});
        if (buffer.size()==buffer.capacity()) flush();
    }
    void finish(int anchor) {
        flush();
        struct Cursor { Word word; std::size_t source; };
        auto later=[](const Cursor& a,const Cursor& b){return before(b.word,a.word);};
        std::priority_queue<Cursor,std::vector<Cursor>,decltype(later)> heap(later);
        std::vector<std::ifstream> streams;
        auto advance=[&](std::size_t i) {
            Word w;
            if (streams[i].read(reinterpret_cast<char*>(&w),sizeof w)) heap.push({w,i});
            else if (!streams[i].eof() || streams[i].gcount()) throw std::runtime_error("reading run");
        };
        for (const auto& file: files) {
            streams.emplace_back(file,std::ios::binary);
            advance(streams.size()-1);
        }
        // On-disk per-mark index: 28 uint16 link IDs, then seven uint32
        // counts, native endianness. ID i uses labels[i-1] in geometry.json.
        std::string suffix = std::to_string(anchor);
        std::ofstream index(dir/("per-mark-"+suffix+".bin"),std::ios::binary);
        std::map<Profile,Count> histogram;
        while (!heap.empty()) {
            Whole mark=heap.top().word.mark;
            Profile profile{};
            do {
                Cursor item=heap.top(); heap.pop();
                auto& value=profile.at(item.word.length/2-1);
                Count sum=value+item.word.ways;
                assert(sum<=UINT32_MAX);
                value=static_cast<std::uint32_t>(sum);
                advance(item.source);
            } while (!heap.empty() && heap.top().word.mark==mark);
            write_object(index, mark);
            write_object(index, profile);
            if (mark[0]) ++histogram[profile];
            else {
                std::cout<<"zero";
                for (auto v: profile) std::cout<<' '<<v;
                std::cout<<'\n';
            }
        }
        index.close();
        if (!index) throw std::runtime_error("closing mark index");
        std::ofstream out(dir/("profiles-"+suffix+".tsv"));
        out<<"n2\tn4\tn6\tn8\tn10\tn12\tn14\tmarks\n";
        for (const auto& entry: histogram) {
            for (auto x: entry.first) out<<x<<'\t';
            out<<entry.second<<'\n';
        }
        out.close();
        if (!out) throw std::runtime_error("closing histogram");
        streams.clear();
        for (const auto& file: files) fs::remove(file);
        std::cout<<"distinct nonzero profiles "<<histogram.size()<<std::endl;
    }
};

void all_marks(const Graph& graph, int length, const Bins& forward, const Bins& backward,
               Runs& runs) {
    for (int v=0; v<graph.size(); ++v) for (const Prefix& f: forward[v]) {
        for (int b=6*v; b<6*v+6; ++b) if (b!=f.forbidden) {
            const Edge& edge=graph.edges[b];
            assert(edge.reverse>=0);
            const Bin& back=backward[edge.reverse/6];
            if (back.empty()) continue;
            Half left=cross(f.mark,edge);
            for (const Prefix& right: back) if (right.forbidden!=edge.reverse)
                runs.add(symmetric_difference(left,right.mark),length,Count(f.ways)*right.ways);
        }
    }
}

void run_root(const Graph& graph, int a, Runs* runs) {
    int rev=graph.edges[a].reverse;
    Layer f(graph.size()), b(graph.size());
    f.add(rev,1); b.add(a,1);
    int limit = runs ? 7 : 12;
    for (int r=1; r<=limit; ++r) {
        if (!runs) {
            Totals t=ordinary(graph,f,b);
            std::cout<<"ordinary "<<r<<' '<<t.closed<<' '<<t.collision<<'\n';
        }
        if (r<=11) {
            Bins front=prefixes(graph,f,rev,r-1,cross({},graph.edges[a]));
            Bins back=prefixes(graph,b,a,r-1,{});
            if (runs) all_marks(graph,2*r,front,back,*runs);
            else {
                Totals z=zero_mark(graph,front,back);
                std::cout<<"marked "<<r<<' '<<z.closed<<' '<<z.collision<<std::endl;
            }
        }
        if (r<limit) { f=f.step(graph); b=b.step(graph); }
    }
}

int main(int argc,char** argv) {
    if (argc!=3) return 2;
    fs::path dir=argv[1];
    Graph graph(dir);
    std::string mode=argv[2];
    if (mode=="arcs") {
        for (std::size_t i=0;i<graph.roots.size();++i) {
            std::cout<<"orbit "<<i<<std::endl;
            run_root(graph,graph.roots[i],nullptr);
        }
    } else if (mode=="marks") {
        for (std::size_t i=0;i<graph.through.size();++i) {
            Runs runs(dir);
            for (int a: graph.through[i]) run_root(graph,a,&runs);
            runs.finish(static_cast<int>(i));
        }
    } else return 2;
    check_memory();
    std::cerr<<"peak resident bytes "<<peak_bytes()<<'\n';
}
