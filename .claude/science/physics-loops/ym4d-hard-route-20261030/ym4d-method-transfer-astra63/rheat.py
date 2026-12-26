"""Propose packed root histories for the quotient that kills the physical 2x2 patch.
Old Board.lean is used only as integer data. The claims are in the new Lean files.
"""
import re,sys,hashlib,json
from pathlib import Path
S=Path(__file__).resolve().parent
L=Path(sys.argv[1])
b0=L/'ym4d-walk45-lean'/'Board.lean'
board=b0.read_text().splitlines()[2]
arcs=[tuple(map(int,m.split(','))) for m in re.findall(r'⟨([-0-9,]+)⟩',board)]
assert len(arcs)==192 and all(len(r)==6 for r in arcs)
assert all(arcs[j][0]==i for i,(j,*_) in enumerate(arcs))
P=257
bits=128
last=46
dim=8
tags=list(hashlib.sha256(b'projected-r2456-37').digest())
tags=[i%(1<<dim) for i in tags]
bias=1<<(bits-9)
digit=(1<<bits)-1
ones=((1<<(bits*P))-1)//digit
B=bias*ones
size=bits*P
def hroot(c):
 rules=[(i//6,a//6,bits*((-d)%P),-1 if ((c&(tags[v]^tags[w])).bit_count()&1) else 1)for i,(a,d,v,_,w,_) in enumerate(arcs)]
 h=[B+1]+[B]*31
 old=[B]*32
 seq=[1]
 for n in range(1,last+1):
  new=[B-(6 if n==2 else 5)*(v-B) for v in old]
  for i,j,d,sign in rules:
   a=h[j]
   new[i]+=sign*((((a << d)&((1<<size)-1))+(a>>(size-d)))-B)
  h,old=new,h
  if n%2==0:seq.append((h[0]&digit)-bias)
 return seq
def record(seq):
 return sum((bias+v)<<(i*bits) for i,v in enumerate(seq))
def leanList(l):return '['+','.join(map(str,l))+']'
def base():
 return f'''-- Arithmetic only. The 192 tuples reproduce row 2174's graph.
namespace R2456.Res
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000
structure Rule where
  rev : Nat
  jump : Int
  left : Nat
  lo : Int
  right : Nat
  ro : Int
  deriving Inhabited
{board}
def tag : Array Nat := #{leanList(tags)}
def cells : Nat := {P}
def bits : Nat := {bits}
def last : Nat := {last}
def dim : Nat := {dim}
def bias : Nat := 1 <<< (bits-9)
def width := cells*bits
def mask (n : Nat) := (1 <<< n)-1
def base := bias*(mask width / mask bits)
def rot (w d : Nat) := ((w <<< d) &&& mask width) + (w >>> (width-d))
def oddBits (n : Nat) := (List.range dim).foldl (fun v j => v != n.testBit j) false
def rule (c : Nat) := board.map fun r =>
  (r.rev/6, bits*((-r.jump) % Int.ofNat cells).toNat,
      oddBits (c &&& (tag[r.left]! ^^^ tag[r.right]!)))
def step (m : Array (Nat × Nat × Bool)) (fac : Nat) (old h : Array Nat) : Array Nat :=
  (List.range 32).toArray.map fun j =>
    let s := (List.range 6).foldl (fun y i =>
      let (src,d,neg) := m[6*j+i]!
      let w := rot h[src]! d
      y + if neg then 2*base-w else w) 0
    s + (fac-5)*base - fac*old[j]!
def seq (c : Nat) :=
  let m := rule c
  let u := Array.replicate 32 base
  let z := (List.range last).foldl (fun (st : Array Nat × Array Nat × Nat) i =>
    let w := step m (if i == 1 then 6 else 5) st.1 st.2.1
    (st.2.1,w, if i%2 == 0 then st.2.2 else
       st.2.2 + ((w[0]! &&& mask bits) <<< ((i/2+1)*bits)))) (u,u.set! 0 (base+1),bias+1)
  z.2.2
'''
def make(name,first=0,count=1):
 out=S/(name+'.lean')
 assert not out.exists()
 body=base()
 for n in range(first,first+count):
  s=hroot(n)
  body+=f'theorem sector{n} : seq {n} = {record(s)} := by decide +kernel\n#print axioms sector{n}\n'
 body+='end R2456.Res\n'
 out.write_text(body)
if __name__=='__main__':
 if len(sys.argv)>2:make(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
 else:
  vals=[hroot(n) for n in range(1<<dim)]
  v=[sum(l)//(1<<dim) for l in zip(*vals)]
  assert sum(record(l) for l in vals)==(1<<dim)*record(v)
  print(v)
