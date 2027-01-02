import PlanarEdge

/- Independent integer implementation of the finite tests (8)--(12).
   A profile sample has scale S. A local price has scale P. All intermediate
   right sides below have the stated integer scales. -/
namespace PlanarProfile
open PlanarEdge

set_option autoImplicit false
set_option maxHeartbeats 0
set_option maxRecDepth 32768

def S : Nat := 10000000000
def P : Nat := 1000000000

structure Data where
  betaN : Nat
  betaD : Nat
  childParity : Nat
  rootParity : Nat
  child : Array (Array Nat)
  rung : Array Nat
  masses : Array Nat
  far : Array Nat
  front : Array (Array Nat)
  root : Array (Array Nat)

structure Prices where
  x : Nat
  d2 : Nat
  c2 : Nat
  d3 : Nat
  c3 : Nat
  d4 : Nat
  c4 : Nat

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n
def curvature (t : Q) : Q :=
  let u := t/4
  let sums := ([5,4,3,2,1,0] : List Nat).foldl (fun (v : Q × Q) j =>
    let den := q (fac (2*j+2)) (fac j*(fac (j+1))^2*fac (j+2))
    let ratio := q (2*j+3) (2*(j+2)*(j+3)^2*(j+4))
    (v.1*u+den*ratio,v.2*u+den)) (0,0)
  sums.1/sums.2
def defect (b : Q) : Q :=
  let v := sq b
  let amt := 25*sq v*(5*curvature (26*v)+6*curvature (21*v)+curvature (16*v))/24
  let scale := 10000000
  q ((amt.n*scale+amt.d-1)/amt.d) scale
def small (b : Q) := sq b * sq (b + q 3 4) / 96
def err (b : Q) (n : Nat) :=
  let nd := q n 1 * defect b
  sq b * nd / (4*(1-nd))

def up (a : Q) : Nat := (a.n*P+a.d-1)/a.d
def direct (b : Q) (m : Nat) := b/4 * price (q m 1) (defect b) 0
def cross (b : Q) (m : Nat) :=
  let n := m-1
  sq (b/4) * refined b m (price (q n 1) (defect b) 0 * price 1 (small b) (err b n))

def prices (b : Q) : Prices :=
  ⟨up (b/4), up (direct b 2), up (cross b 2), up (direct b 3),
   up (cross b 3), up (direct b 4), up (cross b 4)⟩

def checkPrice (b : Q) : Bool :=
  let x := b/4
  let p := prices b
  0 < b.d && lt 0 b && le b (q 53 100) &&
  le (4*defect b) (q 1 16) && le (small b) (defect b) &&
  le (q p.x P) x && le x (q p.x P) &&
  p.d3 ≤ p.d4 && p.c3 ≤ p.c4 &&
  [2,3,4].all fun m =>
    let e := err b (m-1)
    let den := 1 - q m 1*sq x
    let ds := q (up (direct b m)) P
    let cs := q (up (cross b m)) P
    lt 0 den && le (defect b+e) (q 1 16) &&
    le (price 1 (defect b) e) (q 100 99) &&
    le (direct b m) ds && le ds (x/den) &&
    le (cross b m) cs && le cs (sq x/den)

abbrev Site := Int × Nat

def odd (k : Site) : Bool := (k.1.natAbs + k.2) % 2 == 1
def childKept (a : Data) (k : Site) : Bool := odd k == (a.childParity == 1)
def rootKept (a : Data) (k : Site) : Bool := odd k == (a.rootParity == 1)
def origin (k : Site) : Bool := k.1 == 0 && k.2 == 0
def nbr (k : Site) : List Site :=
  [(k.1-1,k.2), (k.1+1,k.2), (k.1,(k.2+3)%4), (k.1,(k.2+1)%4)]
def subSite (k a : Site) : Site := (k.1-a.1,(k.2+4-a.2)%4)
def sites (radius : Nat) : List Site :=
  (List.range (2*radius+1)).flatMap fun t =>
    (List.range 4).map fun i => ((t : Int)-(radius : Int),i)
def total {α : Type} (xs : List α) (f : α → Nat) : Nat :=
  xs.foldl (fun acc k => acc + f k) 0
def entry (table : Array (Array Nat)) (k : Site) (outside : Nat := 0) : Nat :=
  match table[k.1.natAbs]? with
  | some row => row[min k.2 (4-k.2)]?.getD 0
  | none => outside

def validShape (a : Data) : Bool :=
  let good := fun (v : Array (Array Nat)) => v.size > 0 && v.all (fun r => r.size == 3)
  a.childParity ≤ 1 && a.rootParity ≤ 1 && good a.child && good a.front && good a.root &&
  a.rung.size == a.child.size && a.front.size == a.root.size &&
  a.root.size ≥ 2 && a.masses.size == 3 && a.far.size == 3

def h (a : Data) (k : Site) : Nat := entry a.child k
def rung (a : Data) (t : Int) : Nat := a.rung[t.natAbs]?.getD 0
def support (a : Data) : List Site := sites (a.child.size-1)
def mLow (a : Data) (k : Site) : Nat := h a k + rung a k.1

/-- Scaled by S². -/
def w (a : Data) (k : Site) : Nat :=
  (if origin k then S*S else 0) +
  total (support a) (fun u => h a u * mLow a (subSite k u))
def u (a : Data) (e : Site) : Nat :=
  w a e + S*(total (nbr e) (h a) + rung a e.1)

def nextNormal (a : Data) (p : Prices) (k : Site) : Nat :=
  if childKept a k then p.d4*(w a k+S*rung a k.1) +
                         p.c4*total (nbr k) (fun e => u a e - S*h a k)
  else p.x*u a k

def rungPoly (a : Data) (p : Prices) (t : Int) : Nat :=
  let atT := (List.range 4).map fun i => (t,i)
  let directN := total atT (fun k => if childKept a k then h a k else 0)
  let through := total atT (fun k => if childKept a k then 0 else u a k - S*rung a t)
  p.d2*S*(directN + rung a (t-1) + rung a (t+1)) + p.c2*through

/-- Check each row separately in the kernel to bound its working set. -/
def childRow (a : Data) (p : Prices) (t : Nat) : Bool :=
  let j : Int := t
  let br := rung a j
  (if t == 0 then br == 0 else br*S*P ≤ rungPoly a p j) &&
  (List.range 3).all fun i => h a (j,i)*S*P ≤ nextNormal a p (j,i)

def mass (a : Data) (i : Nat) : Nat := a.masses[i]?.getD 0
def far (a : Data) (i : Nat) : Nat := a.far[i]?.getD 0

def massCheck (a : Data) (p : Prices) : Bool :=
  let r := mass a 0
  let e := mass a 1
  let b := mass a 2
  let mr := r+2*b
  let me := e+2*b
  let evenW := S*S+r*mr+e*me
  let oddW := r*me+e*mr
  let wr := if a.childParity == 0 then evenW else oddW
  let we := if a.childParity == 0 then oddW else evenW
  let sp := support a
  let sumR := total sp fun k => if childKept a k then h a k else 0
  let sumE := total sp fun k => if childKept a k then 0 else h a k
  let sumB := total sp fun k => if k.2 == 0 then rung a k.1 else 0
  let srcB := p.d2*S*(r+2*b)+p.c2*(we+4*S*r)
  let loss := rungPoly a p 0
  sumR ≤ r && sumE ≤ e && sumB ≤ b && loss ≤ srcB &&
  p.d4*(wr+2*S*b)+p.c4*(4*we+12*S*r+8*S*b) ≤ r*S*P &&
  p.x*(we+4*S*r+2*S*b) ≤ e*S*P && srcB ≤ b*S*P+loss

def cap (a : Data) (k : Site) : Nat := if rootKept a k then far a 1 else far a 2
def front (a : Data) (j : Site) : Nat := entry a.front j (far a 0)
def z (a : Data) (j : Site) : Nat := entry a.root j (cap a j)

def base (a : Data) (retained : Bool) : Nat :=
  let mr := mass a 0 + 2*mass a 2
  let me := mass a 1 + 2*mass a 2
  if retained == (a.childParity == 0) then mr*far a 1 + me*far a 2
  else mr*far a 2 + me*far a 1

def farCheck (a : Data) (p : Prices) : Bool :=
  let v := far a 0
  let gr := S*S+2*base a true
  let ge := S*S+2*base a false
  P*gr+4*p.x*ge+12*p.c4*S*v ≤ P*S*v &&
  p.d4*v ≤ P*far a 1 && p.x*ge+4*p.c4*S*v ≤ P*S*far a 2

def g (a : Data) (k : Site) : Nat :=
  if origin k then 0 else
    let saved := total (support a) fun u =>
      let near := subSite k u
      mLow a u*(cap a near-z a near)
    S*S+2*(base a (rootKept a k)-saved)

def smallDegree (j : Site) : Bool := (nbr j).any origin

def c (p : Prices) (j : Site) : Nat := if smallDegree j then p.c3 else p.c4
def d (p : Prices) (j : Site) : Nat := if smallDegree j then p.d3 else p.d4

def rootTest (a : Data) (p : Prices) (k : Site) : Bool :=
  let v := front a k
  let zk := z a k
  v ≤ far a 0 && zk ≤ cap a k &&
    (if origin k then zk == 0 && v == 0 else
     if rootKept a k then
       let near := (nbr k).filter fun e => !(origin e)
       let across := total near fun e =>
         total (nbr e) fun j => if j == k || origin j then 0 else c p j*front a j
       P*g a k + p.x*total near (g a) + S*across ≤ P*S*v &&
       d p k*v ≤ P*zk
     else p.x*g a k + S*total (nbr k) (fun j => if origin j then 0 else c p j*front a j)
            ≤ P*S*zk)

def rootRow (a : Data) (p : Prices) (t : Nat) : Bool :=
  (List.range 3).all fun i => rootTest a p ((t : Int),i)

def edgeCheck (a : Data) (power : Nat) : Bool :=
  let b := q a.betaN a.betaD
  let h := q (mass a 0+mass a 1) S
  let br := q (mass a 2) S
  let corner := q (z a (0,1)) S
  let bridge := q (z a (1,0)) S
  let qbulk := (2*corner*(1+h)+8*bridge*br)/(1-h)
  let ratio := b/(q 27 50)
  let eps := (2976+496/(1-ratio))/q (2^power) 1
  lt 0 corner && le corner (2*bridge) && le (2*bridge) (3*corner) &&
  lt h 1 && lt ratio 1 && lt (qbulk+eps) 1

end PlanarProfile
