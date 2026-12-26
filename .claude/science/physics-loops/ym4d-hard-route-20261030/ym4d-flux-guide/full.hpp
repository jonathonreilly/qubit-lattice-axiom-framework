// All pin links for one face and all middle faces for one pin link.
struct FullProbe {
    const Box& box;
    int origins;
    vector<int> shifted;
    vector<drift::Mark> faces;
    vector<Q> scores;
    vector<double> traces;
    FullProbe(const Box& b, bool translate): box(b),origins(translate ? b.V : 1),
        shifted(origins*b.V),scores(b.E),traces(b.E) {
        for(int i=0;i<b.V;++i) for(int mu=0;mu<3;++mu) for(int nu=mu+1;nu<3;++nu)
            faces.push_back({i,{3*i+mu,3*b.up[i][mu]+nu,3*b.up[i][nu]+mu,3*i+nu}});
        for(int o=0;o<origins;++o) for(int r=0;r<b.V;++r) {
            int j=o;
            for(int a=0;a<3;++a) for(int step=0;step<b.xyz[r][a];++step) j=b.up[j][a];
            shifted[o*b.V+r]=j;
        }
    }
    void read(const Slab& s,vector<double>& sums) {
        int d=box.E;
        for(int e=0;e<d;++e) {
            scores[e]=s.score(e,false);
            traces[e]=drift::loop(s.layers.front(),faces[e]).s;
        }
        for(int o=0;o<origins;++o) {
            double f0=traces[3*o]; Q s0=scores[3*o];
            for(int r=0;r<box.V;++r) for(int a=0;a<3;++a) {
                int e=3*r+a, j=3*shifted[o*box.V+r]+a;
                double f=traces[j]; Q v=scores[j];
                sums[e]+=f;
                for(int q=0;q<3;++q) {
                    double g=dot(v,axis[q]);
                    sums[d+3*e+q]+=g;
                    sums[4*d+3*e+q]+=f0*g;
                    sums[7*d+3*e+q]+=f*dot(s0,axis[q]);
                }
            }
        }
    }
};

// Two inexpensive signed sums spanning the entire spatial cube at any depth.
struct GlobalProbe {
    const Box& box;
    int origins;
    Probe origin;
    vector<drift::Mark> faces;
    vector<double> stats=vector<double>(7);
    std::ofstream out;
    GlobalProbe(const Box& b, bool translate, const char* filename):
        box(b),origins(translate?b.V:1),origin(b),out(filename) {
        if(!out) throw std::runtime_error("global block output");
        out<<std::setprecision(16);
        for(int i=0;i<b.V;++i) for(int a=0;a<3;++a) for(int c=a+1;c<3;++c)
            faces.push_back({i,{3*i+a,3*b.up[i][a]+c,3*b.up[i][c]+a,3*i+c}});
    }
    void read(const Slab& p,int depth) {
        double big_s=0,big_f=0,f=0,s=0,trace=0;
        const Field& mid=p.layers[depth-1];
        for(int e=0;e<box.E;++e) {
            double g=dot(p.score(e,false),axis[e%3]);
            double h=drift::loop(mid,faces[e]).s;
            big_s+=g; big_f+=h;
            if(e%3==0 && e/3<origins) {s+=g; f+=h;}
            if(origins>1 && e%3<2) trace+=h/(2*origins);
        }
        if(origins==1) for(auto& face:origin.faces) trace+=drift::loop(mid,face).s/4;
        f/=origins; s/=origins;
        std::array<double,7> now{big_s,f,big_s*f,s,big_f,s*big_f,trace};
        for(size_t j=0;j<stats.size();++j) stats[j]+=now[j];
    }
    void flush(int count) {
        for(double val:stats) out<<val/count<<' ';
        out<<'\n'; std::fill(stats.begin(),stats.end(),0.);
        if(!out.flush()) throw std::runtime_error("global block write failure");
    }
};
