// Row 2001. macOS single-threaded random-scan SU(2) heat bath.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <sys/sysctl.h>
#include <vector>

struct Q {
    double a = 0, b = 0, c = 0, d = 0;
};
Q operator+(Q x, Q y) {
    return {x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d};
}
Q operator-(Q x, Q y) {
    return {x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d};
}
Q operator*(double s, Q x) {
    return {s * x.a, s * x.b, s * x.c, s * x.d};
}
Q conj(Q x) {
    return {x.a, -x.b, -x.c, -x.d};
}
double dot(Q x, Q y) {
    return x.a * y.a + x.b * y.b + x.c * y.c + x.d * y.d;
}
Q operator*(Q x, Q y) {
    return {x.a * y.a - x.b * y.b - x.c * y.c - x.d * y.d,
            x.a * y.b + x.b * y.a + x.c * y.d - x.d * y.c,
            x.a * y.c - x.b * y.d + x.c * y.a + x.d * y.b,
            x.a * y.d + x.b * y.c - x.c * y.b + x.d * y.a};
}
const Q one{1, 0, 0, 0};
using RNG = std::mt19937_64;
double unit(RNG &r) {
    return (r() >> 11) * 0x1.0p-53;
}

// Axial coordinate from a truncated exponential, accepted under a semicircle.
// Rotate (x, sqrt(1-x*x)*Uniform(S^2)) to the pole of b.
Q draw(Q b, RNG &r) {
    double k = std::sqrt(dot(b, b)), x, t;
    if (k < 0.1) {
        do {
            x = 2 * unit(r) - 1;
            t = unit(r);
        } while (t * t > (1 - x * x) * std::exp(2 * k * (x - 1)));
    } else {
        double width = -std::expm1(-2 * k);
        do {
            x = 1 + std::log1p(-unit(r) * width) / k;
            t = unit(r);
        } while (t * t > 1 - x * x);
    }
    double u, v, s;
    do {
        u = 2 * unit(r) - 1;
        v = 2 * unit(r) - 1;
        s = u * u + v * v;
    } while (s >= 1);
    double rad = std::sqrt(std::max(0.0, 1 - x * x)), scale = 2 * rad * std::sqrt(1 - s);
    Q q{x, scale * u, scale * v, rad * (1 - 2 * s)};
    return k ? q * ((1 / k) * b) : q;
}

void guard(bool start = false) {
    static auto last = std::chrono::steady_clock::time_point::min();
    auto now = std::chrono::steady_clock::now();
    if (!start && last != std::chrono::steady_clock::time_point::min() &&
        now - last < std::chrono::seconds(1))
        return;
    last = now;
    int pct = 0;
    size_t n = sizeof(pct);
    rusage usage{};
    if (sysctlbyname("kern.memorystatus_level", &pct, &n, nullptr, 0) ||
        getrusage(RUSAGE_SELF, &usage))
        throw std::runtime_error("memory check failed");
    if (start)
        std::cerr << "start_free_percent=" << pct << "\n";
    if (pct < (start ? 50 : 40) || usage.ru_maxrss > 2000000000L)
        throw std::runtime_error("memory stop, free percent " + std::to_string(pct));
}

struct Path {
    int a, b, c;
}; // indices in an oriented 3-link staple
struct Link {
    int idx, z, dir;
    bool corner;
    Q field;
    std::array<Path, 4> paths;
};
struct Geometry {
    int m, L;
    std::vector<Link> active;
    std::vector<int> vertical;
    std::array<int, 3> corner{};
    using Site = std::array<int, 3>;
    int idx(Site p, int mu) const {
        for (int &i : p)
            i = (i + L) % L;
        return 3 * ((p[2] * L + p[1]) * L + p[0]) + mu;
    }
    Geometry(int side, bool periodic, const std::string &name, double beta)
        : m(side), L(periodic ? m : m + 2) {
        int count = m * m * m;
        vertical.reserve(count);
        for (int z = 0; z < m; z++)
            for (int y = 0; y < m; y++)
                for (int x = 0; x < m; x++) {
                    Site p{x, y, z};
                    for (int mu = 0; mu < 3; mu++) {
                        bool tip = x == m - 1 && y == m - 1 && z == m - 1;
                        int id = idx(p, mu);
                        if (tip)
                            corner[mu] = id;
                        if (mu == 2)
                            vertical.push_back(id);
                        if (name == "sheet" && mu != 2)
                            continue;
                        Link e{id, z, mu, tip, {}, {}};
                        if (name == "uniform" ||
                            ((name == "a" || name == "wilson-a" || name == "frozen") && mu != 2) ||
                            (name == "surface" && (mu != 2 || z != m - 1)))
                            e.field = (2 * beta) * one;
                        if (name == "frustrated") {
                            const Q axes[3] = {{0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}};
                            e.field = (2 * beta) * axes[mu];
                        }
                        int j = 0;
                        for (int nu = 0; nu < 3; nu++)
                            if (nu != mu) {
                                Site f = p, h = p, back = p;
                                f[nu]++;
                                h[mu]++;
                                back[nu]--;
                                e.paths[j++] = {idx(p, nu), idx(f, mu), idx(h, nu)};
                                h[nu]--;
                                e.paths[j++] = {idx(back, nu), idx(back, mu), idx(h, nu)};
                            }
                        active.push_back(e);
                    }
                }
    }
};
using Field = std::vector<Q>;
Q parameter(const Field &u, const Link &e, double beta) {
    Q sum{};
    for (int j = 0; j < 4; j += 2) {
        auto f = e.paths[j], b = e.paths[j + 1];
        sum = sum + (u[f.a] * u[f.b]) * conj(u[f.c]) + (conj(u[b.a]) * u[b.b]) * u[b.c];
    }
    return e.field + beta * sum;
}
struct Chain {
    RNG rng;
    Field u;
    Chain(const Geometry &g, const Field &exterior, uint64_t seed, bool hot)
        : rng(seed), u(exterior) {
        for (const auto &e : g.active)
            u[e.idx] = hot ? draw({}, rng) : one;
    }
};
enum Obs { SiteLinks, Planes, Top, Corner, NumObs };
using Totals = std::array<double, NumObs>;
Totals sweep(Chain &c, const Geometry &g, double beta) {
    guard();
    Totals change{};
    std::uniform_int_distribution<int> choose(0, int(g.active.size()) - 1);
    for (size_t i = 0; i < g.active.size(); i++) {
        const Link &e = g.active[choose(c.rng)];
        Q next = draw(parameter(c.u, e, beta), c.rng), delta = next - c.u[e.idx];
        c.u[e.idx] = next;
        double sq = dot(delta, delta);
        if (e.dir == 2) {
            change[SiteLinks] += sq;
            change[Planes] += sq;
            if (e.z == g.m - 1)
                change[Top] += sq;
        }
        if (e.corner)
            change[Corner] += sq;
    }
    return change;
}
Field exterior(const Geometry &g, const std::string &name, double beta) {
    Field base(3 * g.L * g.L * g.L, one);
    if (name != "wilson" && name != "wilson-a" && name != "frozen")
        return base;
    Geometry torus(g.L, true, "zero", beta);
    Chain bath(torus, base, 900000 + g.m, true);
    for (int t = 0; t < 256; t++)
        sweep(bath, torus, beta);
    if (name == "frozen")
        for (size_t i = 0; i < base.size(); i++)
            if (i % 3 != 2)
                bath.u[i] = one;
    return bath.u;
}

using Snapshot = std::array<Field, NumObs>;
void difference(Snapshot &out, const Chain &a, const Chain &b, const Geometry &g) {
    out[SiteLinks].resize(g.vertical.size());
    out[Planes].assign(g.m, {});
    int i = 0;
    for (int id : g.vertical) {
        Q d = a.u[id] - b.u[id];
        out[SiteLinks][i] = d;
        int z = i / (g.m * g.m);
        out[Planes][z] = out[Planes][z] + d;
        i++;
    }
    out[Top].assign(1, out[Planes].back());
    Q c{};
    for (int id : g.corner)
        c = c + (a.u[id] - b.u[id]);
    out[Corner].assign(1, c);
}
Totals inner(const Snapshot &a, const Snapshot &b) {
    Totals x{};
    for (int o = 0; o < NumObs; o++)
        for (size_t i = 0; i < a[o].size(); i++)
            x[o] += dot(a[o][i], b[o][i]);
    return x;
}

void measure(const Geometry &g, const Field &base, const std::string &name, bool periodic,
             double beta, int rep, int burn, int steps, uint64_t seed) {
    Chain cold(g, base, seed, false), hot(g, base, seed + 1, true);
    for (int i = 0; i < burn; i++) {
        sweep(cold, g, beta);
        sweep(hot, g, beta);
    }
    for (int half = 0; half < 2; half++) {
        Totals energy{}, var{}, cov[2]{}, norm[2]{}, prev_sq[3]{};
        Snapshot history[3];
        for (int i = 0; i < steps / 2; i++) {
            auto e1 = sweep(cold, g, beta), e2 = sweep(hot, g, beta);
            int j = i % 3;
            difference(history[j], cold, hot, g);
            prev_sq[j] = inner(history[j], history[j]);
            for (int o = 0; o < NumObs; o++) {
                energy[o] += (e1[o] + e2[o]) / 4;
                var[o] += prev_sq[j][o] / 2;
            }
            for (int k = 1; k <= std::min(i, 2); k++) {
                int prev = (j + 3 - k) % 3;
                Totals cross = inner(history[j], history[prev]);
                for (int o = 0; o < NumObs; o++) {
                    cov[k - 1][o] += cross[o];
                    norm[k - 1][o] += (prev_sq[j][o] + prev_sq[prev][o]) / 2;
                }
            }
        }
        const char *obs[] = {"links", "planes", "top", "corner"};
        for (int o = 0; o < NumObs; o++)
            std::cout << (periodic ? "torus" : "box") << ',' << g.m << ',' << name << ',' << beta
                      << ',' << g.active.size() << ',' << rep << ',' << seed << ',' << half << ','
                      << steps / 2 << ',' << obs[o] << ',' << energy[o] << ',' << var[o] << ','
                      << cov[0][o] << ',' << norm[0][o] << ',' << cov[1][o] << ',' << norm[1][o]
                      << '\n';
        std::cout.flush();
    }
}

// Independent action path: enumerate each positive plaquette on the embedding torus.
double action(const Geometry &g, const Field &u, double beta) {
    double a = 0;
    for (int x = 0; x < g.L; x++)
        for (int y = 0; y < g.L; y++)
            for (int z = 0; z < g.L; z++) {
                Geometry::Site p{x, y, z};
                for (int mu = 0; mu < 3; mu++)
                    for (int nu = mu + 1; nu < 3; nu++) {
                        auto pm = p, pn = p;
                        pm[mu]++;
                        pn[nu]++;
                        Q loop = u[g.idx(p, mu)] * u[g.idx(pm, nu)] * conj(u[g.idx(pn, mu)]) *
                                 conj(u[g.idx(p, nu)]);
                        a += beta * loop.a;
                    }
            }
    for (const auto &e : g.active)
        a += dot(u[e.idx], e.field);
    return a;
}
void selftest() {
    RNG r(7001);
    for (bool periodic : {false, true}) {
        Geometry g(3, periodic, "frustrated", 1.02);
        Field u(3 * g.L * g.L * g.L);
        for (auto &v : u)
            v = draw({}, r);
        double err = 0;
        for (const auto &e : g.active) {
            double before = action(g, u, 1.02);
            Q b = parameter(u, e, 1.02), next = draw({}, r), delta = next - u[e.idx];
            u[e.idx] = next;
            err = std::max(err, std::abs(action(g, u, 1.02) - before - dot(b, delta)));
        }
        std::cout << "action periodic=" << periodic << " max_error=" << err << "\n";
        if (err > 1e-10)
            throw std::runtime_error("staple/action disagreement");
    }
    const Q pole{0.5, -0.5, 0.5, -0.5};
    for (double k : {0., 0.03, 1.02, 6.12}) {
        double a = 0, aa = 0, z = 0;
        for (int i = 0; i < 10000; i++) {
            double angle = (i + 0.5) * std::acos(-1.) / 10000, v = std::cos(angle);
            double w = std::pow(std::sin(angle), 2) * std::exp(k * v);
            a += w * v;
            aa += w * v * v;
            z += w;
        }
        a /= z;
        aa /= z;
        double mean = 0, second = 0, err = 0;
        Q meanq{};
        for (int i = 0; i < 200000; i++) {
            Q q = draw(k * pole, r);
            double v = dot(q, pole);
            mean += v / 200000;
            second += v * v / 200000;
            meanq = meanq + (1. / 200000) * q;
            err = std::max(err, std::abs(dot(q, q) - 1));
        }
        Q residual = meanq - mean * pole;
        std::cout << "k=" << k << " theory=" << a << " sampled=" << mean << " theory2=" << aa
                  << " sampled2=" << second << " transverse=" << std::sqrt(dot(residual, residual))
                  << " norm_error=" << err << "\n";
        if (std::abs(mean - a) > 0.006 || std::abs(second - aa) > 0.006 ||
            dot(residual, residual) > 0.006 * 0.006 || err > 1e-12)
            throw std::runtime_error("sampler check failed");
    }
}
int main(int argc, char **argv) try {
    std::cout << std::setprecision(16);
    if (argc == 2 && std::string(argv[1]) == "--check") {
        selftest();
        return 0;
    }
    if (argc != 10)
        throw std::runtime_error("geometry m case beta pairs burn sweeps seed_base replica_offset");
    std::string shape = argv[1], name = argv[3];
    int m = std::stoi(argv[2]), pairs = std::stoi(argv[5]), burn = std::stoi(argv[6]);
    int steps = std::stoi(argv[7]), offset = std::stoi(argv[9]);
    uint64_t seed = std::stoull(argv[8]);
    double beta = std::stod(argv[4]);
    std::vector<std::string> names = {"zero",     "uniform", "a",       "frozen",    "wilson",
                                      "wilson-a", "sheet",   "surface", "frustrated"};
    bool periodic = shape == "torus";
    if ((!periodic && shape != "box") || m < 3 || m > 100 || pairs < 1 || burn < 0 || steps < 8 ||
        steps % 2 || offset < 0 || !std::isfinite(beta) || beta < 0 || beta > 1.02 ||
        std::find(names.begin(), names.end(), name) == names.end() ||
        (periodic && (name == "wilson" || name == "wilson-a" || name == "frozen")) ||
        (!periodic && name == "sheet"))
        throw std::runtime_error("invalid parameters");
    guard(true);
    Geometry g(m, periodic, name, beta);
    Field base = exterior(g, name, beta);
    std::cout
        << "geometry,m,field,beta,N,rep,seed,half,steps,obs,energy,var,cov1,norm1,cov2,norm2\n";
    for (int i = offset; i < offset + pairs; i++)
        measure(g, base, name, periodic, beta, i, burn, steps, seed + 2 * i);
    return std::cout ? 0 : 1;
} catch (const std::exception &e) {
    std::cerr << e.what() << "\n";
    return 1;
}
