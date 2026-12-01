import Gram

/- Finite suffix states with a compact lower flow and a stopped-walk saving. -/
namespace Window
open PlanarEdge PlanarProfile
set_option autoImplicit false
set_option maxHeartbeats 0
set_option maxRecDepth 65536

structure Data where
  base : SourceFirst.Witness
  childG : Gram.Data
  rootG : Gram.Data
  memory : Nat
  rootMemory : Nat
  count : Nat
  keys : Gram.Packed
  uniformMap : Gram.Packed
  uniform : Array (Array Nat)
  span : Nat
  saveMap : Gram.Packed
  savings : Array (Array Nat)
  flowMap : Gram.Packed
  flows : Array (Array Nat)

def core (w : Data) := w.base.a
def modH (w : Data) := 8^w.memory
def Fscale : Nat := 1000000000000000000
def raw (w : Data) (s : Nat) := Gram.atP w.keys s
def lookup (w : Data) (k : Nat) := Gram.idx w.keys w.count k
def found (w : Data) (k : Nat) : Bool :=
  let j := lookup w k
  j<w.count && raw w j==k
def kind (w : Data) (s : Nat) : Nat := if raw w s/modH w == 4 then 1 else 0
def decode (k : Site) (a : Nat) : Site :=
  if a==1 then (k.1-1,k.2) else if a==2 then (k.1+1,k.2) else (k.1,a-3)
def enc (k j : Site) := if j.1<k.1 then 1 else if k.1<j.1 then 2 else 3+j.2
def past : Nat → Site → Nat → List Site
  | 0, _, _ => []
  | m+1, k, h =>
    if h==0 then [] else let j := decode k (h%8); j :: past m j (h/8)
def valid : Nat → Site → Nat → List Site → Bool
  | 0, _, h, _ => h==0
  | m+1, k, h, seen =>
    if h==0 then true else
      let j := decode k (h%8)
      (Gram.nbrs true k).contains j && enc k j==h%8 && !(seen.contains j) &&
      valid m j (h/8) (j::seen)
def fresh (w : Data) (i : Nat) := lookup w (i*modH w)
def state (w : Data) (s : Nat) : Site := (0,raw w s/modH w)
def old (w : Data) (s : Nat) := past w.memory (state w s) (raw w s%modH w)
def nextRaw (w : Data) (s : Nat) (j : Site) :=
  j.2*modH w+enc j (state w s)+8*(raw w s%(modH w/8))
def ways (w : Data) (s : Nat) := (Gram.nbrs true (state w s)).filter fun j => !((old w s).contains j)
def hom (w : Data) (s : Nat) := Gram.priceAt w.childG (state w s) (old w s)
def pinned (w : Data) (s : Nat) (t : Int) :=
  Gram.quote w.childG (state w s) (old w s) (some (-t,4))
def isPin (w : Data) (s : Nat) (t : Int) := t==0 && kind w s==1
def uniformQ (w : Data) (target up s : Nat) :=
  Gram.atRow w.uniform (2*target+up) (Gram.atP w.uniformMap s)
def save (w : Data) (target s : Nat) (t : Int) :=
  if t.natAbs>w.span then 0 else
    Gram.atRow w.savings (Gram.atP w.saveMap s) (target*(2*w.span+1)+(t+(w.span : Int)).toNat)
def flow (w : Data) (s : Nat) (t : Int) :=
  let r := (core w).child.size-1
  if t.natAbs>r then 0 else Gram.atRow w.flows (Gram.atP w.flowMap s) (t+(r : Int)).toNat
def interval (r : Nat) := (List.range (2*r+1)).map (fun k => (k : Int)-(r : Int))
def slice (count offset n : Nat) (p : Nat → Bool) :=
  (List.range (min n (count-offset))).all (fun j => p (offset+j))

def shape (w : Data) : Bool :=
  let a := core w
  let beta := q a.betaN a.betaD
  SourceFirst.shape w.base && Gram.shape w.childG true && Gram.shape w.rootG false &&
  lt (7*(beta/4)) 1 && 1≤w.memory && w.memory≤8 && 1≤w.rootMemory && w.rootMemory≤12 &&
  w.count>0 && w.span≥2*(a.child.size-1) && Gram.shapeP w.keys w.count &&
  Gram.shapeP w.uniformMap w.count && Gram.shapeP w.saveMap w.count && Gram.shapeP w.flowMap w.count &&
  w.uniform.size==4 && w.uniform.all (fun r => r.size==(w.uniform[0]?.getD #[]).size) &&
  w.savings.all (fun r => r.size==2*(2*w.span+1)) &&
  w.flows.all (fun r => r.size==2*(a.child.size-1)+1) &&
  (List.range 5).all (fun i => found w (i*modH w)) &&
  mass a 1==0 && rung a 0==0

def lowerIn (w : Data) (s : Nat) (t : Int) : Nat :=
  let hkey := raw w s%modH w
  let k := state w s
  if hkey==0 then 0 else
    let prev := decode k (hkey%8)
    let t0 := t+prev.1
    let here : Site := (-prev.1,k.2)
    total (List.range 8) fun a =>
      let h := hkey/8+a*(modH w/8)
      let rk := prev.2*modH w+h
      let j := lookup w rk
      if j≥w.count || raw w j!=rk || isPin w j t0 || (old w j).contains here then 0
      else pinned w j t0*flow w j t0

def row (w : Data) (s : Nat) : Bool :=
  let rk := raw w s
  let k := state w s
  let hs := rk%modH w
  let ns := ways w s
  let dest := ns.map (fun j => (lookup w (nextRaw w s j),j.1))
  let p := hom w s
  let rad := (core w).child.size-1
  (s==0 || raw w (s-1)<rk) && k.2<5 && valid w.memory k hs [k] &&
  Gram.atP w.uniformMap s<(w.uniform[0]?.getD #[]).size && Gram.atP w.saveMap s<w.savings.size &&
  Gram.atP w.flowMap s<w.flows.size && ns.all (fun j => found w (nextRaw w s j)) &&
  p*ns.length<P &&
  (List.range 2).all (fun typ =>
    let term := if typ==kind w s then S else 0
    let l := uniformQ w typ 0 s
    let u := uniformQ w typ 1 s
    let base := term+total dest (fun j => uniformQ w typ 0 j.1)
    l≤u && P*l≤p*base && p*(term+total dest (fun j => uniformQ w typ 1 j.1))≤P*u &&
    (interval w.span).all (fun t =>
      let a := pinned w s t
      let v := save w typ s t
      if isPin w s t then v≤l else a≤p &&
        v*P≤(p-a)*base+a*total dest (fun j => save w typ j.1 (t+j.2)))) &&
  (interval rad).all fun t =>
    let f := flow w s t
    let source := if hs==0 && k.2<4 then PlanarProfile.w (core w) (t,k.2) else 0
    if isPin w s t then f==0 else
      f*P*S*S≤source*Fscale*P+S*S*lowerIn w s t

def terminal (w : Data) (t : Int) (i : Nat) : Bool :=
  let a := core w
  let amt := if i==4 then rung a t else h a (t,i)
  let tot := total (List.range w.count) (fun s =>
    if (state w s).2==i then flow w s t*pinned w s t else 0)
  amt*Fscale*P≤S*tot

def massTest (w : Data) : Bool :=
  let a := core w
  let H := mass a 0
  let B := mass a 2
  let sp := sites (2*(a.child.size-1))
  total (support a) (h a)≤H && total (support a) (fun k => if k.2==0 then rung a k.1 else 0)≤B &&
  (List.range 2).all fun typ =>
    let cap := if typ==0 then H else B
    let loss := total sp (fun k => PlanarProfile.w a k * save w typ (fresh w k.2) k.1)
    (List.range 4).all fun i =>
      uniformQ w typ 1 (fresh w i)*(S*S+H*(H+4*B))≤cap*S*S+loss

def rootTree (w : Data) (farOnly : Bool) (hole : Option Site) :
    Nat → Site → List Site → Nat → Nat
  | 0, _, _, _ => 0
  | n+1, k, past0, prev =>
    if past0.contains k || hole==some k then 0 else
      let free := (nbr k).filter (fun j => !(past0.contains j) && hole!=some j)
      let base := w.base
      let charge := min (SourceFirst.arrival base free.length)
        (Gram.quote w.rootG k (past0.take w.rootMemory) hole)
      let wt := (prev*charge+P-1)/P
      let msg := if farOnly then base.messageFar else entry base.messages k base.messageFar
      let value := wt*msg*SourceFirst.tailDen base
      if n==0 then value+wt*free.length*SourceFirst.arrival base 3*base.messageFar
      else value+total free (fun j => rootTree w farOnly hole n j (k::past0) wt)
def rootFar (w : Data) : Bool :=
  rootTree w true none w.base.depth (0,0) [] SourceFirst.W ≤
    SourceFirst.farZ w.base*SourceFirst.W*SourceFirst.tailDen w.base
def rootNear (w : Data) (t i : Nat) : Bool :=
  let k : Site := (Int.ofNat t,i)
  rootTree w false (some (0,0)) w.base.depth k [] SourceFirst.W ≤
    z (core w) k*SourceFirst.W*SourceFirst.tailDen w.base

end Window
