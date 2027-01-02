import Std

/- Finite calculations for the P manuscript. No formal continuum
   construction, analytic estimates or axioms for the physics. -/
namespace RowsP
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd

-- Sections 1-4. Slab count, pair count and dimensions.
theorem counts (n : Nat) :
    2*(2*n) = 4*n ∧ 4*n = (n+n)+(n+n) ∧
    5+5 = 10 ∧ 5-1 = 4 ∧ 5-3 = 2 ∧ 5-4 = 1 := by omega
#print axioms counts

-- Integration by parts weights. Multiply weight exponents by 2m.
theorem weights (m j k : Nat) (jpos : 1 ≤ j) (km : k ≤ m) :
    (j-1)+(j+1) = 2*j ∧ (j-1)+j = 2*j-1 ∧
    2*(2*m-k)-2*m = 2*(m-k) := by omega
#print axioms weights

-- Finite runs used after the octave estimate.
theorem run_count (h r n : Nat)
    (hr : h*r ≤ n) (next : n < h*r + h) (hp : 1 ≤ r) :
    n ≤ 2*(h*r) ∧ n + h*r ≤ 2*n := by
  have aux : h ≤ h*r := by
    have := Nat.mul_le_mul_left h hp
    simpa using this
  omega
#print axioms run_count

variable {R : Type} [CommRing R]

-- The two opposite null stresses isolate the mixed component.
theorem null_stress (a b c : R) :
    (a + 2*b + c) - (a - 2*b + c) = 4*b := by grind
#print axioms null_stress

-- Formula (3.5). u,v denote 2b times the two boosted coordinates.
theorem boost (b E k : R) :
    let u := (1+b^2)*E + (1-b^2)*k
    let v := (1-b^2)*E + (1+b^2)*k
    u = E+k + b^2*(E-k) ∧ v = E+k - b^2*(E-k) ∧
    u^2-v^2 = 4*b^2*(E^2-k^2) := by
  dsimp
  constructor
  · grind
  constructor <;> grind
#print axioms boost

-- Eq. (3.7), cleared of denominators with delta=b*a and w^2=a.
theorem patch_cost (b w : R) :
    let a := w^2
    let δ := b*a
    b^2*δ*δ = b^4*w*(a*w) ∧ δ^2 = b^2*a^2 := by
  dsimp
  constructor <;> grind
#print axioms patch_cost

-- Eq. (5.4) local inverse slack as a polynomial identity.
theorem inverse_cost (q r : R) (h : q*r=1) :
    (q-1)*r*(q-1) = (q-1)-(1-r) := by
  have eq : (q-1)*r = q*r-r := by grind
  rw [eq, h]
  grind
#print axioms inverse_cost

-- Geometric costs in (6.4), extracting an extra factor v/t.
theorem discount (a u y : R) : (a*u*y)^2 = a^2*u^2*y^2 := by grind
#print axioms discount

-- (7.5), r*k=epsilon and Lambda=k^3.
theorem analytic_gain (r k : R) :
    r^2*k^3 = (r*k)^2*k ∧ r*k^3 = (r*k)*k^2 := by
  constructor <;> grind
#print axioms analytic_gain

-- (8.6) with Z, D, previous q, and increment d.
theorem history (z D d q : R) :
    z+D - ((z-d)+(q*D+d)) = (1-q)*D := by grind
#print axioms history

-- (9.1) after symmetrization, valid over complex scalars.
theorem two_copies (x y u v : R) :
    2*(x*y+u*v) - (x+u)*(y+v) = (x-u)*(y-v) ∧
    x*y+u*v-(x-u)*(y-v) = x*v+u*y := by
  constructor <;> grind
#print axioms two_copies

-- Section 9.1, spectral example. u=w^3, l=log u.
theorem next_atom (w l : R) :
    let u := w^3
    let v := w^4*l^2
    v^3 = u^4*l^6 ∧ v^3 = (u^2*l^3)^2 ∧
    (u*l)^4*l^2 = v^3 := by
  dsimp
  constructor
  · grind
  constructor <;> grind
#print axioms next_atom

variable [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R]

-- On the cone, the boost of energy E through b is through one.
-- u = 2b times the transformed energy.
theorem boosted_band (b E k : R) (hn : -E ≤ k) (hp : k ≤ E)
    (he : E ≤ b) (hb : b^2 ≤ 1) :
    0 ≤ E+k + b^2*(E-k) ∧ E+k + b^2*(E-k) ≤ 2*b := by
  have s : 0 ≤ b^2 := sq_nonneg
  have h1 := mul_nonneg s (sub_nonneg_iff.mpr hp)
  have h2 := mul_nonneg (sub_nonneg_iff.mpr hb) (sub_nonneg_iff.mpr hp)
  have eq : 2*E-(E+k + b^2*(E-k)) = (1-b^2)*(E-k) := by grind
  grind
#print axioms boosted_band

-- The lowering estimate (3.4) through any finite number of steps.
-- budget j is the j-fold sum of the commutator cost.
theorem lowering (f budget : Nat → R) (c : R)
    (f0 : f 0 = 0) (b0 : budget 0 = 0)
    (recF : ∀ j, f (j+1) ≤ f j+c)
    (recB : ∀ j, budget (j+1) = budget j+c) (n : Nat) :
    f n ≤ budget n := by
  induction n with
  | zero => grind
  | succ j ih =>
    have := recF j
    rw [recB]
    grind
#print axioms lowering

-- Quadratic absorptions (5.4), (5.5) and (8.2).
theorem quadratic (x y : R) : 2*x*y ≤ x^2+y^2 := by
  have h : 0 ≤ (x-y)^2 := sq_nonneg
  have eq : x^2+y^2-2*x*y = (x-y)^2 := by grind
  exact sub_nonneg_iff.mp (eq.symm ▸ h)
#print axioms quadratic

-- A positive quadratic A + u*s + B*u^2 cannot dip below zero.
theorem slope (A B s : R) (hb : 0 < B)
    (test : 0 ≤ 4*B^2*A-2*B*s^2+B*s^2) :
    s^2 ≤ 4*A*B := by
  by_cases h : s^2 ≤ 4*A*B
  · exact h
  have p := mul_pos hb (show 0 < s^2-4*A*B by grind)
  have eq : (4*B^2*A-2*B*s^2+B*s^2) + B*(s^2-4*A*B) = 0 := by grind
  grind
#print axioms slope

-- Cost of the inverse on the low part and the high-energy tail.
theorem fractions (x y e : R) (hex : x ≤ y+e) (hy : 2*y ≤ x) :
    x ≤ 2*e := by grind
#print axioms fractions

-- (8.6) forces a constant drop in square root above threshold.
theorem root_drop (x y c : R) (px : 0 < x) (ny : 0 ≤ y)
    (mono : y ≤ x) (nc : 0 ≤ c) (drop : 2*c*x ≤ x^2-y^2) :
    y+c ≤ x := by
  by_cases h : y+c ≤ x
  · exact h
  have hp := mul_pos (show 0 < y+c-x by grind) (show 0 < x+y by grind)
  have hn := mul_nonneg nc (sub_nonneg_iff.mpr mono)
  have eq : (y+c-x)*(x+y) + c*(x-y) + (x^2-y^2-2*c*x) = 0 := by grind
  grind
#print axioms root_drop

-- Arbitrary-length descent without any assumption on how many
-- consecutive indices are above the threshold. spent j = j*c.
theorem descent (x spent : Nat → R) (c L : R)
    (nc : 0 ≤ c) (nl : 0 ≤ L)
    (positive : ∀ j, 0 ≤ x j) (mono : ∀ j, x (j+1) ≤ x j)
    (drop : ∀ j, L < x j → 2*c*x j ≤ (x j)^2-(x (j+1))^2)
    (start : spent 0 = 0) (step : ∀ j, spent (j+1) = spent j+c)
    (n : Nat) (stop : x 0 < spent n) : x n ≤ L := by
  have budget (j : Nat) : L < x j → x j + spent j ≤ x 0 := by
    induction j with
    | zero => grind
    | succ j ih =>
      intro h
      have m := mono j
      have p : L < x j := by grind
      have d := root_drop (x j) (x (j+1)) c (by grind) (positive (j+1)) m nc (drop j p)
      have prev := ih p
      rw [step]
      grind
  have hn := positive n
  have bn := budget n
  grind
#print axioms descent

end RowsP
