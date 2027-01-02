import math
def f(q):
    if q<=.5:return 0
    return 1-(1-q)**2/(2*q*q)
def route(q,r,i):
    for j in range(3):
        q=max(q,r if j<i else 0)**2*f(q)
    return f(q)
for q0 in [.52,.53,.55,.58,.6,.625,.65,.67,.7,.71,.72,.73,.75,.77,.78,.8,.82,.85,.875,.9,.93,.94]:
    print('q',q0,'h',round(-math.log(q0),4))
    for i in [1,2,3]:
        lo=0.;hi=1
        for _ in range(35):
            z=(lo+hi)*.5
            if route(q0,z,i)>.9381:hi=z
            else:lo=z
        print(i,round(hi,5),end='  ')
    print()
for s in [.5,.55,.6,.65,.7,.75,.78,.8,.85]:
    print(s,round(f(s),4))
