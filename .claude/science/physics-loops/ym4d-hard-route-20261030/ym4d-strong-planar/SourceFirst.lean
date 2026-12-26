import PlanarProfile

/- Closed prices and outward-rounded, simple normal-row paths. The checker
   sums the messages along each path directly. The producer groups paths by
   their terminal sites. The proof of the geometric remainder is in the note. -/
namespace SourceFirst
open PlanarEdge PlanarProfile

set_option autoImplicit false
set_option maxHeartbeats 0
set_option maxRecDepth 32768

def W : Nat := 10000000000000000000000

structure Witness where
  a : Data
  depth : Nat
  inverseRoots : Array Nat
  arrivals : Array Nat
  messages : Array (Array Nat)
  messageFar : Nat

def arrival (w : Witness) (i : Nat) : Nat := w.arrivals[i]?.getD 0
def tailDen (w : Witness) : Nat := P-3*arrival w 3
def farZ (w : Witness) : Nat := far w.a 1

def shape (w : Witness) : Bool :=
  validShape w.a && w.depth > 0 && w.depth ≤ 14 && w.inverseRoots.size == 3 &&
  w.arrivals.size == 5 && w.messages.size == w.a.root.size+w.depth &&
  w.messages.all (fun r => r.size == 3) && far w.a 1 == far w.a 2 &&
  z w.a (0,0) == 0 && entry w.messages (0,0) == 0 &&
  (List.range 4).all (fun n => arrival w n ≤ arrival w (n+1)) && 0 < tailDen w

def priceCheck (w : Witness) : Bool :=
  let b := q w.a.betaN w.a.betaD
  let x := b/4
  let inv := fun (i : Nat) => q (w.inverseRoots[i]?.getD 0) S
  let gr := (inv 0+2*inv 1+inv 2)/4
  let fg := 1-4*sq x-1/gr-22*sq (sq x)
  let count := fun (d : Nat) => 3*d+d*(d-1)-(if d==4 then 2 else 0)
  checkPrice b && lt (4*x) 1 && lt (4*sq x) 1 &&
  le 1 (sq (inv 0)*(1-4*x)) && le 1 (sq (inv 1)*(1-4*sq x)) &&
  le 1 (sq (inv 2)*(1+4*x)) && le (4*sq x+1/gr+22*sq (sq x)) 1 &&
  le x (q (arrival w 0) P) &&
  [1,2,3,4].all fun d =>
    let f := q (count d) 1 * sq (sq x) + fg
    let ch := cross b d / sq x
    let upper := q (arrival w d) P
    lt (ch*f) 1 && le (direct b d) (upper*(1-ch*f))

def maxG (w : Witness) : Nat :=
  let a := w.a
  S*S+2*(mass a 0+mass a 1+4*mass a 2)*farZ w

def gCheck (w : Witness) (k : Site) : Bool :=
  let m := entry w.messages k w.messageFar
  let zr := z w.a k
  (k.1.natAbs ≥ w.a.root.size || zr ≤ farZ w) && m ≤ w.messageFar &&
  (if origin k then m == 0 && zr == 0 else
    let saved := total (support w.a) fun i => mLow w.a i*(farZ w-z w.a (subSite k i))
    maxG w ≤ S*m+2*saved)

def messageRow (w : Witness) (t : Nat) : Bool :=
  maxG w ≤ S*w.messageFar && (List.range 3).all (fun i => gCheck w ((t : Int),i))

/-- Output has scale W*S*(P-3*p3). Each edge rounds its path weight up. -/
def tree (w : Witness) (farOnly : Bool) : Nat → Site → List Site → Nat → Nat
  | 0, _, _, _ => 0
  | n+1, k, seen, prev =>
      if seen.contains k then 0 else
        let free := (nbr k).filter (fun j => !(seen.contains j))
        let weight := (prev*arrival w free.length+P-1)/P
        let message := if farOnly then w.messageFar else entry w.messages k w.messageFar
        let terminal := weight*message*tailDen w
        if n==0 then terminal+weight*free.length*arrival w 3*w.messageFar
        else terminal + total free (fun j => tree w farOnly n j (k::seen) weight)

def fullRow (w : Witness) : Bool :=
  tree w true w.depth (0,0) [] W ≤ farZ w*W*tailDen w
def nearSite (w : Witness) (t i : Nat) : Bool :=
  let k : Site := ((t : Int),i)
  tree w false w.depth k [(0,0)] W ≤ z w.a k*W*tailDen w

end SourceFirst
