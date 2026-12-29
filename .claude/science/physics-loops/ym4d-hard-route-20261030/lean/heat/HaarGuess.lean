import HaarPosterior
import Mathlib.Analysis.SpecialFunctions.Exp

/-!
Converting overlap into an upper bound on the number of true
positions found by an arbitrary rule using all lists.
-/
noncomputable section
open Real Finset MeasureTheory
namespace HaarLists

variable {E Ω : Type*} [Fintype E] [DecidableEq E] {N : ℕ}
local notation "Λ" => E → Fin N

def score (w : Λ → Ω → ℝ) (g : Ω → Λ) (x : Ω) :=
  ∑ i, w i x * agree i (g x)

omit [DecidableEq E] in
theorem match_count (i j : Λ) :
    (agree i j : ℝ) = ∑ e, if i e = j e then (1:ℝ) else 0 := by
  simp [agree]

theorem single (p : Λ → ℝ) (hp : ∀ i, 0 ≤ p i) (g : Λ) (r : ℝ) (e : E) :
    2*r * (∑ i, p i) * (∑ i, p i * (if i e = g e then 1 else 0)) ≤
    (∑ i, ∑ j, p i * p j * (if i e = j e then 1 else 0)) + r^2*(∑ i, p i)^2 := by
  let y := ∑ i, p i * (if i e = g e then 1 else 0)
  have h : y^2 ≤ ∑ i, ∑ j, p i * p j * (if i e = j e then 1 else 0) := by
    unfold y
    rw [sq,sum_mul]
    apply sum_le_sum; intro i _; rw [mul_sum]
    apply sum_le_sum; intro j _
    by_cases a : i e = g e
    · simp [a,eq_comm]
    · simp only [if_neg a,mul_zero,zero_mul]
      split
      · exact mul_nonneg (mul_nonneg (hp i) (hp j)) zero_le_one
      · simp
  linarith only [h,sq_nonneg (y-r*∑ i, p i)]

theorem predict (w : Λ → Ω → ℝ) (x : Ω) (g : Ω → Λ)
    (hp : ∀ i, 0 ≤ w i x) (r : ℝ) :
    2*r * (∑ i, w i x) * score w g x ≤
      pairs w (fun i j => agree i j) x +
        Fintype.card E * (r^2 * (∑ i, w i x)^2) := by
  have h := sum_le_sum (s := univ) (fun e _ => single (fun i => w i x) hp (g x) r e)
  rw [sum_add_distrib,sum_const,card_univ,nsmul_eq_mul,← mul_sum] at h
  unfold score pairs
  simp_rw [match_count, mul_sum]
  -- Put the link sum on the outside in both terms.
  simp only [mul_sum] at h
  refine le_trans (le_of_eq ?_) (h.trans (le_of_eq ?_))
  · rw [sum_comm]
  · congr 1
    rw [sum_comm]
    apply sum_congr rfl; intro i _
    rw [sum_comm]

theorem tangent (w : Λ → Ω → ℝ) (x : Ω) (g : Ω → Λ)
    (hp : ∀ i, 0 ≤ w i x) (hz : 0 < ∑ i, w i x) (r v : ℝ) :
    exp v * ((1-Fintype.card E*r^2-v) * (∑ i, w i x) + 2*r * score w g x) ≤
      planted w (fun i j => exp 1 ^ agree i j) x := by
  let z := ∑ i, w i x
  let l := pairs w (fun i j => agree i j) x
  have q : exp v * ((1-v)*z^2 + l) ≤ pairs w (fun i j => exp 1 ^ agree i j) x := by
    unfold l pairs z
    rw [sq, sum_mul]
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_le_sum; intro i _
    apply sum_le_sum; intro j _
    have u := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left (add_one_le_exp ((agree i j : ℝ) - v)) (exp_pos v).le)
      (mul_nonneg (hp i) (hp j))
    rw [← exp_add,show v + ((agree i j:ℝ) - v) = (agree i j:ℝ) by ring] at u
    rw [← exp_nat_mul, mul_one]
    linarith only [u]
  apply (le_div_iff₀ hz).mpr
  apply le_trans _ q
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
  unfold z l
  linarith only [predict w x g hp r]

variable [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- The score is the expected number of correct positions. Its
ratio to the number of links is at most sqrt((D e² - 1)/(2N)). -/
theorem accuracy [NeZero N] [Nonempty E] (w : Λ → Ω → ℝ) (g : Ω → Λ) (D : ℝ)
    (hw : ∀ x i, 0 ≤ w i x) (hz : ∀ x, 0 < ∑ i, w i x)
    (hp : Integrable (planted w (fun i j => exp 1 ^ agree i j)) μ)
    (hi : ∀ i j, Integrable (fun x => w i x * w j x) μ)
    (joint : ∀ i j, (∫ x, w i x * w j x ∂μ) ≤
      D^agree i j / ((N:ℝ)^Fintype.card E)^2)
    (hd : 1 ≤ D)
    (hs : Integrable (score w g) μ)
    (hm : Integrable (fun x => ∑ i, w i x) μ)
    (mass : ∫ x, ∑ i, w i x ∂μ = 1) :
    2*((∫ x, score w g x ∂μ) / Fintype.card E)^2 ≤ (D*(exp 1)^2 - 1)/N := by
  let m := (Fintype.card E:ℝ)
  have pm : 0 < m := by unfold m; exact_mod_cast Fintype.card_pos
  let r := (∫ x, score w g x ∂μ)/m
  let v := m*r^2
  let d := (D*(exp 1)^2 - 1)/N
  have lb : exp v ≤ ∫ x, planted w (fun i j => exp 1 ^ agree i j) x ∂μ := by
    have hi' := ((hm.const_mul (1-m*r^2-v)).add (hs.const_mul (2*r))).const_mul (exp v)
    apply le_trans _ (integral_mono hi' hp (fun x => tangent w x g (hw x) (hz x) r v))
    simp only [Pi.add_apply,integral_const_mul,
      integral_add (hm.const_mul _) (hs.const_mul _),mass]
    have eq : ∫ x, score w g x ∂μ = r*m := (div_mul_cancel₀ _ pm.ne').symm
    rw [eq]; unfold v
    exact le_of_eq (by ring)
  have ub := (pow_le_pow_left₀ (exp_pos _).le lb 2).trans
    (posterior w D (exp 1) hw hz hp hi joint)
  have pn : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne N)
  have ep : 1 ≤ exp 1 := one_le_exp_iff.mpr zero_le_one
  have pd : 0 ≤ d := div_nonneg
    (sub_nonneg.mpr (one_le_mul_of_one_le_of_one_le hd (one_le_pow₀ ep))) pn.le
  rw [show ((N:ℝ) - 1 + D*(exp 1)^2)/N = d+1 by unfold d; field_simp; ring] at ub
  have z := ub.trans (pow_le_pow_left₀ (by linarith : 0 ≤ d + 1)
    (add_one_le_exp d) (Fintype.card E))
  rw [← exp_nat_mul,← exp_nat_mul,exp_le_exp] at z
  change 2*r^2 ≤ d
  apply le_of_mul_le_mul_left _ pm
  norm_num at z
  change 2*(m*r^2) ≤ m*d at z
  linarith only [z]

#print axioms accuracy
end HaarLists
