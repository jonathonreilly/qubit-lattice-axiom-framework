// Retain the original sampler, geometry, score, feature gradients and resource guard.
#define main row2008_main
#include "../ym4d-gbn-guide/guide.cpp"
#undef main
#include <fstream>

Q rotation(int colour,double angle) {
    return one*std::cos(angle)+axis[colour]*std::sin(angle);
}

void scan_ends(const Box& b, Field& x, Field& y, int id, double beta, unsigned seed) {
    if (id<4) {
        endpair(b,x,y,id,beta,seed);
        return;
    }
    for (int i=0;i<b.V;i++) {
        // Large plaquette angle, with a small change at each link, or a flat partner.
        if (id==12 || id==13) {
            for (int a=0;a<3;a++) {
                x[3*i+a]=rotation(a,1.28);
                y[3*i+a]=rotation(a,id==12 ? 1.30 : 0.);
            }
            continue;
        }
        if (b.xyz[i][2]!=0) continue;
        const int parity=b.sign(i);
        const bool band=b.xyz[i][0]<b.L/2;
        double u=0, v=0;
        switch(id) {
            case 4: u=pi/2; v=u+.04; break;
            case 5: u=pi/2; v=pi; break;
            case 6: u=.90*pi; v=0; break;
            case 7: u=parity*1.30; v=u+.04; break;
            case 8: u=parity*.80; v=pi; break;
            case 9: u=pi/2+parity*.65; v=pi/2-parity*.65; break;
            case 10: u=band ? pi-.22 : .22; v=band ? pi : 0; break;
            case 11: u=band ? pi-.22 : .22; v=band ? 0 : pi; break;
            case 14: u=.28; v=pi-.28; break;
            case 15: u=pi-.35+parity*.18; v=.20*parity; break;
            default: throw std::runtime_error("unknown end");
        }
        x[3*i+2]=rotation(2,u);
        y[3*i+2]=rotation(2,v);
    }
}

void split_run(const Box& b, int hundredths, int id, bool test, const char* fit) {
    const double beta=hundredths/100.;
    const unsigned design=hundredths*100000+b.L*1000+id*10;
    Field x(b.E,one),y(b.E,one);
    scan_ends(b,x,y,id,beta,170000000+design);
    auto dirs=directions(b,x);
    const int n=dirs.size();
    Fvec a{};
    Field tangent(b.E);
    if (test) {
        std::ifstream input(fit);
        for (double& value:a) if (!(input>>value)) throw std::runtime_error("missing loop fit");
        for (const auto& d:dirs) {
            double v;
            if (!(input>>v)) throw std::runtime_error("missing score fit");
            for (int e=0;e<b.E;e++) tangent[e]=tangent[e]+d[e]*v;
        }
        if (std::abs(inner(tangent,tangent)-1)>1e-8) throw std::runtime_error("score norm");
    }
    int count=test ? 8192 : 2048;
    std::cout<<features<<" "<<n<<" "<<count<<"\n"<<std::setprecision(17);
    for (int c=0;c<2;c++) {
        unsigned seed=1000000000+design+2*int(test)+c;
        Random rng(seed);
        std::cerr<<"chain "<<c<<" seed "<<seed<<" end seed "<<170000000+design<<"\n";
        Field w(b.E,one),g(b.V,one),h(b.V,one),score(b.E);
        if (c) for (Field* field:{&w,&g,&h}) for (Q& q:*field) q=rng.bath({});
        auto sweep=[&] {
            b.links(w,x,y,g,h,beta,rng);
            b.spins(w,x,g,beta,rng);
            b.spins(w,y,h,beta,rng);
        };
        for (int t=0;t<1024;t++) {guard.check(); sweep();}
        Grad grad;
        for (int k=0;k<count/32;k++) {
            vector<double> sums(test ? 4 : features+n+features*n+features*features);
            for (int t=0;t<32;t++) {
                guard.check();
                sweep(); sweep();
                auto f=b.observe(w,&grad);
                std::fill(score.begin(),score.end(),Q{});
                for (int j=0;j<4;j++) {
                    b.spins(w,x,g,beta,rng);
                    for (int e=0;e<b.E;e++) {
                        Q pulled=hopping_score(g[e/3],w[e],g[b.up[e/3][e%3]],x[e]);
                        score[e]=score[e]+pulled*(beta/4);
                    }
                }
                if (test) {
                    double loop=0, energy=0, s=inner(score,tangent);
                    for (int j=0;j<features;j++) loop+=a[j]*f[j];
                    for (int e=0;e<b.E;e++) {
                        Q v{};
                        for (int j=0;j<features;j++) v=v+grad[j][e]*a[j];
                        energy+=dot(v,v);
                    }
                    sums[0]+=loop; sums[1]+=s; sums[2]+=loop*s; sums[3]+=energy;
                } else {
                    vector<double> s(n);
                    for (int j=0;j<n;j++) s[j]=inner(score,dirs[j]);
                    int z=0;
                    for (double q:f) sums[z++]+=q;
                    for (double q:s) sums[z++]+=q;
                    for (double q:f) for (double v:s) sums[z++]+=q*v;
                    for (int j=0;j<features;j++) for (int l=0;l<features;l++)
                        sums[z++]+=l<j ? 0 : inner(grad[j],grad[l]);
                }
            }
            std::cout<<c<<" "<<k;
            for (double q:sums) std::cout<<" "<<q/32;
            std::cout<<"\n";
        }
    }
}

int main(int argc,char** argv) {
    try {
        if (argc!=5 && argc!=6) throw std::runtime_error("usage: scan L beta_hundredths end train|test [fit]");
        int l=std::stoi(argv[1]), b=std::stoi(argv[2]), id=std::stoi(argv[3]);
        bool test=std::string(argv[4])=="test";
        if ((l!=4 && l!=6 && l!=8) || id<0 || id>15 ||
            (b!=160 && b!=200 && b!=230 && b!=260 && b!=300) ||
            (test ? argc!=6 : argc!=5 || std::string(argv[4])!="train"))
            throw std::runtime_error("invalid design");
        guard.check(true);
        int priority=getpriority(PRIO_PROCESS,0);
        if (priority<1) throw std::runtime_error("requires positive nice");
        Box box(l);
        verify(box);
        std::cerr<<"effective nice "<<priority<<"\n";
        split_run(box,b,id,test,test ? argv[5] : nullptr);
        guard.check(true);
        std::cerr<<"min sampled free "<<guard.lowest<<"% max sampled RSS "<<guard.peak<<" bytes\n";
    } catch (const std::exception& e) {std::cerr<<e.what()<<"\n"; return 1;}
}
