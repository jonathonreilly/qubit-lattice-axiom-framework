/- Row 2356 (checker). Independent kernel check of the tetrahedral curvature traces.
   No quaternions. Lambda^2 is defined by 2x2 minors, as in the SA release
   (ResponseInTheExpansion/KernelOfTheCurvature.lean 17-19).
   For an integer edge vector v, Rv := |v|^2 I - 2 v v^T = |v|^2 (I - 2 u u^T).
   Lambda^2 Rv = |v|^4 Lambda^2 R_u, so the trace of a four-cycle product equals
   N^2 tr(U) with N the product of the four squared edge lengths. -/
set_option autoImplicit false
set_option maxRecDepth 100000

namespace R2356

abbrev Mat := List (List Int)

def planes : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

def get (A : Mat) (i j : Nat) : Int := (A.getD i []).getD j 0

def sqn (v : List Int) : Int := (v.map fun x => x * x).foldr (· + ·) 0

def refl (v : List Int) : Mat :=
  (List.range 4).map fun i => (List.range 4).map fun j =>
    (if i = j then sqn v else 0) - 2 * v.getD i 0 * v.getD j 0

def wedge2 (A : Mat) : Mat :=
  planes.map fun p => planes.map fun q =>
    get A p.1 q.1 * get A p.2 q.2 - get A p.1 q.2 * get A p.2 q.1

def mmul (A B : Mat) : Mat :=
  A.map fun row => (List.range 6).map fun j =>
    ((List.range 6).map fun k => row.getD k 0 * get B k j).foldr (· + ·) 0

def trace (A : Mat) : Int := ((List.range 6).map fun i => get A i i).foldr (· + ·) 0

def sub (a b : List Int) : List Int := List.zipWith (· - ·) a b

/-- Trace of the product of the four exterior-square reflections along the cycle p q r s p. -/
def cyc (p q r s : List Int) : Int :=
  trace (mmul (mmul (mmul (wedge2 (refl (sub p q))) (wedge2 (refl (sub q r))))
    (wedge2 (refl (sub r s)))) (wedge2 (refl (sub s p))))

/-- The author's closed form, cleared of denominators: N^2 * 2(4P^2 - N)/N. -/
def dot (a b : List Int) : Int := (List.zipWith (· * ·) a b).foldr (· + ·) 0
def quatForm (p q r s : List Int) : Int :=
  let a := sub p q
  let b := sub q r
  let c := sub r s
  let d := sub s p
  let n := sqn a * sqn b * sqn c * sqn d
  let u := dot a b * dot c d - dot a c * dot b d + dot a d * dot b c
  2 * n * (4 * u ^ 2 - n)

def A : List Int := [1, 1, 1, 0]
def B : List Int := [1, -1, -1, 0]
def C : List Int := [-1, 1, -1, 0]
def D : List Int := [-1, -1, 1, 0]

/-- All three undirected four-cycles of the regular tetrahedron have zero trace. -/
theorem tetra_cycles_zero : cyc A B C D = 0 ∧ cyc A B D C = 0 ∧ cyc A C B D = 0 := by decide
#print axioms tetra_cycles_zero

/-- The same with the tetrahedron in a three-plane containing the time axis. -/
theorem tetra_cycles_zero_time :
    cyc [1,1,0,1] [1,-1,0,-1] [-1,1,0,-1] [-1,-1,0,1] = 0 ∧
    cyc [1,1,0,1] [1,-1,0,-1] [-1,-1,0,1] [-1,1,0,-1] = 0 ∧
    cyc [1,1,0,1] [-1,1,0,-1] [1,-1,0,-1] [-1,-1,0,1] = 0 := by decide
#print axioms tetra_cycles_zero_time

/-- Sanity: an exterior-square reflection squares to |v|^4 I (here |v|^2 = 8). -/
theorem wedge_refl_sq : mmul (wedge2 (refl [0,2,2,0])) (wedge2 (refl [0,2,2,0])) =
    (List.range 6).map (fun i => (List.range 6).map fun j => if i = j then (4096 : Int) else 0) := by
  decide
#print axioms wedge_refl_sq

/-- Non-vacuity: collinear points give 6 N^2 (N = 1*1*4*16 = 64), and a generic quadruple
    is neither 0 nor 6 N^2. -/
theorem collinear_six : cyc [0,0,0,0] [1,0,0,0] [2,0,0,0] [4,0,0,0] = 6 * 64 ^ 2 := by decide
#print axioms collinear_six

theorem generic_nonzero : cyc [0,0,0,0] [1,0,0,0] [0,2,0,0] [1,1,3,0] ≠ 0 := by decide
#print axioms generic_nonzero

/-- The run's quaternion closed form agrees with the minor-defined trace at the
    tetrahedron and at three generic quadruples in a three-plane. -/
theorem quat_form_samples :
    cyc A B C D = quatForm A B C D ∧
    cyc [0,0,0,0] [1,0,0,0] [0,2,0,0] [1,1,3,0] = quatForm [0,0,0,0] [1,0,0,0] [0,2,0,0] [1,1,3,0] ∧
    cyc [2,-1,0,0] [0,3,1,0] [-2,1,4,0] [1,1,-3,0] = quatForm [2,-1,0,0] [0,3,1,0] [-2,1,4,0] [1,1,-3,0] ∧
    cyc [0,0,0,0] [3,0,1,0] [1,2,0,0] [2,2,2,0] = quatForm [0,0,0,0] [3,0,1,0] [1,2,0,0] [2,2,2,0] := by
  decide
#print axioms quat_form_samples

end R2356
