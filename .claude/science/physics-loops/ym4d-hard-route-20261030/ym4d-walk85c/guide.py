"""Exact-rational exploration for row 2184. Proposes numbers; Lean checks them."""
from fractions import Fraction as F
import math
A=F(617,1000); B=F(964,1000)
def sq(w): return (2*(w+w**3)*B+2*w**2*A+2*w**4)/(1-w**4)
def between(w): return 1+4*w/(1-w)
def pre(w): return 1+2*w/(1-w)
def ratio(w): return sq(w)*between(w)
def rowsum(w): return pre(w)+2*pre(w)**2*sq(w)/(1-ratio(w))
xf=F(2040,9889)
for w in (xf,F(2087,10**4),F(21,100),F(2105,10**4),F(2107,10**4),F(2108,10**4),F(211,1000)):
    r=ratio(w); print(float(w),float(r), float(rowsum(w)) if r<1 else None)
# D-b composite: 48*x*rowsum(x)*O[r]*x^r at the floor
O={}
for line in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','ym4d-e85','returns.tsv')).read().split('\n')[1:]:
    p=line.split('\t')
    if len(p)>1: O[int(p[0])]=int(p[1])
best=min((float(48*xf*rowsum(xf)*O[n]*xf**n),n) for n in O if n>=4)
print('min composite at floor',best)
for n in (4,8,16,32,48,56): print(n,float(O[n]*xf**n), float(O[n]*F(21,100)**n))
# Lemma P constants
zc=F(2366,10**4); t0=1+F(17,20)**2/24
print('zc ok', zc**13*6**13*6 <= F(6,25)**13*5*6**13/1 , float((F(6,25))*(5/6)**(1/13)))
for Bp in (F(1,100),F(1,50),F(1,40),F(3,100),F(1,25),F(1,20)):
    delta=Bp/(6*zc+6*zc**2); v=zc*(1-Bp); eta=F(999,1000); x=F(21,100)
    L=math.log(float(eta*v/x)); 
    print(float(Bp),float(delta),float(v),'K/D >=',math.log(math.sqrt(5)*float(t0)/float(delta))/L,'K/m >=',math.log(4)/L,'const',math.log(1/float(delta))/L)
