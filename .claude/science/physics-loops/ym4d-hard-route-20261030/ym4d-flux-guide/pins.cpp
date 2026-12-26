// Generate two spatial slices using the existing isotropic 4D Wilson sampler.
#define main unused_pin_main
#include "../runs/gap-descent-mc-astra/su2_guarded.cpp"
#undef main
#include <sys/sysctl.h>
#include <unistd.h>
int main(int argc,char** argv) {
    try {
        if(argc!=3 || getpriority(PRIO_PROCESS,0)<=0) throw std::runtime_error("need n beta1000 and nice");
        long allowance=1100;
        if(const char* end=std::getenv("FLUX_DEADLINE"))
            allowance=std::min(allowance,std::stol(end)-std::time(nullptr));
        if(allowance<1) throw std::runtime_error("campaign deadline");
        alarm(allowance);
        int n=std::stoi(argv[1]), k=std::stoi(argv[2]);
        if(n<3 || n>11 || k<2300 || k>6000) throw std::runtime_error("invalid pin inputs");
        std::cout<<std::setprecision(17);
        for(int hot=1;hot>=0;--hot) {
            unsigned seed=98200000+10*k+hot;
            Lattice l(n,k/1000.,k/1000.,k/1000.,false,seed,hot);
            for(int t=0;t<1024;++t) {
                if(t%8==0) {
                    int pct=0; size_t length=sizeof(pct);
                    if(sysctlbyname("kern.memorystatus_level",&pct,&length,nullptr,0)
                       || pct<(t==0?50:40)) throw std::runtime_error("memory floor");
                    memory_gate();
                }
                l.cycle(1);
            }
            std::cerr<<"pin seed "<<seed<<" mean plaquette "<<l.action()/(6*l.V*k/1000.)<<"\n";
            for(int i=0;i<n*n*n;++i) for(int a=0;a<3;++a) {
                auto u=l.U[4*i+a];
                std::cout<<u[0]<<' '<<u[1]<<' '<<u[2]<<' '<<u[3]<<'\n';
            }
        }
        if(!std::cout.flush()) throw std::runtime_error("pin write failed");
    } catch(const std::exception& e) {std::cerr<<e.what()<<"\n";return 1;}
}
