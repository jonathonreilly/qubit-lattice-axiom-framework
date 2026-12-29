import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-!
Moment of posterior overlap. The reference measure is the product
of all the lists before planting. w i is the likelihood given the
true slot vector i, multiplied by its prior mass. The two samples
are conditionally independent given the observed lists.
-/
noncomputable section
open Finset MeasureTheory
namespace HaarLists

variable {I Ω : Type*} [Fintype I] [MeasurableSpace Ω]

def pairs (w : I → Ω → ℝ) (f : I → I → ℝ) (x : Ω) :=
  ∑ i, ∑ j, w i x * w j x * f i j

def planted (w : I → Ω → ℝ) (f : I → I → ℝ) (x : Ω) :=
  pairs w f x / ∑ i, w i x

omit [MeasurableSpace Ω] in
theorem pointwise (w : I → Ω → ℝ) (f : I → I → ℝ) (x : Ω)
    (hw : ∀ i, 0 ≤ w i x) (hz : 0 < ∑ i, w i x) :
    planted w f x ^ 2 ≤ pairs w (fun i j => f i j ^ 2) x := by
  let z := ∑ i, w i x
  let a := pairs w f x / z^2
  have eq : pairs w (fun i j => 2*a * f i j - a^2) x =
      2*a * pairs w f x - a^2*z^2 := by
    unfold pairs z
    rw [sq (∑ i, w i x),show (∑ i, w i x) * ∑ i, w i x = ∑ i, ∑ j, w i x * w j x from by
      rw [sum_mul]; simp_rw [mul_sum]]
    simp only [mul_sum,← sum_sub_distrib]
    apply sum_congr rfl; intro i _
    apply sum_congr rfl; intro j _
    ring
  refine le_trans (b := pairs w (fun i j => 2*a * f i j - a^2) x) ?_ ?_
  · rw [eq]
    change (pairs w f x / z)^2 ≤ _
    have h : 0 < z := hz
    unfold a
    field_simp
    nlinarith
  · unfold pairs
    apply sum_le_sum; intro i _
    apply sum_le_sum; intro j _
    exact mul_le_mul_of_nonneg_left (by nlinarith [sq_nonneg (f i j - a)])
      (mul_nonneg (hw i) (hw j))

variable {μ : Measure Ω} [IsProbabilityMeasure μ]

theorem moments (w : I → Ω → ℝ) (f : I → I → ℝ)
    (hw : ∀ x i, 0 ≤ w i x) (hz : ∀ x, 0 < ∑ i, w i x)
    (hp : Integrable (planted w f) μ)
    (hi : ∀ i j, Integrable (fun x => w i x * w j x) μ) :
    (∫ x, planted w f x ∂μ)^2 ≤
    ∑ i, ∑ j, (∫ x, w i x * w j x ∂μ) * (f i j)^2 := by
  let m := ∫ x, planted w f x ∂μ
  have hi' := fun (i j : I) => (hi i j).mul_const (f i j ^ 2)
  have H : Integrable (pairs w (fun i j => f i j ^ 2)) μ :=
    integrable_finsetSum _ (fun i _ => integrable_finsetSum _ (fun j _ => hi' i j))
  have r : (∫ x, pairs w (fun i j => f i j ^ 2) x ∂μ) =
      ∑ i, ∑ j, (∫ x, w i x * w j x ∂μ) * (f i j)^2 := by
    unfold pairs
    rw [integral_finsetSum]
    · apply sum_congr rfl; intro i _
      rw [integral_finsetSum _ (fun j _ => hi' i j)]
      simp_rw [integral_mul_const]
    · exact fun i _ => integrable_finsetSum _ (fun j _ => hi' i j)
  rw [← r]
  have p := (hp.const_mul (2*m)).sub (integrable_const (m^2))
  apply le_trans _ (integral_mono p H ?_)
  · simp only [Pi.sub_apply,integral_sub (hp.const_mul _) (integrable_const _),
      integral_const_mul,integral_const,probReal_univ,one_smul]
    unfold m
    nlinarith
  · intro x
    change 2*m*planted w f x - m^2 ≤ _
    exact le_trans (by nlinarith [sq_nonneg (m-planted w f x)]) (pointwise w f x (hw x) (hz x))

variable {E : Type*} [Fintype E] [DecidableEq E] {N : ℕ}

def agree (i j : E → Fin N) : ℕ := (univ.filter (fun e => i e = j e)).card

theorem overlap_sum (i : E → Fin N) (d : ℝ) :
    ∑ j : E → Fin N, d^agree i j = ((N:ℝ)-1+d)^Fintype.card E := by
  calc
    _ = ∑ j : E → Fin N, ∏ e, if i e = j e then d else 1 := by
      apply sum_congr rfl; intro j _
      simp [agree, ← prod_filter]
    _ = ∏ e, ∑ n : Fin N, if i e = n then d else 1 := by
      exact (Fintype.prod_sum (fun e n => if i e = n then d else (1:ℝ))).symm
    _ = _ := by
      have t (e : E) : ∑ n : Fin N, (if i e = n then d else 1) = (N:ℝ)-1+d := by
        calc
          _ = ∑ n : Fin N, (1 + if i e = n then d-1 else 0) := by
            apply sum_congr rfl; intro n _; split <;> ring
          _ = _ := by simp [sum_add_distrib]; ring
      simp [t]

/-- Moment bound with D the marginal L² cost per common link.
The integral is under the reference law. The planted density
is already included in the integrand. -/
theorem posterior [NeZero N] (w : (E → Fin N) → Ω → ℝ) (D t : ℝ)
    (hw : ∀ x i, 0 ≤ w i x) (hz : ∀ x, 0 < ∑ i, w i x)
    (hp : Integrable (planted w (fun i j => t^agree i j)) μ)
    (hi : ∀ i j, Integrable (fun x => w i x * w j x) μ)
    (joint : ∀ i j, (∫ x, w i x * w j x ∂μ) ≤
      D^agree i j / ((N:ℝ)^Fintype.card E)^2) :
    (∫ x, planted w (fun i j => t^agree i j) x ∂μ)^2 ≤
      (((N:ℝ)-1 + D*t^2)/N)^Fintype.card E := by
  apply (moments w (fun i j => t^agree i j) hw hz hp hi).trans
  have h (i j : E → Fin N) :
      (∫ x, w i x * w j x ∂μ) * (t^agree i j)^2 ≤
      (D*t^2)^agree i j / ((N:ℝ)^Fintype.card E)^2 := by
    apply (mul_le_mul_of_nonneg_right (joint i j) (sq_nonneg _)).trans
    rw [div_mul_eq_mul_div, mul_pow,← pow_mul,← pow_mul, Nat.mul_comm (agree i j),pow_mul t]
  apply (sum_le_sum (fun i (_ : i ∈ univ) =>
    sum_le_sum (fun j (_ : j ∈ univ) => h i j))).trans
  simp_rw [← sum_div,overlap_sum]
  rw [sum_const, card_univ, nsmul_eq_mul,Fintype.card_fun,Fintype.card_fin]
  push_cast
  rw [div_pow]
  have n : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  field_simp
  exact le_rfl

#print axioms posterior
#print axioms pointwise
#print axioms moments
#print axioms overlap_sum
end HaarLists
