import PlanarProfile

/- Exact, closed finite inequalities for the two-parity, short-circuit argument. -/
namespace SplitTests
open PlanarEdge PlanarProfile
set_option autoImplicit false
set_option maxHeartbeats 0
set_option maxRecDepth 32768

abbrev Row := Array Nat
abbrev Table := Array Row
structure Witness where
  betaN : Nat
  betaD : Nat
  grid : Nat
  priceGrid : Nat
  power : Nat
  norm : Array Table
  pins : Table
  hit : Table
  childP : Row
  caps : Row
  unpin : Row
  gains : Row
  inv : Row
  prices : Row
  sourceP : Row
  stepP : Row
  z : Table
  credit : Table
  farZ : Nat
  farCredit : Nat

def val (a : Row) (i : Nat) := a[i]?.getD 0
def row (a : Table) (i : Nat) := a[i]?.getD #[]
def normal (a : Witness) (p : Nat) (k : Site) := entry (a.norm[p]?.getD #[]) k
def r (a : Witness) (p : Nat) (t : Int) := val (row a.pins p) t.natAbs
def h (a : Witness) (k : Site) := normal a 0 k + normal a 1 k
def massAt (a : Witness) (k : Site) := h a k + r a 0 k.1 + r a 1 k.1
def rad (a : Witness) := (row a.pins 0).size-1
def siteSet (a : Witness) := sites (rad a)
def srcW (a : Witness) (k : Site) :=
  (if origin k then a.grid^2 else 0) + total (siteSet a) (fun j => h a j*massAt a (subSite k j))
def lift (a : Witness) (p : Nat) (k : Site) := total (nbr k) (normal a p) + r a p k.1
def keep (p : Nat) (k : Site) := (k.1.natAbs+k.2)%2==p
def cq (a : Witness) (i : Nat) := q (val a.childP i) a.priceGrid
def b (a : Witness) := q a.betaN a.betaD
def px (a : Witness) := b a/4
def childLine (a : Witness) (p t : Nat) : Bool :=
  let atT := (List.range 4).map fun i => (Int.ofNat t,i)
  let j : Int := t
  let d := val a.childP
  let kept := atT.filter (keep p)
  let rest := atT.filter (fun k => !(keep p k))
  let rb := r a p j
  let forward := r a p (j-1)+r a p (j+1)+total kept (normal a p)
  let indirect := total rest (fun k => lift a p k-rb)
  (if t==0 then rb==0 else rb*a.priceGrid ≤ d 1*forward+d 2*indirect) &&
  atT.all fun k =>
    let n := normal a p k
    if keep p k then
      n*a.priceGrid*a.grid ≤ d 3*(srcW a k+a.grid*rb)+d 4*a.grid*total (nbr k) (fun e => lift a p e-n)
    else n*a.priceGrid ≤ d 0*lift a p k

def hit (a : Witness) (p : Nat) (t : Int) := val (row a.hit p) t.natAbs
def visitLine (a : Witness) (t : Nat) : Bool :=
  let j : Int := t
  let n := hit a 0
  let v := hit a 1
  let d := val a.childP
  let n1 := n (j-1)+n (j+1)
  let v1 := v (j-1)+v (j+1)
  a.priceGrid*n j ≤ d 4*(2*n j+4*n1+n (j-2)+n (j+2))+(d 1+2*d 2)*v j+d 2*v1 &&
  (if t==0 then v j==a.grid else
    a.priceGrid*v j ≤ (2*d 3+4*d 4)*n j+2*d 4*n1+d 1*v1)

def massRows (a : Witness) : Bool :=
  let d := cq a
  let aa := 12*d 4
  let ab := 2*d 3+8*d 4
  let ba := d 1+4*d 2
  let bb := 2*d 1
  let det := (1-aa)*(1-bb)-ab*ba
  let amt := total (sites (2*rad a)) (fun k => srcW a k*hit a 0 k.1)
  let saved := d 3*q amt (a.grid^3)
  let cap := fun i => q (val a.caps i) a.grid
  let W := 1+cap 0*(cap 0+4*cap 1)
  lt aa 1 && lt bb 1 && lt (ab*ba) ((1-aa)*(1-bb)) &&
  total (siteSet a) (h a) ≤ val a.caps 0 &&
  total (siteSet a) (fun k => if k.2==0 then r a 0 k.1+r a 1 k.1 else 0) ≤ val a.caps 1 &&
  (List.range 2).all fun i =>
    let un := q (val a.unpin i) a.grid
    let gain := q (val a.gains i) a.grid
    let V := if i==0 then 1+4*d 0 else 0
    let U := if i==0 then 2*d 0 else 1
    le (d 3*(V*(1-bb)+U*ba)) (un*det) && le (gain*det) (saved*(V*ab+U*(1-aa))) &&
    le (un*W) (cap i+gain)

def arr (a : Witness) (k : Nat) := q (val a.prices (k-2)) a.priceGrid
def rootPrices (a : Witness) : Bool :=
  let x := px a
  let phi := fun i => q (val a.inv i) a.priceGrid
  let green := (phi 0+2*phi 1+phi 2)/4
  let v := sq x
  let nearest := x*(1+v*(9+v*(100+v*(1225+15876*v))))
  let old := 1-4*v-1/green
  let b0 := b a
  let D := defect b0
  let broad := fun i => q ([9975,10011,10047][i-2]?.getD 20000) 10000
  lt 0 x && le (q 519 1000) b0 && le b0 (q 21 40) && le x (cq a 0) &&
  [2,4].all (fun k =>
    let i := if k==2 then 1 else 3
    le (x*price (q k 1) D 0) (cq a i) && le (sq x*broad k) (cq a (i+1))) &&
  le 1 (sq (phi 0)*(1-4*x)) && le 1 (sq (phi 1)*(1-4*v)) && le 1 (sq (phi 2)*(1+4*x)) &&
  le (4*v+1/green+22*sq v) 1 &&
  lt (price 1 (small b0) 0*(old-19*sq v)) 1 &&
  le (x*price 1 D 0) (arr a 2*(1-price 1 (small b0) 0*(old-19*sq v))) &&
  [2,3,4].all (fun k =>
    let m := 4-k
    let mq := q m 1
    let alpha := q (if k==2 then 13 else 14) 100
    let plus := green+mq*sq alpha*(green+q (m-1) 1*(green-1))
    let minus := 2*mq*alpha*nearest
    let diag := plus-minus
    let n4 := 3*k+k*(k-1)-(if k==4 then 2 else 0)
    let rem := old-q (22-n4) 1*sq v
    let r0 := if k==4 then rem else lo rem (1-q k 1*v-1/diag)
    lt minus plus && (k==4 || le (q k 1*v+1/diag) 1) &&
    lt (broad k*r0) 1 && le (x*price (q k 1) D 0) (arr a k*(1-broad k*r0))) &&
  le x (arr a 2) && le (arr a 2) (arr a 3) && le (arr a 3) (arr a 4) && lt (3*arr a 3) 1

def deg (k : Site) := if k.1.natAbs+min k.2 (4-k.2)==1 then 3 else 4
def sp (a : Witness) (d n : Nat) := val a.sourceP (if d==3 then 0 else 1+n)
def tp (a : Witness) (d j : Nat) := val a.stepP (if d==3 then 0 else if j==3 then 1 else 2)
def getZ (a : Witness) (k : Site) := entry a.z k a.farZ
def getD (a : Witness) (k : Site) := entry a.credit k a.farCredit
def count4 (k : Site) : Nat :=
  match k.1.natAbs,min k.2 (4-k.2) with
  | 0,1 => 4
  | 1,0 => 6
  | 0,2 | 1,1 => 8
  | _,_ => 10

def pricesST (a : Witness) : Bool :=
  [(3,0),(4,0),(4,1),(4,2)].all (fun (s : Nat × Nat) =>
    let (d,n) := s
    let u := arr a (d-1)*arr a 2
    let v := arr a (d-1)*arr a 3
    lt u 1 && lt v 1 && le (arr a d) (q (sp a d n) a.priceGrid*
      (1+q n 1*u/(1-u)+q (d-n) 1*v/(1-v)))) &&
  [(3,4),(4,3),(4,4)].all fun (s : Nat × Nat) =>
    let (d,j) := s
    let t := arr a (d-1)*arr a (j-1)
    lt t 1 && le (arr a (j-1)) (q (tp a d j) a.priceGrid*arr a j*(1-t))

def rootLine (a : Witness) (k : Site) (farOnly : Bool) : Bool :=
  if origin k then getZ a k==0 else
    let xs := (nbr k).filter (fun j => !(origin j))
    let one := total xs (fun v => count4 v-(if v.1==k.1 then 6 else 4))
    let two := total xs (fun v => total ((nbr v).filter (fun w => w!=k && !(origin w))) (fun w =>
      count4 w-(if w.1==v.1 then 6 else 4)-(if (w.1-k.1).natAbs==2 then 0 else 2)))
    let ang := min k.2 (4-k.2)
    let rect := 24-2*((3-k.1.natAbs)*([2,1,0][ang]?.getD 0)+(2-k.1.natAbs)*([3,2,2][ang]?.getD 0))
    let x := px a
    let allMass := total (siteSet a) (massAt a)
    let excluded := (siteSet a).foldl (fun v j => if origin j then v else max v (massAt a j)) 0
    let msgMin := 1+q (allMass-excluded) (2*a.grid)
    let cycles := q (count4 k) 1+x*q one 1+sq x*q (two+rect) 1+6*x*sq x/(1-x)
    let credit := q (getD a k) a.grid
    let g := a.grid^2+2*(val a.caps 0+4*val a.caps 1)*a.farZ
    let deficit := if farOnly then 0 else total (siteSet a) (fun j =>
      massAt a j*(a.farZ-getZ a (subSite k j)))
    let d := xs.length
    let n := (xs.filter (fun j => deg j==3)).length
    let more := if farOnly then 4*tp a 4 4*(a.farZ+a.farCredit) else
      total xs (fun j => tp a d (deg j)*(getZ a j+getD a j))
    let zk := getZ a k
    4*zk≥a.grid && zk≤a.farZ && getD a k≤a.farCredit && 2*deficit≤g &&
    le (credit*(1-6*sq x)) (msgMin*x*sq (sq x)*cycles*(1+2*x)) &&
    sp a d n*(a.priceGrid*(g-2*deficit)+a.grid*more) ≤
      a.priceGrid^2*a.grid*(zk+getD a k)

def outer (a : Witness) : Bool :=
  let b0 := b a
  let H := q (val a.caps 0) a.grid
  let B := q (val a.caps 1) a.grid
  let u := q (getZ a (0,1)) a.grid
  let v := q (getZ a (1,0)) a.grid
  let err0 := (2976+496/(1-b0/(q 54 100)))/q (2^a.power) 1
  0<a.grid && 0<a.priceGrid && a.z.size≥5 && a.z.size==a.credit.size &&
  lt H 1 && lt 0 u && le u (2*v) && le (2*v) (3*u) && lt b0 (q 54 100) &&
  lt (2*u*(1+H)+8*v*B+(1-H)*err0) (1-H)

def smallerSquare (a : Witness) : Bool :=
  let s := q 13 25
  let frac := s/b a
  let second := sq frac
  let extra := frac-second
  let H := second*q (val a.caps 0) a.grid+extra*cq a 3
  let B := second*q (val a.caps 1) a.grid
  let u := second*q (getZ a (0,1)) a.grid+extra*arr a 3
  let v := second*q (getZ a (1,0)) a.grid+extra*arr a 3
  let bound := q 99896 100000
  le s (b a) && lt H 1 && lt 0 u && le u (2*v) && le (2*v) (3*u) &&
  lt (2*u*(1+H)+8*v*B) (bound*(1-H)) &&
  lt (bound+(2976+496/(1-s/(q 54 100)))/q (2^24) 1) 1

end SplitTests
