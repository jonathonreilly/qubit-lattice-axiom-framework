import Std

/- This file deals with arbitrary linearly ordered commutative rings
   in the core Lean hierarchy. No analytic operator hypotheses proved. -/
namespace Iteration
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd
variable {R : Type} [CommRing R]

-- h,D are positive in the application. b^2 D = h and b D = U.
theorem boost (h D b U : R) (eq : b^2 * D = h) (eu : b*D = U) :
    h+b^2*D = 2*b*U ∧ h*D = U^2 := by
  subst h
  subst U
  constructor <;> grind
#print axioms boost

-- 1 - q^2 for the contour square root, before division.
theorem radius (t u a v q : R)
    (re : v^2-a^2*q^2 = t^2+u^2-a^2) (im : v*q = t) :
    (1-q^2)*(t^2+u^2+a^2*q^2) = u^2 := by
  have h : (1-q^2)*(t^2+u^2+a^2*q^2) - u^2 =
      (t-v*q)*(t+v*q) + q^2*(v^2-a^2*q^2-(t^2+u^2-a^2)) := by grind
  rw [im, re] at h
  grind
#print axioms radius

variable [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R]

-- The two nonnegative terms left by the shifted contour.
theorem contour_cost (D H k v : R) (hv : H*v=k) :
    4*D*k ≤ (D*H+v)^2 := by
  subst k
  have h : 0 ≤ (D*H-v)^2 := sq_nonneg
  have eq : (D*H+v)^2 - 4*D*(H*v) = (D*H-v)^2 := by grind
  exact sub_nonneg_iff.mp (eq.symm ▸ h)
#print axioms contour_cost

-- One induction step with D = K B.
theorem one_step (D M e z : R) (hd : 0 ≤ D) (he : 0 ≤ e)
    (hz : 0 ≤ z) (h : z ≤ M*e) (small : D*(M^2+1)*e ≤ M) :
    D*(z^2+e^2) ≤ M*e := by
  have h1 := mul_nonneg he (sub_nonneg_iff.mpr small)
  have h2 := mul_nonneg (mul_nonneg hd (sub_nonneg_iff.mpr h))
      (show 0 ≤ M*e+z by grind)
  have eq : M*e-D*(z^2+e^2) =
      e*(M-D*(M^2+1)*e) + D*(M*e-z)*(M*e+z) := by grind
  apply sub_nonneg_iff.mp
  rw [eq]
  grind
#print axioms one_step

-- q is the sequence B^j. The last premise is the needed
-- Archimedean divergence, made explicit here.
theorem kill (D M e y : R) (q x : Nat → R) (hd : 0 ≤ D) (he : 0 ≤ e)
    (hy : 0 ≤ y) (hq : ∀ j, 0 ≤ q j) (hx : ∀ j, y ≤ x j)
    (init : q 0 * x 0 ≤ M*e)
    (rec : ∀ j, q (j+1)*x (j+1) ≤ D*((q j * x j)^2+e^2))
    (small : D*(M^2+1)*e ≤ M)
    (diverges : ∀ a : R, 0 < a → ∃ j, M*e < q j*a) : y = 0 := by
  have bounded (j : Nat) : q j * x j ≤ M*e := by
    induction j with
    | zero => exact init
    | succ j ih =>
      have hx0 : 0 ≤ x j := Std.IsPreorder.le_trans _ _ _ hy (hx j)
      exact Std.IsPreorder.le_trans _ _ _ (rec j)
        (one_step D M e (q j*x j) hd he (mul_nonneg (hq j) hx0) ih small)
  by_cases hp : 0 < y
  · obtain ⟨j, hj⟩ := diverges y hp
    have hj' := mul_le_mul_of_nonneg_left (hx j) (hq j)
    have hj'' := bounded j
    grind
  · grind
#print axioms kill

end Iteration
