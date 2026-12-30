import WilsonScreenTrace
import WilsonScreenSplit

/-!
Keep the squared norm and the pairing in a single quadratic.
After a step of averaging its form is unchanged except for r.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def trialQ (r : ℕ) (t : ℝ) (f b : Obs G N) : Obs G N :=
  let u := ((choose β).x^2)^r
  (t^2*((1-u)/4)) • (1 : Obs G N) + (t^2*u) • (f*f) -
    (2*t*meanStep β^r) • (f*b)

variable (r : ℕ) (t : ℝ) {f b : Obs G N}

omit [NeZero N] in
theorem advanceQ {p : Face N} (h : singleVisit p f) (ext : outside p b) :
    forward β p (trialQ β r t f b) =
      (8:ℝ) • trialQ β (r+1) t f b - (2:ℝ) • trialQ β r t f b := by
  ext U
  have eq (i : Move) : b (rot β p i U) = b U :=
    (ext U _ (unchanged _ _ _ _ _ U)).symm
  obtain ⟨a,c⟩ := rolls β p h U
  simp only [forward,moved,trialQ,ContinuousMap.sum_apply,ContinuousMap.coe_mk,
    ContinuousMap.add_apply,ContinuousMap.sub_apply,ContinuousMap.mul_apply,
    ContinuousMap.one_apply,ContinuousMap.smul_apply,smul_eq_mul,mul_one,eq,
    sum_sub_distrib,sum_add_distrib,sum_const,six,nsmul_eq_mul,Nat.cast_ofNat,
    ← mul_sum,← sum_mul,← sq,ContinuousMap.pow_apply,a,c]
  rw [pow_succ _ r,pow_succ _ r,meanStep]
  ring

omit [NeZero N] in
theorem pointQ (U : Field G N) (h : |f U| ≤ 1) :
    -(peak β r) * (b*b) U ≤ trialQ β r t f b U := by
  let u := ((choose β).x^2)^r
  have hi : u ≤ 1 := pow_le_one₀ (sq_nonneg _)
    (pow_le_one₀ (choose β).pos (choose β).hi)
  have a : f U ^ 2 ≤ 1 := by simpa using pow_le_pow_left₀ (abs_nonneg _) h 2
  have c : high β r * (t*f U)^2 ≤
      t^2*((1-u)/4) + t^2*u*(f U*f U) := by
    change (1+3*u)/4 * (t*f U)^2 ≤ _
    linarith only [mul_nonneg (sq_nonneg t)
      (mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr a))]
  have k : -(peak β r) * (b U * b U) ≤
      high β r * (t*f U)^2 - 2*t*meanStep β^r*(f U*b U) := by
    rw [peak,← pow_mul,Nat.mul_comm,pow_mul]
    have := high_pos β r
    field_simp
    nlinarith only [sq_nonneg (high β r * t * f U - meanStep β ^ r * b U)]
  simp only [trialQ,ContinuousMap.sub_apply,ContinuousMap.add_apply,
    ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.mul_apply,ContinuousMap.one_apply,mul_one]
  exact k.trans (sub_le_sub c le_rfl)

#print axioms advanceQ
#print axioms pointQ
end ObliqueWilson.Response.Screen
