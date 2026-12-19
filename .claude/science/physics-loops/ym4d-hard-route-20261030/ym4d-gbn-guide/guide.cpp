// Finite-volume SU(2) orbit response guide. Quaternion metric is the unit round S3.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
#include <sys/resource.h>
using std::vector;
using Clock = std::chrono::steady_clock;
const double pi = std::acos(-1.);
struct Guard {
    Clock::time_point start = Clock::now(), last = start;
    int lowest = 100;
    long peak = 0;
    void check(bool force=false) {
        auto now = Clock::now();
        if (now-start > std::chrono::seconds(1100)) throw std::runtime_error("wall limit");
        if (!force && now-last < std::chrono::seconds(2)) return;
        last = now;
        FILE *f = popen("/usr/bin/memory_pressure -Q", "r");
        char line[256]; int pct = -1;
        if (!f) throw std::runtime_error("memory monitor unavailable");
        while (fgets(line, sizeof line, f))
            if (sscanf(line,"System-wide memory free percentage: %d%%",&pct)==1) break;
        int rc = pclose(f);
        if(rc || pct<25) throw std::runtime_error("memory guard: free percent "+std::to_string(pct));
        rusage u{};
        if(getrusage(RUSAGE_SELF,&u)) throw std::runtime_error("RSS monitor unavailable");
        lowest = std::min(lowest,pct); peak = std::max(peak,u.ru_maxrss); // bytes on Darwin
        if(peak>=2000000000L) throw std::runtime_error("RSS guard");
    }
} guard;
struct Q { double s=0,x=0,y=0,z=0; };
Q operator+(Q a,Q b){return {a.s+b.s,a.x+b.x,a.y+b.y,a.z+b.z};}
Q operator*(Q a,double d){return {a.s*d,a.x*d,a.y*d,a.z*d};}
Q operator*(Q a,Q b){return {a.s*b.s-a.x*b.x-a.y*b.y-a.z*b.z,
    a.s*b.x+a.x*b.s+a.y*b.z-a.z*b.y, a.s*b.y-a.x*b.z+a.y*b.s+a.z*b.x,
    a.s*b.z+a.x*b.y-a.y*b.x+a.z*b.s};}
Q star(Q a){return {a.s,-a.x,-a.y,-a.z};}
double dot(Q a,Q b){return a.s*b.s+a.x*b.x+a.y*b.y+a.z*b.z;}
const Q one{1,0,0,0}, axis[]={{0,1,0,0},{0,0,1,0},{0,0,0,1}};
struct Random {
    std::mt19937_64 gen;
    explicit Random(unsigned seed):gen(seed){}
    double u(){return std::generate_canonical<double,53>(gen);}
    Q bath(Q field){
        double k=std::sqrt(dot(field,field)), t, r;
        // Draw t from exp(k t) on [-1,1], accept the S3 Jacobian.
        do {
            t=k<1e-14 ? 2*u()-1 : 1+std::log1p(u()*std::expm1(-2*k))/k;
            r=std::sqrt(std::max(0.,1-t*t));
        } while(u()>=r);
        double a,b,m;
        do {a=2*u()-1;b=2*u()-1;m=a*a+b*b;} while(m>=1);
        double v=2*r*std::sqrt(1-m);
        Q q{t,a*v,b*v,r*(1-2*m)};
        return k<1e-14?q:(field*(1/k))*q;
    }
};
using Field=vector<Q>;
constexpr int features=16;
using Fvec=std::array<double,features>;
using Grad=std::array<Field,features>;
struct Path {int n=0,shape=0; std::array<int,8> edge{}; std::array<double,4> weight{};};
struct Box{
    int L,V,E;
    vector<std::array<int,3>> up,dn,xyz;
    vector<Path> loops;
    explicit Box(int l):L(l),V(l*l*l),E(3*V),up(V),dn(V),xyz(V){
        for(int i=0;i<V;i++){
            int stride=1;
            for(int a=0;a<3;a++,stride*=L){
                int h=i/stride%L; xyz[i][a]=h;
                up[i][a]=i+(h+1==L?1-L:1)*stride;
                dn[i][a]=i+(h==0?L-1:-1)*stride;
            }
        }
        for(int i=0;i<V;i++){
            for(int a=0;a<3;a++)for(int b=a+1;b<3;b++)
                for(int m=1;m<=2;m++)for(int n=1;n<=2;n++){
                    Path p=path(i,m+n-2);int j=i;
                    for(int k=0;k<m;k++)step(p,j,a,1);
                    for(int k=0;k<n;k++)step(p,j,b,1);
                    for(int k=0;k<m;k++)step(p,j,a,-1);
                    for(int k=0;k<n;k++)step(p,j,b,-1);
                    loops.push_back(p);
                }
            if(xyz[i][2]==0){Path p=path(i,3);int j=i;
                for(int k=0;k<L;k++)step(p,j,2,1);
                loops.push_back(p);}
        }
    }
    int sign(int i) const {return (xyz[i][0]+xyz[i][1])%2?-1:1;}
    Path path(int i,int shape) const {
        Path p; p.shape=shape;double h=2*pi*xyz[i][0]/L;
        p.weight={1.,std::cos(h),std::sin(h),double(sign(i))};return p;
    }
    void step(Path& p,int& i,int a,int dir) const{
        if(dir<0)i=dn[i][a];
        p.edge[p.n++]=dir*(3*i+a+1);
        if(dir>0)i=up[i][a];
    }
    Q staple(const Field& w,int i,int a) const{
        Q h{};
        for(int b=0;b<3;b++)if(b!=a){
            int j=dn[i][b];
            h=h+w[3*i+b]*w[3*up[i][b]+a]*star(w[3*up[i][a]+b])
                +star(w[3*j+b])*w[3*j+a]*w[3*up[j][a]+b];
        }
        return h;
    }
    // Sweep spins in the gauge convention g_i x_ij g_j^*.
    Q spin_field(const Field& w,const Field& x,const Field& g,int i) const{
        Q h{};
        for(int a=0;a<3;a++){
            int e=3*i+a,j=dn[i][a],d=3*j+a;
            h=h+w[e]*g[up[i][a]]*star(x[e])+star(w[d])*g[j]*x[d];
        }
        return h;
    }
    void spins(const Field& w,const Field& x,Field& g,double beta,Random& rng) const{
        for(int i=0;i<V;i++)g[i]=rng.bath(spin_field(w,x,g,i)*beta);
    }
    void links(Field& w,const Field& x,const Field& y,const Field& g,const Field& h,
               double beta,Random& rng,bool pure=false) const{
        for(int i=0;i<V;i++)for(int a=0;a<3;a++){
            int e=3*i+a,j=up[i][a];Q v=staple(w,i,a);
            if(!pure)v=v+g[i]*x[e]*star(g[j])+h[i]*y[e]*star(h[j]);
            w[e]=rng.bath(v*beta);
        }
    }
    // Store gradient in left tangent coordinates, delta w = e_a w.
    Fvec observe(const Field& w,Grad* grad) const{
        Fvec vals{};
        if(grad)for(auto& g:*grad)g.assign(E,Q{});
        Q u[8],pre[9];
        for(const auto& p:loops){
            pre[0]=one;
            for(int k=0;k<p.n;k++){
                int e=p.edge[k];u[k]=w[std::abs(e)-1];if(e<0)u[k]=star(u[k]);
                pre[k+1]=pre[k]*u[k];
            }
            int b=4*p.shape;
            for(int m=0;m<4;m++)vals[b+m]+=pre[p.n].s*p.weight[m];
            if(!grad)continue;
            Q suffix=one;
            for(int k=p.n-1;k>=0;k--){
                int e=p.edge[k]; Q cyclic;
                if(e>0)cyclic=(u[k]*suffix)*pre[k];
                else cyclic=(suffix*pre[k])*u[k];
                double sign=e>0?-1:1;
                Q v{0,sign*cyclic.x,sign*cyclic.y,sign*cyclic.z};
                for(int m=0;m<4;m++){
                    Q& at=(*grad)[b+m][std::abs(e)-1];at=at+v*p.weight[m];
                }
                suffix=u[k]*suffix;
            }
        }return vals;
    }
};
double inner(const Field& u,const Field& v){
    double s=0;for(size_t i=0;i<u.size();i++)s+=dot(u[i],v[i]);return s;
}
void endpair(const Box& b,Field& x,Field& y,int kind,double beta,unsigned seed){
    if(kind==1)for(int i=0;i<b.V;i++){if(b.xyz[i][2]==0)x[3*i+2]=axis[2]*b.sign(i);}
    if(kind==2)for(int t=0;t<2;t++){
        Random rng(seed+131*t); Field& u=t?y:x;
        for(Q& q:u)q=rng.bath({});
        for(int k=0;k<512;k++){guard.check();b.links(u,{},{},{},{},beta,rng,true);}
    }
    if(kind==3)for(int e=0;e<b.E;e++)
        y[e]=x[e]=(one+axis[e%3])*std::sqrt(.5);
}
vector<Field> directions(const Box& b,const Field& x){
    Grad g;b.observe(x,&g);vector<Field> basis;
    auto add=[&](Field v){
        for(int k=0;k<2;k++)for(const auto& d:basis){
            double c=inner(v,d);for(int e=0;e<b.E;e++)v[e]=v[e]+d[e]*(-c);
        }
        double n=std::sqrt(inner(v,v));if(n<1e-8)return;
        for(Q& q:v)q=q*(1/n);
        basis.push_back(v);
    };
    for(auto& v:g)add(v);
    for(int a=0;a<4;a++){
        Field v(b.E);for(int i=0;i<b.V;i++){
            if(a<3)v[3*i+a]=axis[a];
            else if(b.xyz[i][2]==0)v[3*i+2]=axis[2]*b.sign(i);
        }add(v);
    }return basis;
}
double action(const Box& b,const Field& w,const Field& x,const Field& y,const Field& g,const Field& h){
    double s=b.observe(w,nullptr)[0];
    for(int i=0;i<b.V;i++)for(int a=0;a<3;a++){
        int e=3*i+a,j=b.up[i][a];
        s+=dot(w[e],g[i]*x[e]*star(g[j])+h[i]*y[e]*star(h[j]));
    }
    return s;
}
void verify(const Box& b){
    Random rng(1234);Field w(b.E),x(b.E),y(b.E),g(b.V),h(b.V);
    for(Field* f:{&w,&x,&y,&g,&h})for(auto& q:*f)q=rng.bath({});
    Grad grad;auto f=b.observe(w,&grad);double err=0, eps=1e-5;
    for(int e:{0,7,b.E-1})for(Q v:axis){
        Q q=w[e]; double orig=action(b,w,x,y,g,h);int i=e/3,a=e%3,j=b.up[i][a];
        Q force=b.staple(w,i,a)+g[i]*x[e]*star(g[j])+h[i]*y[e]*star(h[j]);
        w[e]=(one*std::cos(eps)+v*std::sin(eps))*q;auto plus=b.observe(w,nullptr);
        err=std::max(err,std::abs(action(b,w,x,y,g,h)-orig-dot(w[e]+q*(-1),force)));
        w[e]=(one*std::cos(eps)+v*(-std::sin(eps)))*q;auto minus=b.observe(w,nullptr);
        for(int l=0;l<features;l++)err=std::max(err,std::abs((plus[l]-minus[l])/(2*eps)-dot(v,grad[l][e])));
        w[e]=q;
        orig=action(b,w,x,y,g,h);Q old=g[i];force=b.spin_field(w,x,g,i);g[i]=rng.bath({});
        err=std::max(err,std::abs(action(b,w,x,y,g,h)-orig-dot(g[i]+old*(-1),force)));g[i]=old;
    }
    Field transformed=w;
    for(int e=0;e<b.E;e++)transformed[e]=g[e/3]*w[e]*star(g[b.up[e/3][e%3]]);
    auto other=b.observe(transformed,nullptr);
    for(int l=0;l<features;l++)err=std::max(err,std::abs(f[l]-other[l]));
    if(err>1e-6)throw std::runtime_error("energy, gradient or gauge check failed");
    std::cerr<<"check residual "<<err<<"\n";
}
// Left-trivialized differential of the hopping energy, without beta.
Q hopping_score(Q left_spin, Q link, Q right_spin, Q end){
    Q value = star(left_spin) * link * right_spin * star(end);
    value.s = 0;
    return value;
}

void check_cycle_score(){
    const Box b(4);
    const double beta=1.6, angle=0.9;
    Field links(b.E,one), end(b.E), spin(b.V,one);
    // Turn on just the four hoppings around a 0-1 plaquette.
    int top=b.up[0][1], right=b.up[0][0];
    end[0]=one*std::cos(angle)+axis[2]*std::sin(angle);
    end[3*right+1]=end[3*top]=end[1]=one;
    auto reference=[&](int nodes,int terms){
        double z=0,dz=0;
        for(int d=1;d<=terms;d++){
            double eigen=0;
            for(int i=0;i<nodes;i++){
                double t=pi*(i+0.5)/nodes;
                eigen+=2*std::sin(t)*std::sin(d*t)*std::exp(beta*std::cos(t))/(nodes*d);
            }
            double weight=d*std::pow(eigen,4);
            double ch=std::sin(d*angle)/std::sin(angle);
            z+=weight*ch;
            dz+=weight*(d*std::cos(d*angle)-ch*std::cos(angle))/std::sin(angle);
        }
        return dz/z;
    };
    double target=reference(256,8);
    double fine=reference(512,16);
    if(std::abs(target-fine)>1e-12)throw std::runtime_error("cycle quadrature did not stabilize");
    Random rng(873203);
    for(int i=0;i<512;i++)b.spins(links,end,spin,beta,rng);
    std::array<double,128> blocks{};
    for(double& mean:blocks){
        guard.check();
        for(int j=0;j<1024;j++){
            b.spins(links,end,spin,beta,rng);
            mean+=beta*hopping_score(spin[0],links[0],spin[right],end[0]).z/1024;
        }
    }
    double avg=0,var=0;
    for(double v:blocks)avg+=v/blocks.size();
    for(double v:blocks)var+=(v-avg)*(v-avg)/(blocks.size()*(blocks.size()-1));
    std::cout<<std::setprecision(12)<<"cycle reference "<<fine<<" sampled "<<avg
             <<" block SE "<<std::sqrt(var)<<" quadrature change "<<std::abs(fine-target)<<"\n";
    if(std::abs(avg-fine)>5*std::sqrt(var))throw std::runtime_error("cycle score failed");
}

void run(const Box& b,double beta,int kind,unsigned seed,int count,unsigned chain_offset){
    Field x(b.E,one),y(b.E,one);
    endpair(b,x,y,kind,beta,seed);auto dirs=directions(b,x);int n=dirs.size();
    std::cout<<features<<" "<<n<<" "<<count<<"\n"<<std::setprecision(16);
    for(int c=0;c<4;c++){
        Random rng(seed+chain_offset+2027*(c+1));Field w(b.E,one),g(b.V,one),h(b.V,one),s(b.E);
        if(c%2)for(Field* u:{&w,&g,&h})for(auto& q:*u)q=rng.bath({});
        auto sweep=[&]{b.links(w,x,y,g,h,beta,rng);b.spins(w,x,g,beta,rng);b.spins(w,y,h,beta,rng);};
        for(int i=0;i<256;i++){guard.check();sweep();}
        Grad grad;
        for(int k=0;k<count/32;k++){
            vector<double> sums(features+n+features*n+features*features);
            for(int t=0;t<32;t++){
                guard.check();sweep();sweep();
                auto vals=b.observe(w,&grad);
                std::fill(s.begin(),s.end(),Q{});
                for(int j=0;j<4;j++){
                    b.spins(w,x,g,beta,rng);
                    for(int e=0;e<b.E;e++){
                        Q pulled=hopping_score(g[e/3],w[e],g[b.up[e/3][e%3]],x[e]);
                        s[e]=s[e]+pulled*(beta/4);
                    }
                }
                vector<double> scores(n);for(int j=0;j<n;j++)scores[j]=inner(s,dirs[j]);
                int z=0;
                for(double d:vals)sums[z++]+=d;
                for(double d:scores)sums[z++]+=d;
                for(double d:vals)for(double v:scores)sums[z++]+=d*v;
                for(int a=0;a<features;a++)for(int j=0;j<features;j++)
                    sums[z++]+=j<a?0:inner(grad[a],grad[j]);
            }
            std::cout<<c<<" "<<k;for(double d:sums)std::cout<<" "<<d/32;std::cout<<"\n";
        }
    }
}
int main(int argc,char** argv){
    try{
        if(argc==2 && std::string(argv[1])=="--score-check"){
            guard.check(true);
            if(getpriority(PRIO_PROCESS,0)<1)throw std::runtime_error("requires positive nice");
            check_cycle_score();guard.check(true);return 0;
        }
        if(argc!=6 && argc!=7)throw std::runtime_error("usage: guide L beta end_id seed observations_per_chain [chain_offset]");
        int l=std::stoi(argv[1]),kind=std::stoi(argv[3]),count=std::stoi(argv[5]);
        if((l!=4&&l!=6)||kind<0||kind>3||count<0||count%32)throw std::runtime_error("invalid design");
        guard.check(true);
        int priority=getpriority(PRIO_PROCESS,0);
        std::cerr<<"effective nice "<<priority<<"\n";
        if(priority<1)throw std::runtime_error("requires positive nice");
        Box b(l);verify(b);
        if(count)run(b,std::stod(argv[2]),kind,std::stoul(argv[4]),count,argc==7?std::stoul(argv[6]):0);
        guard.check(true);
        std::cerr<<"min sampled free "<<guard.lowest<<"% max sampled RSS "<<guard.peak<<" bytes\n";
    }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
