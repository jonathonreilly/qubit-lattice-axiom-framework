import SourceFirst

/- The child row is the axial line times the four-cycle with a hub.
   Row tests depend on the actual neighbours and suffix geometry. -/
namespace Wheel
open PlanarEdge PlanarProfile

set_option autoImplicit false
set_option maxHeartbeats 0
set_option maxRecDepth 32768

structure Witness where
  common : SourceFirst.Witness
  memory : Nat
  order : Nat
  lowerDepth : Nat
  saveDepth : Nat
  greens : Array (Array (Array Nat))
  priceRows : Array (Array Nat)
  subsetRows : Array (Array Nat)
  uniform : Array (Array Nat)
  saveN : Array Nat
  saveP : Array Nat

def core (w : Witness) := w.common.a
def b (w : Witness) := q (core w).betaN (core w).betaD
def x (w : Witness) := b w/4
def hub (k : Site) := k.2 == 4
def nbrs (k : Site) : List Site :=
  let ring := if hub k then [0,1,2,3] else [(k.2+3)%4,(k.2+1)%4,4]
  [(k.1-1,k.2),(k.1+1,k.2)] ++ ring.map (fun i => (k.1,i))
def blockPin : Site := (0,4)
def flag (mask i : Nat) : Bool := (mask/2^i)%2 == 1
def subset (xs : List Site) (mask : Nat) : List Site :=
  (xs.zip (List.range xs.length)).filterMap fun s => if flag mask s.2 then some s.1 else none
def maskOf (k : Site) (blocked : List Site) : Nat :=
  let xs := nbrs k
  total (xs.zip (List.range xs.length)) (fun s => if blocked.contains s.1 then 0 else 2^s.2)
def gType (k : Site) : Nat := if hub k then 1 else 0
def cell (a : Array (Array Nat)) (kind mask : Nat) : Nat := (a[kind]?.getD #[])[mask]?.getD 0
def val (w : Witness) (k : Site) (blocked : List Site) : Nat :=
  cell w.priceRows (gType k) (maskOf k blocked)

def enc (k j : Site) : Nat :=
  if j.1 < k.1 then 1 else if k.1 < j.1 then 2 else 3+j.2
def decode (k : Site) (h : Nat) : Site :=
  if h==1 then (k.1-1,k.2) else if h==2 then (k.1+1,k.2) else (k.1,h-3)
def pastSites : Nat → Site → Nat → List Site
  | 0, _, _ => []
  | m+1, k, h =>
    if h==0 then [] else
      let j := decode k (h%8)
      j :: pastSites m j (h/8)
def valid : Nat → Site → Nat → List Site → Bool
  | 0, _, h, _ => h==0
  | m+1, k, h, seen =>
    if h==0 then true else
      let j := decode k (h%8)
      0 < h%8 && (nbrs k).contains j && enc k j == h%8 &&
      !(seen.contains j) && valid m j (h/8) (j::seen)
def nextCode (w : Witness) (k j : Site) (h : Nat) :=
  enc j k+8*(h % (8^(w.memory-1)))
def rowCount (w : Witness) : Nat := 8^w.memory
def uq (w : Witness) (which : Nat) (k : Site) (h : Nat) : Nat :=
  cell w.uniform which (k.2*rowCount w+h)

def shape (w : Witness) : Bool :=
  let a := core w
  SourceFirst.shape w.common && 1 ≤ w.memory && w.memory ≤ 4 &&
  2 ≤ w.order && w.order ≤ 10 && 1 ≤ w.lowerDepth && w.lowerDepth ≤ 12 &&
  1 ≤ w.saveDepth && w.saveDepth ≤ 14 &&
  w.greens.size == 2 && w.greens.all (fun t => t.size ≥ 4 && t.all (fun s => s.size==4)) &&
  w.priceRows.size == 2 && w.subsetRows.size == 2 &&
  (w.priceRows[0]?.getD #[]).size == 32 && (w.priceRows[1]?.getD #[]).size == 64 &&
  (w.subsetRows[0]?.getD #[]).size == 32 && (w.subsetRows[1]?.getD #[]).size == 64 &&
  w.uniform.size == 4 && w.uniform.all (fun u => u.size==5*rowCount w) &&
  w.saveN.size == 2*(a.child.size-1)+1 && w.saveP.size==w.saveN.size &&
  rung a 0 == 0 && mass a 1 == 0

def green (w : Witness) (src : Nat) (k : Site) : Nat :=
  let table := w.greens[(if src==4 then 1 else 0 : Nat)]?.getD #[]
  let period := 2*(table.size-1)
  let t := k.1.natAbs%period
  let i := if hub k then 3 else min k.2 (4-k.2)
  cell table (min t (period-t)) i
def greenRow (w : Witness) (src t : Nat) : Bool :=
  let px := x w
  (List.range 5).all fun i =>
    let k : Site := (Int.ofNat t,i)
    let term := if t==0 && i==src then S else 0
    term*px.d+px.n*total (nbrs k) (green w src) ≤ px.d*green w src k

/-- Number of lost first returns when current is distinct from the origin.
    There are n+1 steps still to take. -/
def lostSuffix (j : Site) (allow : List Site) (badFirst : Bool) : Nat → Site → Nat
  | 0, k => if (nbrs k).contains j && (badFirst || !(allow.contains k)) then 1 else 0
  | n+1, k => total ((nbrs k).filter (fun q => q != j)) (lostSuffix j allow badFirst n)
def lostCount (j : Site) (allow : List Site) (n : Nat) : Nat :=
  total (nbrs j) (fun k => lostSuffix j allow (!(allow.contains k)) (n-2) k)

def scalarTest (w : Witness) (src mask : Nat) : Bool :=
  let j : Site := (0,src)
  let kind := gType j
  let nbs := nbrs j
  let allowed := subset nbs mask
  let star := subset nbs (cell w.subsetRows kind mask)
  let m := star.length
  let px := x w
  let den := px.d^w.order
  let num := total (List.range (w.order-1)) fun a =>
    let n := a+2
    lostCount j allowed n * px.n^n * px.d^(w.order-n)
  let gr := q (green w src j) S
  let loss := q num den
  let rest := 1-1/gr-loss-q m 1*sq px
  let d := price (q m 1) (defect (b w)) 0
  let c := if m==0 then 0 else cross (b w) m / sq px
  let scale := hi d c
  let cap := q (cell w.priceRows kind mask) P
  m ≤ 4 && star.all (fun k => allowed.contains k &&
     star.all (fun u => !((nbrs k).contains u))) &&
  (List.range nbs.length).all (fun i => !flag mask i ||
    cell w.priceRows kind (mask-2^i) ≤ cell w.priceRows kind mask) &&
  (if mask==0 then le px cap else
   lt 0 gr && le (1/gr+loss+q m 1*sq px) 1 && lt (scale*rest) 1 &&
   le (px*d) (cap*(1-scale*rest)))

def uniformTest (w : Witness) (i hist : Nat) : Bool :=
  let k : Site := (0,i)
  if !(valid w.memory k hist [k]) then true else
    let blocked := pastSites w.memory k hist
    let steps := (nbrs k).filter (fun j => !(blocked.contains j))
    let p := val w k blocked
    p*steps.length < P &&
    (List.range 2).all fun target =>
      let term := if target==gType k then S else 0
      let lo := 2*target
      let high := lo+1
      let sum := fun (which : Nat) => term+total steps (fun j => uq w which j (nextCode w k j hist))
      uq w lo k hist ≤ uq w high k hist && P*uq w lo k hist ≤ p*sum lo &&
      p*sum high ≤ P*uq w high k hist

/-- Lower prefix sum to one named terminal in a finite window, with
    denominator P^n. A cut path contributes zero. -/
def kernel (w : Witness) (goal : Site) : Nat → Site → Nat → Nat
  | 0, _, _ => 0
  | n+1, k, hist =>
    if k==blockPin then 0 else
      let blocked := blockPin :: pastSites w.memory k hist
      let steps := (nbrs k).filter (fun j =>
        !(blocked.contains j) && j.1.natAbs < (core w).child.size)
      let term := if k==goal then P^n else 0
      val w k blocked * (term+total steps (fun j => kernel w goal n j (nextCode w k j hist)))

def lowSite (w : Witness) (t i : Nat) : Bool :=
  let a := core w
  let j : Site := (Int.ofNat t,i)
  let entry := if i==4 then rung a j.1 else h a j
  entry*S*P^w.lowerDepth ≤
    total (support a) (fun k => PlanarProfile.w a k * kernel w j w.lowerDepth k 0)

/-- Lower bound, scaled by S, on the mass lost at the fixed hub. -/
def saved (w : Witness) (target : Nat) : Nat → Site → Nat → Nat
  | 0, k, hist => if k==blockPin then uq w (2*target) k hist else 0
  | n+1, k, hist =>
    if k==blockPin then uq w (2*target) k hist else
      let full := pastSites w.memory k hist
      let steps := (nbrs k).filter (fun j => !(full.contains j))
      let p := val w k full
      let small := val w k (blockPin::full)
      let tail := total steps (fun j => uq w (2*target) j (nextCode w k j hist))
      let term := if target==gType k then S else 0
      let gains := total steps (fun j => saved w target n j (nextCode w k j hist))
      ((p-small)*(term+tail)+small*gains)/P
def saveTest (w : Witness) (t target : Nat) : Bool :=
  let tab := if target==0 then w.saveN else w.saveP
  tab[t]?.getD 0 ≤ saved w target w.saveDepth (Int.ofNat t,0) 0

def massTest (w : Witness) : Bool :=
  let a := core w
  let H := mass a 0
  let B := mass a 2
  let fullW := S*S+H*(H+4*B)
  let starts := sites (2*(a.child.size-1))
  let start : Site := (0,0)
  let seen := support a
  total seen (h a) ≤ H && total seen (fun k => if k.2==0 then rung a k.1 else 0) ≤ B &&
  (List.range 2).all fun target =>
    let cap := if target==0 then H else B
    let gain := if target==0 then w.saveN else w.saveP
    let correction := total starts (fun k => PlanarProfile.w a k * (gain[k.1.natAbs]?.getD 0))
    uq w (2*target+1) start 0 * fullW ≤ cap*S*S+correction

end Wheel

