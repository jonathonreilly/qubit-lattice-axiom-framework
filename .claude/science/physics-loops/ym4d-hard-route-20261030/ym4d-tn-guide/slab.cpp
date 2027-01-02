// Row 2038. The single-link heat bath, lattice paths and runtime guard are row 2008's.
#define main row2008_entry
#include "../ym4d-gbn-guide/guide.cpp"
#undef main
#include <fstream>
#include <numeric>

using Four = std::array<double,4>;
using Fields = std::array<Field,4>;
Q rot(int a,double t){ return one*std::cos(t)+axis[a]*std::sin(t); }
struct Loops {
    Four value{};
    Fields grad;
    explicit Loops(const Box& b,const Field& w) {
        for(auto& v:grad)v.resize(b.E);
        double sum=0;
        for(const auto& p:b.loops) {
            if(p.shape==2)continue;
            Q link[8],prefix[9]; prefix[0]=one;
            for(int k=0;k<p.n;k++){
                int e=p.edge[k]; link[k]=e>0?w[e-1]:star(w[-e-1]);
                prefix[k+1]=prefix[k]*link[k];
            }
            double h=prefix[p.n].s;
            bool wind=p.shape==3;
            if(wind){sum+=h;value[2]+=h*h;}else value[p.shape]+=h;
            Q tail=one;
            for(int k=p.n-1;k>=0;k--){
                int e=p.edge[k], j=std::abs(e)-1;
                Q cyclic=e>0?(link[k]*tail)*prefix[k]:(tail*prefix[k])*link[k];
                cyclic.s=0; Q v=cyclic*(e>0?-1.:1.);
                if(wind){grad[2][j]=grad[2][j]+v*(2*h);grad[3][j]=grad[3][j]+v;}
                else grad[p.shape][j]=grad[p.shape][j]+v;
                tail=link[k]*tail;
            }
        }
        value[3]=sum*sum;
        for(auto& v:grad[3])v=v*(2*sum);
    }
};
Fields vectors(const Box& b,const Field& x,char id){
    Loops loops(b,x);
    Fields d{loops.grad[0],loops.grad[3],Field(b.E),Field(b.E)};
    for(int i=0;i<b.V;i++){
        if(b.xyz[i][2]==0)d[2][3*i+2]=axis[2]*(id=='B' && b.xyz[i][0]>=b.L/2?-1.:1.);
        d[3][3*i]=axis[0];
    }
    for(auto& v:d){
        double norm=std::sqrt(inner(v,v));
        for(int e=0;e<b.E;e++)v[e]=norm>1e-9?(v[e]*(1/norm))*x[e]:Q{};
    }
    return d; // ambient tangents at x, including the right factor x
}
void pins(const Box& b,int hundred,char id,Field& x,Field& z,const char* parfile){
    if(id=='R'){
        endpair(b,x,z,2,hundred/100.,170000000+hundred*100000+b.L*1000+20);
        return;
    }
    if(id=='E'){endpair(b,x,z,3,hundred/100.,0);return;}
    if(id=='J'){
        for(int i=0;i<b.V;i++)if(b.xyz[i][2]==0){
            x[3*i+2]=rot(2,pi/2+.65*b.sign(i));
            z[3*i+2]=rot(2,pi/2-.65*b.sign(i));
        }
        return;
    }
    if(id=='A'){
        std::ifstream in(parfile);
        for(auto target:{&x,&z}){
            std::array<double,5> p;for(double& t:p)if(!(in>>t))throw std::runtime_error("end file");
            for(int i=0;i<b.V;i++)for(int a=0;a<3;a++){
                auto h=b.xyz[i];double t=p[4]*(1+.3*std::sin(2*pi*h[(a+1)%3]/b.L));
                Q seam=one;
                if(a==2 && h[2]==0)seam=rot(2,p[0]+p[1]*(h[0]<b.L/2?1:-1)+p[2]*b.sign(i)+p[3]*std::cos(2*pi*h[0]/b.L));
                (*target)[3*i+a]=seam*rot(a,t);
            }
        }
        return;
    }
    for(int i=0;i<b.V;i++){
        if(id=='B' && b.xyz[i][2]==0){
            bool left=b.xyz[i][0]<b.L/2;
            x[3*i+2]=rot(2,left?pi-.22:.22);z[3*i+2]=rot(2,left?0:pi);
        }else if(id=='C' || id=='T'){
            double s=3./8,t=5./16;
            x[3*i]=z[3*i]=rot(0,s+std::asin(std::sin(2*s)*std::pow(std::sin(t),2)));
            x[3*i+1]=z[3*i+1]=rot(1,t+std::asin(std::sin(2*t)*std::pow(std::sin(s),2)));
        }
    }
}
struct Slab {
    const Box& b; double beta; bool free_tip;
    vector<Field> q; Field z,spin,signed_z;
    std::array<int,3> sign; Random rng;
    int sector=-1;
    double seam_scale=1.;
    Slab(const Box& box,double strength,int bonds,const Field& x,const Field& end,
         bool hot,unsigned seed,bool free=false,int fixed=-1,double scale=1.):
        b(box),beta(strength),free_tip(free),q(bonds+1,Field(b.E,one)),z(end),
        spin(b.V,one),signed_z(end),rng(seed),sector(fixed),seam_scale(scale) {
        q[0]=x;sign.fill(hot?-1:1);
        if(sector>=0)for(int a=0;a<3;a++)sign[a]=(sector>>a&1)?-1:1;
        if(hot){
            for(size_t t=1;t<q.size();t++)for(Q& u:q[t])u=rng.bath({});
            for(Q& g:spin)g=rng.bath({});
        }
        if(!free_tip)boundary();
    }
    int factor(int e)const{return b.xyz[e/3][e%3]==0?sign[e%3]:1;}
    void boundary(){
        for(int e=0;e<b.E;e++){
            signed_z[e]=z[e]*(factor(e)*(b.xyz[e/3][e%3]==0?seam_scale:1.));
            q.back()[e]=spin[e/3]*signed_z[e]*star(spin[b.up[e/3][e%3]]);
        }
    }
    void sweep(){
        guard.check();
        for(size_t t=1;t<q.size()-1+int(free_tip);t++){
            bool tip=t+1==q.size();
            for(int e=0;e<b.E;e++){
                Q force=b.staple(q[t],e/3,e%3)*(tip?.5:1.)+q[t-1][e];
                if(!tip)force=force+q[t+1][e];
                q[t][e]=rng.bath(force*beta);
            }
        }
        if(free_tip)return;
        const Field& last=q[q.size()-2];
        b.spins(last,signed_z,spin,beta,rng);
        std::array<double,3> field{};
        for(int e=0;e<b.E;e++)if(b.xyz[e/3][e%3]==0)
            field[e%3]+=dot(last[e],spin[e/3]*z[e]*star(spin[b.up[e/3][e%3]]));
        if(sector<0)for(int a=0;a<3;a++)sign[a]=rng.u()<1/(1+std::exp(-2*beta*seam_scale*field[a]))?1:-1;
        boundary();
    }
    Four scores(const Fields& ds,bool right)const{
        Four s{};
        for(int e=0;e<b.E;e++){
            Q w=q[1][e];
            if(right)w=(star(spin[e/3])*q[q.size()-2][e]*spin[b.up[e/3][e%3]])*factor(e);
            for(int d=0;d<4;d++)s[d]+=dot(w,ds[d][e]);
        }
        for(auto& v:s)v*=beta;
        return s;
    }
};
void check(const Box& b) {
    Random r(2098);Field w(b.E),g(b.V);
    for(auto& v:w)v=r.bath({});
    for(auto& v:g)v=r.bath({});
    Loops orig(b,w);Field changed=w; double err=0;
    for(int mask=0;mask<8;mask++){
        for(int e=0;e<b.E;e++){
            int i=e/3,a=e%3;int flip=((mask>>a&1)&&b.xyz[i][a]==0)?-1:1;
            changed[e]=(g[i]*w[e]*star(g[b.up[i][a]]))*flip;
        }
        Loops other(b,changed);
        for(int j=0;j<4;j++){
            err=std::max(err,std::abs(other.value[j]-orig.value[j]));
            err=std::max(err,std::abs(inner(other.grad[j],other.grad[j])-inner(orig.grad[j],orig.grad[j]))/(1+inner(orig.grad[j],orig.grad[j])));
        }
    }
    int e=2;double eps=1e-5;Q old=w[e];
    w[e]=rot(0,eps)*old;Loops plus(b,w);
    w[e]=rot(0,-eps)*old;Loops minus(b,w);
    for(int j=0;j<4;j++)err=std::max(err,std::abs((plus.value[j]-minus.value[j])/(2*eps)-orig.grad[j][e].x));
    if(err>2e-6)throw std::runtime_error("neutrality or gradient discrepancy");
    std::cerr<<"neutral_and_gradient_residual "<<err<<"\n";
}
#ifndef ROW2038_CHECK
int main(int argc,char** argv){
    try{
        if(argc!=8 && argc!=9)throw std::runtime_error("slab L beta100 N family draw repeat parfile");
        int l=std::stoi(argv[1]),beta=std::stoi(argv[2]),n=std::stoi(argv[3]);
        char id=argv[4][0];int draw=std::stoi(argv[5]),repeat=std::stoi(argv[6]);
        if((l!=4&&l!=6&&l!=8)||(n!=1&&n!=2&&n!=4)||(beta!=230&&beta!=260&&beta!=300)||
           std::string("RBACFTEJ").find(id)==std::string::npos||draw<0||draw>=24||repeat<0||repeat>1)
            throw std::runtime_error("invalid design");
        if(getpriority(PRIO_PROCESS,0)<=0)throw std::runtime_error("positive nice required");
        guard.check(true);Box b(l); check(b);
        Field x(b.E,one),z(b.E,one);pins(b,beta,id,x,z,argv[7]);
        int sector=argc==9?std::stoi(argv[8]):-1;
        if(sector < -1 || sector>8)throw std::runtime_error("bad sector");
        bool typ=id=='T';
        unsigned key=(((beta*10u+l)*5+n)*6+std::string("RBACFTEJ").find(id))*48+(draw*2+repeat);
        if(id=='E' || id=='J')key+=32000000u;
        if(typ){
            Slab outer(b,beta/100.,n,x,z,draw%2,4*key+1+(sector>=0?870000000u:0u),true);
            for(int i=0;i<512;i++)outer.sweep();
            z=outer.q.back();
        }
        auto dx=vectors(b,x,id),dz=vectors(b,z,id);
        std::cout<<std::setprecision(16);
        int first=sector==8?0:sector, last=sector==8?7:sector;
        for(int fixed=first;fixed<=last;fixed++)for(int c=0;c<2;c++){
            unsigned seed=4*key+2+c;
            if(fixed>=0)seed+=900000000u+100000000u*fixed;
            Slab s(b,beta/100.,2*n,x,z,c,seed,false,fixed);
            for(int i=0;i<(typ?256:512);i++)s.sweep();
            for(int k=0;k<(typ?32:128);k++){
                vector<double> block;
                for(int i=0;i<16;i++){
                    s.sweep(); Loops f(b,s.q[n]);auto a=s.scores(dx,false);
                    vector<double> row(f.value.begin(),f.value.end());
                    for(auto& v:f.grad)row.push_back(inner(v,v));
                    auto add=[&](Four v){
                        row.insert(row.end(),v.begin(),v.end());
                        for(double u:f.value)for(double t:v)row.push_back(u*t);
                    };
                    add(a);if(typ)add(s.scores(dz,true));
                    for(int m:s.sign)row.push_back(m);
                    if(block.empty())block.resize(row.size());
                    for(size_t j=0;j<row.size();j++)block[j]+=row[j]/16;
                }
                if(sector==8)std::cout<<fixed<<" ";
                std::cout<<c<<" "<<k;for(double v:block)std::cout<<" "<<v;std::cout<<"\n";
            }
        }
        guard.check(true);
        std::cerr<<"resource nice "<<getpriority(PRIO_PROCESS,0)<<" free "<<guard.lowest
                 <<" rss "<<guard.peak<<" seconds "<<std::chrono::duration<double>(Clock::now()-guard.start).count()<<" seed_key "<<key<<"\n";
    }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
#endif
