import Init

/- All monetary units are integers: a witness and a child payment use 1/F,
   and a star price uses 1/P. Low-order digits are independent test vectors.
   The report bounds intermediates below the digit base. -/
namespace SquareCheck

abbrev Vec := Array Nat
def F : Nat := 10^8
def P : Nat := 10^10
def bits : Nat := 192
def digit (v k : Nat) := (v >>> (bits*k)) % (2^bits)
def atBit (k : Nat) := 2^(bits*k)
def fieldMask (count width : Nat) :=
  (List.range count).foldl (fun a k => a + (2^width - 1)*atBit k) 0

structure Prices where
  x : Nat
  d : Vec
  c : Vec

def nSpokes (n : Nat) := 4*n + 2
-- Physical IDs: four normals per section, two axial ends, then rung groups.
def sectionOf (n i : Nat) :=
  if i < 4*n then i/4 else if i == 4*n then 0 else
  if i == 4*n+1 then n-1 else (i - nSpokes n)%n

def adjacent (n i j : Nat) : Bool := Id.run do
  if i == j then return false
  let t := sectionOf n i
  let u := sectionOf n j
  let next := t+1 == u || u+1 == t
  let sp := nSpokes n
  if i < 4*n && j < 4*n then
    return (t == u && i%2 != j%2) || (next && i%4 == j%4)
  if i < sp && j < sp then return t == u && (i < 4*n || j < 4*n)
  if i < sp || j < sp then return t == u
  return (i-sp)/n == (j-sp)/n && next

def parity (n i : Nat) := if i < 4*n then (i/4+i%4)%2 else 2

-- kind=root uses absolute row r, otherwise r is the positive child width.
def freeSites (n : Nat) (root : Bool) (r pin : Nat) : List Nat :=
  let sp := nSpokes n
  (List.range (sp+2*n)).filter fun i =>
    i != pin && (i < sp || (if i < sp+n then !root || r == 0
      else if root then r+1 == n else r == 1))

abbrev ChildTable := Nat → Nat → Nat
-- child w a packs its exported terminal and return payments, after unit reward.
-- Digits 0=unit, 1=terminal, 2+j=return on parent spoke j.
-- One witness word per physical site. g is the reward after child returns,
-- in units 1/F². Neighbours and leaf counts are certified locally as well.
structure SiteData where
  w : Nat
  v0 : Nat
  v1 : Nat
  g : Nat
  choice : Nat
  ns : List Nat
  m0 : Nat
  m1 : Nat
deriving Inhabited

def siteProof (n : Nat) (root : Bool) (r pin : Nat) (p : Prices) (child : ChildTable)
    (terminalAt : Nat → Nat) (vPlan : Nat) (z : Nat → SiteData) (i : Nat) : Bool := Id.run do
  let sp := nSpokes n
  let cols := if root then 2 else 2+sp
  let sites := freeSites n root r pin
  if !(sites.contains i) then return true
  let d := z i
  let mask := fieldMask cols 40
  if !([d.w,d.v0,d.v1].all fun a => (a &&& mask) == a) then return false
  if d.choice ≥ 2 || parity n i == d.choice then return false
  if d.ns != sites.filter (adjacent n i) then return false
  if d.m0 != (d.ns.filter fun j => parity n j == 0).length ||
      d.m1 != (d.ns.filter fun j => parity n j == 1).length ||
      d.m0 > 4 || d.m1 > 4 then return false
  if parity n i < 2 && d.ns.any (fun j => parity n j == parity n i) then return false
  let kids := if root then [r,n-1-r] else [r-1]
  let prev := if i < sp then kids.foldl (fun v k =>
    if k == 0 then v else v + child k i) 0 else 0
  let term := (if i < 4*n then F else vPlan) + digit prev 1
  let c0 := F + term*atBit 1
  let c := if root then c0 else (List.range sp).foldl (fun acc a =>
    acc + (if a == i || i == sp+sectionOf n a then F*atBit (a+2) else 0)) c0
  let g := (sites.filter (· < sp)).foldl (fun acc j => acc + digit prev (j+2)*(z j).w) (c*F)
  if d.g != g then return false
  let top := fieldMask cols 1 * 2^(bits-1)
  let leVec := fun (lo hi : Nat) => ((hi + top - lo) &&& top) == top
  for pi in [0,1] do
    if parity n i != pi then
      let vv := fun (s : SiteData) => if pi == 0 then s.v0 else s.v1
      let countE := fun (s : SiteData) => if pi == 0 then s.m0 else s.m1
      let mut rhs := P*d.g
      for j in d.ns do
        let zj := z j
        if parity n j != pi then
          rhs := rhs + F*p.d[countE zj]! * vv zj
        else
          rhs := rhs + p.x*zj.g
          for h in zj.ns do
            if h != i then
              let zh := z h
              rhs := rhs + F*p.c[countE zh]! * vv zh
      if !leVec rhs (F*P*vv d) then return false
      if d.choice == pi && !leVec (p.d[countE d]! * vv d) (P*d.w) then return false
  if root then return digit d.w 1 == terminalAt i
  if i < sp && pin == sp+sectionOf n i then return d.w == child r i
  return true

end SquareCheck

namespace SquareCheck

-- Same four-coordinate representation as row 1981, with base 32 to fit N=12.
def enc (x y z t axis : Nat) := 4*(((32*x+y)*32+z)*32+t)+axis
def coord (e j : Nat) := (e/4)/32^(3-j)%32
def stride (j : Nat) := 4*32^(3-j)
def inQ (n e : Nat) : Bool :=
  4 ≤ coord e 0 && coord e 0 < n+4 && 4 ≤ coord e 1 && coord e 1 < n+4 &&
  coord e 2 == 4 && coord e 3 == 4
def inB (n e : Nat) := inQ n e || inQ n (e+stride (e%4))
def faces (e : Nat) := ((List.range 4).filter (· != e%4)).flatMap fun j =>
  [e/4*4, e/4*4-stride j].map fun b =>
    [b+e%4, b+stride (e%4)+j, b+stride j+e%4, b+j]
def swap (e : Nat) := enc (coord e 1) (coord e 0) (coord e 2) (coord e 3)
  (if e%4 == 0 then 1 else if e%4 == 1 then 0 else e%4)
def rowLink (n r i : Nat) :=
  let y := r+4
  let sp := nSpokes n
  if i < 4*n then
    let t := 4+i/4
    match i%4 with
    | 0 => enc t y 4 4 2
    | 1 => enc t y 4 4 3
    | 2 => enc t y 3 4 2
    | _ => enc t y 4 3 3
  else if i == 4*n then enc 3 y 4 4 0
  else if i == 4*n+1 then enc (n+3) y 4 4 0
  else if i < sp+n then enc (4+i-sp) (y-1) 4 4 1
  else enc (4+i-sp-n) y 4 4 1

-- A root row has all spokes and only the rungs facing away from the square.
def rootIds (n r : Nat) := freeSites n true r (nSpokes n+2*n)
abbrev RootTable := Nat → Nat → Nat
def rootPayment (tab : RootTable) (r a b : Nat) :=
  (tab r a >>> (40*b)) % (2^40)

def eventPrice (n : Nat) (tab : RootTable) (e : Nat) : Option Nat := Id.run do
  if inB n e then return some 0
  let touching := (faces e).filter fun p => p.any (inB n)
  if touching.isEmpty then return some 0
  if touching.length != 1 then return none
  let block := touching.head!.filter (inB n)
  let mut best : Option Nat := none
  for flip in [false,true] do
    let bs := if flip then block.map swap else block
    let vs := (bs.flatMap fun l => [l,l+stride (l%4)]).filter (inQ n)
    if !vs.isEmpty then
      let r := coord vs.head! 1 - 4
      if vs.all (fun v => coord v 1 == r+4) then
        let active := bs.filter fun l => !(inQ n l && inQ n (l+stride (l%4)) && l%4 == 0)
        if let [a,b] := active then
          let ids := rootIds n r
          if let some i := ids.find? (fun i => rowLink n r i == a) then
            if let some j := ids.find? (fun j => rowLink n r j == b) then
              let cost := min (rootPayment tab r i j) (rootPayment tab r j i)
              best := some (min cost (best.getD cost))
  return best

-- All possible face link bases are in [-1,N]^2 x [-1,1]^2 before shifting.
def candidate (n i dir : Nat) :=
  enc (3+i/(9*(n+2))) (3+(i/9)%(n+2)) (3+i/3%3) (3+i%3) dir

def eventSlice (n : Nat) (tab : RootTable) (dir lo len : Nat) : Option Nat :=
  (List.range len).foldlM (fun total k => do
    let p ← eventPrice n tab (candidate n (lo+k) dir)
    return total+p) 0

end SquareCheck
