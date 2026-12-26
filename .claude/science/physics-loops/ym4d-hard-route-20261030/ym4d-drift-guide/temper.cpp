#define DRIFT_NO_MAIN
#include "sample.cpp"
#include <memory>

namespace drift {
constexpr int levels=13;
struct Ladder {
    std::array<std::unique_ptr<Slab>,levels> states;
    std::array<bool,levels> visited{};
    std::array<int,levels-1> accepted{},proposed{};
    bool crossed=false;
    Random swap_rng;
    int sweeps=0;
    Ladder(const Box& b,const Field& x,const Field& z,int n,double beta,int hot,unsigned seed):
        swap_rng(seed) {
        std::mt19937 seeds(seed+1);
        for(int k=0;k<levels;++k) {
            states[k]=std::make_unique<Slab>(b,x,&z,2*n,beta,hot,seeds());
            states[k]->seam=double(k)/(levels-1);
        }
    }
    double seam_energy(const Slab& p) const {
        double energy=0;
        for(int i=0;i<p.b.V;++i) for(int a=0;a<3;++a) if(p.cut(i,a)) {
            int e=3*i+a;
            energy+=dot(p.layers.back()[e],p.g[i]*p.signed_end(e)*star(p.g[p.b.up[i][a]]));
        }
        return p.beta*energy;
    }
    void step() {
        for(auto& p:states){resources();p->sweep();}
        visited[0]=true;
        for(int k=sweeps%2;k+1<levels;k+=2) {
            auto& a=*states[k];auto& b=*states[k+1];
            double log_ratio=(b.seam-a.seam)*(seam_energy(a)-seam_energy(b));
            if(sweeps>=384) ++proposed[k];
            if(std::log(swap_rng.u())>=log_ratio) continue;
            if(sweeps>=384) ++accepted[k];
            a.layers.swap(b.layers);a.g.swap(b.g);a.signs.swap(b.signs);
            // orbit() rebuilds each level's weighted terminal field before the next sweep.
            std::swap(visited[k],visited[k+1]);
        }
        crossed|=visited.back();
        ++sweeps;
    }
};
void repeat(const Box& b,int n,double beta,int hot,unsigned seed,int block) {
    std::mt19937 seeds(seed);
    Field x(b.E);
    for(int e=0;e<b.E;++e) x[e]=(one+axis[e%3])*std::sqrt(.5);
    Slab free(b,x,nullptr,2*n,beta,hot,seeds());
    for(int t=0;t<128;t++){resources();free.sweep();}
    const Field& z=free.layers.back();
    Ladder p(b,x,z,n,beta,hot,seeds()),q(b,x,z,n,beta,hot,seeds());
    measure(b,n,beta,x,z,*p.states.back(),*q.states.back(),
        [&]{p.step();q.step();},384,seed,block);
    std::cerr<<"mix "<<block<<" "<<int(p.crossed)+int(q.crossed);
    for(int k=0;k<levels-1;++k)
        std::cerr<<" "<<p.accepted[k]+q.accepted[k];
    std::cerr<<" "<<p.proposed[0]+q.proposed[0]<<"\n";
}
}
int main(int argc,char** argv) {
    try {
        if(argc!=6) throw std::runtime_error("expected L N beta100 hot half");
        int l=std::stoi(argv[1]),n=std::stoi(argv[2]),b=std::stoi(argv[3]);
        int hot=std::stoi(argv[4]),half=std::stoi(argv[5]);
        bool cell=(b==160&&n==1&&(l==6||l==8)) ||
            (b==230&&((n==1&&(l==4||l==6||l==8))||(n==2&&(l==6||l==8))));
        if(!cell||hot<0||hot>1||half<0||half>1) throw std::runtime_error("invalid cell");
        int seconds=1120;
        if(const char* end=std::getenv("DRIFT_DEADLINE"))
            seconds=std::min<long>(seconds,std::stol(end)-std::time(nullptr));
        if(seconds<1) throw std::runtime_error("guide time limit");
        alarm(seconds);drift::resources(true);Box box(l);
        std::cout<<std::setprecision(14);
        for(int i=0;i<16;++i) {
            unsigned seed=2142000000u+b*100000+l*1000+n*100+hot*40+half*20+i;
            drift::repeat(box,n,b*.01,hot,seed,i);
        }
        drift::resources();
        std::cerr<<"free_min="<<guard.lowest<<" rss_bytes="<<guard.peak<<"\n";
    } catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
