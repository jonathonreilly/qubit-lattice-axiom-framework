// Reuse row 2008's SU(2) heat bath, periodic geometry and directed staples.
#define main previous_guide_main
#include "../ym4d-gbn-guide/guide.cpp"
#undef main

namespace {
Field start(int count, bool hot, Random& rng) {
    Field field(count, one);
    if (hot) for (auto& q : field) q = rng.bath({});
    return field;
}

void ends(const Box& box, int kind, int depth, Field& x, Field& y) {
    Random rough(42100 + box.L), other(85400 + box.L);
    for (int e = 0; e < box.E; ++e) {
        Q a = rough.bath({}), b = other.bath({});
        switch (kind) {
            case 0: break;
            case 1:
                if (e % 3 == 2) y[e] = one * -1;
                if (!depth) x[e] = y[e];
                break;
            case 2: x[e] = a; y[e] = b; break;
            case 3: x[e] = one * -1; break;
            case 4: x[e] = axis[e % 3]; y[e] = x[e] * -1; break;
            case 5: x[e] = a; y[e] = a * -1; break;
            case 6:
                x[e] = one * (box.xyz[e / 3][(e % 3 + 1) % 3] < box.L/2 ? 1 : -1);
                y[e] = x[e] * -1;
                break;
            case 7:
                x[e] = a + b * 0.45;
                x[e] = x[e] * (1 / std::sqrt(dot(x[e], x[e])));
                y[e] = a * -1;
                break;
            default: throw std::logic_error("unknown field");
        }
    }
}

void sweep(const Box& box, Field& w, const Field& left, const Field& right,
           double spatial, double hopping, Random& rng) {
    for (int e = 0; e < box.E; ++e) {
        Q h = left[e];
        if (!right.empty()) h = h + right[e];
        Q force = h * hopping;
        if (spatial) force = force + box.staple(w, e/3, e%3) * spatial;
        w[e] = rng.bath(force);
    }
}

double plaquette(const Box& b, const Field& w) {
    double sum = 0;
    for (int i=0; i<b.V; ++i) for (int a=0; a<3; ++a) for (int d=a+1; d<3; ++d) {
        Q p = w[3*i+a] * w[3*b.up[i][a]+d] * star(w[3*b.up[i][d]+a]) * star(w[3*i+d]);
        sum += p.s;
    }
    return sum / b.E;
}
}

// out: replica overlap, plaquette, cross staple, early/late B, outer alignment.
extern "C" int sample(int side, int depth, int kind, double beta, int null,
                      int hot, unsigned seed, double* out) {
    if ((side!=4 && side!=6 && side!=8) || depth<0 || depth>2 || kind<0 || kind>7) return 1;
    Box box(side);
    Field x(box.E, one), y(box.E, one), empty;
    ends(box, kind, depth, x, y);
    // Three independent PRNG streams, derived from the block seed.
    std::mt19937 seeds(seed);
    Random outer(seeds()), first(seeds()), second(seeds());
    Field v = start(box.E, hot, outer), t = depth == 2 ? start(box.E, hot, outer) : empty;
    const double spatial = null ? 0. : beta;
    if (depth) {
        for (int s=0; s<64; ++s) {
            sweep(box, v, y, t, spatial, beta, outer);
            if (depth==2) sweep(box, t, v, empty, spatial, beta, outer);
        }
        out[5] = inner(v,y) / box.E;
    }
    const Field& neighbour = depth ? v : empty;
    auto u = start(box.E, hot, first), w = start(box.E, hot, second);
    for (int s=0; s<128; ++s) {
        sweep(box, u, x, neighbour, spatial, beta, first);
        sweep(box, w, x, neighbour, spatial, beta, second);
        if (s<64 || s%2==0) continue;
        double h=0, p=0, j=0;
        for (int e=0; e<box.E; ++e) {
            Q su=box.staple(u,e/3,e%3), sw=box.staple(w,e/3,e%3);
            h+=dot(u[e],w[e]); p+=dot(u[e],su)+dot(w[e],sw);
            j+=dot(u[e],sw)+dot(w[e],su);
        }
        h/=box.E; p/=8*box.E; j/=8*box.E;
        if (s==65 && std::abs(p-(plaquette(box,u)+plaquette(box,w))/2)>1e-11) return 2;
        out[0]+=h/32; out[1]+=p/32; out[2]+=j/32;
        out[s<96 ? 3 : 4]+=beta*(1-h+4*(p-j))/(32*std::sqrt(3.));
    }
    return 0;
}
