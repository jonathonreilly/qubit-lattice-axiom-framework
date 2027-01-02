import Init

set_option autoImplicit false
set_option maxRecDepth 16384
set_option maxHeartbeats 2000000

namespace WholeCell

inductive Axis where
  | x | y | z | t
  deriving BEq, DecidableEq

structure Site where
  x : Int
  y : Int
  z : Int
  t : Int
  deriving BEq, DecidableEq

def move (p : Site) (a : Axis) (n : Int) : Site :=
  match a with
  | .x => {p with x := p.x + n}
  | .y => {p with y := p.y + n}
  | .z => {p with z := p.z + n}
  | .t => {p with t := p.t + n}

structure Edge where
  tail : Site
  dir : Axis
  deriving BEq, DecidableEq

structure Square where
  base : Site
  first : Axis
  second : Axis
  deriving BEq, DecidableEq

def zeroSite : Site := ⟨0, 0, 0, 0⟩

def active : List Edge :=
  [⟨zeroSite, .x⟩, ⟨move zeroSite .x 1, .x⟩,
   ⟨move zeroSite .x 1, .y⟩, ⟨move zeroSite .y 1, .x⟩]

def planes : List (Axis × Axis) :=
  [(.x,.y), (.x,.z), (.x,.t), (.y,.z), (.y,.t), (.z,.t)]

def incident (e : Edge) : List Square :=
  planes.flatMap fun (ab : Axis × Axis) =>
    if e.dir == ab.1 then
      [⟨e.tail, ab.1, ab.2⟩, ⟨move e.tail ab.2 (-1), ab.1, ab.2⟩]
    else if e.dir == ab.2 then
      [⟨e.tail, ab.1, ab.2⟩, ⟨move e.tail ab.1 (-1), ab.1, ab.2⟩]
    else []

def squares : List Square := (active.flatMap incident).eraseDups

def edges (p : Square) : List Edge :=
  [⟨p.base, p.first⟩, ⟨move p.base p.first 1, p.second⟩,
   ⟨move p.base p.second 1, p.first⟩, ⟨p.base, p.second⟩]

def multiplicity (p : Square) : Nat :=
  ((edges p).filter (fun (e : Edge) => active.contains e)).length

theorem pointIncidences :
    squares.length = 21 ∧ (squares.map multiplicity).sum = 24 ∧
    squares.filter (fun (p : Square) => decide (3 ≤ multiplicity p)) =
      [⟨zeroSite, .x, .y⟩] := by decide

def quadrantCount (negZ negT : Bool) : Nat :=
  let owned := squares.filter fun (p : Square) =>
    (decide (p.base.z < 0) == negZ) && (decide (p.base.t < 0) == negT)
  (owned.map multiplicity).sum

theorem ownedIncidences :
    [quadrantCount false false, quadrantCount true false,
     quadrantCount false true, quadrantCount true true] = [16, 4, 4, 0] := by decide

structure Q where
  re : Int
  i : Int
  j : Int
  k : Int

def mul (u v : Q) : Q :=
  ⟨u.re*v.re - u.i*v.i - u.j*v.j - u.k*v.k,
   u.re*v.i + u.i*v.re + u.j*v.k - u.k*v.j,
   u.re*v.j - u.i*v.k + u.j*v.re + u.k*v.i,
   u.re*v.k + u.i*v.j - u.j*v.i + u.k*v.re⟩

def signedOne (s : Bool) : Int := if s then 1 else -1

-- The list indexes the eight terms of (c + s t i)(c + t j)(c - t k).
def scalarCoefficients (s : Bool) : List Int :=
  let a : Q := ⟨0, signedOne s, 0, 0⟩
  let b : Q := ⟨0, 0, 1, 0⟩
  let d : Q := ⟨0, 0, 0, -1⟩
  [1, a.re, b.re, d.re, (mul a b).re, (mul a d).re, (mul b d).re,
   (mul (mul a b) d).re]

theorem signedWord (s : Bool) :
    scalarCoefficients s = [1, 0, 0, 0, 0, 0, 0, signedOne s] := by
  cases s <;> rfl

-- At the other three visits the zero residual identifies consecutive
-- diagonal contrasts. At the distinguished visit it translates one by a
-- nonzero amount. This statement works in any set with a fixed-point-free map.
universe u

theorem noMatchedCycle {A : Type u} (shift : A → A)
    (noFixed : ∀ (x : A), shift x ≠ x)
    (p0 p1 p2 p3 : A) (at0 : p0 = shift p3) (at1 : p1 = p0)
    (at2 : p2 = p1) (at3 : p3 = p2) : False := by
  exact noFixed p3 (at3.trans (at2.trans (at1.trans at0))).symm

#print axioms pointIncidences
#print axioms ownedIncidences
#print axioms signedWord
#print axioms noMatchedCycle

end WholeCell
