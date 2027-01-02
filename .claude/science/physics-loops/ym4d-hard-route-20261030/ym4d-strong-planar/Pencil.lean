import SourceFirst

/- A small certificate for the transposed, nonbacktracking normal graph.
   The lower child table and its three total upper bounds use PlanarProfile. -/
namespace Pencil
open PlanarEdge PlanarProfile

set_option autoImplicit false
set_option maxHeartbeats 0

structure Witness where
  base : SourceFirst.Witness
  childPrice : Prices
  source : Array Nat -- 30, 40, 41, 42
  step : Array Nat   -- 44, 43, 34
  power : Nat

def degree (k : Site) := if k.1.natAbs + min k.2 (4-k.2) == 1 then 3 else 4
def src (w : Witness) (d r : Nat) := w.source[if d==3 then 0 else 1+r]?.getD 0
def tr (w : Witness) (d e : Nat) := w.step[if d==3 then 2 else if e==3 then 1 else 0]?.getD 0
def arrival (w : Witness) (d : Nat) := q (SourceFirst.arrival w.base d) P
def oneSrc (w : Witness) (d r : Nat) : Bool :=
  let ak := arrival w (d-1)
  let t3 := ak*arrival w 2
  let t4 := ak*arrival w 3
  lt t3 1 && lt t4 1 && le (arrival w d)
   (q (src w d r) P*(1+q r 1*t3/(1-t3)+q (d-r) 1*t4/(1-t4)))
def oneStep (w : Witness) (d e : Nat) : Bool :=
  let ak := arrival w (d-1)
  let aj := arrival w (e-1)
  lt (ak*aj) 1 && le aj (q (tr w d e) P*arrival w e*(1-ak*aj))

def shape (w : Witness) : Bool :=
  let a := w.base.a
  let q0 := prices (q a.betaN a.betaD)
  let cp := w.childPrice
  validShape a && 3 ≤ a.root.size && w.base.arrivals.size==5 && w.base.inverseRoots.size==3 &&
  z a (0,0)==0 && far a 1 == far a 2 && w.source.size==4 && w.step.size==3 &&
  (List.range 4).all (fun n => SourceFirst.arrival w.base n ≤ SourceFirst.arrival w.base (n+1)) &&
  3*SourceFirst.arrival w.base 3 < P && q0.x ≤ cp.x && q0.d2 ≤ cp.d2 && q0.c2 ≤ cp.c2 &&
  q0.d4 ≤ cp.d4 && q0.c4 ≤ cp.c4 &&
  oneSrc w 3 0 && oneSrc w 4 0 && oneSrc w 4 1 && oneSrc w 4 2 &&
  oneStep w 3 4 && oneStep w 4 3 && oneStep w 4 4

def farOK (w : Witness) : Bool :=
  let a := w.base.a
  let Z := far a 1
  let g0 := SourceFirst.maxG w.base
  src w 4 0*(P*g0+4*S*tr w 4 4*Z) ≤ P*P*S*Z

def shortRow (w : Witness) (t : Nat) : Bool :=
  let a := w.base.a
  let Z := far a 1
  (List.range 3).all fun i =>
    let k : Site := (Int.ofNat t,i)
    let zk := z a k
    let xs := nbr k
    let free := xs.filter (fun j => !(origin j))
    let d := free.length
    let r := (free.filter (fun j => degree j==3)).length
    let saved := mLow a (0,0)*(Z-zk) +
      total xs (fun e => mLow a (subSite k e)*(Z-z a e)) +
      (if t+min i (4-i) ≥ 2 then mLow a k*Z else 0)
    let g0 := SourceFirst.maxG w.base
    zk ≤ Z && (if origin k then zk==0 else 2*saved ≤ g0 &&
      src w d r*(P*(g0-2*saved)+S*total free (fun j => tr w d (degree j)*z a j)) ≤ P*P*S*zk)

def outer (w : Witness) : Bool :=
  let a := w.base.a
  let b := q a.betaN a.betaD
  let h := q (mass a 0+mass a 1) S
  let g := q (mass a 2) S
  let u := q (z a (0,1)) S
  let v := q (z a (1,0)) S
  let loss := (2976+496/(1-b/(q 54 100)))/q (2^w.power) 1
  lt h 1 && lt 0 u && le u (2*v) && le (2*v) (3*u) && lt b (q 54 100) &&
  lt (2*u*(1+h)+8*v*g+(1-h)*loss) (1-h)

end Pencil
