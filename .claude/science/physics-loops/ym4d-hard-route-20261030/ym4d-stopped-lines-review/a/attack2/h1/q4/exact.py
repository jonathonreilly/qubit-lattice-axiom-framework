from math import *
def I(n,x):
    s=0; t=(x/2)**n/factorial(n)
    k=0
    while t>1e-30 or k<5:
        s+=t; k+=1; t*=(x/2)**2/(k*(k+n))
    return s
def r(n,b): return I(n+1,b)/I(1,b)
def Phi(b): return 2*I(1,b)/b
def twoD(b,A):   # <x> on a 2D torus with A plaquettes
    f=lambda b: A*log(Phi(b))+log(sum(r(n,b)**A for n in range(0,12)))
    h=1e-4; return (f(b+h)-f(b-h))/(2*h)/A
def f3(b):       # strong coupling, 3^3 in three dimensions, through u^10
    u=r(1,b); return 81*log(Phi(b))+27*(4*u**6+9*r(2,b)**6)+81*4*u**10+9*u**9
def f4(b,T):     # 4D box T*3^3, bulk cubes only (leading), winding surfaces left out
    V=27*T; u=r(1,b); return 6*V*log(Phi(b))+4*V*4*u**6
if __name__=='__main__':
    h=1e-4
    print('u=',r(1,.85),'r2=',r(2,.85),'r3',r(3,.85),'Phi(.85)',Phi(.85),'Phi(1.7)',Phi(1.7),'u(1.7)',r(1,1.7))
    print('2D exact A=6 b=.85',twoD(.85,6),' A=6 b=1.7',twoD(1.7,6),' A=12 b=1.7',twoD(1.7,12))
    print('3D 3^3 b=.85',(f3(.85+h)-f3(.85-h))/(2*h)/81, 'b=.6',(f3(.6+h)-f3(.6-h))/(2*h)/81)
