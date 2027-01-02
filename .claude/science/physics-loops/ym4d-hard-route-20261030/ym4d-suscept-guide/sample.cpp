// Isotropic periodic 4D Wilson field; reuse the lane's quaternion heat bath.
#define main prior_guide_main
#include "../runs/gap-descent-mc-astra/su2_guarded.cpp"
#undef main
#include <algorithm>
#include <sys/sysctl.h>

using Clock = std::chrono::steady_clock;
int free_percent() {
    int percent = -1;
    size_t size = sizeof(percent);
    if (sysctlbyname("kern.memorystatus_level", &percent, &size, nullptr, 0) != 0 ||
        percent < 0 || percent > 100) throw std::runtime_error("memory level unavailable");
    return percent;
}

void guard(Clock::time_point start) {
    memory_gate();
    if (free_percent() < 40) throw std::runtime_error("under 40 percent free memory");
    if (Clock::now()-start > std::chrono::seconds(1090))
        throw std::runtime_error("chain time limit");
}

// Positive oriented plaquettes, including distinct based faces on the 2-cube.
double total_action(Lattice& lat) {
    double sum = 0;
    for (int x=0; x<lat.V; ++x)
        for (int mu=0; mu<4; ++mu)
            for (int nu=mu+1; nu<4; ++nu)
                sum += 1 - lat.loop(lat.U,x,mu,nu)[0];
    return sum;
}

double winding_square(Lattice& lat) {
    double sum = 0;
    for (int mu=0; mu<4; ++mu) {
        for (int x=0; x<lat.V; ++x) {
            if (lat.coord[x][mu] != 0) continue;
            Q line{1,0,0,0};
            int y=x;
            for (int j=0; j<lat.L; ++j) {
                line=mul(line,lat.U[4*y+mu]);
                y=lat.up[y][mu];
            }
            sum += line[0]*line[0];
        }
    }
    return sum * lat.L / (4.0 * lat.V);
}

int main(int argc, char** argv) {
    try {
        if (argc!=8) throw std::runtime_error("side B hot seed burn blocks width");
        int b=std::stoi(argv[1]), B=std::stoi(argv[2]), hot=std::stoi(argv[3]);
        auto seed=std::stoull(argv[4]);
        int burn=std::stoi(argv[5]), blocks=std::stoi(argv[6]), width=std::stoi(argv[7]);
        if (!(b==2 || b==4 || b==6 || b==12) || B<0 || B>32 ||
            (hot!=0 && hot!=1) || burn<0 || blocks<1 || width<1)
            throw std::runtime_error("invalid chain inputs");
        if (free_percent()<50) throw std::runtime_error("under 50 percent free at start");
        auto start=Clock::now();
        Lattice lat(b,B,B,B,false,seed,hot);
        // A zero-staple Haar draw at each link is an independent whole-field null.
        auto advance=[&]() {
            if (B) lat.cycle(1);
            else for (auto& link:lat.U) link=lat.haar();
        };
        for (int i=0; i<burn; ++i) {
            if (i%8==0) guard(start);
            advance();
        }
        std::cout << "block,n,A,A2,winding2\n" << std::setprecision(17);
        for (int block=0; block<blocks; ++block) {
            double first=0, second=0, wind=0;
            int wind_count=0;
            for (int j=0; j<width; ++j) {
                if (j%8==0) guard(start);
                advance();
                const double action=total_action(lat);
                first+=action;
                second+=action*action;
                if (j%8==0) {wind+=winding_square(lat); ++wind_count;}
            }
            std::cout << block << "," << width << "," << first/width << ","
                      << second/width << "," << wind/wind_count << "\n";
        }
        if (!std::cout.flush()) throw std::runtime_error("output write failed");
        std::cerr << "side=" << b << " B=" << B << " hot=" << hot << " seed=" << seed
                  << " burn=" << burn << " blocks=" << blocks << " width=" << width
                  << " seconds=" << std::chrono::duration<double>(Clock::now()-start).count()
                  << " free_end=" << free_percent() << "\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 1;
    }
}
