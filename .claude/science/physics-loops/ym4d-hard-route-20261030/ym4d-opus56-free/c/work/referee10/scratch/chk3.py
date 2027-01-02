import subprocess,random,sys
from math import exp,log,expm1,log1p
random.seed(int(sys.argv[1])); N=int(sys.argv[2]); pm=4
worst={}
def rec(name,lhs,rhs,info):
    r=lhs-rhs
    s=(lhs+1e-300)/(rhs+1e-300)
    if name not in worst or s>worst[name][0]: worst[name]=(s,lhs,rhs,info)
    if lhs>rhs+1e-11*(1+abs(rhs)): print("VIOLATION",name,lhs,rhs,info)
for r in range(N):
    hi=random.choice([.3,.6,1.0,1.6])
    b=[random.uniform(.02,hi) for _ in range(3)]
    out=subprocess.run(["./ising3"]+["%.6f"%x for x in b]+[str(pm),"2"],capture_output=True,text=True).stdout
    Z={};T={}
    for l in out.split("\n"):
        w=l.split()
        if len(w)==6: Z[tuple(map(int,w[1:4]))]=float(w[4]); T[tuple(map(int,w[1:4]))]=float(w[5])
    def up(e,i,m=1):
        e=list(e); e[i]+=m; return tuple(e)
    def d(i,e,Q=Z): return 2*Q[e]-Q[up(e,i)]
    g={e:Z[e]-T[e] for e in Z}; o={e:-.5*expm1(-g[e]) for e in Z}
    print("b=%.3f %.3f %.3f"%tuple(b)," o(1,1,1)-box (2,2,2): %.4f  o(4,4,16): %.3g  g(4,4,16): %.3g"%(o[(1,1,1)],o[(2,2,4)],g[(2,2,4)]))
    for e in Z:
        rec("C.1 o>=0",0,o[e]+1e-12,(b,e))
        if o[e]<=.25: rec("(a) g<=2.8o",g[e],2.8*o[e]+1e-11,(b,e))
        for i in range(3):
            if up(e,i) in Z: rec("d_i>=0",0,d(i,e)+1e-11,(b,e))
        for i in (0,1):
            if up(e,i) in Z: rec("(c) dir %d"%i,o[up(e,i)],o[e]**2*exp(d(i,e))+1e-12,(b,e))
        for i in range(3):
            if up(e,i,2) in Z:
                rec("(C.2) for T",d(i,up(e,i)),2*d(i,e)+1e-11,(b,e,i))
        if up(e,2,2) in Z:
            rec("(d)",g[up(e,2,2)],4*g[up(e,2)]+2*d(2,e)+1e-11,(b,e))
            rec("(C.2) for T^tw",d(2,up(e,2),T),2*d(2,e,T)+1e-11,(b,e))
for k in worst: print("%-16s worst lhs/rhs %.4f  lhs %.4g rhs %.4g  b=%s box exps %s"%(k,worst[k][0],worst[k][1],worst[k][2],["%.3f"%x for x in worst[k][3][0]],worst[k][3][1]))
