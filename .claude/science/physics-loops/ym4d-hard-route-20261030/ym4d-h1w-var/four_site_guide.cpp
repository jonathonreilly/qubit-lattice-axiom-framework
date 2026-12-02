// Monte Carlo guide for the four-site spatial period. Prints only batch summaries.
// Compile with c++ -std=c++17 -O3. A configuration has at most 256 quaternions.
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <random>
#include <stdexcept>

struct Q { double c, x, y, z; };
Q operator+(Q a, Q b) { return {a.c+b.c, a.x+b.x, a.y+b.y, a.z+b.z}; }
Q operator*(double k, Q a) { return {k*a.c, k*a.x, k*a.y, k*a.z}; }
Q conj(Q a) { return {a.c,-a.x,-a.y,-a.z}; }
double dot(Q a, Q b) { return a.c*b.c+a.x*b.x+a.y*b.y+a.z*b.z; }
Q operator*(Q a, Q b) {
    return {a.c*b.c-a.x*b.x-a.y*b.y-a.z*b.z, a.c*b.x+a.x*b.c+a.y*b.z-a.z*b.y,
            a.c*b.y+a.y*b.c+a.z*b.x-a.x*b.z, a.c*b.z+a.z*b.c+a.x*b.y-a.y*b.x};
}
constexpr Q unit{1,0,0,0};
constexpr int side=4, sites=side*side*side;
Q cross(Q a, Q b) { return {0,a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x}; }

// b denotes a score derivative per site. Q is the per-site divergence Gram matrix.
enum CostEntry {
    bRamp, bComm, qRR, qRC, qCC, bTemporal, qRT, qCT, qTT, costCount
};
using Costs = std::array<double,costCount>;

struct Slab {
    int height;
    double beta;
    std::mt19937_64 generator;
    std::normal_distribution<double> normal{0,1};
    std::uniform_real_distribution<double> uniform{0,1};
    std::array<Q,sites> spin;
    std::array<std::array<Q,3>,sites> link;
    int plus[sites][3], minus[sites][3];

    Slab(int d, int b, std::uint64_t seed) : height(d), beta(b), generator(seed) {
        for (int x=0; x<sites; ++x) {
            spin[x]=unit;
            for (int i=0, step=1; i<3; ++i, step*=side) {
                link[x][i]=unit;
                int coord=(x/step)%side;
                plus[x][i]=x+step*(coord==side-1 ? 1-side : 1);
                minus[x][i]=x+step*(coord==0 ? side-1 : -1);
            }
        }
    }

    Q draw(Q field) {
        double norm=std::sqrt(dot(field,field)), k=beta*norm;
        if (k<1) {
            for (;;) {
                Q q{normal(generator),normal(generator),normal(generator),normal(generator)};
                double length=std::sqrt(dot(q,q));
                if (length==0) continue;
                q=(1/length)*q;
                if (uniform(generator)<std::exp(beta*dot(q,field)-k)) return q;
            }
        }
        for (;;) {
            double x=normal(generator), y=normal(generator), z=normal(generator);
            double radius=x*x+y*y+z*z;
            double t=radius/(2*k); // t = 1 - scalar
            if (t>=2 || radius==0 || uniform(generator)>std::sqrt(1-t/2)) continue;
            double s=std::sqrt(t*(2-t)/radius);
            return ((1/norm)*field)*Q{1-t,s*x,s*y,s*z};
        }
    }

    void sweep() {
        for (int x=0; x<sites; ++x) {
            Q h{};
            for (int i=0; i<3; ++i) {
                int y=minus[x][i];
                h=h+link[x][i]*spin[plus[x][i]]+conj(link[y][i])*spin[y];
            }
            spin[x]=draw(h);
        }
        if (height==2)
            for (int x=0; x<sites; ++x) for (int i=0; i<3; ++i)
                link[x][i]=draw(staple(x,i));
    }

    Q staple(int x, int i) const {
        Q h=unit+spin[x]*conj(spin[plus[x][i]]);
        for (int j=0; j<3; ++j) if (j!=i) {
            int y=minus[x][j];
            h=h+link[x][j]*link[plus[x][j]][i]*conj(link[plus[x][i]][j]);
            h=h+conj(link[y][j])*link[y][i]*link[plus[y][i]][j];
        }
        return h;
    }

    Costs costs() const {
        Costs total{};
        for (int i=0; i<3; ++i) {
            Q ramp{}, comm{}, temporal{};
            for (int x=0; x<sites; ++x) {
                Q b=link[x][i], force=beta*(staple(x,i)*conj(b));
                total[bRamp]+=beta*b.c;
                total[bComm]+=2*beta*(1-b.c*b.c)/3;
                b.c=0;
                force.c=0;
                ramp=ramp+force;
                comm=comm+cross(force,b)+(-2)*b;
                Q j=b+link[minus[x][i]][i], divergence{};
                j.c=0;
                for (int k=0; k<3; ++k)
                    divergence=divergence+link[minus[x][k]][k]+(-1)*link[x][k];
                total[bTemporal]+=2*beta*dot(j,j)/3;
                temporal=temporal+beta*cross(divergence,j)+(-2)*j;
            }
            total[qRR]+=dot(ramp,ramp)/3;
            total[qRC]+=dot(ramp,comm)/3;
            total[qCC]+=dot(comm,comm)/3;
            total[qRT]+=dot(ramp,temporal)/3;
            total[qCT]+=dot(comm,temporal)/3;
            total[qTT]+=dot(temporal,temporal)/3;
        }
        for (double &v : total) v/=3*sites;
        return total;
    }

    double stiffness() const {
        double total=0;
        for (int i=0; i<3; ++i) {
            Q s{};
            for (int x=0; x<sites; ++x) {
                s=s+(height==1 ? spin[x]*conj(spin[plus[x][i]]) : link[x][i]);
            }
            total+=beta*s.c-beta*beta*(s.x*s.x+s.y*s.y+s.z*s.z)/3;
        }
        return height*total/(3*sites);
    }
};

struct Estimate { double mean, error; };
constexpr int cost_batches=24;
using Blocks=std::array<Costs,cost_batches>;

Estimate run(int d, int b, Blocks &saved) {
    constexpr int warm=400, batches=cost_batches, sweeps=90;
    Slab slab(d,b,5727961+1903*d+829*b);
    for (int i=0; i<warm; ++i) slab.sweep();
    double mean=0, centered=0;
    for (int batch=1; batch<=batches; ++batch) {
        double block=0;
        for (int i=0; i<sweeps; ++i) {
            slab.sweep();
            block+=slab.stiffness();
            if (d==2 && b==2) {
                Costs c=slab.costs();
                for (unsigned k=0; k<c.size(); ++k) saved[batch-1][k]+=c[k]/sweeps;
            }
        }
        block/=sweeps;
        double delta=block-mean;
        mean+=delta/batch;
        centered+=delta*(block-mean);
    }
    return {mean,std::sqrt(centered/(batches*(batches-1)))};
}

double trial(const Blocks &blocks, int omit, bool report, bool includeTemporal) {
    Costs a{};
    for (int j=0; j<cost_batches; ++j) if (j!=omit)
        for (unsigned k=0; k<a.size(); ++k) a[k]+=blocks[j][k]/(cost_batches-(omit>=0));
    double det=a[qRR]*a[qCC]-a[qRC]*a[qRC];
    if (!(a[qRR]>0 && det>0)) throw std::runtime_error("Indefinite ramp/commutator Gram estimate");
    double ramp=(a[qCC]*a[bRamp]-a[qRC]*a[bComm])/det;
    double comm=(a[qRR]*a[bComm]-a[qRC]*a[bRamp])/det;
    if (report && !includeTemporal)
        std::printf("beta=2 bR %.6f bC %.6f Qrr %.6f Qrc %.6f Qcc %.6f lambda %.6f eta %.6f\n",
                    a[bRamp],a[bComm],a[qRR],a[qRC],a[qCC],ramp,comm);
    double rhs=2*(a[bRamp]-ramp*a[bRamp]-comm*a[bComm]);
    if (!includeTemporal) return rhs;
    double projectionR=(a[qCC]*a[qRT]-a[qRC]*a[qCT])/det;
    double projectionC=(a[qRR]*a[qCT]-a[qRC]*a[qRT])/det;
    double variance=a[qTT]-a[qRT]*projectionR-a[qCT]*projectionC;
    if (!(variance>0)) throw std::runtime_error("Nonpositive temporal residual variance");
    double gain=a[bTemporal]-a[qRT]*ramp-a[qCT]*comm;
    if (report)
        std::printf("temporal bT %.6f Qrt %.6f Qct %.6f Qtt %.6f coefficient %.6f\n",
                    a[bTemporal],a[qRT],a[qCT],a[qTT],gain/variance);
    return rhs-2*gain*gain/variance;
}

int main() {
    std::puts("GUIDE n=4, beta H1 H2 D batch_SE(D)");
    for (int b : {1,2,4,8}) {
        Blocks blocks{};
        Estimate a=run(1,b,blocks), c=run(2,b,blocks);
        std::printf("%d %.6f %.6f %.6f %.6f\n", b,a.mean,c.mean,a.mean-c.mean,
                    std::hypot(a.error,c.error));
        if (b==2) for (bool temporal : {false,true}) {
            double optimum=trial(blocks,-1,true,temporal), mean=0, centered=0;
            for (int j=0; j<cost_batches; ++j) {
                double v=trial(blocks,j,false,temporal), delta=v-mean;
                mean+=delta/(j+1);
                centered+=delta*(v-mean);
            }
            double error=std::sqrt(centered*(cost_batches-1)/cost_batches);
            std::printf("trial RHS %.6f, RHS-H1 %.6f, jackknife_SE %.6f\n",
                        optimum,optimum-a.mean,std::hypot(error,a.error));
        }
    }
}
