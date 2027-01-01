import Thermal.RibbonSum
import Thermal.RestrictedWilson

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {d : ℕ} {w β : ℝ} {s : Plaquettes N}

def ribbonRate (w : ℝ) := Real.exp (-(32*w + 16))

theorem ribbon_score_nonneg (β : ℝ) (s : Plaquettes N) (U : Config N) :
    0 ≤ scorePatch β (1/2) s U :=
  mul_nonneg (pow_nonneg (by norm_num) _) (Real.exp_pos _).le

theorem ribbon_large (hs : (s.card:ℝ) ≤ d*w) {U : Config N}
    (hh : (d:ℝ)*(4*w+2) ≤ β*totalLoss s U) :
    1 ≤ Real.exp (-(d:ℝ)) * scorePatch β (1/2) s U := by
  have hl : -1 ≤ Real.log (1/2) := by
    rw [one_div,Real.log_inv,neg_le_neg_iff]
    linarith only [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)]
  have hp := mul_le_mul_of_nonneg_left hl (by positivity : 0 ≤ (s.card:ℝ))
  unfold scorePatch
  have he : (1/2:ℝ)^(2*s.card) = Real.exp (↑(2*s.card:ℕ)*Real.log (1/2)) := by
    rw [Real.exp_nat_mul,Real.exp_log (by norm_num : (0:ℝ) < 1/2)]
  rw [he,← Real.exp_add,← Real.exp_add,
    Real.one_le_exp_iff]
  push_cast
  linarith only [hs,hh,hp]

theorem ribbon_budget (hs : (s.card:ℝ) ≤ d*w) (U V : Config N) (D : Fin d → ℝ)
    (hd : (∑ i, max (D i) 0) ≤ 4 * β * (totalLoss s U + totalLoss s V)) :
    ∏ i, unpaired (D i) ≤ Real.exp (-(d * ribbonRate w)) +
      Real.exp (-(d:ℝ)) * (scorePatch β (1/2) s U + scorePatch β (1/2) s V) := by
  have hu := ribbon_score_nonneg β s U
  have hv := ribbon_score_nonneg β s V
  by_cases hb : (∑ i, max (D i) 0) ≤ d*(32*w+16)
  · exact (unpaired_prod D hb).trans (le_add_of_nonneg_right
      (mul_nonneg (Real.exp_pos _).le (add_nonneg hu hv)))
  refine (Finset.prod_le_one (fun i _ => (unpaired_range (D i)).1)
    (fun i _ => (unpaired_range (D i)).2)).trans
      (le_trans ?_ (le_add_of_nonneg_left (Real.exp_pos _).le))
  rw [mul_add]
  by_cases hh : (d:ℝ)*(4*w+2) ≤ β*totalLoss s U
  · exact (ribbon_large hs hh).trans (le_add_of_nonneg_right (mul_nonneg (Real.exp_pos _).le hv))
  exact (ribbon_large hs (show (d:ℝ)*(4*w+2) ≤ β*totalLoss s V by
    linarith only [hd,hb,hh])).trans (le_add_of_nonneg_left (mul_nonneg (Real.exp_pos _).le hu))

#print axioms ribbon_score_nonneg
#print axioms ribbon_large
#print axioms ribbon_budget
end
end GapChain.Thermal
