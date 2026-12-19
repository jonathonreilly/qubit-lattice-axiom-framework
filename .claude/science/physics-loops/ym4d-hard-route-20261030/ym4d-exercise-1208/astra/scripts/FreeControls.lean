import Std

/- Exact rational tests for separated free scalar four-point functions.
   Three spatially resolved coordinates (x1, x2, time) suffice for the
   chosen points. The analytical reduction from the six Maxwell components
   to the cycle expression below is in EXERCISE.md. No lattice dynamics
   or continuum limit is postulated in this file. -/
set_option autoImplicit false
set_option maxHeartbeats 18000000
set_option maxRecDepth 100000

namespace Row2355

structure Vec where
  x : Int
  y : Int
  t : Int

def diff (a b : Vec) : Vec := ⟨a.x-b.x, a.y-b.y, a.t-b.t⟩

def dot (a b : Vec) : Int := a.x*b.x + a.y*b.y + a.t*b.t

def sqLength (a : Vec) : Int := dot a a

/-- Unreduced fractions. The predicates check the positive denominators
    as part of each inequality. All tested points are distinct. -/
structure Frac where
  num : Int
  den : Int

def add (a b : Frac) : Frac := ⟨a.num*b.den+b.num*a.den, a.den*b.den⟩
def sub (a b : Frac) : Frac := ⟨a.num*b.den-b.num*a.den, a.den*b.den⟩
def mul (a b : Frac) : Frac := ⟨a.num*b.num, a.den*b.den⟩
def scale (k : Int) (a : Frac) : Frac := ⟨k*a.num,a.den⟩
def lt (a b : Frac) : Bool := 0 < a.den && 0 < b.den && a.num*b.den < b.num*a.den
def pos (a : Frac) : Bool := lt ⟨0,1⟩ a

/-- Sum of square contractions for q=(1/2)Σ :F²: with three colours. -/
def pairMoment (a b : Vec) : Frac := ⟨9, sqLength (diff a b) ^ 4⟩

/-- Trace of four six-dimensional curvature covariances along one cycle. -/
def cycleTrace (p q r s : Vec) : Frac :=
  let a := diff p q
  let b := diff q r
  let c := diff r s
  let d := diff s p
  let n := sqLength a * sqLength b * sqLength c * sqLength d
  let u := dot a b * dot c d - dot a c * dot b d + dot a d * dot b c
  ⟨2 * (4 * u^2 - n), n^3⟩

def fourMoment (a b c d : Vec) : Frac :=
  let p := mul (pairMoment a b) (pairMoment c d)
  let q := mul (pairMoment a c) (pairMoment b d)
  let r := mul (pairMoment a d) (pairMoment b c)
  let cycles := add (add (cycleTrace a b c d) (cycleTrace a b d c)) (cycleTrace a c b d)
  add (add (add p q) r) (scale 3 cycles)

/-- Half-widths are in units of 1/64. Time separation is in physical
    units. Four covariances contribute 64^16, the two widths 64^(-8). -/
def gram (h k sep : Int) : Frac :=
  let a : Vec := ⟨-h, 0, 0⟩
  let b : Vec := ⟨h, 0, 0⟩
  let c : Vec := ⟨-k, 0, 64*sep⟩
  let d : Vec := ⟨k, 0, 64*sep⟩
  let e : Vec := ⟨0, -k, 64*sep⟩
  let f : Vec := ⟨0, k, 64*sep⟩
  scale (2 * 64^8 * (2*h)^4 * (2*k)^4) (sub (fourMoment a b c d) (fourMoment a b e f))

def stepError (h k : Int) : Frac :=
  sub (add (gram h h 1) (gram k k 1)) (scale 2 (gram h k 1))

/-- At an axis, Λ²R flips exactly those coordinate planes containing that axis. -/
def planes : List (Nat × Nat) := [(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]

def reflectionSign (axis : Nat) (p : Nat × Nat) : Int :=
  if p.1 == axis || p.2 == axis then -1 else 1

def axisContrast (p : Nat × Nat) : Int := reflectionSign 1 p - reflectionSign 2 p

theorem limiting_axis_coefficient :
    2 * 3 * ((planes.map fun p => (axisContrast p)^2).sum) = (96 : Int) := by decide
#print axioms limiting_axis_coefficient

def perms3 : List (List Nat) :=
  [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]]

def permSign (p : List Nat) : Int :=
  let inv := ((p.zipIdx.map fun (x,i) => ((p.drop (i+1)).filter fun y => y < x).length).sum)
  (-1)^inv

/-- For a unit-time magnetic covariance δij δab, cross contractions in this
    determinant require the same colour permutation at both ends. -/
def colorPair (p q : List Nat) : Int :=
  if p == q then permSign p * permSign q else 0

theorem cubic_magnetic_coefficient :
    (perms3.map fun p => (perms3.map fun q => colorPair p q).sum).sum = 6 := by decide
#print axioms cubic_magnetic_coefficient

theorem oriented_frames : (1 : Int)^3 = 1 ∧ (-1 : Int)^3 = -1 := by decide
#print axioms oriented_frames

theorem shallow_norms :
    pos (gram 8 8 1) ∧ lt (gram 8 8 1) (gram 4 4 1) := by decide
#print axioms shallow_norms

theorem finer_norms :
    lt (gram 4 4 1) (gram 2 2 1) ∧ lt (gram 2 2 1) (gram 1 1 1) ∧
    lt (gram 1 1 1) ⟨96,1⟩ := by decide
#print axioms finer_norms

theorem error_contraction :
    pos (stepError 2 1) ∧ lt (scale 2 (stepError 2 1)) (stepError 4 2) ∧
    lt (scale 2 (stepError 4 2)) (stepError 8 4) := by decide
#print axioms error_contraction

theorem shallow_lag :
    pos (gram 4 4 8) ∧ lt (scale 4 (gram 4 4 9)) (scale 3 (gram 4 4 8)) := by decide
#print axioms shallow_lag

theorem deep_lag :
    pos (gram 4 4 32) ∧ lt (scale 3 (gram 4 4 32)) (scale 4 (gram 4 4 33)) := by decide
#print axioms deep_lag

structure Shape where
  a : Vec
  b : Vec
  c : Vec
  d : Vec

def tetra : Shape := ⟨⟨1,1,1⟩, ⟨1,-1,-1⟩, ⟨-1,1,-1⟩, ⟨-1,-1,1⟩⟩
def line : Shape := ⟨⟨0,0,0⟩, ⟨1,0,0⟩, ⟨2,0,0⟩, ⟨4,0,0⟩⟩
def square : Shape := ⟨⟨1,1,0⟩, ⟨-1,1,0⟩, ⟨-1,-1,0⟩, ⟨1,-1,0⟩⟩

def equalF (a b : Frac) : Bool := 0 < a.den && 0 < b.den && a.num*b.den == b.num*a.den

def sumCycles (s : Shape) (f : Vec → Vec → Vec → Vec → Frac) : Frac :=
  add (add (f s.a s.b s.c s.d) (f s.a s.b s.d s.c)) (f s.a s.c s.b s.d)

def curvatureC4 (s : Shape) : Frac := scale 3 (sumCycles s cycleTrace)

def scalarCycle (a b c d : Vec) : Frac :=
  let n := sqLength (diff a b) * sqLength (diff b c) *
           sqLength (diff c d) * sqLength (diff d a)
  ⟨18,n^2⟩

def signedC4 (s : Shape) : Frac := sumCycles s scalarCycle

def pairProduct (s : Shape) : Frac := mul (pairMoment s.a s.b) (pairMoment s.c s.d)

theorem line_and_square :
    equalF (curvatureC4 line) (signedC4 line) ∧
    equalF (curvatureC4 square) (signedC4 square) := by decide
#print axioms line_and_square

theorem tetrahedron_test :
    pos (pairProduct tetra) ∧ equalF (curvatureC4 tetra) ⟨0,1⟩ ∧
    equalF (scale 3 (signedC4 tetra)) (scale 2 (pairProduct tetra)) := by decide
#print axioms tetrahedron_test

/-- With eta=1/1000 and edge d, every edge length lies between
    (998/1000)d and (1002/1000)d. The geometric and analytic estimates
    giving the constants 768, 81 and 18 are written in the report. -/
theorem ball_margins :
    (8 * 9 * 768 * 1002^16 : Nat) < 81 * 1000 * 998^16 ∧
    (3 * 1002^16 : Nat) < 4 * 998^16 := by decide
#print axioms ball_margins

end Row2355
