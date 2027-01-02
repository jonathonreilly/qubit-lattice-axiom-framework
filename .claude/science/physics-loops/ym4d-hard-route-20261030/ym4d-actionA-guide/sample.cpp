// The lattice, heat bath, microcanonical sweep and RSS guard are the lane's.
#define main legacy_main
#include "../runs/gap-descent-mc-astra/su2_guarded.cpp"
#undef main
#include <sys/sysctl.h>

int free_pct() {
    int value = -1;
    size_t len = sizeof(value);
    if (sysctlbyname("kern.memorystatus_level", &value, &len, nullptr, 0)
        || value < 0 || value > 100) throw std::runtime_error("memory sensor");
    return value;
}

double winding2(Lattice& lat) {
    double sum = 0;
    for (int mu=0; mu<4; ++mu) for (int x=0; x<lat.V; ++x) {
        if (lat.coord[x][mu]) continue;
        int y = x;
        Q line{1,0,0,0};
        for (int j=0; j<lat.L; ++j) {
            line = mul(line, lat.U[4*y+mu]);
            y = lat.up[y][mu];
        }
        sum += line[0]*line[0];
    }
    return sum*lat.L/(4.*lat.V);
}

int main(int argc, char** argv) {
    try {
        if (argc!=7) throw std::runtime_error("side beta hot seed burn count");
        int side=std::stoi(argv[1]), hot=std::stoi(argv[3]);
        double beta=std::stod(argv[2]);
        auto seed=std::stoull(argv[4]);
        int burn=std::stoi(argv[5]), count=std::stoi(argv[6]);
        if (!(side==2 || side==3 || side==4 || side==6 || side==8)
            || !(beta==0 || beta==2.2 || beta==4 || beta==8)
            || (hot!=0 && hot!=1) || burn<0 || count<1)
            throw std::runtime_error("invalid chain");
        using Clock = std::chrono::steady_clock;
        auto start=Clock::now();
        int low=free_pct();
        if (low<50) throw std::runtime_error("below 50 percent at start");
        Lattice lat(side,beta,beta,beta,false,seed,hot);
        std::cout << std::setprecision(17) << "action,winding2\n";
        for (int j=-burn; j<count; ++j) {
            if (j%8==0) {
                memory_gate();
                low=std::min(low, free_pct());
                if (low<40 || Clock::now()-start>std::chrono::seconds(1090))
                    throw std::runtime_error("memory or wall clock stop");
            }
            if (beta==0) for (auto& link:lat.U) link=lat.haar();
            else lat.cycle(1);
            if (j<0) continue;
            double action=0;
            for (int x=0; x<lat.V; ++x) for (int mu=0; mu<4; ++mu)
                for (int nu=mu+1; nu<4; ++nu) action+=1-lat.loop(lat.U,x,mu,nu)[0];
            std::cout << action << ',';
            if (j%16==0) std::cout << winding2(lat);
            std::cout << '\n';
        }
        if (!std::cout.flush()) throw std::runtime_error("write failure");
        std::cerr << side << ',' << beta << ',' << hot << ',' << seed << ',' << burn
                  << ',' << count << ',' << low << ','
                  << std::chrono::duration<double>(Clock::now()-start).count() << '\n';
    } catch (const std::exception& error) { std::cerr << error.what() << '\n'; return 1; }
}
