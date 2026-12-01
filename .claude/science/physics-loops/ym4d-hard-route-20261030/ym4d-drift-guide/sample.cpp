// One independent free endpoint and two conditional bridges per error unit.
#define main original_guide_main
#include "../ym4d-gbn-guide/guide.cpp"
#undef main
#include <csignal>
#include <ctime>
#include <cstdint>
#include <unistd.h>

namespace drift {
void resources(bool start=false) {
    guard.check(start);
    if (guard.lowest < (start ? 50 : 40) || getpriority(PRIO_PROCESS,0)<1)
        throw std::runtime_error("free memory or nice limit");
}
Field initial(int n, bool hot, Random& r) {
    Field f(n,one);
    if (hot) for (Q& q:f) q=r.bath({});
    return f;
}
struct Slab {
    const Box& b;
    const Field& x;
    const Field* z;
    double beta;
    double seam=1.;
    Random rng;
    vector<Field> layers;
    Field g, end;
    std::array<int,3> signs{1,1,1};
    Slab(const Box& box, const Field& pin, const Field* terminal, int steps,
         double coupling, bool hot, unsigned seed):
        b(box),x(pin),z(terminal),beta(coupling),rng(seed),
        g(initial(b.V,hot,rng)),end(b.E) {
        for (int t=1;t<=steps-(z!=nullptr);++t) layers.push_back(initial(b.E,hot,rng));
        if(z && hot) for(int& s:signs) s=rng.u()<.5?-1:1;
    }
    bool cut(int i,int a) const {return b.xyz[i][a]==0;}
    Q signed_end(int e) const {
        int i=e/3,a=e%3;
        return (*z)[e]*double(cut(i,a)?signs[a]:1);
    }
    void orbit() {
        const Field& last=layers.back();
        std::array<double,3> energy{};
        for(int i=0;i<b.V;++i) for(int a=0;a<3;++a) if(cut(i,a)) {
            int e=3*i+a;
            energy[a]+=dot(last[e],g[i]*(*z)[e]*star(g[b.up[i][a]]));
        }
        for(int a=0;a<3;++a)
            signs[a]=(rng.u()<1./(1.+std::exp(-2.*beta*seam*energy[a])))?1:-1;
        for(int e=0;e<b.E;++e) {
            end[e]=signed_end(e);
            if(seam!=1. && cut(e/3,e%3)) end[e]=end[e]*seam;
        }
        b.spins(last,end,g,beta,rng);
        for(int e=0;e<b.E;++e)
            end[e]=g[e/3]*end[e]*star(g[b.up[e/3][e%3]]);
    }
    void sweep() {
        if(z) orbit();
        for(size_t t=0;t<layers.size();++t) {
            const Field& lo=t?layers[t-1]:x;
            bool free_last=(t+1==layers.size() && !z);
            const Field& hi=(t+1<layers.size())?layers[t+1]:end;
            Field& f=layers[t];
            for(int e=0;e<b.E;++e) {
                Q force=b.staple(f,e/3,e%3)*(free_last?.5:1.)+lo[e];
                if(!free_last) force=force+hi[e];
                f[e]=rng.bath(force*beta);
            }
        }
    }
    Q score(int e, bool far) const {
        if(!far) return hopping_score(one,layers.front()[e],one,x[e])*beta;
        return hopping_score(g[e/3],layers.back()[e],g[b.up[e/3][e%3]],signed_end(e))*beta;
    }
};
struct Mark {int site; std::array<int,4> edges;};
vector<Mark> marks(const Box& b) {
    vector<Mark> out;
    for(int i=0;i<b.V;i++)
        if(b.xyz[i][0]%2==0 && b.xyz[i][1]%2==0)
            out.push_back({i,{3*i,3*b.up[i][0]+1,3*b.up[i][1],3*i+1}});
    return out;
}
Q loop(const Field& f,const Mark& m) {
    const auto& e=m.edges;
    return f[e[0]]*f[e[1]]*star(f[e[2]])*star(f[e[3]]);
}
Q direction(Q p) {
    p.s=0.;
    double n=std::sqrt(dot(p,p));
    return n>1.e-14?p*(1./n):Q{};
}
double weight(const Box& b,const Field& f,int e,double beta) {
    // Scalar product with the staple sums the four incident real traces.
    return 1./(1.+beta*(4.-dot(f[e],b.staple(f,e/3,e%3))));
}
struct Tangents {Q near,far; double ux,uz;};
struct Read {double theta,trace,uj,us,sx,sz,nx,nz;};
double gauge_score(const Slab& p,const Field& f,int site,bool far) {
    double s=0.;
    for(int a=0;a<3;++a) {
        int out=3*site+a,in=3*p.b.dn[site][a]+a;
        s+=dot(axis[0],p.score(out,far));
        s-=dot(f[in]*axis[0]*star(f[in]),p.score(in,far));
    }
    return s;
}
Read observe(const Slab& p,const Mark& m,const Tangents& v,int n) {
    const Field& f=p.layers[n-1];
    Read r{};
    r.trace=std::clamp(loop(f,m).s,-1.,1.);
    r.theta=std::acos(r.trace);
    int e=m.edges[0];
    r.uj=weight(p.b,f,e,p.beta);
    r.us=r.uj;
    for(int k=1;k<4;++k) r.us+=weight(p.b,f,m.edges[k],p.beta);
    r.sx=dot(v.near,p.score(e,false));
    r.sz=dot(v.far,p.score(e,true));
    r.nx=gauge_score(p,p.x,m.site,false);
    r.nz=gauge_score(p,*p.z,m.site,true);
    return r;
}
struct Moments {
    double mass=0,trace=0,uj=0,us=0,dx=0,dz=0,wx=0,wz=0,nx=0,nz=0;
    struct Patch { double mass=0,dx=0,dz=0,ratio=0; };
    std::array<Patch,2> patches{};
    void add(const Read& a,const Read& b,const Tangents& v,int bin,bool high) {
        double lo=bin?(bin-1)*pi/3:0,hi=bin?bin*pi/3:pi;
        auto hit=[&](double t){return double(t>=lo && (t<hi || hi==pi));};
        double ha=hit(a.theta),hb=hit(b.theta);
        double df=.5*(std::clamp(a.theta,lo,hi)-std::clamp(b.theta,lo,hi));
        mass+=(ha+hb)*.5;
        trace+=(a.trace+b.trace)*.5;
        uj+=(ha*a.uj+hb*b.uj)*.5;
        us+=(ha*a.us+hb*b.us)*.5;
        double cx=df*(a.sx-b.sx),cz=df*(a.sz-b.sz);
        dx+=cx; dz+=cz; wx+=cx*std::sqrt(v.ux); wz+=cz*std::sqrt(v.uz);
        nx+=df*(a.nx-b.nx); nz+=df*(a.nz-b.nz);
        auto& patch=patches[high];
        patch.mass+=(ha+hb)*.5;
        patch.dx+=cx; patch.dz+=cz;
        patch.ratio+=(ha*a.uj+hb*b.uj)*.5/v.uz;
    }
};
template<class Step>
void measure(const Box& b,int n,double beta,const Field& x,const Field& z,
             Slab& p,Slab& q,Step step,int burn,unsigned seed,int block) {
    const auto selected=marks(b);
    vector<Tangents> dirs;
    for(auto& m:selected) {
        int e=m.edges[0];
        dirs.push_back({direction(loop(x,m)),direction(loop(z,m)),
                        weight(b,x,e,beta),weight(b,z,e,beta)});
    }
    for(int t=0;t<burn;t++){resources();step();}
    std::array<Moments,4> bins{};
    double sector=0, norm=32.*selected.size();
    for(int t=0;t<32;t++){
        for(int k=0;k<2;k++){resources();step();}
        for(int a=0;a<3;++a) sector+=(p.signs[a]+q.signs[a])/192.;
        for(size_t k=0;k<selected.size();++k) {
            Read a=observe(p,selected[k],dirs[k],n), b2=observe(q,selected[k],dirs[k],n);
            for(int bin=0;bin<4;++bin) bins[bin].add(a,b2,dirs[k],bin,dirs[k].uz<=1./(1.+4.*beta));
        }
    }
    for(int bin=0;bin<4;++bin){
        auto& m=bins[bin];
        std::cout<<block<<','<<seed<<','<<bin;
        for(double num:{m.mass,m.trace,m.uj,m.us,m.dx,m.dz,m.wx,m.wz,m.nx,m.nz})
            std::cout<<','<<num/norm;
        std::cout<<','<<sector;
        for(const auto& patch:m.patches)
            for(double val:{patch.mass,patch.dx,patch.dz,patch.ratio}) std::cout<<','<<val/norm;
        std::cout<<'\n';
    }
    std::cout.flush();
}
void unit(const Box& b,int n,double beta,int hot,unsigned seed,int block) {
    std::mt19937 streams(seed);
    Field x(b.E);
    for(int e=0;e<b.E;++e) x[e]=(one+axis[e%3])*std::sqrt(.5);
    Slab free(b,x,nullptr,2*n,beta,hot,streams());
    for(int t=0;t<128;t++){resources();free.sweep();}
    const Field& z=free.layers.back();
    Slab p(b,x,&z,2*n,beta,hot,streams()), q(b,x,&z,2*n,beta,hot,streams());
    measure(b,n,beta,x,z,p,q,[&]{p.sweep();q.sweep();},128,seed,block);
}
}
#ifndef DRIFT_NO_MAIN
int main(int argc,char** argv) {
    try {
        if(argc!=8) throw std::runtime_error("expected L N beta100 hot half first count");
        int l=std::stoi(argv[1]),n=std::stoi(argv[2]),b=std::stoi(argv[3]);
        int hot=std::stoi(argv[4]),half=std::stoi(argv[5]),first=std::stoi(argv[6]),count=std::stoi(argv[7]);
        if((l!=4 && l!=6 && l!=8)||(n!=1 && n!=2 && n!=4)||(b!=102 && b!=160 && b!=230)
           ||hot<0||hot>1||half<0||half>1||first<0||count<1||first+count>16)
            throw std::runtime_error("invalid design");
        int seconds=1120;
        if (const char* limit=std::getenv("DRIFT_DEADLINE"))
            seconds=std::min<long>(seconds,std::stol(limit)-std::time(nullptr));
        if(seconds<1) throw std::runtime_error("guide time limit");
        alarm(seconds);
        drift::resources(true);
        Box box(l);
        std::cout<<std::setprecision(14);
        for(int i=first;i<first+count;++i) {
            unsigned seed=2042000000u+b*100000+l*1000+n*100+hot*40+half*20+i;
            drift::unit(box,n,b*.01,hot,seed,i);
        }
        drift::resources();
        std::cerr<<"free_min="<<guard.lowest<<" rss_bytes="<<guard.peak<<"\n";
    } catch(const std::exception& e) {std::cerr<<e.what()<<"\n";return 1;}
}
#endif
