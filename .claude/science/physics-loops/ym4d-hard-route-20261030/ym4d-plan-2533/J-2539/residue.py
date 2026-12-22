from graphs import *
import resource
poly=total(combine())
c={m:[F(a,192) for a in jets(cs)] for m,cs in poly.items()}
print(c)
def mult(z,x):return (z[0]*x[0],z[0]*x[1]+z[1]*x[0])
def terms(*args):
    result=(F(1),F(0))
    for a in args:
        result=mult(result,(a,0) if type(a) in (F,int) else a)
    return result
G2=(1,4)
J0=(F(1,2),F(5,2))
J1=(0,-F(1,4))
J2=(0,-F(1,12))
H=(F(1,3),F(1,18))
Pi=(F(5,3),F(1,9))
sumjets=lambda *x:tuple(map(sum,zip(*x)))
val={'e':terms(G2,sumjets(c['E'],terms(-F(1,2),c['EE']),terms(H,c['EEE']))),
     'a':sumjets(terms(c['A'],J0),terms(c['AA'],F(1,2),sumjets(J0,terms(-1,J1)))),
     'ad':sumjets(terms(c['AD'],J1),terms(c['AAD'],J2)),
     'se':terms(4,Pi,(1,-F(5,2)),sumjets(J0,terms(-2,J1),J2))}
print(val)
print('double, simple',sumjets(*val.values()))
print('niceness',os.getpriority(os.PRIO_PROCESS,0),'peak RSS bytes',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
