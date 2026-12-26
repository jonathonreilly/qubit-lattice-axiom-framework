from fractions import Fraction as Q
def phi(q):
    return 1-(1-q)**2/(2*q*q)
trials=[(1,.8,.981),(1,.85,.973),(1,.9,.969),(2,.6,.966),(2,.65,.951),(2,.7,.944),(2,.75,.94),(2,.80,.938),(2,.9,.936),(3,.505,.995),(3,.52,.971),(3,.55,.935),(3,.6,.907),(3,.625,.90),(3,.65,.896),(3,.7,.891),(3,.75,.888)]
def trial(n,q,r):
    x=Q(str(q))
    out=[]
    for j in range(3):
        x=phi(x)*max(x,Q(str(r)) if j<n else 0)**2
        out.append(round(float(x),6))
    print(n,q,r,out,float(phi(x)))
for t in trials:trial(*t)
