"""Generate finite supersolution certificates for the two-visit test.
Floating-point guesses only. Natural-number inequalities in PortPacket.lean.
"""
from pathlib import Path
import port_flow as p
import numpy as np
from itertools import product
from math import ceil
def vec(q):
 return np.array([q%4,(q//4)%4,q//16])
def edge(i):
 q=i%64
 e,t,a=(i//64)%2,(i//128)%2,i//256
 b=(a+t+1)%3
 x=2*vec(q)
 x[a]+=1
 y=x.copy()
 y[b]+=1-2*e
 return frozenset((tuple(x%8),tuple(y%8)))
ix=[p.ids[edge(i)] for i in range(768)]
assert len(set(ix))==768
C=[tuple(vec(i)) for i in range(64)]
adj=np.array([[float(any(p.near(tuple(2*np.array(x)),i,d*2)==tuple(2*np.array(y)) for i,d in product(range(3),[-1,1]))) for y in C] for x in C])
assert np.max(np.sum(adj,axis=1))==6
def guess(num,den):
 h=num/den
 W=np.linalg.inv((1+5*h**4)*np.eye(64)-h**2*adj)[0]
 H,R,T=p.init(h)
 D=R*T
 A=D-h*h*p.G
 V=(H[ix[0]]@A)[ix]
 print('norm',np.linalg.norm(V),'D total',np.sum(D[ix[0]]),'q upper with v=.215',.215**2*np.sum(D[ix[0]])*(2*np.sum(H[ix[0]])-1))
 return W,V
D=10**12
W,V=guess(11,50)
def lit(arr):return '#['+','.join(str(x) for x in arr)+']'
src=r'''namespace R2456.PortPacket
set_option maxRecDepth 100000
set_option maxHeartbeats 0
def p : Nat := 11
def q : Nat := 50
def d : Nat := 1000000000000
def w : Array Nat := WVAL
def f : Array Nat := FVAL
def off (i a m : Nat) :=
  let r := 4^a
  let j := i/r % 4
  i - j*r + ((j+m)%4)*r
def checkW (i : Nat) :=
  let s := (List.range 3).foldl (fun v a => v + w[off i a 1]! + w[off i a 3]!) 0
  decide ((if i == 0 then d*q^4 else 0) + s*p^2*q^2 ≤ (q^4+5*p^4)*w[i]!)
def code (i a b e : Nat) := i+64*(e+2*((b+2-a)%3+2*a))
-- D,D links listed by odd midpoint axis a, following axis b, sign (negative if e=1).
def linked (i : Nat) :=
  let r := i%64
  let e := i/64%2
  let a := i/256
  let b := (a+i/128%2+1)%3
  let c := 3-a-b
  let s := off r b (3*e)
  (code r a c 0,code r a c 1,code s b a 0,code (off s a 1) b a 1)
def den : Nat := (q^2+p^2)*q^2*d
def twoW (r a m : Nat) := w[r]!+w[off r a m]!
def path (i : Nat) (same : Bool) (z : Nat) :=
  (q^2-p^2)*((if same then q^2*d else 0)+p^2*z) - (if i == 0 then den else 0)
def pair (i : Nat) :=
  let r := i%64
  let e := i/64%2
  let a := i/256
  let b := (a+i/128%2+1)%3
  let c := 3-a-b
  let s := off r b (3*e)
  let t := path i (a == 0 && r == 0) (twoW r a 1 + twoW (off r 0 3) a 1)
  let u := path i (c == 2 && s == 0) (twoW s c 3 + twoW (off s 2 1) c 3)
  t*u
def sq (i : Nat) :=
  let (a,b,c,g) := linked 0
  i==a || i==b || i==c || i==g
def checkF (i : Nat) :=
  let (a,b,c,g) := linked i
  let u := f[a]!+f[b]!+f[c]!+f[g]!
  let v := if sq i then den^2*p^2/q^2 else 0
  decide ((q^2-p^2)*(pair i-v)*d + u*p*q*den^2 ≤ (q^2+3*p^2)*f[i]!*den^2)
def rowSum := (List.range 768).foldl (fun s i => s+pair i) 0
def normSum := (List.range 768).foldl (fun s i => s+f[i]!^2) 0
theorem inverse : (List.range 64).all checkW = true ∧ w.size = 64 := by decide +kernel
#print axioms inverse
theorem packets : (List.range 768).all checkF = true ∧ f.size = 768 := by decide +kernel
#print axioms packets
theorem radius : 1000*rowSum ≤ 240*den^2 ∧ 2500*normSum ≤ d^2 := by decide +kernel
#print axioms radius
def b : Rat := 17/20
def h : Rat := 11/50
def v : Rat := 43/200
def a : Rat := 7/100
def l : Rat := 1+4*h/(1-3*h)
theorem size : b/(4+b^2/(6+b^2/8)) < 207/1000 ∧
   (207/1000:Rat)*(1+35/1000) < v ∧ (17/80:Rat)*(1+35/1000) < h ∧
   5*h^2 < 1 ∧ 3*h < 1 ∧ 6*h^2 < 1+5*h^4 ∧ 4*h < 1+3*h^2 ∧
   (1+h^2)*(1+5*h^2)-6*h^2 = 1+5*h^4 ∧
   v^2*(2*l-1)*(240/1000) < a ∧
   2*v^4*768*((1+a)/(1-a))^2/2500 < 175/100000 ∧
   4^3*3*2*2=768 := by decide +kernel
#print axioms size
end R2456.PortPacket
'''
src=src.replace('WVAL',lit([ceil(D*x)+5 for x in W])).replace('FVAL',lit([ceil(D*x)+200 for x in V]))
Path(__file__).with_name('PortPacket.lean').open("x").write(src)
