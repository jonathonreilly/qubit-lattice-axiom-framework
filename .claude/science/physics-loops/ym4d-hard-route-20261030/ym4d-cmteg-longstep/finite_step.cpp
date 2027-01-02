// Finite one-loop Wilson trace on a spatial torus. Basis and normalization:
// .claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-slabkernel/gauge_trace.py
// Usage: finite_step space_time_dimension n child_height step_ratio [--plain-poles]
// All outputs are floating-point guides. Single-threaded and O(h+n) storage.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Real = double;
constexpr Real pi = 3.141592653589793238462643383279502884;

struct Sum {
    Real value = 0, error = 0;
    void add(Real x) {
        Real y = x - error;
        Real next = value + y;
        error = (next - value) - y;
        value = next;
    }
};

struct Mode {
    Real lambda, off_weight = 0, orbital_pole = 0, spin_pole = 0;
};

struct TimeTrace {
    int dim, h;
    bool center_poles;
    std::vector<Mode> modes;
    Real zero_su, zero_u1;

    TimeTrace(int dimension, int height, bool center)
        : dim(dimension), h(height), center_poles(center), modes(h) {
        for (int j = 0; j < h; ++j)
            modes[j].lambda = 4 * std::pow(std::sin(pi * j / (2*h)), 2);
        // t has diagonal h/2. Its other nonzero matrix elements have
        // opposite reflection parity. J maps N midpoints to D sites.
        for (int j = 0; j < h; ++j) {
            for (int l = j+1; l < h; l += 2) {
                Real plus = pi*(j+l)/(2*h), minus = pi*(j-l)/(2*h);
                Real sp = std::sin(plus), sm = std::sin(minus);
                Real cp = std::cos(plus), cm = std::cos(minus);
                Real ndj = std::sqrt((j == 0 ? 1.0 : 2.0)/h);
                Real ndl = std::sqrt(2.0/h);
                Real td = j == 0 ? 0 : (1/(sp*sp)-1/(sm*sm))/(2*h);
                Real tn = -ndj*ndl*(cp/(sp*sp)+cm/(sm*sm))/4;
                Real weight = (dim-3)*td*td + tn*tn;
                // lambda_l-lambda_j in a form regular near the band ends.
                Real gap = -4*sp*sm;
                modes[j].off_weight += weight;
                modes[l].off_weight += weight;
                Real pole = 2*weight/gap;
                modes[j].orbital_pole += pole;
                modes[l].orbital_pole -= pole;
                Real jl = j == 0 ? 0 : ndl*ndl*std::cos(pi*l/(2*h))*(cp/sp + cm/sm);
                Real lj = ndl*ndj*std::cos(pi*j/(2*h))*(cp/sp - cm/sm);
                Real spin = (jl*jl + lj*lj)/gap;
                modes[j].spin_pole += spin;
                modes[l].spin_pole -= spin;
            }
        }
        Sum moment;
        for (int t = 1; t < h; ++t) {
            Real f = Real(t)/h;
            moment.add(f*f*t*(1-f));
        }
        // Raw E derivatives, E = theta/h. Remove the common wall frame only.
        zero_u1 = -(h-1.0);
        zero_su = 16*(dim-2)*Real(h)*h*moment.value
                  - (2.0/3)*(Real(h)*h-1) + zero_u1;
    }

    std::array<Real,2> line(int n, Real transverse) const {
        // Average over the distinguished momentum before summing the others.
        // B=<g>, C=<cos(k)g>, S=<sin(k)^2 g>, P=<cos(k/2)^2 g>,
        // W=C-2<sin(k)^2 g^2>, with g=1/(a+2-2cos k).
        Sum su, ab;
        bool punctured = transverse == 0;
        Real mass = punctured ? 1-1.0/n : 1;
        const Real winding_cutoff = 2*(std::cosh(std::min(750.0/n, 40.0))-1);
        auto averages = [&](Real a) {
            Real B, C, S, P, W;
            if (a == 0) {
                B = (Real(n)*n-1)/(12*n);
                C = B-mass/2;
                S = 0.5-1.0/n;
                P = B-mass/4;
                W = -B;
            } else {
                Real r = std::sqrt(a*(a+4)), A = a+2;
                Real inv = 1/(A+r);
                Real winding = 0;
                // Above this cutoff exp(-n*omega) is below double range.
                if (a < winding_cutoff || n < 19)
                    winding = std::exp(-n*2*std::asinh(std::sqrt(a)/2));
                Real tail = winding/(1-winding);
                B = (1+2*tail)/r;
                C = (2*inv + A*tail)/r;
                S = inv - r*tail/2;
                P = (1+a/4)*B-0.25;
                W = n*tail/(1-winding);
                if (punctured) {
                    Real subtract = 1/(n*a);
                    B -= subtract;
                    C -= subtract;
                    P -= subtract;
                    W -= subtract;
                }
            }
            return std::array<Real,5>{B, C, S, P, W};
        };
        // Subtract the line joining the spectral endpoints before applying
        // the divided-difference weights. Constant terms sum to zero. For
        // the linear term the orbital pole moment is -sum(off_weight), and
        // the mixed moment is -||J||_HS^2 = -2(h-1).
        auto left = averages(transverse);
        auto right = center_poles ? averages(transverse+4) : left;
        Real slope_s = (right[2]-left[2])/4, slope_p = (right[3]-left[3])/4;
        su.add(32*(h-1)*slope_p);
        for (int j = 0; j < h; ++j) {
            const Mode &m = modes[j];
            Real a = transverse + m.lambda;
            auto [B, C, S, P, W] = (j == 0 ? left : averages(a));
            bool low = m.lambda < 2;
            const auto &end = low ? left : right;
            Real distance = low ? m.lambda : m.lambda-4;
            Real centered_s = center_poles ? (S-end[2])-slope_s*distance : S;
            Real centered_p = center_poles ? (P-end[3])-slope_p*distance : P;
            int scalar_count = j == 0 ? 1 : dim-2;
            int contact_count = j == 0 ? 1 : 2;
            Real orb = 8*m.off_weight*(C+2*slope_s) - 16*m.orbital_pole*centered_s
                     + 2*Real(h)*h*scalar_count*W;
            Real charged = orb - 2*contact_count*B - 8*m.spin_pole*centered_p;
            Real neutral = -(mass - a*B) - m.lambda*B;
            su.add(2*charged + neutral);
            ab.add(neutral);
        }
        return {su.value, ab.value};
    }
};

std::array<Real,2> trace(int dim, int n, int h, bool center_poles) {
    TimeTrace time(dim,h,center_poles);
    const int end = n/2;
    std::vector<Real> hat(end+1);
    std::vector<int> sign(end+1,2);
    for (int k = 0; k <= end; ++k)
        hat[k] = 4*std::pow(std::sin(pi*k/n),2);
    sign[0] = 1;
    if (n%2 == 0) sign[end] = 1;
    Sum su, ab;
    su.add(time.zero_su/n);
    ab.add(time.zero_u1/n);
    std::uint64_t count = 0;
    auto line = [&](Real u, int weight) {
        auto val = time.line(n,u);
        su.add(weight*val[0]);
        ab.add(weight*val[1]);
        count += weight;
    };
    for (int a = 0; a <= end; ++a) {
        for (int b = a; b <= end; ++b) {
            if (dim == 4) {
                line(hat[a]+hat[b],sign[a]*sign[b]*(a == b ? 1 : 2));
            } else {
                for (int c = b; c <= end; ++c) {
                    int perms = (a == c) ? 1 : ((a == b || b == c) ? 3 : 6);
                    line(hat[a]+hat[b]+hat[c],sign[a]*sign[b]*sign[c]*perms);
                }
            }
        }
    }
    std::uint64_t expected = std::uint64_t(n)*n;
    if (dim == 5) expected *= n;
    if (count != expected) throw std::runtime_error("transverse weight mismatch");
    Real norm = 2.0*h*count;
    return {su.value/norm, ab.value/norm};
}

int main(int argc, char** argv) {
    if (argc != 5 && (argc != 6 || std::string(argv[5]) != "--plain-poles")) return 2;
    int dim = std::stoi(argv[1]), n = std::stoi(argv[2]);
    int d = std::stoi(argv[3]), s = std::stoi(argv[4]);
    if ((dim != 4 && dim != 5) || n < 2 || d < 1 || s < 2 ||
        d > 8192/s || n > 8192) return 2;
    bool center_poles = argc == 5;
    auto child = trace(dim,n,d,center_poles), parent = trace(dim,n,s*d,center_poles);
    std::cout << std::setprecision(15) << dim << ',' << n << ',' << d << ',' << s
              << ',' << child[0] << ',' << parent[0] << ',' << child[0]-parent[0]
              << ',' << child[1] << ',' << parent[1] << ',' << child[1]-parent[1] << '\n';
}
