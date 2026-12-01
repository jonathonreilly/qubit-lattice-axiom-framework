// Independent action-difference tests. Construct spatial loops by explicit coordinates.
#define ROW2038_CHECK
#include "slab.cpp"

double space(const Box& b,const Field& w){
    double s=0;
    for(int i=0;i<b.V;i++)for(int a=0;a<3;a++)for(int d=a+1;d<3;d++)
        s+=(w[3*i+a]*w[3*b.up[i][a]+d]*star(w[3*b.up[i][d]+a])*star(w[3*i+d])).s;
    return s;
}
double exponent(const Slab& s) {
    double total=0;
    for(size_t t=1;t<s.q.size();t++){
        bool last=t+1==s.q.size();
        if(!last || s.free_tip)total+=space(s.b,s.q[t])*(last?.5:1.);
        for(int e=0;e<s.b.E;e++)total+=dot(s.q[t-1][e],s.q[t][e]);
    }
    return total*s.beta;
}
void move(Field& x,const Field& tangent,double arc){
    for(size_t e=0;e<x.size();e++){
        double norm=std::sqrt(dot(tangent[e],tangent[e]));
        if(norm>0)x[e]=x[e]*std::cos(arc*norm)+tangent[e]*(std::sin(arc*norm)/norm);
    }
}
int main(){
    try{
        guard.check(true);
        if(getpriority(PRIO_PROCESS,0)<=0)throw std::runtime_error("nice");
        const Box b(4); Random rng(139271);
        Field x(b.E), z(b.E); for(auto w:{&x,&z})for(Q& v:*w)v=rng.bath({});
        const double eps=1e-5;
        double maxerr=0,signerr=0;
        auto compare=[&](double a,double v){maxerr=std::max(maxerr,std::abs(a-v));};
        for(int n:{1,2,4})for(bool free:{false,true}){
            Slab s(b,2.6,free?n:2*n,x,z,true,91243+n,free);
            s.sweep();
            for(size_t t=1;t<s.q.size()-1+int(free);t++){
                int e=3*b.L+2;
                bool end=t+1==s.q.size();
                Q h=b.staple(s.q[t],e/3,e%3)*(end?.5:1.)+s.q[t-1][e];
                if(!end)h=h+s.q[t+1][e];
                double old=exponent(s);Q v=s.q[t][e];s.q[t][e]=rng.bath({});
                compare(exponent(s)-old,s.beta*dot(s.q[t][e]+v*(-1),h));s.q[t][e]=v;
            }
            if(free)continue;
            for(bool right:{false,true}){
                auto dirs=vectors(b,right?z:x,'B');
                Four scores=s.scores(dirs,right);
                for(int d=0;d<4;d++){
                    Field& pin=right?s.z:s.q[0];Field save=pin;
                    move(pin,dirs[d],eps);s.boundary();double plus=exponent(s);
                    pin=save;move(pin,dirs[d],-eps);s.boundary();double minus=exponent(s);
                    pin=save;s.boundary();compare(scores[d],(plus-minus)/(2*eps));
                }
            }
            for(int a=0;a<3;a++){
                int original=s.sign[a];s.sign[a]=1;s.boundary();double plus=exponent(s);
                s.sign[a]=-1;s.boundary();double minus=exponent(s);
                double projection=0;
                for(int i=0;i<b.V;i++)if(b.xyz[i][a]==0){
                    int e=3*i+a;projection+=dot(s.q[s.q.size()-2][e],
                        s.spin[i]*z[e]*star(s.spin[b.up[i][a]]));
                }
                signerr=std::max(signerr,std::abs(plus-minus-2*s.beta*projection));
                s.sign[a]=original;s.boundary();
            }
            int i=0;Q h=b.spin_field(s.q[s.q.size()-2],s.signed_z,s.spin,i);
            double old=exponent(s);Q g=s.spin[i];s.spin[i]=rng.bath({});s.boundary();
            compare(exponent(s)-old,s.beta*dot(s.spin[i]+g*(-1),h));
        }
        // At fixed configurations, log density is affine in the seam strength.
        Slab first(b,3.,4,x,z,true,98241,false,-1,.25);
        Slab second(b,3.,4,x,z,false,98242,false,-1,.75);
        first.sweep();second.sweep();
        auto seam=[&](const Slab& s){
            double h=0;
            for(int i=0;i<b.V;i++)for(int a=0;a<3;a++)if(b.xyz[i][a]==0){
                int e=3*i+a;
                h+=s.beta*s.sign[a]*dot(s.q[s.q.size()-2][e],s.spin[i]*s.z[e]*star(s.spin[b.up[i][a]]));
            }
            return h;
        };
        double predicted=.5*(seam(first)-seam(second));
        double before=exponent(first)+exponent(second);
        first.seam_scale=.75;first.boundary();second.seam_scale=.25;second.boundary();
        compare(exponent(first)+exponent(second)-before,predicted);
        if(maxerr>1e-6 || signerr>1e-9)throw std::runtime_error("conditional/score check failed");
        std::cout<<"direct action, spin and two end scores, maximum discrepancy "<<maxerr
                 <<"\nthree sign log odds, maximum discrepancy "<<signerr<<"\n";
    }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
