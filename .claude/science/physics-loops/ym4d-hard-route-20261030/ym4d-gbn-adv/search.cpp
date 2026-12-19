#include "guide.hpp"
#include <fstream>

constexpr int dim = features + 4;
using Params = std::array<double, 5>;
using Values = std::array<double,dim>;
using Gradient = std::array<Field,dim>;

Q rot(int a, double t) { return one*std::cos(t) + axis[a]*std::sin(t); }

struct Design {
    const Box& b;
    std::vector<const Path*> extra;
    explicit Design(const Box& box): b(box) {
        for (const auto& p:b.loops)
            if (p.shape==3 || (p.shape==0 && b.xyz[(p.edge[0]-1)/3][0]==0))
                extra.push_back(&p);
    }
    // A seam is left-multiplied onto the smooth field. The fifth tangent
    // therefore needs the adjoint of that seam in left coordinates.
    Field end(const Params& par, vector<Field>* tangents=nullptr) const {
        Field out(b.E);
        if (tangents) tangents->assign(5,Field(b.E));
        for (int i=0;i<b.V;i++) {
            const auto& pos=b.xyz[i];
            const double wave=std::cos(2*pi*pos[0]/b.L);
            std::array<double,4> w={1.,pos[0]<b.L/2 ? 1.:-1.,double(b.sign(i)),wave};
            for(int a=0;a<3;a++){
                int e=3*i+a;
                double profile=1.+.3*std::sin(2*pi*pos[(a+1)%3]/b.L);
                Q seam=one;
                if(a==2 && pos[2]==0){
                    double angle=0;
                    for(int k=0;k<4;k++){
                        angle+=w[k]*par[k];
                        if(tangents)(*tangents)[k][e]=axis[2]*w[k];
                    }
                    seam=rot(2,angle);
                }
                out[e]=seam*rot(a,par[4]*profile);
                if(tangents)(*tangents)[4][e]=(seam*axis[a]*star(seam))*profile;
            }
        }
        return out;
    }

    Values observe(const Field& w, Gradient& grad) const {
        Grad base;
        auto previous=b.observe(w,&base);
        Values f{};
        std::copy(previous.begin(),previous.end(),f.begin());
        for(int k=0;k<features;k++) grad[k].swap(base[k]);
        for(int k=features;k<dim;k++) grad[k].assign(b.E,Q{});
        for(auto ptr:extra) {
            const auto& p=*ptr;
            int i=(p.edge[0]-1)/3;
            bool winding=p.shape==3;
            Q u[10],prefix[11];
            prefix[0]=one;
            for(int k=0;k<p.n;k++){
                int e=p.edge[k];
                u[k]=e>0?w[e-1]:star(w[-e-1]);
                prefix[k+1]=prefix[k]*u[k];
            }
            double tr=prefix[p.n].s;
            double band=b.xyz[i][0]<b.L/2 ? 1.:-1.;
            bool local=b.xyz[i][0]==0 && b.xyz[i][1]==0;
            std::array<double,4> weights={winding?band:0.,winding?tr:0.,winding?0.:1.,winding&&local?1.:0.};
            for(int m=0;m<4;m++)f[features+m]+=tr*weights[m];
            weights[1]*=2;
            Q suffix=one;
            for(int k=p.n-1;k>=0;k--){
                int e=p.edge[k];
                Q cycle=e>0?(u[k]*suffix)*prefix[k]:(suffix*prefix[k])*u[k];
                cycle.s=0;
                for(int m=0;m<4;m++){
                    auto& at=grad[features+m][std::abs(e)-1];
                    at=at+cycle*(weights[m]*(e>0?-1.:1.));
                }
                suffix=u[k]*suffix;
            }
        }
        return f;
    }
};

void add_direction(vector<Field>& basis, Field v) {
    for(int pass=0;pass<2;pass++) for(const auto& d:basis){
        double c=inner(v,d);
        for(size_t e=0;e<v.size();e++)v[e]=v[e]+d[e]*(-c);
    }
    double norm=std::sqrt(inner(v,v));
    if(norm<1e-8)return;
    for(auto& q:v)q=q*(1/norm);
    basis.push_back(std::move(v));
}

void checks(const Design& des,const Params& par) {
    const auto& b=des.b;
    verify(b);
    Random rng(10234);
    Field w(b.E),g(b.V);
    for(auto& q:w)q=rng.bath({});
    for(auto& q:g)q=rng.bath({});
    Field changed=w;
    for(int e=0;e<b.E;e++)
        changed[e]=g[e/3]*w[e]*star(g[b.up[e/3][e%3]]);
    Gradient grad,tmp;
    auto f=des.observe(w,grad), other=des.observe(changed,tmp);
    double err=0,eps=1e-5;
    for(int j=0;j<dim;j++)err=std::max(err,std::abs(f[j]-other[j]));
    for(int e:{0,1,2,3*(b.L/2)+2,b.E-1}){
        Q q=w[e];
        w[e]=rot(1,eps)*q;auto plus=des.observe(w,tmp);
        w[e]=rot(1,-eps)*q;auto minus=des.observe(w,tmp);
        w[e]=q;
        for(int j=features;j<dim;j++)
            err=std::max(err,std::abs((plus[j]-minus[j])/(2*eps)-grad[j][e].y));
    }
    vector<Field> tangent;
    auto x=des.end(par,&tangent);
    for(int k=0;k<5;k++){
        auto pp=par,pm=par;pp[k]+=eps;pm[k]-=eps;
        auto plus=des.end(pp),minus=des.end(pm);
        for(int e=0;e<b.E;e++){
            Q diff=((plus[e]+minus[e]*(-1))*(.5/eps))*star(x[e])+tangent[k][e]*(-1);
            err=std::max(err,std::sqrt(dot(diff,diff)));
        }
    }
    if(err>1e-6)throw std::runtime_error("extra feature or tangent check failed");
    std::cerr<<"extra check residual "<<err<<"\n";
}

int main(int argc,char** argv){
    try{
        if(argc!=9)throw std::runtime_error("need side beta burn count seed paramfile fit-or-dash check");
        guard.check(true);
        const int priority=getpriority(PRIO_PROCESS,0);
        if(priority<=0)throw std::runtime_error("needs positive nice");
        int l=std::stoi(argv[1]),burn=std::stoi(argv[3]),count=std::stoi(argv[4]);
        if(l<4 || l>10 || l%2 || burn<=0 || count<=0 || count%64)
            throw std::runtime_error("invalid side or chain length");
        double beta=std::stod(argv[2]);
        unsigned seed=std::stoul(argv[5]);
        Box b(l); Design des(b);
        Params xp,yp;
        std::ifstream params(argv[6]);
        for(auto* par:{&xp,&yp})for(auto& v:*par)
            if(!(params>>v) || !std::isfinite(v))throw std::runtime_error("invalid ends");
        if(std::string(argv[8])=="check")checks(des,xp);
        vector<Field> tangents;
        auto x=des.end(xp,&tangents), y=des.end(yp);
        auto dirs=directions(b,x);
        Gradient grad;
        des.observe(x,grad);
        for(int j=features;j<dim;j++)add_direction(dirs,grad[j]);
        for(auto& v:tangents)add_direction(dirs,std::move(v));
        int n=dirs.size();
        bool test=std::string(argv[7])!="-";
        Values a{};
        Field tangent(b.E);
        if(test){
            std::ifstream fit(argv[7]);
            for(auto& v:a)if(!(fit>>v))throw std::runtime_error("invalid loop fit");
            for(auto& d:dirs){
                double v;if(!(fit>>v))throw std::runtime_error("invalid tangent fit");
                for(int e=0;e<b.E;e++)tangent[e]=tangent[e]+d[e]*v;
            }
            if(std::abs(inner(tangent,tangent)-1)>1e-8)throw std::runtime_error("tangent norm");
        }
        std::cout<<dim<<" "<<n<<" "<<count<<"\n"<<std::setprecision(17);
        for(int c=0;c<2;c++){
            Random rng(seed+c);
            Field w(b.E,one),g(b.V,one),h(b.V,one),score(b.E);
            if(c)for(Field* field:{&w,&g,&h})for(Q& q:*field)q=rng.bath({});
            auto sweep=[&]{b.links(w,x,y,g,h,beta,rng);b.spins(w,x,g,beta,rng);b.spins(w,y,h,beta,rng);};
            for(int t=0;t<burn;t++){guard.check();sweep();}
            // Training needs only chain means. Test errors use blocks of 32.
            const int block=test?32:count;
            for(int k=0;k<count/block;k++){
                vector<double> sums(test?4:dim+n+dim*n+dim*dim);
                for(int t=0;t<block;t++){
                    guard.check();sweep();sweep();
                    auto f=des.observe(w,grad);
                    std::fill(score.begin(),score.end(),Q{});
                    for(int j=0;j<4;j++){
                        b.spins(w,x,g,beta,rng);
                        for(int e=0;e<b.E;e++)
                            score[e]=score[e]+hopping_score(g[e/3],w[e],g[b.up[e/3][e%3]],x[e])*(beta/4);
                    }
                    if(test){
                        double loop=0,energy=0,s=inner(score,tangent);
                        for(int j=0;j<dim;j++)loop+=a[j]*f[j];
                        for(int e=0;e<b.E;e++){
                            Q q{};
                            for(int j=0;j<dim;j++)q=q+grad[j][e]*a[j];
                            energy+=dot(q,q);
                        }
                        sums[0]+=loop;sums[1]+=s;sums[2]+=loop*s;sums[3]+=energy;
                    }else{
                        vector<double> s(n);
                        for(int j=0;j<n;j++)s[j]=inner(score,dirs[j]);
                        int z=0;
                        for(double q:f)sums[z++]+=q;
                        for(double q:s)sums[z++]+=q;
                        for(double q:f)for(double v:s)sums[z++]+=q*v;
                        for(int j=0;j<dim;j++)for(int m=0;m<dim;m++)
                            sums[z++]+=m<j?0:inner(grad[j],grad[m]);
                    }
                }
                std::cout<<c<<" "<<k;
                for(double q:sums)std::cout<<" "<<q/block;
                std::cout<<"\n";
            }
        }
        guard.check(true);
        std::cerr<<"nice "<<priority<<" minimum free "<<guard.lowest<<" percent, peak RSS "<<guard.peak<<" bytes\n";
    }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
