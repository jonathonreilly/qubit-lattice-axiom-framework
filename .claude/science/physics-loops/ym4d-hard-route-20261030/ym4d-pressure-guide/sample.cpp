// Reuse the pinned lane's SU(2) Wilson updater and winding observable.
#include "row2051.inc"
#include <algorithm>
#include <cstdlib>

struct Observables { double ray, magnetic, square, winding; };

Observables measure(Lattice& lat, double beta, double lambda) {
    double electric = 0, magnetic = 0, square = 0;
    for (int x=0; x<lat.V; ++x) {
        for (int j=1; j<4; ++j)
            electric += 1-lat.loop(lat.U,x,0,j)[0];
        if (lat.coord[x][0] != 0) continue;
        for (int i=1; i<4; ++i) for (int j=i+1; j<4; ++j) {
            double trace = 0;
            int y = x;
            for (int t=0; t<lat.L; ++t) {
                trace += lat.loop(lat.U,y,i,j)[0];
                y = lat.up[y][0];
            }
            magnetic += lat.L-trace;
            square += trace*trace;
        }
    }
    double scale = beta ? beta : 1;
    return {scale*(electric+lambda*magnetic),scale*magnetic,square,winding2(lat)};
}

int main(int argc,char** argv) {
    try {
        if (argc!=6) throw std::runtime_error("side beta twice-lambda hot half");
        int side=std::stoi(argv[1]), beta=std::stoi(argv[2]), field=std::stoi(argv[3]);
        int hot=std::stoi(argv[4]), half=std::stoi(argv[5]);
        if (!(side==2 || side==3 || side==4 || side==6 || side==8)
            || !(beta==0 || beta==16 || beta==64 || beta==256 || beta==1024)
            || field<0 || field>2 || (beta==0 && field!=2)
            || hot<0 || hot>1 || half<0 || half>1) throw std::runtime_error("invalid cell");
        int seed=205800000 + beta*10000 + field*1000 + side*10 + hot*2 + half;
        bool repeat=std::getenv("ROW2058_REPEAT")!=nullptr;
        if(repeat) seed+=500000000;
        bool confirm=std::getenv("ROW2058_CONFIRM")!=nullptr;
        if(confirm) seed+=600000000;
        using Clock=std::chrono::steady_clock;
        auto start=Clock::now();
        int seconds=1080;
        if (const char* cap=std::getenv("ROW2058_SECONDS"))
            seconds=std::min(seconds,std::stoi(cap));
        int low=free_pct();
        if(low<50) throw std::runtime_error("below 50 percent free at start");
        double lambda=.5*field;
        int count=side==8 ? 2048 : 4096;
        int burn=1024;
        if(std::getenv("ROW2058_SHORT")) { burn=512; count=512; }
        if(repeat && beta) { burn=8192; count=16384; }
        if(confirm && beta) {
            burn=beta==1024 ? 8192 : 4096;
            count=beta==1024 ? 16384 : 8192;
        }
        Lattice lat(side,beta,beta,beta,false,seed,hot);
        for(int i=1;i<4;++i) for(int j=i+1;j<4;++j)
            lat.B[i][j]=lat.B[j][i]=lambda*beta;
        std::array<double,22> block{};
        std::array<double,2> shifts{};
        if (beta>=64 && field==2) {
            double base=beta/4., pi=std::acos(-1.);
            double C=49-4*std::log(8/(3*std::pow(pi,3)))+3*std::log(std::pow(pi,2.5)/2);
            for (int g=0;g<2;++g) {
                int n=2+g, m=n+1;
                double W=34*(std::pow(n,4)+std::pow(m,4));
                double tau=1/(1+16*(C+6*std::log(base)/n)*W/base);
                shifts[g]=std::round(3*base/tau)*tau-3*base;
            }
        }
        std::cout << std::setprecision(17)
                  << "x0,y0,x,y,xx,xy,yy,xxy,xyy,xxyy,z,zx,zxx,wind,ray,mag,w0,wx0,wxx0,ww0,w1,wx1,wxx1,ww1\n";
        double x0=0,y0=0;
        for(int sweep=beta ? -burn : 0;sweep<count;++sweep) {
            if(sweep%8==0) {
                memory_gate();
                low=std::min(low,free_pct());
                if(low<40 || Clock::now()-start>std::chrono::seconds(seconds))
                    throw std::runtime_error("free memory or time limit");
            }
            if(beta) lat.cycle(1);
            else for(auto& link:lat.U) link=lat.haar();
            if(sweep<0) continue;
            auto obs=measure(lat,beta,lambda);
            if(sweep==0){x0=obs.ray; y0=obs.magnetic;}
            double x=obs.ray-x0,y=obs.magnetic-y0,z=obs.square;
            std::array<double,14> values{x,y,x*x,x*y,y*y,x*x*y,x*y*y,x*x*y*y,
                                          z,z*x,z*x*x,obs.winding,obs.ray,obs.magnetic};
            for(size_t i=0;i<values.size();++i) block[i]+=values[i];
            for(int g=0;g<2;++g) {
                double w=std::exp(-shifts[g]*x/(beta ? beta : 1));
                int k=14+4*g;
                block[k]+=w;
                block[k+1]+=w*x;
                block[k+2]+=w*x*x;
                block[k+3]+=w*w;
            }
            if(sweep%16==15) {
                std::cout << x0 << ',' << y0;
                for(auto value:block) std::cout << ',' << value/16;
                std::cout << '\n';
                block.fill(0);
            }
        }
        if(!std::cout.flush()) throw std::runtime_error("write failed");
        rusage usage{};
        if(getrusage(RUSAGE_SELF,&usage)) throw std::runtime_error("RSS read failed");
        std::cerr<<side<<','<<beta<<','<<field<<','<<hot<<','<<half<<','<<seed<<','
                 <<count<<','<<low<<','<<usage.ru_maxrss<<','
                 <<std::chrono::duration<double>(Clock::now()-start).count()<<'\n';
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n'; return 1;}
}
