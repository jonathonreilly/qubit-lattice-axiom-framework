import Std

set_option autoImplicit false
set_option Elab.async false
set_option maxRecDepth 65536
set_option maxHeartbeats 0

namespace Cubic1922

structure V where
  x : Int
  y : Int
  z : Int
  deriving BEq, DecidableEq, Inhabited

def zV : V := ⟨0, 0, 0⟩
def plus (a b : V) : V := ⟨a.x+b.x, a.y+b.y, a.z+b.z⟩
def times (n : Int) (a : V) : V := ⟨n*a.x, n*a.y, n*a.z⟩
def dot (a b : V) : Int := a.x*b.x + a.y*b.y + a.z*b.z
def cross (a b : V) : V :=
  ⟨a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x⟩

/-- Coefficients of h, t, ht and t² in a log, scaled by D, D, D² and D². -/
structure J where
  x : V
  u : V
  xu : V
  uu : V
  deriving BEq, DecidableEq, Inhabited

def one : J := ⟨zV, zV, zV, zV⟩
def addJ (a b : J) : J :=
  ⟨plus a.x b.x, plus a.u b.u, plus a.xu b.xu, plus a.uu b.uu⟩
def scaleJ (n : Int) (a : J) : J :=
  ⟨times n a.x, times n a.u, times n a.xu, times n a.uu⟩
def inv (a : J) : J := scaleJ (-1) a
def mul (a b : J) : J :=
  ⟨plus a.x b.x, plus a.u b.u,
   plus (plus a.xu b.xu) (plus (cross a.x b.u) (cross a.u b.x)),
   plus (plus a.uu b.uu) (cross a.u b.u)⟩

abbrev Field := Nat → Nat → Nat → J
def axes : List Nat := [0,1,2,3]
def stride : Nat → Nat
  | 0 => 27
  | 1 => 9
  | 2 => 3
  | _ => 1
def digit (site axis : Nat) := (site / stride axis) % 3
def advance (phase axis : Nat) := (phase + (if axis < 2 then 0 else 1)) % 3
def retreat (phase axis : Nat) := (phase + (if axis < 2 then 0 else 2)) % 3

/-- Site 40 has all four ternary digits equal to one (the cell root). -/
structure Pos where
  phase : Nat
  site : Nat
  deriving Inhabited

def step (p : Pos) (axis : Nat) (forward : Bool) : Pos :=
  let d := stride axis
  if forward then
    if digit p.site axis == 2 then ⟨advance p.phase axis, p.site-2*d⟩
    else ⟨p.phase, p.site+d⟩
  else
    if digit p.site axis == 0 then ⟨retreat p.phase axis, p.site+2*d⟩
    else ⟨p.phase, p.site-d⟩

def edge (f : Field) (p : Pos) (axis : Nat) (forward : Bool) : J :=
  if forward then f p.phase p.site axis
  else
    let q := step p axis false
    inv (f q.phase q.site axis)

/-- Walk from the root to a prescribed ternary site in the supplied axis order. -/
def toSite (f : Field) (phase site : Nat) (order : List Nat) : J :=
  let start : Pos × J := (⟨phase, 40⟩, one)
  let out := order.foldl (fun (st : Pos × J) axis =>
    let d := digit site axis
    if d == 1 then st
    else
      let forward := d == 2
      (step st.1 axis forward, mul st.2 (edge f st.1 axis forward))) start
  out.2

def squares (f : Field) (phase site mu nu : Nat) : J :=
  let p : Pos := ⟨phase, site⟩
  let a := f phase site mu
  let nextMu := step p mu true
  let b := f nextMu.phase nextMu.site nu
  let nextNu := step p nu true
  let c := f nextNu.phase nextNu.site mu
  let d := f phase site nu
  mul (mul a b) (inv (mul d c))

def centerDigit (site axis : Nat) : Nat :=
  if digit site axis == 0 then site + stride axis else site - stride axis

/-- Root-to-root transport of a single crossing, with the normal step first. -/
def transported (f : Field) (phase site mu : Nat) : J :=
  let order := mu :: axes.filter (fun axis => axis != mu)
  let l := toSite f phase site order
  let q := step ⟨phase,site⟩ mu true
  let r := toSite f q.phase q.site order
  mul (mul l (f phase site mu)) (inv r)

def linearThroughTestedOrders (a : J) : Bool := a.xu == zV && a.uu == zV

def above (site mu : Nat) : List Nat :=
  axes.filter (fun axis => decide (mu < axis) && digit site axis != 1)

def transverse (site mu : Nat) : List Nat :=
  axes.filter (fun axis => axis != mu && digit site axis != 1)

/-- Log jet of the numbered group quotient. At a tree bond return its
    physical jet; at a central crossing there is no quotient to read. -/
def chartJet (f : Field) (left : Bool) (phase site mu : Nat) : J :=
  if digit site mu == 2 then
    match (transverse site mu).getLast? with
    | none => one
    | some last =>
      let child := transported f phase site mu
      let parent := transported f phase (centerDigit site last) mu
      mul (inv parent) child
  else
    let child := f phase site mu
    match (above site mu).getLast? with
    | none => child
    | some last =>
      let parent := f phase (centerDigit site last) mu
      if left then mul child (inv parent) else mul (inv parent) child

def chartOK (f : Field) (left : Bool) (phase site mu : Nat) : Bool :=
  let j := chartJet f left phase site mu
  if digit site mu != 2 && (above site mu).isEmpty then j == one
  else linearThroughTestedOrders j

def chartPhase (f : Field) (left : Bool) (phase : Nat) : Bool :=
  (List.range 81).all (fun p => axes.all (fun mu => chartOK f left phase p mu))

/-- Row 1913 order. Ternary site numbers already give lexicographic order. -/
def coordinateSites : List (Nat × Nat) :=
  let depths : List Nat := [1,2,3]
  let internalSites := depths.flatMap (fun k =>
    (List.range 81).flatMap (fun s =>
      (axes.filter (fun mu => digit s mu != 2 && (above s mu).length == k)).map
        (fun mu => (s,mu))))
  let faces := axes.flatMap (fun mu =>
    depths.flatMap (fun k =>
      ((List.range 81).filter (fun s => digit s mu == 2 && (transverse s mu).length == k)).map
        (fun s => (s,mu))))
  internalSites ++ faces

structure RawRow where
  x : V
  u0 : V
  u1 : V
  deriving Inhabited

def inputPhase (f : Field) (raw : Nat → RawRow) (left : Bool) (phase : Nat) : Bool :=
  coordinateSites.length == 240 &&
    ((List.range 240).zip coordinateSites).all (fun entry =>
      let j := chartJet f left phase entry.2.1 entry.2.2
      let a := raw entry.1
      let u := if phase == 0 then a.u0 else if phase == 1 then a.u1
               else times (-1) (plus a.u0 a.u1)
      j.x == times 1944 a.x && j.u == times 1944 u)

def inserts (v : Nat) : List Nat → List (List Nat)
  | [] => [[v]]
  | a :: rest => (v :: a :: rest) :: (inserts v rest).map (fun s => a :: s)

def orders : List Nat → List (List Nat)
  | [] => [[]]
  | a :: rest => (orders rest).flatMap (inserts a)

def pathWeight : Nat → Int
  | 0 => 24
  | 1 => 24
  | 2 => 12
  | 3 => 4
  | _ => 1

/-- Sum of weighted path jets for one offset. The first and second imaginary
    coefficients of each unit quaternion are the corresponding log coefficients. -/
def blockOffset (f : Field) (phase mu site : Nat) : J :=
  let active := axes.filter (fun axis => digit site axis != 1)
  let p : Pos := ⟨phase, site⟩
  let q := step p mu true
  let r := step q mu true
  let straight := mul (mul (f p.phase p.site mu) (f q.phase q.site mu)) (f r.phase r.site mu)
  let far := advance phase mu
  let terms := (orders active).foldl (fun total order =>
    let l := toSite f phase site order
    let b := toSite f far site order
    addJ total (mul (mul l straight) (inv b))) one
  scaleJ (pathWeight active.length) terms

def blockPart (f : Field) (phase mu part : Nat) : J :=
  (List.range 9).foldl (fun total i => addJ total (blockOffset f phase mu (9*part+i))) one

structure Stats where
  peak : Int
  energy : Int
  deficit : Int
  deriving BEq, DecidableEq, Inhabited

def noStats : Stats := ⟨0,0,0⟩
def mergeStats (a b : Stats) : Stats :=
  ⟨max a.peak b.peak, a.energy+b.energy, a.deficit+b.deficit⟩

def squareStats (p : J) : Stats :=
  ⟨dot p.x p.x, dot p.u p.u, -2 * (dot p.x p.uu + dot p.u p.xu)⟩

def planeStats (f : Field) (phase mu nu : Nat) : Stats :=
  (List.range 81).foldl (fun total site =>
    mergeStats total (squareStats (squares f phase site mu nu))) noStats

def statsPass (s : Stats) : Bool :=
  decide (s.peak ≤ (114*1944:Int)^2 ∧ 0 < s.energy ∧
          43*114*1944*s.energy < s.deficit)

def rayPass (s : Stats) : Bool :=
  decide (0 < s.peak ∧ 0 < s.energy ∧ 0 < s.deficit ∧
          (43 : Int)^2 * s.peak * s.energy^2 < s.deficit^2)

end Cubic1922
