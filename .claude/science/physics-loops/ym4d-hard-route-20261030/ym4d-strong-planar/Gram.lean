import SourceFirst

/- A nonnegative vector in the variational identity for a killed Green diagonal. -/
namespace Gram
open PlanarEdge PlanarProfile

set_option autoImplicit false
set_option maxHeartbeats 0

abbrev Packed := Array (Array Nat)
def atP (a : Packed) (i : Nat) := (a[i/128]?.getD #[])[i%128]?.getD 0
def atA (a : Array Nat) (i : Nat) := a[i]?.getD 0
def atRow (a : Array (Array Nat)) (i j : Nat) := atA (a[i]?.getD #[]) j
def shapeP (a : Packed) (n : Nat) : Bool :=
  a.size==(n+127)/128 && (List.range a.size).all fun j => (a[j]?.getD #[]).size==min 128 (n-128*j)

structure Data where
  cut : Nat
  greens : Array (Array (Array (Array Nat)))
  keys : Packed
  caps : Packed
  subsetMasks : Packed
  alpha : Array (Array Nat)
  count : Nat

def GQ : Nat := 1000000000
def gtype (k : Site) : Nat := if k.2==4 then 1 else 0
def nbrs (wheel : Bool) (k : Site) : List Site :=
  if !wheel then nbr k else
    let ring := if k.2==4 then [0,1,2,3] else [(k.2+3)%4,(k.2+1)%4,4]
    [(k.1-1,k.2),(k.1+1,k.2)] ++ ring.map (fun i => (k.1,i))
def flag (v i : Nat) := (v/2^i)%2==1
def maskAt (g : Data) (p : Site) : Nat := 2^(5*(p.1+(g.cut : Int)).toNat+p.2)
def key (g : Data) (k : Site) (hist : List Site) : Nat :=
  let bs := hist.filter fun a => (a.1-k.1).natAbs ≤ g.cut
  let shifts := if k.2==4 then [0,1,2,3] else [k.2]
  let width := 5*(2*g.cut+1)
  let best := shifts.foldl (fun v q => [false,true].foldl (fun v rt =>
      [false,true].foldl (fun v ri => min v (total bs fun a =>
        let t := a.1-k.1
        let j := (a.2+4-q)%4
        let i := if a.2==4 then 4 else if ri then (4-j)%4 else j
        maskAt g (if rt then -t else t,i))) v) v) (2^width)
  gtype k*2^width+best

def seek (ks : Packed) (key : Nat) : Nat → Nat → Nat → Nat
  | 0, lo, _ => lo
  | n+1, lo, hi =>
    if lo≥hi then lo else
      let mid := (lo+hi)/2
      if atP ks mid < key then seek ks key n (mid+1) hi
      else seek ks key n lo mid
def idx (ks : Packed) (count key : Nat) := seek ks key (Nat.log2 (count+1)+2) 0 count
def priceAt (g : Data) (k : Site) (bs : List Site) : Nat :=
  let id := key g k bs
  let j := idx g.keys g.count id
  if j<g.count && atP g.keys j==id then atP g.caps j else P
def quote (g : Data) (k : Site) (bs : List Site) (pin : Option Site) : Nat :=
  let base := priceAt g k bs
  match pin with
  | none => base
  | some j => if j==k || (j.1-k.1).natAbs>g.cut || bs.contains j then base
              else min base (priceAt g k (j::bs))

def entryG (g : Data) (upper : Bool) (k j : Site) : Nat :=
  let table := (g.greens[gtype k]?.getD #[])[if upper then 1 else 0]?.getD #[]
  let span := table.size-1
  let d := (j.1-k.1).natAbs
  let dist := if upper then let r := d%(2*span); min r (2*span-r) else d
  let c := if j.2==4 then 3 else if k.2==4 then 0 else
    min ((j.2+4-k.2)%4) ((k.2+4-j.2)%4)
  atRow table dist c

def shape (g : Data) (wheel : Bool) : Bool :=
  g.cut≥1 && g.cut≤16 && g.count>0 && shapeP g.keys g.count && shapeP g.caps g.count &&
  shapeP g.subsetMasks g.count && g.alpha.size==g.count && g.greens.size==(if wheel then 2 else 1) &&
  g.greens.all fun ts => ts.size==2 && (ts[0]?.getD #[]).size≥7 &&
    (ts[0]?.getD #[]).size==(ts[1]?.getD #[]).size && ts.all fun t =>
      t.all (fun r => r.size==(if wheel then 4 else 3))

def greenRow (g : Data) (px : Q) (wheel : Bool) (src t : Nat) : Bool :=
  let start : Site := (0,if src==1 then 4 else 0)
  [false,true].all fun high => (List.range (if wheel then 5 else 4)).all fun i =>
    let k : Site := (Int.ofNat t,i)
    let val := entryG g high start k
    let term := if k==start then S else 0
    let rhs := term*px.d+px.n*total (nbrs wheel k) (entryG g high start)
    let lhs := val*px.d
    if high then rhs ≤ lhs else lhs ≤ rhs

def crossMax (beta : Q) (m : Nat) : Q :=
  (List.range m).foldl (fun a j => hi a (cross beta (j+1)/sq (beta/4))) 1

def priceTest (g : Data) (beta : Q) (wheel : Bool) (ix : Nat) : Bool :=
  let j0 := atP g.keys ix
  let width := 5*(2*g.cut+1)
  let typ := j0/2^width
  let k : Site := (0,if typ==1 then 4 else 0)
  let bs := ((List.range width).filter (flag j0)).map (fun u => (Int.ofNat (u/5)-(g.cut : Int), u%5))
  let al := g.alpha[ix]?.getD #[]
  let pairs := bs.zip al.toList
  let g0 := entryG g true k k
  let minus := 2*GQ*total pairs (fun u => u.2*entryG g false u.1 k)
  let plus := GQ^2*g0+total pairs (fun u => u.2*total pairs (fun v => v.2*entryG g true u.1 v.1))
  let U := q (plus-minus) (GQ^2*S)
  let ns := nbrs wheel k
  let allowed := ns.filter (fun v => !(bs.contains v))
  let chosen := (ns.zip (List.range ns.length)).filterMap (fun p => if flag (atP g.subsetMasks ix) p.2 then some p.1 else none)
  let m := chosen.length
  let px := beta/4
  let A := price (q m 1) (defect beta) 0
  let C0 := crossMax beta m
  let J := if wheel then hi A C0 else C0
  let rem := 1-1/U-q m 1*sq px
  let cap := q (atP g.caps ix) P
  (ix==0 || atP g.keys (ix-1)<j0) && typ ≤ (if wheel then 1 else 0) &&
  !(bs.contains k) && bs.all (fun v => v.2 < (if wheel then 5 else 4)) &&
  m≤4 && chosen.all (fun v => allowed.contains v && chosen.all (fun w => !((nbrs wheel v).contains w))) &&
  (if allowed.isEmpty then le px cap else
     (wheel || m==allowed.length) && al.size==bs.length && minus<plus &&
     le (1/U+q m 1*sq px) 1 && lt (J*rem) 1 && le (px*A) (cap*(1-J*rem)))

end Gram
