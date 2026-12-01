// Replay one held-out block via the full feature/score matrices of row 2008.
// Independently differentiate the fitted loop and the first-end hopping action.
#define main unused_guide_main
#include "../ym4d-gbn-guide/guide.cpp"
#undef main
#include <fstream>

int main(int argc,char** argv) {
    if(argc!=2 || getpriority(PRIO_PROCESS,0)<1) return 2;
    guard.check(true);
    Box b(4);
    const double beta=2.3;
    Field x(b.E,one),y(b.E,one);
    for(int i=0;i<b.V;i++) if(b.xyz[i][2]==0) {
        x[3*i+2]={std::cos(pi/2),0,0,std::sin(pi/2)};
        y[3*i+2]={std::cos(pi/2+.04),0,0,std::sin(pi/2+.04)};
    }
    auto basis=directions(b,x);
    std::ifstream in(argv[1]);
    Fvec a{};
    vector<double> v(basis.size());
    std::array<double,4> expected{},sums{};
    for(double& c:a) if(!(in>>c)) return 2;
    for(double& c:v) if(!(in>>c)) return 2;
    for(double& c:expected) if(!(in>>c)) return 2;
    Random rng(1023004042); // cold test at b=230, L=4, ID 4
    Field w(b.E,one),g(b.V,one),h(b.V,one);
    auto sweep=[&]{
        b.links(w,x,y,g,h,beta,rng);
        b.spins(w,x,g,beta,rng);
        b.spins(w,y,h,beta,rng);
    };
    for(int k=0;k<1024;k++) {guard.check(); sweep();}
    double gradient_error=0,score_error=0;
    for(int t=0;t<32;t++) {
        guard.check();
        sweep(); sweep();
        Grad grads;
        Fvec f=b.observe(w,&grads);
        double loop=0,energy=0,score=0;
        for(int j=0;j<features;j++) {
            loop+=a[j]*f[j];
            for(int k=0;k<features;k++) energy+=a[j]*a[k]*inner(grads[j],grads[k]);
        }
        const double step=1e-5;
        if(t==0) {
            double fd_energy=0;
            for(int e=0;e<b.E;e++) for(Q dir:axis) {
                Q saved=w[e];
                w[e]=(one*std::cos(step)+dir*std::sin(step))*saved;
                auto plus=b.observe(w,nullptr);
                w[e]=(one*std::cos(step)+dir*(-std::sin(step)))*saved;
                auto minus=b.observe(w,nullptr);
                w[e]=saved;
                double slope=0;
                for(int j=0;j<features;j++) slope+=a[j]*(plus[j]-minus[j])/(2*step);
                fd_energy+=slope*slope;
            }
            gradient_error=std::abs(fd_energy-energy);
        }
        for(int j=0;j<4;j++) {
            b.spins(w,x,g,beta,rng);
            Field unprojected(b.E);
            double derivative=0;
            for(int e=0;e<b.E;e++) {
                int i=e/3,k=b.up[i][e%3];
                unprojected[e]=hopping_score(g[i],w[e],g[k],x[e]);
                if(t==0 && j==0) {
                    Q d{};
                    for(size_t m=0;m<v.size();m++) d=d+basis[m][e]*v[m];
                    double len=std::sqrt(dot(d,d));
                    if(len==0) continue;
                    Q radial=one*std::cos(step*len),delta=d*(std::sin(step*len)/len);
                    Q plus=g[i]*((radial+delta)*x[e])*star(g[k]);
                    Q minus=g[i]*((radial+delta*(-1))*x[e])*star(g[k]);
                    derivative+=beta*(dot(w[e],plus)-dot(w[e],minus))/(2*step);
                }
            }
            double projected=0;
            for(size_t m=0;m<v.size();m++) projected+=beta*v[m]*inner(unprojected,basis[m]);
            if(t==0 && j==0) score_error=std::abs(derivative-projected);
            score+=projected/4;
        }
        sums[0]+=loop/32; sums[1]+=score/32; sums[2]+=loop*score/32; sums[3]+=energy/32;
    }
    double error=0;
    for(int j=0;j<4;j++) error=std::max(error,std::abs(expected[j]-sums[j]));
    guard.check(true);
    std::cout<<std::setprecision(12)<<"first test block max moment difference "<<error
             <<"\nloop gradient energy finite difference residual "<<gradient_error
             <<"\nend hopping score finite difference residual "<<score_error<<"\n";
    return error>1e-10 || gradient_error>1e-7 || score_error>1e-7;
}
