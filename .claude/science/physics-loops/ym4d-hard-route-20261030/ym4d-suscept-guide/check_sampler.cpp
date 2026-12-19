// Positive-coupling checks of the shared update, separate from the B=0 null.
#define main other_guide_main
#include "../runs/gap-descent-mc-astra/su2_guarded.cpp"
#undef main
#include <sys/sysctl.h>

bool enough_memory(int floor) {
    memory_gate();
    int free=-1;
    size_t size=sizeof(free);
    return sysctlbyname("kern.memorystatus_level",&free,&size,nullptr,0)==0 && free>=floor;
}

int main() {
    if (!enough_memory(50)) return 1;
    std::cout << std::setprecision(12);
    for (int b: {2,4,6,12}) {
        if (!enough_memory(40)) return 1;
        Lattice lat(b,1,1,1,false,71044+b,true);
        int x=lat.V-1, mu=2;
        Q before=lat.U[4*x+mu], after=lat.haar();
        Q staple=lat.staple(lat.U,x,mu);
        // lat.action() sums positive traces; the target action is P minus this.
        double old_sum=lat.action();
        lat.U[4*x+mu]=after;
        double new_sum=lat.action();
        double delta_error=std::abs((old_sum-new_sum)-dot(add(before,scale(after,-1)),staple));
        lat.sweep(true);
        double reflection_error=std::abs(lat.action()-new_sum);
        std::cout << "side=" << b << " change_error=" << delta_error
                  << " reflection_error=" << reflection_error << "\n";
        if (delta_error>1.e-8 || reflection_error>1.e-8) return 2;
    }
    Lattice lat(2,1,1,1,false,79014,false);
    for (double a: {0.5,6.,32.,150.}) {
        if (!enough_memory(40)) return 1;
        // Haar angle density times the Wilson tilt, midpoint quadrature.
        double norm=0, weighted=0, sum=0, square=0;
        constexpr int grid=8192, draws=131072;
        for (int j=0;j<grid;++j) {
            double theta=(j+0.5)*std::acos(-1.0)/grid, z=std::cos(theta);
            double weight=std::exp(a*(z-1))*std::pow(std::sin(theta),2);
            norm+=weight;
            weighted+=z*weight;
        }
        for (int j=0;j<draws;++j) {
            double z=lat.hb(a)[0];
            sum+=z; square+=z*z;
        }
        double mean=sum/draws, se=std::sqrt((square/draws-mean*mean)/(draws-1));
        double error=mean-weighted/norm;
        std::cout << "force=" << a << " mean_error=" << error << " se=" << se << "\n";
        if (std::abs(error)>5*se) return 3;
    }
    return 0;
}
