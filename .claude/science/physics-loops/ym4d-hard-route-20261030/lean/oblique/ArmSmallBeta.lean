import ArmTimeRadius
import ArmOscillation

/-! Small plaquette coefficient on a finite periodic Wilson
lattice. This estimate has no volume factor. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Mixing
open ObliqueWilson.Local

theorem exponential (small : |β| ≤ 1/64000) {t : ℕ} (ok : 2*t ≤ N) :
    |V β (clover N) t| ≤ 64000 / 2^t := by
  let f := slide 2 (t:ZMod N) (clover N)
  let w := Local.price (temporal N) (Time.point t)
  have l : (∫ U, |f U| ∂law G N β) ≤ 2 := by
    have h := integral_mono
      (f.continuous.abs.integrable_of_hasCompactSupport (μ:=law G N β)
        (HasCompactSupport.of_compactSpace _))
      (integrable_const (2:ℝ)) (fun U => show |f U| ≤ 2 from bounded (move (Time.point t) U))
    simpa only [integral_const,probReal_univ,one_smul] using h
  have a (g : Obs G N) (o : Osc g Local.source) : bil β f g ≤ 64000 / 2^t := by
    have h := compare β small w (price_pos _ _) (price_near _ _) f
      (keep odd t) (centered β odd _) g _ o
    have p : Local.cost w Local.source ≤ 32000 / 2^t := by
      simpa only [length ok] using first_cost (temporal N) (Time.point t)
    exact h.trans ((mul_le_mul p l (integral_nonneg fun _ => abs_nonneg _)
      (by positivity)).trans_eq (by ring))
  have b := a _ start
  have c := a (-clover N) (by
    refine ⟨start.pos,?_⟩
    intro i U V e
    simp only [ContinuousMap.neg_apply,neg_sub_neg,abs_sub_comm (clover N V)]
    exact start.change _ _ _ e)
  rw [map_neg] at c
  rw [V,Columns.cross,Columns.sym,abs_neg,abs_le]
  exact ⟨neg_le.mp c,b⟩

theorem finite (small : |β| ≤ 1/64000) {t : ℕ} (ok : 2*t ≤ N) :
    2^t * |V β (stress β N) t| ≤ 64000 * β^2 := by
  have a := (le_div_iff₀ (by positivity : (0:ℝ) < 2^t)).mp (exponential β small ok)
  rw [stress,rescale,abs_mul,abs_of_nonneg (sq_nonneg _)]
  linarith only [mul_le_mul_of_nonneg_left a (sq_nonneg β)]

#print axioms exponential
#print axioms finite
end Mixing
end Arm
end ObliqueWilson.Time.Shear.Ward
