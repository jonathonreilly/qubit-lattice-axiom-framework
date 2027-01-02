#define DRIFT_NO_MAIN
#include "sample.cpp"

namespace {
double spatial(const Box& b,const Field& f) {
    double sum=0;
    for(int i=0;i<b.V;++i) for(int a=0;a<3;++a) for(int c=a+1;c<3;++c)
        sum+=(f[3*i+a]*f[3*b.up[i][a]+c]*star(f[3*b.up[i][c]+a])*star(f[3*i+c])).s;
    return sum;
}
double action(const drift::Slab& p) {
    const Field* prev=&p.x;
    double sum=0.;
    for(size_t t=0;t<p.layers.size();++t) {
        auto& w=p.layers[t];
        sum+=spatial(p.b,w)*(!p.z && t+1==p.layers.size()?.5:1.);
        for(int e=0;e<p.b.E;++e) sum+=(star((*prev)[e])*w[e]).s;
        prev=&w;
    }
    if(p.z) for(int e=0;e<p.b.E;++e)
        sum+=(p.cut(e/3,e%3)?p.seam:1.)*(star((*prev)[e])*p.g[e/3]*p.signed_end(e)*star(p.g[p.b.up[e/3][e%3]])).s;
    return sum*p.beta;
}
void compare(double a,double b,double& error) {
    if(!std::isfinite(a)||!std::isfinite(b)) throw std::runtime_error("nonfinite check");
    error=std::max(error,std::abs(a-b));
}
}
int main() {
    drift::resources(true);
    const Box b(4);
    Random rng(31415);
    double err=0,eps=1.e-5;
    Field x=drift::initial(b.E,true,rng),z=drift::initial(b.E,true,rng);
    for(int n:{1,2,4}) for(bool fixed:{false,true}) for(double scale:{0.,.5,1.}) {
        drift::Slab p(b,x,fixed?&z:nullptr,2*n,1.6,true,42);
        p.seam=scale; p.sweep();
        // Finite replacements include the half-weight free surface.
        for(size_t t=0;t<p.layers.size();++t) {
            Field& f=p.layers[t];
            int e=3*b.up[0][1]+1;
            Q old=f[e], next=rng.bath({});
            bool last=t+1==p.layers.size();
            Q h=b.staple(f,e/3,e%3)*(!fixed && last?.5:1.)+(t?p.layers[t-1][e]:x[e]);
            if(!last) h=h+p.layers[t+1][e];
            if(fixed && last) h=h+p.end[e];
            double before=action(p);
            f[e]=next;compare(action(p)-before,p.beta*dot(h,next+old*(-1)),err); f[e]=old;
        }
        if(!fixed) continue;
        for(bool far:{false,true}) {
            Field& f=far?z:x;
            for(const auto& m:drift::marks(b)) {
                int e=m.edges[0]; Q old=f[e],v=drift::direction(drift::loop(f,m));
                double score=dot(p.score(e,far),v)*(far && p.cut(e/3,e%3)?scale:1.);
                f[e]=(one*std::cos(eps)+v*std::sin(eps))*old;
                double plus=action(p),theta=std::acos(drift::loop(f,m).s);
                f[e]=(one*std::cos(eps)+v*(-std::sin(eps)))*old;
                compare((plus-action(p))/(2*eps),score,err);
                compare((theta-std::acos(drift::loop(f,m).s))/(2*eps),1.,err);
                f[e]=old;
            }
        }
        // A vertex gauge on Z and its inverse on the spin leave the action fixed.
        double before=action(p);int i=b.up[0][1];Q h=rng.bath({});
        for(int a=0;a<3;++a) {
            z[3*i+a]=h*z[3*i+a];
            int e=3*b.dn[i][a]+a; z[e]=z[e]*star(h);
        }
        p.g[i]=p.g[i]*star(h);compare(action(p),before,err);
    }
    std::cout<<"whole action, link derivative, angle and gauge residual "<<err<<"\n";
    return err<2.e-7?0:1;
}
