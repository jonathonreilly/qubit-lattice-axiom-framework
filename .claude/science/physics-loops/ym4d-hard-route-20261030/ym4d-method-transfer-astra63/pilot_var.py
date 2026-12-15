from pilot_flow import g,start
import math
w=lambda y:1/(1+math.exp(y))
def margin(n,z,b,a,i,eta=.001,adj=.37):
    # scaled x=μ b, k=1/b
    k=1/b;e=i/3
    # interpolation candidate, use zeta positive gain after dilation
    # μ_i = z/b (1 - e*(1-eta)*k/(1+k)+ adj * e*(1-e)*k²) 
    def u(t):return z*(1-t*(1-eta)*k/(1+k)+adj*t*(1-t)*k*k)
    A=u(e);B=u(e+1/3);f=a/b;Y=A*f;H=(1+k)*A
    exact=g(f*B)-(1+k)*g(f*A)-f*(g(B)-g(H))
    # pay by averaged lower w, upper w using exp geometric
    lower=(A-B)*f*w((A+B)*f/2)
    cost=k*g(A*f)+f*(H-B)*(w(B)+w(H))/2
    return (exact/(k*g(Y)),(lower-cost)/(k*g(Y)))
for goal in [.064,.0625,.06]:
    z0=2*start(1,goal)
    for b in (24,40,80,120,250):
        result=[]
        for j in range(-30,31):
            vals=[]
            for d in (b,):
                for f in [-.5, 0,.5]:
                    a=(4/7)*(d+.5)+f
                    for i in range(3):vals.append(margin(12,z0,d,a,i,.0001,j/20)[1])
            result.append((min(vals),j/20))
        print(goal,round(z0,6),b,max(result))
