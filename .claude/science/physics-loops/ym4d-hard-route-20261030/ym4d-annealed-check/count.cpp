// Row 2136. Exact cover enumeration. Each output row is one terminal arc.
// No path arrays are serialized. Compile as C++17 with optimization.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
#include <sys/resource.h>

using namespace std;
using Count = uint64_t;
constexpr int Kmax = 10, Tile = 64;
constexpr int stride[4] = {1,32,1024,32768};
constexpr int origin = 16*(1+32+1024+32768);
constexpr int J[4] = {0,2,3,1};
using Mark = array<int,2>;

int physical(int site, int axis) { return 4*site + axis; }
int parity_axes(int site) {
    int bits = 0;
    for (int j=0; j<4; ++j) {
        int x = (site >> (5*j)) & 31;
        assert(x > 0 && x < 31); // no carries or wrap in our radius
        bits |= (x & 1) << j;
    }
    return bits;
}
int colour(int link) {
    int i = link%4, bits = parity_axes(link/4), sum = 0;
    for (int j=0; j<4; ++j) if ((bits >> j)&1) sum ^= j;
    return i ^ J[sum ^ (__builtin_parity(unsigned(bits)) ? i : 0)];
}
struct Edge { int head; Mark marks; };
using Graph = unordered_map<int,array<Edge,6>>;
const array<Edge,6>& neighbours(Graph& graph, int link) {
    auto inserted = graph.try_emplace(link);
    auto it = inserted.first;
    if (!inserted.second) return it->second;
    int z=link/4, i=link%4, n=0;
    auto add = [&](int dst, int a, int b) {
        assert((colour(link)^colour(dst)) == 1 && colour(link)<2);
        if (colour(a)==3) swap(a,b);
        assert(colour(a)==2 && colour(b)==3);
        it->second[n++]={dst,{a,b}};
    };
    for (int end : {0,1}) {
        int shared=z+end*stride[i], other=z+(1-end)*stride[i];
        int j=i ^ (__builtin_parity(unsigned(parity_axes(shared))) ? 2 : 1);
        for (int sign : {1,-1}) {
            int shift=sign*stride[j], low=min(shift,0);
            add(physical(shared+low,j), physical(other+low,j), physical(z+shift,i));
        }
    }
    int j=i^3;
    for (int sign : {1,-1}) {
        int shift=sign*stride[j], low=min(shift,0);
        add(physical(z+shift,i), physical(z+low,j), physical(z+stride[i]+low,j));
    }
    assert(n==6);
    return it->second;
}

struct Prefix { int parent; Mark marks; };
struct Bucket { Mark last; vector<int> prefixes; };
struct Enumeration {
    int k;
    Graph graph;
    vector<Prefix> tree{{-1,{-1,-1}}};
    map<pair<int,int>,Bucket> endpoints;
    void visit(int prev, int v, int length, int prefix) {
        for (const Edge& e : neighbours(graph,v)) {
            if (e.head==prev) continue;
            if (length+1==k) {
                auto& bucket=endpoints[{v,e.head}];
                bucket.last=e.marks;
                bucket.prefixes.push_back(prefix);
            } else {
                int child=int(tree.size());
                tree.push_back({prefix,e.marks});
                visit(v,e.head,length+1,child);
            }
        }
    }
};

// In an endpoint bucket remove both physical sides of the common last
// square from *all* occurrences. Neither can have total multiplicity one.
// For each remaining physical link record whether the prefix uses it once
// or at least twice. Compress IDs only within one endpoint bucket.
struct Side {
    array<int,Kmax> keys{}; // 2*local ID + 0 (single) or 1 (multiple)
    int size=0, singles=0;
    void insert(int id) {
        for (int j=0; j<size; ++j) if (keys[j]/2==id) {
            if (!(keys[j]&1)) { ++keys[j]; --singles; }
            return;
        }
        keys[size++]=2*id;
        ++singles;
    }
};
using Path = array<Side,2>;
using Row = array<unsigned char,Tile>;
using Hist = array<Count,2*Kmax+1>;

// Fix a block of second paths. At a shared link subtract from the sum
// of the two single counts one for each side on which it was a single.
Hist histogram(const vector<Prefix>& tree, const Bucket& bucket) {
    int n=int(bucket.prefixes.size());
    vector<Path> paths(n);
    unordered_map<int,int> ids;
    for (int b=0; b<n; ++b) {
        for (int p=bucket.prefixes[b]; p; p=tree[p].parent) {
            for (int c=0; c<2; ++c) {
                int link=tree[p].marks[c];
                if (link==bucket.last[c]) continue;
                auto it=ids.try_emplace(link,int(ids.size())).first;
                paths[b][c].insert(it->second);
            }
        }
    }
    Hist hist{};
    hist[0]=n; // the diagonal
    vector<Row> loss(2*ids.size());
    for (int start=0; start<n; start+=Tile) {
        int width=min(Tile,n-start);
        fill(loss.begin(),loss.end(),Row{});
        array<Row,2> base{};
        for (int j=0; j<width; ++j) for (int c=0; c<2; ++c) {
            const auto& b=paths[start+j][c];
            base[c][j]=b.singles;
            for (int s=0; s<b.size; ++s) {
                int key=b.keys[s], even=key & ~1;
                loss[even][j]=2-(key&1);
                loss[even+1][j]=1-(key&1);
            }
        }
        for (int i=0; i<start+width-1; ++i) {
            array<Row,2> d;
            for (int c=0; c<2; ++c) {
                const Side& a=paths[i][c];
                for (int j=0; j<Tile; ++j) d[c][j]=base[c][j]+a.singles;
                for (int s=0; s<a.size; ++s) {
                    const Row& sub=loss[a.keys[s]];
                    for (int j=0; j<Tile; ++j) d[c][j]-=sub[j];
                }
            }
            for (int j=max(0,i-start+1); j<width; ++j)
                hist[max(d[0][j],d[1][j])]+=2;
        }
    }
    Count total=0;
    for (auto h : hist) total+=h;
    assert(total==Count(n)*n);
    return hist;
}
void rss_guard() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF,&usage)) throw runtime_error("getrusage failed");
    uint64_t bytes=usage.ru_maxrss;
#ifndef __APPLE__
    bytes*=1024;
#endif
    if (bytes >= (uint64_t(2)<<30)) throw runtime_error("2 GiB RSS guard");
}
int main(int argc, char** argv) {
    if (argc!=3) return 2;
    int k=stoi(argv[1]);
    string type=argv[2];
    if (k<1 || k>Kmax || (type!="adj" && type!="par")) return 2;
    Enumeration count{};
    count.k=k;
    int root=physical(origin,0);
    auto e=neighbours(count.graph,root)[type=="adj" ? 0 : 4];
    count.visit(root,e.head,0,0);
    rss_guard();
    Count total=0, expected=1;
    for (int i=0; i<k; ++i) expected*=5;
    for (const auto& [arc,bucket] : count.endpoints) {
        Hist h=histogram(count.tree,bucket);
        int n=int(bucket.prefixes.size());
        total+=n;
        cout << n;
        for (int d=0; d<=2*k; ++d) cout << ' ' << h[d];
        cout << '\n';
        rss_guard();
    }
    assert(total==expected);
}
