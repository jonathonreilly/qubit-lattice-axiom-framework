import Std
/-! Row 2546, check 0.  Exact finite work only, by routes different from Price.lean / Circle.lean. -/
namespace Check

/-! ### A. Incidence, by enumeration on the periodic lattice 3^4 (time is direction 3).
A link is (x0,x1,x2,x3,mu); a plaquette is a base point with a pair mu < nu. -/
abbrev Link := Nat × Nat × Nat × Nat × Nat
def side : Nat := 3
def pts : List (Nat × Nat × Nat × Nat) :=
  (List.range side).flatMap fun a => (List.range side).flatMap fun b =>
  (List.range side).flatMap fun c => (List.range side).map fun d => (a,b,c,d)
def shift (p : Nat × Nat × Nat × Nat) (m : Nat) : Nat × Nat × Nat × Nat :=
  match p, m with
  | (a,b,c,d), 0 => ((a+1)%side,b,c,d)
  | (a,b,c,d), 1 => (a,(b+1)%side,c,d)
  | (a,b,c,d), 2 => (a,b,(c+1)%side,d)
  | (a,b,c,d), _ => (a,b,c,(d+1)%side)
def mk (p : Nat × Nat × Nat × Nat) (m : Nat) : Link := (p.1,p.2.1,p.2.2.1,p.2.2.2,m)
def pairs : List (Nat × Nat) := [(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]
structure Plaq where
  links : List Link
  temporal : Bool
  base : Nat
def plaqs : List Plaq := pts.flatMap fun p => pairs.map fun (m,n) =>
  ⟨[mk p m, mk (shift p m) n, mk (shift p n) m, mk p n], n == 3, p.2.2.2⟩
def spatial (l : Link) : Bool := l.2.2.2.2 < 3
def row (l : Link) : Nat := l.2.2.2.1
/-- each of the 243 spatial links lies in exactly 4 spatial and 2 temporal plaquettes -/
def countOK : Bool := pts.all fun p => [0,1,2].all fun m =>
  let l := mk p m
  let h := plaqs.filter fun q => q.links.contains l
  (h.filter (·.temporal)).length == 2 && (h.filter (fun q => !q.temporal)).length == 4
theorem count_ok : countOK = true := by decide +kernel
#print axioms count_ok
/-- four different edges in every plaquette; a spatial plaquette stays in one row; a temporal one has
exactly one spatial link in its row, one in the next row, and two time bonds based in its row -/
def shapeOK : Bool := plaqs.all fun q => q.links.eraseDups.length == 4 &&
  (if q.temporal then
     (q.links.filter fun l => spatial l && row l == q.base).length == 1 &&
     (q.links.filter fun l => spatial l && row l == (q.base+1)%side).length == 1 &&
     (q.links.filter fun l => !spatial l && row l == q.base).length == 2
   else q.links.all fun l => spatial l && row l == q.base)
theorem shape_ok : shapeOK = true := by decide +kernel
#print axioms shape_ok

/-! ### B. Quaternion identities behind (11), over the rationals as polynomial identities -/
structure Q where
  a : Rat
  b : Rat
  c : Rat
  d : Rat
def Q.mul (x y : Q) : Q :=
  ⟨x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,
   x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a⟩
def Q.conj (x : Q) : Q := ⟨x.a,-x.b,-x.c,-x.d⟩
def Q.dot (x y : Q) : Rat := x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d
/-- moving twice along an imaginary direction u multiplies by -|u|^2: every linear coordinate of a
link has second derivative -|u|^2 times itself along the geodesic -/
theorem second_derivative (x v : Q) (p q r : Rat) :
    ((x.mul ⟨0,p,q,r⟩).mul ⟨0,p,q,r⟩).dot v = -(p*p+q*q+r*r) * x.dot v := by
  simp only [Q.mul, Q.dot]; grind
#print axioms second_derivative
theorem trace_is_dot (x w : Q) : (x.mul w).a = x.dot w.conj := by
  simp only [Q.mul, Q.dot, Q.conj]; grind
#print axioms trace_is_dot
theorem trace_inverse_is_dot (x w : Q) : (x.conj.mul w).a = x.dot w := by
  simp only [Q.mul, Q.dot, Q.conj]; grind
#print axioms trace_inverse_is_dot
theorem norm_mul (x y : Q) : (x.mul y).dot (x.mul y) = x.dot x * y.dot y := by
  simp only [Q.mul, Q.dot]; grind
#print axioms norm_mul

/-! ### C. The sign test, from the two-point posterior itself -/
def signs : List Int := [1,-1]
def Mentry : Int := (signs.map fun z => z*z).sum   -- twice the covariance of the fair sign
/-- twice (joint cost, diagonal price at beta=1, different-link sum) for m aligned links -/
def cost (m : Nat) : Int × Int × Int :=
  ((signs.map fun z => ((List.range m).map fun _ => z).sum ^ 2).sum,
   ((List.range m).map fun _ => 2*(1+6)+Mentry).sum,
   ((List.range m).flatMap fun i => (List.range m).map fun l => if i == l then 0 else Mentry).sum)
theorem sign_cost : cost 9 = (162,144,144) ∧ (List.range 9).all (fun m => (cost m).1 ≤ (cost m).2.1) ∧
    (List.range 40).all (fun m => (cost m).1 ≤ (cost m).2.1 + (cost m).2.2) := by decide +kernel
#print axioms sign_cost
end Check
