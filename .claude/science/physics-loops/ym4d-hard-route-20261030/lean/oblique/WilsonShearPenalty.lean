import WilsonShearNear

/-! Replace the earlier ordinary pair by a twelfth difference
within the short table. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

def skipSize (k : ℕ) := width k
def delta (k : ℕ) : ℝ[X] := (C 64 * (1-X^(skipSize k)))^12

theorem skip (k : ℕ) : R (k+1)^4 = 16 * (skipSize k:ℝ) := by
  rw [R_succ,skipSize,size]
  ring

theorem degree (k : ℕ) : (delta k).natDegree ≤ 2*width (k+1) := by
  rw [delta,natDegree_pow]
  have b : (C 64 * (1-X^(skipSize k)) : ℝ[X]).natDegree ≤ skipSize k := by
    refine natDegree_mul_le.trans ?_
    rw [natDegree_C,zero_add]
    exact (natDegree_sub_le _ _).trans (by simp)
  have e : width (k+1) = 16*skipSize k := by exact_mod_cast (size (k+1)).trans (skip k)
  omega

theorem pay (k : ℕ) {x : ℝ} (h : 0 ≤ x)
    (small : x = 0 ∨ R (k+1)^4 * log x ≤ -(1/2)) :
    1 ≤ (delta k).eval x := by
  have bound : x^(skipSize k) ≤ 63/64 := by
    rcases small with z|l
    · rw [z,zero_pow (by unfold skipSize width; positivity : skipSize k ≠ 0)]
      norm_num
    rcases h.eq_or_lt with z|p
    · rw [← z,zero_pow (by unfold skipSize width; positivity : skipSize k ≠ 0)]
      norm_num
    rw [skip] at l
    have a := Real.add_one_le_exp (-((skipSize k:ℝ) * log x))
    rw [exp_neg,exp_nat_mul,exp_log p,← one_div] at a
    have b := (le_div_iff₀ (by positivity : 0 < x^skipSize k)).mp a
    linarith only [b,mul_le_mul_of_nonneg_right l (pow_nonneg p.le (skipSize k))]
  rw [delta,eval_pow,eval_mul,eval_C,eval_sub,eval_one,eval_pow,eval_X]
  exact one_le_pow₀ (by linarith)

theorem covered (k : ℕ) (x : ℝ) (h : 0 ≤ x) :
    ((pulse (k+1)).eval x)^2 ≤ x^(after (k+1)) + (delta k).eval x := by
  by_cases a : x = 0 ∨ R (k+1)^4 * log x ≤ -(1/2)
  · have b : x ≤ 1 := by
      by_contra! y
      have l := log_pos y
      have r := R_pos (k+1)
      exact (not_or.mpr ⟨(lt_trans zero_lt_one y).ne',not_le.mpr
        (lt_trans (by norm_num : -(1/2:ℝ)<0) (by positivity))⟩) a
    have u := unit (2*(k+1)) h b
    rw [pulse,eval_pow]
    exact le_add_of_nonneg_of_le (pow_nonneg h _)
      ((pow_le_one₀ (pow_nonneg u.1 _) (pow_le_one₀ u.1 u.2)).trans (pay k h a))
  rw [not_or,not_le] at a
  refine le_add_of_le_of_nonneg (long _ (lt_of_le_of_ne h (Ne.symm a.1)) a.2.le) ?_
  rw [delta,eval_pow]
  positivity

#print axioms degree
#print axioms pay
#print axioms covered
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
