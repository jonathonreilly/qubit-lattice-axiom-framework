import ArmFootprint

/-! A weighted comparison for any centered bounded target,
using only updates that leave it unchanged. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Mixing
open ObliqueWilson.Local

theorem compare (small : |β| ≤ 1/64000)
    (w : Site N → ℝ) (wp : ∀ i, 0 < w i)
    (near : ∀ i j, j ∈ nbr i → w j ≤ 4*w i)
    (f : Obs G N) (fixed : ∀ i, w i < 1 → ∀ U V, f (put i U V) = f U)
    (zero : (∫ U, f U ∂law G N β) = 0)
    (g : Obs G N) (c : Site N → ℝ) (start : Osc g c) :
    bil β f g ≤ Local.cost w c * ∫ U, |f U| ∂law G N β := by
  let μ := law G N β
  let m := ∫ U, |f U| ∂μ
  let v := bil β f g
  by_cases p : 0 < m
  · apply (div_le_iff₀ p).mp
    let R (u : Field G N → ℝ) := Continuous u ∧ (∫ U, u U * f U ∂μ) = v
    apply Local.comparison R w wp _ _ _ (f:=g) ⟨g.continuous,rfl⟩ start
    · intro u b a h
      exact (div_le_iff₀ p).mpr (a.2.ge.trans (Band.rough_mask β f zero a.1 h))
    · intro u b a h i inside
      refine ⟨Local.update i β u,raised (nbr i) i b,⟨update_cont i β ct a.1,?_⟩,
        Local.spread (su_bound 2 (by decide)) small ct a.1 h i,
        reduction wp h.pos (count_nbr i) i (near i)⟩
      exact (Local.preserve i β ct a.1 f.continuous (fixed i inside)).trans a.2
  · have e : m = 0 := le_antisymm (not_lt.mp p) (integral_nonneg fun _ => abs_nonneg _)
    have h : v ≤ (∑ i, c i) * m := Band.rough_mask β f zero g.continuous start
    change v ≤ Local.cost w c * m
    rw [e,mul_zero] at h ⊢
    exact h

#print axioms compare
end Mixing
end Arm
end ObliqueWilson.Time.Shear.Ward
