#define ROW2038_CHECK
#include "slab.cpp"
#include <memory>

// H is the part of the log density whose coefficient changes with level.
double seam_energy(const Slab& s){
    const auto& w=s.q[s.q.size()-2]; double h=0;
    for(int e=0;e<s.b.E;e++)if(s.b.xyz[e/3][e%3]==0){
        Q end=s.spin[e/3]*s.z[e]*star(s.spin[s.b.up[e/3][e%3]]);
        h+=dot(w[e],end)*s.sign[e%3];
    }
    return s.beta*h;
}
int main(int argc,char** argv){
    try{
        if((argc!=5 && argc!=6) || getpriority(PRIO_PROCESS,0)<=0)throw std::runtime_error("need L beta100 N repeat, positive nice");
        int l=std::stoi(argv[1]),beta=std::stoi(argv[2]),n=std::stoi(argv[3]),rep=std::stoi(argv[4]);
        if((l!=4&&l!=6&&l!=8)||(beta!=230&&beta!=260&&beta!=300)||(n!=1&&n!=2&&n!=4)||rep<0||rep>1)
            throw std::runtime_error("bad temper grid");
        guard.check(true);const Box b(l);Field x(b.E,one),z(b.E,one);
        bool longer=argc==6 && std::string(argv[5])=="long";
        bool drawn=argc==6 && !longer;
        int burn=longer?4096:512, measures=longer?32768:2048;
        int draw=drawn?std::stoi(argv[5]):0;
        if(draw<0 || draw>=24)throw std::runtime_error("draw index");
        pins(b,beta,drawn?'T':'R',x,z,"");
        auto dirs=vectors(b,x,drawn?'T':'R');
        unsigned key=1900000000u+beta*100000u+l*1000u+n*120u+rep*50u;
        if(longer)key+=230000000u;
        if(drawn){
            key=2700000000u+beta*100000u+l*10000u+n*1800u+draw*60u+rep*30u;
            Slab outer(b,beta/100.,n,x,z,draw%2,key+48,true);
            for(int sweep=0;sweep<512;sweep++)outer.sweep();
            z=outer.q.back();
        }
        auto dz=vectors(b,z,'T');
        int top=2*l; std::cout<<std::setprecision(16);
        for(int start=0;start<2;start++){
            vector<std::unique_ptr<Slab>> states;
            vector<int> id(top+1),trip(top+1),accept(top),attempt(top);
            std::iota(id.begin(),id.end(),0);Random exchange(key+42+start);
            for(int level=0;level<=top;level++){
                states.push_back(std::make_unique<Slab>(b,beta/100.,2*n,x,z,start,key+2*level+start,false,-1,double(level)/top));
            }
            int complete=0;std::array<int,8> visits{};vector<double> block(drawn?51:31);
            for(int it=-burn;it<measures;it++){
                for(auto& s:states)s->sweep();
                for(int j=(it+burn)%2;j<top;j+=2){
                    double diff=(seam_energy(*states[j])-seam_energy(*states[j+1]))/top;
                    bool take=std::log(exchange.u())<diff;
                    if(it>=0){attempt[j]++;accept[j]+=take;}
                    if(take){
                        std::swap(states[j],states[j+1]);std::swap(id[j],id[j+1]);
                        for(int i=j;i<=j+1;i++){states[i]->seam_scale=double(i)/top;states[i]->boundary();}
                    }
                }
                if(it<0)continue;
                if(trip[id[0]]==2)complete++;
                trip[id[0]]=1;
                if(trip[id[top]]==1)trip[id[top]]=2;
                const Slab& s=*states.back();auto a=s.scores(dirs,false);
                Loops f(b,s.q[n]);int k=0;
                for(double u:f.value)block[k++]+=u/16;
                for(const auto& v:f.grad)block[k++]+=inner(v,v)/16;
                for(double u:a)block[k++]+=u/16;
                for(double u:f.value)for(double v:a)block[k++]+=u*v/16;
                if(drawn){
                    auto far_score=s.scores(dz,true);
                    for(double v:far_score)block[k++]+=v/16;
                    for(double u:f.value)for(double v:far_score)block[k++]+=u*v/16;
                }
                int bits=0;
                for(int j=0;j<3;j++){block[k++]+=s.sign[j]/16.;bits+=(s.sign[j]<0)<<j;}
                visits[bits]++;
                if(it%16==15){
                    std::cout<<start<<" "<<it/16;
                    for(double v:block)std::cout<<" "<<v;
                    std::cout<<"\n";std::fill(block.begin(),block.end(),0);
                }
            }
            double minimum=1;
            for(int i=0;i<top;i++)minimum=std::min(minimum,double(accept[i])/attempt[i]);
            std::cerr<<"exchange start "<<start<<" trips "<<complete<<" min_accept "<<minimum<<" counts";
            for(int c:visits)std::cerr<<" "<<c;
            std::cerr<<"\n";
        }
        guard.check(true);
        std::cerr<<"resource nice "<<getpriority(PRIO_PROCESS,0)<<" free "<<guard.lowest<<" rss "<<guard.peak
                 <<" seconds "<<std::chrono::duration<double>(Clock::now()-guard.start).count()<<" seed_key "<<key<<"\n";
    }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
