// Coefficients of row 2055 (16), relative-orbit temporal gauge.
#define DRIFT_NO_MAIN
#include "../ym4d-drift-guide/sample.cpp"
#include <fstream>
#include <memory>
#include <numeric>
using drift::Slab;
struct Probe {
    std::array<int,4> links;
    std::array<drift::Mark,4> faces;
    explicit Probe(const Box& b,int origin=0) {
        auto face=[&](int i,int a) {
            return drift::Mark{i,{3*i,3*b.up[i][0]+a,3*b.up[i][a],3*i+a}};
        };
        faces={face(origin,1),face(b.dn[origin][1],1),face(origin,2),face(b.dn[origin][2],2)};
        links=faces[0].edges;
    }
    // 4 traces, 12 scores, then 48 products ordered by (face, link, axis).
    void read(const Slab& p,int depth,std::array<double,64>& moments) const {
        std::array<double,4> f;
        std::array<double,12> s;
        for(int i=0;i<4;++i) {
            f[i]=drift::loop(p.layers[depth-1],faces[i]).s;
            Q q=p.score(links[i],false);
            for(int a=0;a<3;++a) s[3*i+a]=dot(q,axis[a]);
        }
        int k=0;
        for(double u:f) moments[k++]+=u;
        for(double v:s) moments[k++]+=v;
        for(double u:f) for(double v:s) moments[k++]+=u*v;
    }
};
// The shared Box also builds winding-loop tools with an eight-edge buffer.
// For the 11-cube only its ordinary periodic neighbour tables are needed.
Box spatial_box(int n) {
    if(n<=8) return Box(n);
    Box box(2);
    box.L=n; box.V=n*n*n; box.E=3*box.V;
    box.loops.clear();
    box.up.resize(box.V); box.dn.resize(box.V); box.xyz.resize(box.V);
    for(int i=0;i<box.V;++i) {
        int stride=1;
        for(int a=0;a<3;++a,stride*=n) {
            int u=(i/stride)%n;
            box.xyz[i][a]=u;
            box.up[i][a]=i+stride*((u+1)%n-u);
            box.dn[i][a]=i+stride*((u+n-1)%n-u);
        }
    }
    for(int i=0;i<box.V;++i) for(int a=0;a<3;++a)
        if(box.dn[box.up[i][a]][a]!=i || box.up[box.dn[i][a]][a]!=i)
            throw std::runtime_error("periodic neighbours");
    return box;
}
double cut_energy(const Slab& p) {
    double total=0;
    for(int e=0;e<p.b.E;++e) {
        int i=e/3,a=e%3;
        if(p.cut(i,a)) total+=dot(p.layers.back()[e],p.g[i]*p.signed_end(e)*star(p.g[p.b.up[i][a]]));
    }
    return total*p.beta;
}
void set_pins(const Box& b,char kind,const char* file,Field& x,Field& z) {
    if(kind=='R') {
        std::ifstream in(file);
        for(Field* f:{&x,&z}) for(Q& v:*f) {
            if(!(in>>v.s>>v.x>>v.y>>v.z) || std::abs(dot(v,v)-1)>1e-12)
                throw std::runtime_error("pin read or norm");
        }
    } else if(kind=='D') x[0]=z[0]=axis[0];
    else if(kind=='A' || kind=='Z') {
        for(int e=0;e<b.E;++e) {
            z[e]=(one+axis[e%3])*std::sqrt(.5);
            if(kind=='A') x[e]=z[e];
        }
    } else throw std::runtime_error("invalid pin");
}
#include "full.hpp"
int main(int argc,char** argv) {
    try {
        bool full=argc==11 && std::string(argv[10])=="full";
        if(argc!=10 && !full) throw std::runtime_error("need n b beta1000 pin half hot width burn pinfile");
        int n=std::stoi(argv[1]),depth=std::stoi(argv[2]),k=std::stoi(argv[3]);
        char kind=argv[4][0];
        int half=std::stoi(argv[5]), hot=std::stoi(argv[6]);
        int width=std::stoi(argv[7]), burn=std::stoi(argv[8]);
        if(n<3 || n>11 || depth<1 || depth>4 || k<2300 || k>6000 || half<0 || half>1 ||
           hot<0 || hot>1 || width<0 || burn<1) throw std::runtime_error("invalid inputs");
        long allowance=1090;
        if(const char* end=std::getenv("FLUX_DEADLINE"))
            allowance=std::min(allowance,std::stol(end)-std::time(nullptr));
        if(allowance<1) throw std::runtime_error("campaign deadline");
        alarm(allowance);
        drift::resources(true);
        const Box box=spatial_box(n); Probe probe(box);
        double beta=k/1000.;
        Field x(box.E,one),z(box.E,one);
        set_pins(box,kind,argv[9],x,z);
        vector<Probe> observations;
        int translations=(kind=='A' || kind=='Z')?box.V:1;
        for(int i=0;i<translations;++i) observations.emplace_back(box,i);
        std::unique_ptr<GlobalProbe> global;
        if(const char* destination=std::getenv("FLUX_SUMMARY"))
            global=std::make_unique<GlobalProbe>(box,translations>1,destination);
        std::unique_ptr<FullProbe> all;
        vector<double> all_moments;
        if(full) {
            if(n!=3 || depth!=1 || width!=512) throw std::runtime_error("full design");
            all=std::make_unique<FullProbe>(box,translations>1);
            all_moments.resize(10*box.E);
        }
        int top=std::ceil(2*n*std::sqrt(beta/2.3));
        const unsigned seed=205600000u+10000u*k+128u*kind+2*half+hot+(full?1000000000u:0u);
        std::mt19937 seeds(seed);
        Random exchange(seeds());
        vector<std::unique_ptr<Slab>> states;
        vector<int> id(top+1),stage(top+1),accept(top),attempt(top);
        std::iota(id.begin(),id.end(),0);
        for(int j=0;j<=top;++j) {
            states.push_back(std::make_unique<Slab>(box,x,&z,2*depth,beta,hot,seeds()));
            states.back()->seam=double(j)/top;
        }
        // Direction and normalization check against the directly perturbed hopping trace.
        for(int e:probe.links) for(Q v:axis) {
            double eps=1e-5;
            Q delta=v*std::sin(eps),base=one*std::cos(eps);
            Q y=states.back()->layers.front()[e];
            double diff=beta*(dot(y,(base+delta)*x[e])-dot(y,(base+delta*(-1))*x[e]))/(2*eps);
            if(std::abs(diff-dot(states.back()->score(e,false),v))>2e-9)
                throw std::runtime_error("score normalization");
        }
        int trips=0;
        std::array<int,8> sectors{};
        std::array<double,64> moments{};
        std::cout<<std::setprecision(16);
        for(int t=-burn;t<64*width;++t) {
            drift::resources();
            for(auto& p:states) p->sweep();
            for(int j=(t+burn)%2;j<top;j+=2) {
                if(t>=0) ++attempt[j];
                if(std::log(exchange.u()) >= (cut_energy(*states[j])-cut_energy(*states[j+1]))/top) continue;
                if(t>=0) ++accept[j];
                std::swap(states[j],states[j+1]); std::swap(id[j],id[j+1]);
                states[j]->seam=double(j)/top; states[j+1]->seam=double(j+1)/top;
                // Each sweep rebuilds the terminal field before updating links.
            }
            if(t<0) continue;
            if(stage[id[0]]==2) ++trips;
            stage[id[0]]=1;
            if(stage[id[top]]==1) stage[id[top]]=2;
            const auto& target=*states.back();
            int sector=0;
            for(int a=0;a<3;++a) sector|=int(target.signs[a]<0)<<a;
            ++sectors[sector];
            if(global) {
                if(t%4==3) global->read(target,depth);
                if((t+1)%(4*width)==0) global->flush(width);
            }
            if(full) {
                if(t%4==3) all->read(target,all_moments);
                if((t+1)%(4*width)==0) {
                    for(double v:all_moments) std::cout<<v/(width*translations)<<' ';
                    std::cout<<'\n';
                    std::fill(all_moments.begin(),all_moments.end(),0.);
                }
                continue;
            }
            for(const auto& obs:observations) obs.read(target,depth,moments);
            if((t+1)%width==0) {
                for(double v:moments) std::cout<<v/(width*translations)<<' ';
                std::cout<<'\n';
                moments.fill(0);
            }
        }
        drift::resources();
        double min_accept=1;
        if(width) for(int j=0;j<top;++j) min_accept=std::min(min_accept,double(accept[j])/attempt[j]);
        std::cerr<<"seed "<<seed<<" trips "<<trips<<" accept "<<min_accept<<" sectors";
        for(auto v:sectors) std::cerr<<' '<<v;
        std::cerr<<" free "<<guard.lowest<<" rss "<<guard.peak<<" elapsed "
                 <<std::chrono::duration<double>(Clock::now()-guard.start).count()<<"\n";
        if(!std::cout.flush()) throw std::runtime_error("moments write failed");
    } catch(const std::exception& e) {std::cerr<<e.what()<<"\n";return 1;}
}
